"""Numerical active-set screening of FVA coordinates in the root relaxation.
No numerical active set or solver output is a mathematical certificate.
"""
from pathlib import Path
from fractions import Fraction as F
import json,time
import numpy as np
P=Path(__file__).resolve().parent;ROOT=P.parent
src=(P/'branch_global_search.py').read_text().split('\nlimit=int(sys.argv[1])')[0]
old="return {'status':'optimal','upper':model['const']-float(ans.fun),'candidate':best,'s':s,'path':path}"
new="""\n active=np.zeros(R,dtype=bool);mag=np.maximum(abs(ans.lower.marginals[:R]),abs(ans.upper.marginals[:R]));active |= mag>1e-10
 for k in range(n):
  start=2*R+1+k*(2*R+1);marg=abs(ans.ineqlin.marginals[start:start+R]);active |= marg>1e-10
 return {'status':'optimal','upper':model['const']-float(ans.fun),'candidate':best,'s':s,'path':path,'active':np.flatnonzero(active).tolist()}
"""
assert old in src;src=src.replace(old,new);ns={'__file__':str(P/'branch_global_search.py')};exec(compile(src,'branch_shared','exec'),ns);models=ns['models'];solve=ns['solve'];box=ns['box'];x0=ns['x0'];D=ns['D'];ids=ns['ids'];met=ns['met'];cols=ns['cols'];R=ns['R'];pair=ns['pair'];e=ns['e'];logs=[]
start=time.time()
for rev in (0,1):
 m=models[rev];origL=m['L'].copy();origH=m['H'].copy();key=m['key'];lo,hi=box([pair[rev]],e);d=D[key,1];h=[F(d['dual_h'].get(i,'0')) for i in ids];lm={i:F(v) for i,v in d['dual_lambda'].items()};q=[h[j]+sum((lm.get(met[i],F(0))*c for i,c in cols[j]),F(0)) for j in range(R)];U=F(d['primal_upper'])+F(1,100000);G=U-F(d['dual_lower']);baseL=[];baseH=[]
 for j in range(R):
  l=max(lo[j],x0[j]-U);u=min(hi[j],x0[j]+U)
  if 1+h[j]>0:l=max(l,x0[j]-G/(1+h[j]))
  if 1-h[j]>0:u=min(u,x0[j]+G/(1-h[j]))
  if q[j]>0:u=min(u,lo[j]+G/q[j])
  if q[j]<0:l=max(l,hi[j]+G/q[j])
  baseL.append(float(l));baseH.append(float(u))
 baseL=np.array(baseL);baseH=np.array(baseH);tight=(origL>baseL+1e-11)|(origH<baseH-1e-11);root=solve(m,[]);assert root['status']=='optimal';keep=set(root['active'])&set(np.flatnonzero(tight));print('order',rev,'FVA tightened',int(tight.sum()),'root active tightened',len(keep),'root upper',root['upper'],flush=True)
 
 # Test the exact-certified subset without trusting numerical FVA intervals.
 cert=json.loads((P/'verified_branch_coordinate_summary.json').read_text())+json.loads((P/'verified_ranked_coordinate_summary.json').read_text())+json.loads((P/'verified_adaptive_coordinate_summary.json').read_text())+json.loads((P/'verified_adaptive2_coordinate_summary.json').read_text())+json.loads((P/'verified_remainder_coordinate_summary.json').read_text()); m['L']=baseL.copy();m['H']=baseH.copy()
 for rec in cert:
  if rec['key']!=key:continue
  j=ids.index(rec['coordinate']);v=float(F(rec['upper']))
  if rec['direction']==1:m['H'][j]=min(m['H'][j],np.nextafter(v,np.inf))
  else:m['L'][j]=max(m['L'][j],np.nextafter(-v,-np.inf))
 trial=solve(m,[]);print('certified subset root',rev,'upper',trial.get('upper'),'status',trial['status'],flush=True);logs.append({'order':rev,'kind':'certified_subset_numerical_lp','upper':trial.get('upper'),'status':trial['status']})
 for iteration in range(1):
  m['L']=baseL.copy();m['H']=baseH.copy();ix=np.array(sorted(keep),dtype=int);m['L'][ix]=origL[ix];m['H'][ix]=origH[ix];r=solve(m,[]);print('iteration',iteration,'order',rev,'keep',len(keep),'status',r['status'],'upper',r.get('upper'),'elapsed',round(time.time()-start,2),flush=True)
  if r['status']!='optimal':break
  newly=(set(r['active'])&set(np.flatnonzero(tight)))-keep;logs.append({'order':rev,'iteration':iteration,'keep':len(keep),'upper':r['upper'],'new_active':len(newly),'retained_indices':[int(j) for j in sorted(keep)]});print('new active',len(newly),flush=True)
  if not newly:break
  keep |= newly
 m['L']=origL;m['H']=origH
(P/'sparse_fva_remainder_certified_results.json').write_text(json.dumps({'status':'numerical only','logs':logs},indent=2)+'\n')
