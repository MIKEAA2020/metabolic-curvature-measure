"""Numerically minimize distance from each v37 anchor to the exact optimal face.
Numerical result alone is not a rigorous containment, feasibility or distance proof.
"""
from pathlib import Path
from fractions import Fraction as F
import json,numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,eye,hstack,vstack
W=Path('/home/user/selector_gap_work');ROOT=Path('/home/user/companion_v41');p=ROOT/'optimality_certificates/verify_certificates.py';source=p.read_text().split('\nstats=[];computed=')[0];n={'__file__':str(p)};exec(compile(source,'rational_model','exec'),n)
ids,mets,cols,a,bounds,flux,check=[n[k] for k in ('ids','mets','column','x0','bounds','flux','check')];M=len(mets);R=len(ids);mi={v:i for i,v in enumerate(mets)};rows=[];cc=[];data=[]
for j,col in enumerate(cols):
 for m,v in col:rows.append(mi[m]);cc.append(j);data.append(float(v))
S=csr_matrix((data,(rows,cc)),shape=(M,R));I=eye(R,format='csr');E=hstack([S,csr_matrix((M,R))]);A=vstack([hstack([I,-I]),hstack([-I,-I])]);obj=np.r_[np.zeros(R),np.ones(R)];cert=json.loads((W/'exact_optimality_rref_search.json').read_text());repaired=json.loads((ROOT/'selected_repair/repair_candidates.json').read_text());out=[]
for rev,z in enumerate(cert):
 x=flux(z['flux']);gene=['b1852','b2029'][rev];bb=bounds([gene],F(1,8));h=[F(z['h'].get(id,'0')) for id in ids];lm={k:F(v) for k,v in z['lambda'].items()};q=[h[j]+sum((lm.get(k,F(0))*c for k,c in col),F(0)) for j,col in enumerate(cols)];new=[]
 for j,(l,u) in enumerate(bb):
  lo,hi=l,u
  if q[j]>0:lo=hi=l
  if q[j]<0:lo=hi=u
  if abs(h[j])<1:lo=max(lo,a[j]);hi=min(hi,a[j])
  elif h[j]==1:lo=max(lo,a[j])
  else:hi=min(hi,a[j])
  assert lo<=x[j]<=hi,(ids[j],str(lo),str(x[j]),str(hi));new.append((float(lo),float(hi)))
 ar=flux(next(t for t in repaired if t['key']==z['key'] and t['stage']==1)['nonzero_fluxes']);aa=np.array([float(v) for v in ar]);res=linprog(obj,A_ub=A,b_ub=np.r_[aa,-aa],A_eq=E,b_eq=np.zeros(M),bounds=new+[(0,None)]*R,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9});print('rev',rev,'status',res.status,res.message,'min distance numeric',res.fun if res.success else None,flush=True)
 rec={'key':z['key'],'status':res.message,'minimum_distance_numeric':float(res.fun) if res.success else None}
 if res.success:np.savez_compressed(W/f'optimal_face_closest_{rev}.npz',anchor=res.x[:R])
 out.append(rec)
(W/'numerical_optimal_face_ball_test.json').write_text(json.dumps({'status':'numerical diagnostic only; exact certification required','results':out},indent=2)+'\n')
