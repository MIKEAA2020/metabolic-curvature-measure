#!/usr/bin/env python3
"""Test the value-layer consequence of the certified common affine flux map."""
from pathlib import Path
from decimal import Decimal
import json
import numpy as np
ROOT=Path('/home/user')
model=json.loads((ROOT/'revision_reproducibility/data/bigg_models/iJO1366.json').read_text(),parse_float=Decimal,parse_int=Decimal)
rx=model['reactions'];c=np.array([float(r.get('objective_coefficient',Decimal(0))) for r in rx])
cert=np.load(ROOT/'v6_glc_o2_lshaped_global_witnesses.npz');Ks=np.asarray(cert['K_regions'],float);K=Ks[0]
path=np.load(ROOT/'v6_path_geometry_locked_original_equal_segment_sampling.npz');T=np.asarray(path['T'],float);growth=np.asarray(path['growth_rate'],float)
# The locked 57 samples allocate 8 equal subintervals to each of 7 anchor segments.
A=T[::8];obs_anchor_growth=growth[::8];dt=1/7;taus=np.diff(A,axis=0)/dt
pred_slopes=np.array([float(c@K@tau) for tau in taus])
obs_slopes=np.array([(obs_anchor_growth[i+1]-obs_anchor_growth[i])/dt for i in range(7)])
pred_jumps=np.diff(pred_slopes);obs_jumps=np.diff(obs_slopes)
rows=[]
for i in range(7):
 rows.append({'segment':i,'q_start':A[i].tolist(),'q_end':A[i+1].tolist(),'predicted_dPhi_dt':pred_slopes[i],'observed_anchor_dPhi_dt':obs_slopes[i],'absolute_error':abs(pred_slopes[i]-obs_slopes[i])})
events=[]
for i in range(6):
 events.append({'anchor_index':i+1,'q_anchor':A[i+1].tolist(),'predicted_slope_jump':pred_jumps[i],'observed_slope_jump':obs_jumps[i],'absolute_error':abs(pred_jumps[i]-obs_jumps[i]),'predicted_pathwise_value_kink':bool(abs(pred_jumps[i])>1e-8)})
out={'claim_tier':'diagnostic numerical consequence of global affine certificate','identity':'On D, Phi(q)=c^T(Kq+b); along each affine path segment dPhi/dt=c^T K tau, and at a path corner Delta(dPhi/dt)=c^T K Delta tau.','jacobian_source':'First stage-3 triangle Jacobian; all 16 certificate Jacobians differ from it by at most the reported 1.95635e-11 L1.','path_parameterization':'Seven equal-duration anchor intervals; tau=7*(q_{k+1}-q_k), matching the 57-point locked trajectory.','max_jacobian_difference_l1':float(np.max(np.abs(Ks-K).sum(axis=(1,2)))),'max_predicted_vs_observed_segment_slope_error':float(np.max(np.abs(pred_slopes-obs_slopes))),'max_predicted_vs_observed_corner_jump_error':float(np.max(np.abs(pred_jumps-obs_jumps))),'n_nonzero_predicted_value_kinks':int(np.sum(np.abs(pred_jumps)>1e-8)),'segments':rows,'corners':events}
(ROOT/'v6_affine_value_path_link_v27.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ('segments','corners')},indent=2))
