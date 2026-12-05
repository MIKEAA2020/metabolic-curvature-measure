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
new="""\n active=np.zeros(R,dtype=bool);model['last_ans']=ans;mag=np.maximum(abs(ans.lower.marginals[:R]),abs(ans.upper.marginals[:R]));active |= mag>1e-10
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
 baseL=np.array(baseL);baseH=np.array(baseH); cert=json.loads((P/'verified_branch_coordinate_summary.json').read_text())+json.loads((P/'verified_ranked_coordinate_summary.json').read_text())+json.loads((P/'verified_adaptive_coordinate_summary.json').read_text()); already=set()
 for rec in cert:
  if rec['key']!=key:continue
  j=ids.index(rec['coordinate']);already.add(j);v=float(F(rec['upper']))
  if rec['direction']==1:baseH[j]=min(baseH[j],np.nextafter(v,np.inf))
  else:baseL[j]=max(baseL[j],np.nextafter(-v,-np.inf))
 tight=(origL>baseL+1e-11)|(origH<baseH-1e-11);m['L']=baseL.copy();m['H']=baseH.copy();root=solve(m,[]);assert root['status']=='optimal';print('order',rev,'current exact coordinates',len(already),'root upper',root['upper'],flush=True)
 ans=m['last_ans']; x=ans.x[:R]; score=abs(ans.lower.marginals[:R])*(origL-baseL)+abs(ans.upper.marginals[:R])*(baseH-origH)
 for k in range(m['n']):
  y=m['Y'][k]; denom=origH-origL; sl=np.divide(abs(origH-y)-abs(origL-y),denom,out=np.zeros(R),where=denom>1e-13); old=abs(origL-y)+sl*(x-origL)
  denom=baseH-baseL; sl=np.divide(abs(baseH-y)-abs(baseL-y),denom,out=np.zeros(R),where=denom>1e-13); wide=abs(baseL-y)+sl*(x-baseL)
  startrow=2*R+1+k*(2*R+1);score += abs(ans.ineqlin.marginals[startrow:startrow+R])*np.maximum(0,wide-old)
 order=np.argsort(-score); chosen=[int(j) for j in order if tight[j] and j not in already and score[j]>1e-12][:50]; print('ranked',rev,len(chosen),'top scores',[(ids[j],float(score[j])) for j in chosen[:5]],flush=True)
 logs.append({'order':rev,'ranked_indices':chosen,'scores':[float(score[j]) for j in chosen]})
 m['L']=origL;m['H']=origH
(P/'adaptive2_fva_targets.json').write_text(json.dumps({'status':'numerical only','logs':logs},indent=2)+'\n')
