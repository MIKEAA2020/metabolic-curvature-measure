#!/usr/bin/env python3
"""Replay only the pinned M4c event census/segment-LS flux-jump pipeline.

Runs the exact event-extraction functions from m4c_regime_dial.py at the
pinned commit. It deliberately does not run the costly smoothing/dial
sections. Compare the recomputed segment-LS vectors against the committed
m4c_cut_events.csv, and preserve those vectors as NPZ for later comparison
with AX-8c's separate local-probe estimator.
"""
from pathlib import Path
import hashlib, json, os, re, subprocess, sys, time
import numpy as np, pandas as pd

ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'external_sources/m4c_regime_dial.py_c796b89.py'
MODEL=ROOT/'m1_detector_inputs/data__bigg_models__iML1515.json'
PINNED=ROOT/'external_sources/m4c_cut_events.csv'
ENGINE=ROOT/'m1_detector_inputs/PINNED_LP_ENGINE.PY'
SUFFIX=os.environ.get('V37_M4C_REPLAY_SUFFIX','').strip()
TAG='_'+SUFFIX if SUFFIX else ''
OUTJSON=ROOT/f'V37_M4C_SEGMENT_LS_REPLAY{TAG}.json'
OUTCSV=ROOT/f'V37_M4C_SEGMENT_LS_REPLAY{TAG}.csv'
OUTNPZ=ROOT/f'V37_M4C_SEGMENT_LS_JUMP_VECTORS{TAG}.npz'
def scipy_linprog_highs_version():
    code="from scipy.optimize import linprog; linprog([1.], bounds=[(0,None)], method='highs', options={'disp':True})"
    p=subprocess.run([sys.executable,'-c',code],capture_output=True,text=True,timeout=30)
    m=re.search(r'Running HiGHS\s+([0-9]+\.[0-9]+\.[0-9]+)',p.stdout+p.stderr)
    return m.group(1) if m else 'unknown'
STAGE=Path('/tmp/v37_m4c_replay_root')
(STAGE/'data/bigg_models').mkdir(parents=True,exist_ok=True)
(STAGE/'download/m4').mkdir(parents=True,exist_ok=True)
model_link=STAGE/'data/bigg_models/iML1515.json'
if model_link.exists() or model_link.is_symlink(): model_link.unlink()
model_link.symlink_to(MODEL)
engine_link=STAGE/'lp_engine.py'
if engine_link.exists() or engine_link.is_symlink(): engine_link.unlink()
engine_link.symlink_to(ENGINE)
sys.path.insert(0,str(STAGE))
# Execute the pinned module definitions with only its hard-coded workspace root
# redirected to our local staged input tree; no source algorithm is rewritten.
text=SOURCE.read_text()
old='BASE = "/home/z/my-project"'
assert old in text
text=text.replace(old, f'BASE = {str(STAGE)!r}',1)
ns={'__name__':'m4c_segment_replay_module','__file__':str(SOURCE)}
exec(compile(text,str(SOURCE),'exec'),ns)
t0=time.time();eng,bi=ns['build']();sv=ns['Solver'](eng,bi)
ts,vs,events,slopes,jumps,telesc=ns['cut_and_events'](sv)
ref=pd.read_csv(PINNED).sort_values('t_event').reset_index(drop=True)
recomp=pd.DataFrame({'t_event_recomputed':events,'jump_L2_recomputed':np.linalg.norm(jumps,axis=1)})
joined=ref.sort_values('t_event').reset_index(drop=True).join(recomp)
joined['event_t_abs_difference_positional']=np.abs(joined.t_event_recomputed-joined.t_event)
joined['jump_L2_abs_difference_positional']=np.abs(joined.jump_L2_recomputed-joined.jump_L2)
joined['kinked_recomputed']=joined.jump_L2_recomputed>1e-6
coord_match_indices=[None]*len(ref);used_recomputed=set();coord_match_differences=[None]*len(ref)
for i,pinned_t in enumerate(ref.t_event.to_numpy()):
    candidates=[j for j,recomputed_t in enumerate(events) if j not in used_recomputed and abs(float(recomputed_t)-float(pinned_t))<1e-8]
    if candidates:
        j=min(candidates,key=lambda q:abs(float(events[q])-float(pinned_t)))
        coord_match_indices[i]=j;used_recomputed.add(j);coord_match_differences[i]=abs(float(events[j])-float(pinned_t))
