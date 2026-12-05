"""Generate floating LP dual candidates for the finite-box root relaxation.
Only the independent exact verifier can turn these into mathematical bounds.
"""
from pathlib import Path
from fractions import Fraction as F
import json
import numpy as np
P=Path(__file__).resolve().parent;ROOT=P.parent
src=(P/'branch_global_search.py').read_text().split('\nlimit=int(sys.argv[1])')[0]
old="bounds=list(zip(L,H))+[(0,None)]*((n+1)*R+1);ans=linprog"
new="zmax=np.maximum(abs(Y-L[None,:]),abs(Y-H[None,:]));smax=float(np.min(zmax.sum(axis=1)));bounds=list(zip(L,H))+[(0,model['U'])]*R+[(0,float(v)) for v in zmax.ravel()]+[(0,smax)];ans=linprog"
assert old in src;src=src.replace(old,new)
old="return {'status':'optimal','upper':model['const']-float(ans.fun),'candidate':best,'s':s,'path':path}"
new="""\n np.savez_compressed(P/('outer_dual_candidate_'+model['key']+'.npz'),inequality_marginals=ans.ineqlin.marginals,equality_marginals=ans.eqlin.marginals)
 return {'status':'optimal','upper':model['const']-float(ans.fun),'candidate':best,'s':s,'path':path}
"""
assert old in src;src=src.replace(old,new);ns={'__file__':str(P/'branch_global_search.py')};exec(compile(src,'shared_numeric_builder','exec'),ns)
R,ids,met,cols,models,solve,box,x0,D,pair,e=[ns[k] for k in ('R','ids','met','cols','models','solve','box','x0','D','pair','e')]
certs=[]
for part in ('branch','ranked','adaptive','adaptive2','remainder'):certs+=json.loads((P/('verified_'+part+'_coordinate_summary.json')).read_text())
for rev in (0,1):
 m=models[rev];key=m['key'];lo,hi=box([pair[rev]],e);d=D[key,1];h=[F(d['dual_h'].get(i,'0')) for i in ids];lm={i:F(v) for i,v in d['dual_lambda'].items()};q=[h[j]+sum((lm.get(met[i],F(0))*c for i,c in cols[j]),F(0)) for j in range(R)];U=F(d['primal_upper'])+F(1,100000);G=U-F(d['dual_lower']);L=[];H=[]
 for j in range(R):
  l=max(lo[j],x0[j]-U);u=min(hi[j],x0[j]+U)
  if 1+h[j]>0:l=max(l,x0[j]-G/(1+h[j]))
  if 1-h[j]>0:u=min(u,x0[j]+G/(1-h[j]))
  if q[j]>0:u=min(u,lo[j]+G/q[j])
  if q[j]<0:l=max(l,hi[j]+G/q[j])
  L.append(l);H.append(u)
 for rec in certs:
  if rec['key']!=key:continue
  j=ids.index(rec['coordinate']);v=F(rec['upper'])
  if rec['direction']==1:H[j]=min(H[j],v)
  else:L[j]=max(L[j],-v)
  assert L[j]<=H[j]
 m['L']=np.nextafter(np.array(list(map(float,L))),-np.inf);m['H']=np.nextafter(np.array(list(map(float,H))),np.inf)
 # Avoid introducing tiny negative-width infinities; outward rounding is only a numerical candidate-generation aid.
 r=solve(m,[]);assert r['status']=='optimal',r;print(key,'numeric finite-box upper',r['upper'],flush=True)
print('Dual candidates only; no exact global claim until verified.')
