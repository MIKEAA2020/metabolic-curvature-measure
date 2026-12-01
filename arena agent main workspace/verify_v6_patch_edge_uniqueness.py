#!/usr/bin/env python3
"""Check stage-3 uniqueness on every edge of the eight certified triangles."""
from pathlib import Path
import json
import numpy as np,scipy.sparse as sp,highspy,cobra
from scipy.sparse.csgraph import structural_rank
from scipy.sparse.linalg import splu
from cobra.util.solver import linear_reaction_coefficients
ROOT=Path(__file__).resolve().parent;BASE=ROOT/'revision_reproducibility'
model=cobra.io.load_json_model(str(BASE/'data/bigg_models/iJO1366.json'));co=linear_reaction_coefficients(model);cb=np.zeros(len(model.reactions))
for r,c in co.items():cb[model.reactions.index(r)]=c
w=np.random.default_rng(20240901).uniform(.5,1.5,len(model.reactions));e=__import__('sys');e.path.insert(0,str(BASE/'scripts'))
from lp_engine import LPEngine
eng=LPEngine(model,w,cb);R=eng.R;A3=sp.vstack([eng.A_eq,eng.A_ub],format='csr')
p=np.load(ROOT/'v6_convex_patch_vertex_primal_dual_data_wide.npz');j=json.load(open(ROOT/'v6_convex_patch_certificate_wide.json'));keys=[tuple(np.round(q,12)) for q in p['q']]
results=[]
for patch in j['patches']:
 ids=[keys.index(tuple(np.round(q,12))) for q in patch['vertices']]
 for a,b in [(0,1),(0,2),(1,2)]:
  ii=[ids[a],ids[b]]
  rc=np.mean(p['s3_rc'][ii],axis=0); y=np.mean(p['s3_y'][ii],axis=0)
  alpha=np.maximum(rc,0);beta=np.maximum(-rc,0);gamma=np.maximum(y,0);delta=np.maximum(-y,0)
  free=np.flatnonzero(~((alpha>1e-10)|(beta>1e-10)))
  act=np.flatnonzero((gamma+delta>1e-10)&(np.arange(len(gamma))>=eng.A_eq.shape[0]))
  B=sp.vstack([eng.A_eq[:,free],A3[act][:,free]],format='csr')
  sr=int(structural_rank(B));lu=splu((B.T@B).tocsc(),diag_pivot_thresh=0.0);minp=float(np.abs(lu.U.diagonal()).min())
  results.append({'anchor_k':patch['anchor_k'],'side':patch['side'],'edge_vertex_positions':[a,b],'free_columns':int(len(free)),'constraint_matrix_shape':[int(B.shape[0]),int(B.shape[1])],'structural_rank':sr,'full_column_rank':sr==len(free),'gram_lu_min_pivot':minp})
out={'n_edges_checked':len(results),'all_edges_full_rank':all(x['full_column_rank'] and x['gram_lu_min_pivot']>0 for x in results),'min_gram_lu_pivot':min(x['gram_lu_min_pivot'] for x in results),'edges':results}
(ROOT/'v6_patch_edge_uniqueness_check.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