joined['coordinate_matched_recomputed_index']=coord_match_indices
joined['coordinate_match_abs_difference']=coord_match_differences
joined['event_coordinate_match_found']=[j is not None for j in coord_match_indices]
joined['jump_L2_recomputed_coordinate_match']=[float(np.linalg.norm(jumps[j])) if j is not None else np.nan for j in coord_match_indices]
joined['jump_L2_abs_difference_coordinate_matched']=[abs(float(np.linalg.norm(jumps[j]))-float(ref.iloc[i].jump_L2)) if j is not None else np.nan for i,j in enumerate(coord_match_indices)]
np.savez_compressed(OUTNPZ,t_event=events,jump_vectors=jumps,segment_slopes=slopes,
                    reaction_ids=np.array(eng.rxn_ids,dtype=object))
matched_jump_diffs=joined.jump_L2_abs_difference_coordinate_matched.dropna().to_numpy()
matched_coord_diffs=joined.coordinate_match_abs_difference.dropna().to_numpy()
unmatched_recomputed_indices=[i for i in range(len(events)) if i not in used_recomputed]
meta={'status':'Replay of exact M4c event-census and segmentwise least-squares functions from pinned source; smoothing/dial sections not executed. Coordinate-aware one-to-one matching uses a strict 1e-8 event-location tolerance; positional comparisons are retained only as diagnostics.',
 'source_commit':'c796b8907a00f36f4e951e5ce749a48ad583b92a','environment_tag':SUFFIX or 'default',
 'method':'run pinned build(), Solver, and cut_and_events() definitions; signature-change bisection, interior samples, least-squares segment slopes, adjacent slope differences.',
 'n_events_recomputed':int(len(events)),'n_events_pinned':int(len(ref)),
 'n_lex_solves_event_pipeline':int(sv.n_solves),
 'max_abs_event_coordinate_difference_positional':float(joined.event_t_abs_difference_positional.max()) if len(joined) else None,
 'n_event_coordinates_matched_within_1e-8':int(len(matched_coord_diffs)),
 'n_pinned_events_unmatched_within_1e-8':int(len(ref)-len(matched_coord_diffs)),
 'n_recomputed_events_unmatched_within_1e-8':int(len(unmatched_recomputed_indices)),
 'unmatched_pinned_event_coordinates':[float(ref.iloc[i].t_event) for i,j in enumerate(coord_match_indices) if j is None],
 'unmatched_recomputed_events':[{'index':int(i),'t_event':float(events[i]),'jump_L2':float(np.linalg.norm(jumps[i]))} for i in unmatched_recomputed_indices],
 'max_abs_event_coordinate_difference_matched':float(matched_coord_diffs.max()) if len(matched_coord_diffs) else None,
 'n_matched_event_jump_L2_values_within_1e-4_abs':int(np.sum(matched_jump_diffs<1e-4)),
 'max_abs_L2_difference_matched_coordinates':float(matched_jump_diffs.max()) if len(matched_jump_diffs) else None,
 'max_abs_L2_difference_positional':float(joined.jump_L2_abs_difference_positional.max()) if len(joined) else None,
 'n_event_coordinates_within_1e-8_positional':int((joined.event_t_abs_difference_positional<1e-8).sum()),
 'n_jump_L2_values_within_1e-6_abs_matched':int(np.sum(matched_jump_diffs<1e-6)),
 'n_jump_L2_values_within_1e-6_abs_positional':int((joined.jump_L2_abs_difference_positional<1e-6).sum()),
 'exact_event_count_match':bool(len(events)==len(ref)),
 'event_coordinate_match_within_1e-8':bool(len(events)==len(ref) and len(matched_coord_diffs)==len(ref) and len(unmatched_recomputed_indices)==0),
 'L2_match_within_1e-6_abs':bool(len(events)==len(ref) and len(matched_coord_diffs)==len(ref) and len(unmatched_recomputed_indices)==0 and np.all(matched_jump_diffs<1e-6)),
 'jump_L2_differences_positional_are_not_eventwise_unless_coordinate_matched':True,
 'kinked_count_pinned':int(ref.kinked.sum()),
 'kinked_count_recomputed':int(joined.kinked_recomputed.sum()),
  'telescoping_residual_max_abs':float(np.abs(telesc).max()),
 'runtime_s':time.time()-t0,
 'runtime':{'python':sys.version.split()[0],'numpy':np.__version__,'pandas':pd.__version__,'scipy':__import__('scipy').__version__,'cobra':__import__('cobra').__version__,'scipy_linprog_highs':scipy_linprog_highs_version()},
 'sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [SOURCE,MODEL,ENGINE,PINNED]}}
OUTJSON.write_text(json.dumps(meta,indent=2)+'\n');joined.to_csv(OUTCSV,index=False)
print(json.dumps(meta,indent=2));print('wrote',OUTJSON,OUTCSV,OUTNPZ)
