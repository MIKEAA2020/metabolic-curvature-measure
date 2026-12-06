"""Numerically sample exposed exact first-stage optimal faces and joint selections.
Floating-point results do not establish exact feasibility, optimality, or a sign counterexample.
"""
from pathlib import Path
from fractions import Fraction as F
import json,time,sys,numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,eye,hstack,vstack
W=Path('/home/user/selector_gap_work');ROOT=Path('/home/user/companion_v41');p=ROOT/'optimality_certificates/verify_certificates.py';source=p.read_text().split('\nstats=[];computed=')[0];n={'__file__':str(p)};exec(compile(source,'rational_model','exec'),n)
ids,mets,cols,a,bounds,flux=[n[k] for k in ('ids','mets','column','x0','bounds','flux')];M=len(mets);R=len(ids);mi={v:i for i,v in enumerate(mets)};rows=[];cc=[];data=[]
for j,col in enumerate(cols):
 for m,v in col:rows.append(mi[m]);cc.append(j);data.append(float(v))
S=csr_matrix((data,(rows,cc)),shape=(M,R));I=eye(R,format='csr');E=hstack([S,csr_matrix((M,R))],format='csr');A=vstack([hstack([I,-I]),hstack([-I,-I])],format='csr');budget=csr_matrix(np.r_[np.zeros(R),np.ones(R)][None,:]);Aj=vstack([A,budget],format='csr');obj=np.r_[np.zeros(R),np.ones(R)];bio=ids.index('Ec_biomass_iML1515_core_75p37M');cert=json.loads((W/'exact_optimality_rref_search.json').read_text());repaired=json.loads((ROOT/'selected_repair/repair_candidates.json').read_text());rng=np.random.default_rng(440013);opts={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9};jb=list(map(lambda x:(float(x[0]),float(x[1])),bounds(['b1852','b2029'],F(1,8))))+[(0,None)]*R;out=[];N=int(sys.argv[1]) if len(sys.argv)>1 else 30;start=time.time()
for rev,z in enumerate(cert):
 x=flux(z['flux']);gene=['b1852','b2029'][rev];bb=bounds([gene],F(1,8));h=[F(z['h'].get(id,'0')) for id in ids];lm={k:F(v) for k,v in z['lambda'].items()};q=[h[j]+sum((lm.get(k,F(0))*c for k,c in col),F(0)) for j,col in enumerate(cols)];new=[]
 for j,(l,u) in enumerate(bb):
  lo,hi=l,u
  if q[j]>0:lo=hi=l
  if q[j]<0:lo=hi=u
  if abs(h[j])<1:lo=max(lo,a[j]);hi=min(hi,a[j])
  elif h[j]==1:lo=max(lo,a[j])
  else:hi=min(hi,a[j])
  assert lo<=x[j]<=hi;new.append((float(lo),float(hi)))
 ar=flux(next(t for t in repaired if t['key']==z['key'] and t['stage']==1)['nonzero_fluxes']);aa=np.array([float(v) for v in ar]);active=np.array([i for i,(lo,hi) in enumerate(new) if hi-lo>1e-7]);print('order',rev,'active candidate coordinates',len(active),flush=True)
 for k in range(N):
  c=np.zeros(R);pick=rng.choice(active,size=min(50,len(active)),replace=False);c[pick]=rng.normal(size=len(pick));c[bio]+=2 if k%2 else -2
  b=linprog(c,A_eq=S,b_eq=np.zeros(M),bounds=new,method='highs',options=opts)
  if not b.success:print('first face fail',rev,k,b.message,flush=True);continue
  anchor=b.x;rhs=np.r_[anchor,-anchor];j=linprog(obj,A_ub=A,b_ub=rhs,A_eq=E,b_eq=np.zeros(M),bounds=jb,method='highs',options=opts)
  if not j.success:print('joint fail',rev,k,j.message,flush=True);continue
  co=np.zeros(2*R);co[bio]=-1 if rev==0 else 1;ext=linprog(co,A_ub=Aj,b_ub=np.r_[rhs,j.fun+0.000009],A_eq=E,b_eq=np.zeros(M),bounds=jb,method='highs',options=opts)
  if not ext.success:print('extreme fail',rev,k,ext.message,flush=True);continue
  rec={'reverse':rev,'sample':k,'anchor_distance':float(np.abs(anchor-aa).sum()),'joint_extreme_biomass':float(ext.x[bio]),'joint_distance':float(j.fun),'elapsed':time.time()-start};out.append(rec);print(json.dumps(rec),flush=True);np.savez_compressed(W/f'face_probe_{rev}_{k}.npz',anchor=anchor,joint=ext.x[:R],competitor=j.x[:R]);(W/'face_probe_results.json').write_text(json.dumps({'status':'numerical; not exact certificate','samples':out},indent=2)+'\n')
for rev in (0,1):
 rr=[r for r in out if r['reverse']==rev]; print('summary',rev,'max distance',max((x['anchor_distance'] for x in rr),default=None),'best biomass', (max((x['joint_extreme_biomass'] for x in rr),default=None) if rev==0 else min((x['joint_extreme_biomass'] for x in rr),default=None)),flush=True)
