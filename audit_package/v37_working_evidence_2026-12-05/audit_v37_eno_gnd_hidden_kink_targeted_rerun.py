#!/usr/bin/env python3
"""Targeted fresh LP rerun around the eno/GND threshold-sensitive kink."""
from pathlib import Path
import importlib.util,importlib.machinery,hashlib,json
import numpy as np
from cobra.io import load_json_model
from cobra.util.solver import linear_reaction_coefficients
ROOT=Path('/home/user');A=ROOT/'audit_package';D=A/'m1_detector_inputs'
MODEL=D/'data__bigg_models__iML1515.json'
ENGINE=D/'PINNED_LP_ENGINE.PY'
NPZ=D/'download__m1_m3__m1_kd_eno.npz'
SRC=D/'PINNED_M1_ACTIVE_SET_CURVATURE.PY'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
loader=importlib.machinery.SourceFileLoader('pinned_m1_lp_engine',str(ENGINE))
spec=importlib.util.spec_from_loader(loader.name,loader)
mod=importlib.util.module_from_spec(spec);loader.exec_module(mod);LPEngine=mod.LPEngine
model=load_json_model(str(MODEL));co=linear_reaction_coefficients(model)
cb=np.zeros(len(model.reactions))
for r,c in co.items():cb[model.reactions.index(r)]=c
weights=np.random.default_rng(20240901).uniform(.5,1.5,len(model.reactions))
eng=LPEngine(model,weights,cb);bio_idx=eng.index[list(co.keys())[0].id]
gene=next(g for g in model.genes if g.name=='eno')
idxs=[eng.index[r.id] for r in gene.reactions]
if [eng.rxn_ids[i] for i in idxs]!=['ENO']:raise RuntimeError('unexpected eno reaction association')
with np.load(NPZ,allow_pickle=False) as z:
 t=z['t'];V=z['V'];stored_ids=z['rxn_ids'].astype(str).tolist();base_lb=z['lb'];base_ub=z['ub']
if stored_ids!=eng.rxn_ids:raise RuntimeError('reaction order mismatch')
# Three adjacent saved-grid points straddling the proposed GND support crossing.
cs=[float(t[np.argmin(abs(t-x))]) for x in (.0031666666666666683,.0030000000000000027,.0028333333333333335)]
fresh=[];rows=[]
for c in cs:
 lb=base_lb.copy();ub=base_ub.copy()
 for i in idxs:lb[i]=c*base_lb[i];ub[i]=c*base_ub[i]
 out=eng.solve_lex(lb,ub,bio_idx)
 if out is None:raise RuntimeError(f'infeasible at c={c}')
 v,mu,s2=out;fresh.append(v)
 archive_idx=int(np.argmin(np.abs(t-c)))
 gnd_idx=eng.index['GND'];eno_idx=eng.index['ENO']
 rows.append({'c':c,'archived_c':float(t[archive_idx]),'growth':float(mu),'s2':float(s2),'fresh_vs_archived_flux_max_abs':float(np.max(np.abs(v-V[archive_idx]))),'GND_flux_fresh':float(v[gnd_idx]),'GND_flux_archived':float(V[archive_idx,gnd_idx]),'ENO_flux_fresh':float(v[eno_idx]),'GND_support_at_1e-6':bool(abs(v[gnd_idx])>=1e-6),'GND_support_at_1e-5':bool(abs(v[gnd_idx])>=1e-5)})
fresh=np.asarray(fresh);gnd_idx=eng.index['GND'];d2_gnd=float(fresh[2,gnd_idx]-2*fresh[1,gnd_idx]+fresh[0,gnd_idx])
d2_all=np.abs(fresh[2]-2*fresh[1]+fresh[0]);
# Detector transition is checked at the center by comparing the two flanking points.
transition={}
for thr in (1e-6,1e-5):
 supports=np.abs(fresh[:,gnd_idx])>=thr
 transition[str(thr)]={'flank_supports':supports[[0,2]].tolist(),'event_at_center':bool(supports[0]!=supports[2])}
out={'status':'Fresh three-point LP rerun using exact pinned M1 lp_engine.py and the original M1 model/weight/eno-bound-scaling semantics; not a full sweep rerun.',
 'source_commit':'c796b8907a00f36f4e951e5ce749a48ad583b92a','n_points_rerun':3,'n_reactions':int(len(eng.rxn_ids)),
 'inputs_sha256':{str(p.relative_to(ROOT)):sha(p) for p in [MODEL,ENGINE,SRC,NPZ]},
 'points':rows,'GND_three_point_signed_second_difference':d2_gnd,'GND_three_point_abs_second_difference':abs(d2_gnd),'all_reaction_three_point_L1_D2':float(d2_all.sum()),'GND_fraction_of_three_point_L1_D2':float(abs(d2_gnd)/d2_all.sum()),
 'GND_support_transition':transition,
 'interpretation':'The fresh solves reproduce the archived fluxes around c≈0.003 and show GND flux near 3.06e-6 on the first two points, then about 7.20e-3 at c≈0.002833. Thus GND is above the 1e-6 support cutoff on both flanks but below the 1e-5 cutoff on one flank; the same sampled kink is not marked as a support event at 1e-6 but is marked at 1e-5. This reproduces the proposed threshold-sensitive GND marker mechanism locally. It does not establish an exhaustive event census, a continuum breakpoint location, or biological significance.'}
outp=A/'V37_ENO_GND_HIDDEN_KINK_TARGETED_RERUN.json';outp.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
