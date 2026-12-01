#!/usr/bin/env python3
"""Probe local affine selected-flux maps at the four V6 reference-path corners.

This is a numerical probe, not a formal basis certificate. Each point reruns the
locked three-stage lex-pFBA selector. Output includes secant maps at three radii
and cross-ray affine fit residuals; basis/optimality certification is a separate
follow-up before calling a local map mathematically certified.
"""
from pathlib import Path
import sys, json, time
import numpy as np
import pandas as pd
import cobra
from cobra.util.solver import linear_reaction_coefficients

ROOT=Path(__file__).resolve().parent
BASE=ROOT/'revision_reproducibility'
sys.path.insert(0,str(BASE/'scripts'))
from lp_engine import LPEngine
model=cobra.io.load_json_model(str(BASE/'data/bigg_models/iJO1366.json'))
co=linear_reaction_coefficients(model)
c_bio=np.zeros(len(model.reactions))
for r,c in co.items(): c_bio[model.reactions.index(r)]=c
bio_id=list(co.keys())[0].id
rng=np.random.default_rng(20240901)
W=rng.uniform(0.5,1.5,len(model.reactions))
eng=LPEngine(model,W,c_bio)
bio_idx=eng.index[bio_id]
i_glc,i_o2=eng.index['EX_glc__D_e'],eng.index['EX_o2_e']
qg=np.array([5.0,4.2,3.4,2.7,2.0,1.5,1.2,1.0])
qo=np.array([22.0,18.5,15.0,12.0,9.0,7.0,5.5,5.0])
waypoints=np.column_stack([qg,qo])
# Each anchor is the waypoint k. Four corners have resolved flux slope jumps.
anchor_ks=[2,4,5,6]
radii=[1e-2,3e-3,1e-3]
rot=np.deg2rad(10.0)

def unit(x): return np.asarray(x,float)/np.linalg.norm(x)
def rotate(x,a):
 c,s=np.cos(a),np.sin(a); return np.array([c*x[0]-s*x[1],s*x[0]+c*x[1]])
def solve(q):
 lb=eng.lb0.copy();ub=eng.ub0.copy()
 lb[i_glc]=-float(q[0]);lb[i_o2]=-float(q[1])
 out=eng.solve_lex(lb,ub,bio_idx)
 if out is None: raise RuntimeError(f'LP failed at {q}')
 return out

locked=np.load(BASE/'download/deepseek_bridge_rebuilt/v6_locked_path_fluxes.npz')
lockedV=locked['fluxes']; lockedT=locked['T']
all_rows=[]; arrays={}; start=time.time()
for k in anchor_ks:
 q0=waypoints[k]
 idx=8*k
 v0_locked=lockedV[idx]
 v0_solved,mu0,s20=solve(q0)
 base_diff=float(np.max(np.abs(v0_solved-v0_locked)))
 # Rays from the corner into the incoming and outgoing path chambers.
 ray_in=unit(waypoints[k-1]-q0)
 ray_out=unit(waypoints[k+1]-q0)
 rays={'incoming':{'minus10':rotate(ray_in,-rot),'center':ray_in,'plus10':rotate(ray_in,rot)},
       'outgoing':{'minus10':rotate(ray_out,-rot),'center':ray_out,'plus10':rotate(ray_out,rot)}}
 for side,rr in rays.items():
  for label,direction in rr.items():
   for eps in radii:
    q=q0+eps*direction
    vv,mu,s2=solve(q)
    sec=(vv-v0_solved)/eps
    key=f'k{k}_{side}_{label}_eps{eps:g}'
    arrays[key]=sec
    all_rows.append({'anchor_k':k,'anchor_q_glc':q0[0],'anchor_q_o2':q0[1],
      'side':side,'ray':label,'eps':eps,'dir_glc':direction[0],'dir_o2':direction[1],
      'mu':mu,'s2':s2,'max_abs_secant':float(np.max(np.abs(sec))),
      'l1_secant':float(np.sum(np.abs(sec))),'q_glc':q[0],'q_o2':q[1]})
 print(f'anchor {k} q={q0.tolist()} base-vs-locked maxabs={base_diff:.3e}',flush=True)
