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
recomp=pd.DataFrame({'t_event':events,'jump_L2_recomputed':np.linalg.norm(jumps,axis=1)})
joined=ref.sort_values('t_event').reset_index(drop=True).join(recomp.drop(columns='t_event'))
joined['event_t_abs_difference']=np.abs(joined.t_event-ref.t_event.to_numpy())
joined['jump_L2_abs_difference']=np.abs(joined.jump_L2_recomputed-joined.jump_L2)
joined['kinked_recomputed']=joined.jump_L2_recomputed>1e-6
np.savez_compressed(OUTNPZ,t_event=events,jump_vectors=jumps,segment_slopes=slopes,
                    reaction_ids=np.array(eng.rxn_ids,dtype=object))
meta={'status':'Replay of exact M4c event-census and segmentwise least-squares functions from pinned source; smoothing/dial sections not executed.',
 'source_commit':'c796b8907a00f36f4e951e5ce749a48ad583b92a','environment_tag':SUFFIX or 'default',
 'method':'run pinned build(), Solver, and cut_and_events() definitions; signature-change bisection, interior samples, least-squares segment slopes, adjacent slope differences.',
 'n_events_recomputed':int(len(events)),'n_events_pinned':int(len(ref)),
 'n_lex_solves_event_pipeline':int(sv.n_solves),
 'max_abs_event_coordinate_difference':float(joined.event_t_abs_difference.max()) if len(joined) else None,
 'max_abs_L2_difference':float(joined.jump_L2_abs_difference.max()) if len(joined) else None,
 'exact_event_count_match':bool(len(events)==len(ref)),
 'event_coordinate_match_within_1e-8':bool(len(events)==len(ref) and np.all(joined.event_t_abs_difference<1e-8)),
 'L2_match_within_1e-6_abs':bool(len(events)==len(ref) and np.all(joined.jump_L2_abs_difference<1e-6)),
 'kinked_count_pinned':int(ref.kinked.sum()),
 'kinked_count_recomputed':int(joined.kinked_recomputed.sum()),
 'telescoping_residual_max_abs':float(np.abs(telesc).max()),
 'runtime_s':time.time()-t0,
 'runtime':{'python':sys.version.split()[0],'numpy':np.__version__,'pandas':pd.__version__,'scipy':__import__('scipy').__version__,'cobra':__import__('cobra').__version__,'scipy_linprog_highs':scipy_linprog_highs_version()},
 'sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [SOURCE,MODEL,ENGINE,PINNED]}}
OUTJSON.write_text(json.dumps(meta,indent=2)+'\n');joined.to_csv(OUTCSV,index=False)
print(json.dumps(meta,indent=2));print('wrote',OUTJSON,OUTCSV,OUTNPZ)
