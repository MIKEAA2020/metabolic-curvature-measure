#!/usr/bin/env python3
"""Exploratory grid probe before attempting a finite global rectangle cover."""
from pathlib import Path
import json
import numpy as np,cobra
from cobra.util.solver import linear_reaction_coefficients
from revision_reproducibility.scripts.lp_engine import LPEngine
ROOT=Path(__file__).resolve().parent;BASE=ROOT/'revision_reproducibility'
model=cobra.io.load_json_model(str(BASE/'data/bigg_models/iJO1366.json'));co=linear_reaction_coefficients(model);cb=np.zeros(len(model.reactions))
for r,c in co.items():cb[model.reactions.index(r)]=c
eng=LPEngine(model,np.random.default_rng(20240901).uniform(.5,1.5,len(model.reactions)),cb);bio=eng.index[list(co.keys())[0].id];ig=eng.index['EX_glc__D_e'];io=eng.index['EX_o2_e']
qs=np.array([(g,o) for g in [1.,2.,3.,4.,5.] for o in [5.,9.25,13.5,17.75,22.]])
V=[];MU=[];S2=[]
for i,(g,o) in enumerate(qs):
 lb=eng.lb0.copy();ub=eng.ub0.copy();lb[ig]=-g;lb[io]=-o;z=eng.solve_lex(lb,ub,bio)
 if z is None:raise RuntimeError(f'infeasible {g,o}')
 V.append(z[0]);MU.append(z[1]);S2.append(z[2]);print(f'grid {i+1}/{len(qs)} q={g:.2f},{o:.2f} mu={z[1]:.6g} s2={z[2]:.6g}',flush=True)
V=np.asarray(V);MU=np.asarray(MU);S2=np.asarray(S2)
# Predict the sampled flux grid from the mean certified local corner Jacobian.
p=np.load(ROOT/'v6_convex_patch_vertex_primal_dual_data_wide.npz');cert=json.load(open(ROOT/'v6_convex_patch_certificate_wide.json'));qrows=[tuple(np.round(q,12)) for q in p['q']];Ks=[];R=eng.R
for patch in cert['patches']:
 idx=[qrows.index(tuple(np.round(q,12))) for q in patch['vertices']];qv=np.asarray(patch['vertices']);vv=np.stack([p['s3_x'][j,:R] for j in idx]);Ks.append(np.column_stack([vv[1]-vv[0],vv[2]-vv[0]])@np.linalg.inv(np.column_stack([qv[1]-qv[0],qv[2]-qv[0]])))
K=np.mean(Ks,axis=0);anchor=np.array([5.,22.]);v0=np.load(BASE/'download/deepseek_bridge_rebuilt/v6_locked_path_fluxes.npz')['fluxes'][0];pred=v0+(qs-anchor)@K.T;res=V-pred
out={'domain_rectangle':{'q_glc':[1,5],'q_o2':[5,22]},'grid_shape':[5,5],'grid_q':qs.tolist(),'stage1_growth_range':[float(MU.min()),float(MU.max())],'stage2_parsimony_range':[float(S2.min()),float(S2.max())],'max_flux_deviation_from_reference_affine_plane':float(np.abs(res).max()),'max_flux_l1_deviation_by_grid_point':float(np.abs(res).sum(axis=1).max()),'max_abs_growth_affine_residual_vs_reference_plane':None,'all_points_successful':True,'classification':'exploratory point grid only; not a certificate of the rectangle'}
np.savez_compressed(ROOT/'v6_glc_o2_rectangle_grid_probe.npz',q=qs,fluxes=V,mu=MU,s2=S2,K_reference=K,residuals=res)
(ROOT/'v6_glc_o2_rectangle_grid_probe.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