# Analyze scale stability and local affine-map fit. Fit K from center ray and
# one adjacent ray; use the other ray as an out-of-fit check, per scale.
summary=[]
for k in anchor_ks:
 for side in ('incoming','outgoing'):
  # Compare each ray's derivative across radius levels.
  entries=[r for r in all_rows if r['anchor_k']==k and r['side']==side]
  scale=[]
  for ray in ('minus10','center','plus10'):
   seq=[]
   for eps in radii:
    row=next(r for r in entries if r['ray']==ray and r['eps']==eps)
    d=arrays[f'k{k}_{side}_{ray}_eps{eps:g}'];seq.append(d)
   for i in range(len(radii)-1):
    den=max(float(np.linalg.norm(seq[i])),1.0)
    scale.append({'ray':ray,'eps_pair':[radii[i],radii[i+1]],'rel_l2_change':float(np.linalg.norm(seq[i]-seq[i+1])/den),'max_abs_change':float(np.max(np.abs(seq[i]-seq[i+1])))})
  # Use (center, minus10) rays to infer the 2x2 local Jacobian per reaction;
  # check prediction of plus10 direction and compare Jacobians across radii.
  d0=next(np.array([r['dir_glc'],r['dir_o2']]) for r in entries if r['ray']=='center')
  dm=next(np.array([r['dir_glc'],r['dir_o2']]) for r in entries if r['ray']=='minus10')
  dp=next(np.array([r['dir_glc'],r['dir_o2']]) for r in entries if r['ray']=='plus10')
  D=np.column_stack([dm,d0]); cond=float(np.linalg.cond(D))
  fits=[]
  for eps in radii:
   ym=arrays[f'k{k}_{side}_minus10_eps{eps:g}'];y0=arrays[f'k{k}_{side}_center_eps{eps:g}'];yp=arrays[f'k{k}_{side}_plus10_eps{eps:g}']
   K=np.column_stack([ym,y0])@np.linalg.inv(D)
   pred=K@dp
   resid=yp-pred
   fits.append({'eps':eps,'condition_number':cond,'plus10_fit_rel_l2':float(np.linalg.norm(resid)/max(np.linalg.norm(yp),1.0)),'plus10_fit_max_abs':float(np.max(np.abs(resid))),'K_flux_l1_col1':float(np.sum(np.abs(K[:,0]))),'K_flux_l1_col2':float(np.sum(np.abs(K[:,1])))})
  summary.append({'anchor_k':k,'anchor_q':waypoints[k].tolist(),'side':side,'scale_stability':scale,'local_affine_fit':fits})

out={'description':'Numerical finite-difference probes of the exact locked three-stage lex-pFBA implementation around four resolved anchor corners. This is diagnostic evidence only; no active-basis primal/dual certificate is yet attached.','locked_selector_seed':20240901,'probe_radii':radii,'angular_offsets_degrees':[-10,0,10],
 'n_lp_probes':len(all_rows)+len(anchor_ks),'anchor_base_maxabs_vs_saved_8x':{str(k):float(np.max(np.abs(solve(waypoints[k])[0]-lockedV[8*k]))) for k in anchor_ks},
 'local_map_checks':summary,'wall_seconds':time.time()-start}
(ROOT/'v6_local_flux_map_probe.json').write_text(json.dumps(out,indent=2)+'\n')
pd.DataFrame(all_rows).to_csv(ROOT/'v6_local_flux_map_probe_points.csv',index=False)
np.savez_compressed(ROOT/'v6_local_flux_map_probe_secants.npz',**arrays)
print(json.dumps(out,indent=2),flush=True)
