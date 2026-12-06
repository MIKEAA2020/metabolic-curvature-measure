"""Numerical search ONLY; optimizer tolerances and near-optimality are not exact certificates."""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack
ROOT=Path('/home/user/companion_v41'); P=ROOT/'global_selector_explore';src=(P/'branch_global_search.py').read_text().split('\nlimit=int(sys.argv[1])')[0];ns={'__file__':str(P/'branch_global_search.py')};exec(compile(src,'setup','exec'),ns)
R,M,S,models,box,pair,e,ids,aa,bio=[ns[k] for k in ('R','M','S','models','box','pair','e','ids','aa','bio')];engine=ns['ns']; Aeq=engine['Aeq'];Aub=engine['Aub']; obj=engine['obj'];row=csr_matrix(np.r_[np.zeros(R),np.ones(R)][None,:]); Ab=vstack([Aub,row],format='csr'); rhs=np.r_[aa,-aa]; opts={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9}; jlo,jhi=box(pair,e); jb=list(zip(map(float,jlo),map(float,jhi)))+[(0,None)]*R
out=Path('/home/user/selector_gap_work');rng=np.random.default_rng(20261201);N=int(sys.argv[1]) if len(sys.argv)>1 else 15; records=[];start=time.time()
for rev in (0,1):
 lo,hi=box([pair[rev]],e);fb=list(zip(map(float,lo),map(float,hi)))+[(0,None)]*R
 first=linprog(obj,A_ub=Aub,b_ub=rhs,A_eq=Aeq,b_eq=np.zeros(M),bounds=fb,method='highs',options=opts)
 if not first.success: raise RuntimeError(first.message)
 print('first numerical optimum',rev,first.fun,flush=True)
 for k in range(N):
  c=np.zeros(2*R)
  if k==0: anchor=first.x[:R]
  else:
   # sparse, varied random directions encourage distant vertices of the thin near-optimal face
   ix=rng.choice(R, size=min(40,R), replace=False);c[ix]=rng.normal(size=len(ix)); c[bio]+=(-1 if k%2 else 1)*3
   f=linprog(c,A_ub=Ab,b_ub=np.r_[rhs,first.fun+0.000009],A_eq=Aeq,b_eq=np.zeros(M),bounds=fb,method='highs',options=opts)
   if not f.success: print('first failed',rev,k,f.message,flush=True);continue
   anchor=f.x[:R]
  rj=np.r_[anchor,-anchor];j=linprog(obj,A_ub=Aub,b_ub=rj,A_eq=Aeq,b_eq=np.zeros(M),bounds=jb,method='highs',options=opts)
  if not j.success: print('joint failed',rev,k,j.message,flush=True);continue
  c=np.zeros(2*R);c[bio]=-1 if rev==0 else 1
  x=linprog(c,A_ub=Ab,b_ub=np.r_[rj,j.fun+0.000009],A_eq=Aeq,b_eq=np.zeros(M),bounds=jb,method='highs',options=opts)
  if not x.success: print('ext failed',rev,k,x.message,flush=True);continue
  rec={'reverse':rev,'sample':k,'first_numeric_optimum':float(first.fun),'first_distance':float(np.abs(anchor-aa).sum()),'joint_numeric_optimum':float(j.fun),'joint_distance':float(np.abs(x.x[:R]-anchor).sum()),'biomass':float(x.x[bio]),'seconds':time.time()-start}
  records.append(rec); print(json.dumps(rec),flush=True)
  np.savez_compressed(out/f'sample_{rev}_{k}.npz',anchor=anchor,joint=x.x[:R],competitor=j.x[:R]);(out/'sampling_results.json').write_text(json.dumps({'status':'numerical exploration only; neither exact feasibility nor near-optimality certified','samples':records},indent=2)+'\n')
if records:
 for rev in (0,1):
  rows=[x for x in records if x['reverse']==rev];print('best',rev,(max(rows,key=lambda x:x['biomass']) if rev==0 else min(rows,key=lambda x:x['biomass'])) if rows else None,flush=True)
