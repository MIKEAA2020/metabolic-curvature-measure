"""Numerical pilot: strengthen verified intervals using Sv=0 row-wise.
Exploration only; floating-point propagation and LPs not certificates.
"""
from pathlib import Path
from fractions import Fraction as F
import json,sys,time
import numpy as np
ROOT=Path(__file__).resolve().parents[2];P=ROOT/'global_selector_explore';here=Path(__file__).resolve().parent
src=(P/'branch_global_search.py').read_text().split('\nlimit=int(sys.argv[1])')[0];src=src.replace("'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9","'primal_feasibility_tolerance':1e-7,'dual_feasibility_tolerance':1e-7,'presolve':False");ns={'__file__':str(P/'branch_global_search.py')};exec(compile(src,'builder','exec'),ns)
R,M,S,ids,met,cols,models,solve,box,x0,D,pair,e=[ns[k] for k in ('R','M','S','ids','met','cols','models','solve','box','x0','D','pair','e')];certs=[]
for part in ('branch','ranked','adaptive','adaptive2','remainder'):certs+=json.loads((P/('verified_'+part+'_coordinate_summary.json')).read_text())
A=S.tocsr();out=[]
for rev in (0,1):
 m=models[rev];key=m['key'];lo,hi=box([pair[rev]],e);d=D[key,1];h=[F(d['dual_h'].get(i,'0')) for i in ids];lm={i:F(v) for i,v in d['dual_lambda'].items()};q=[h[j]+sum((lm.get(met[i],F(0))*c for i,c in cols[j]),F(0)) for j in range(R)];U=F(d['primal_upper'])+F(1,100000);G=U-F(d['dual_lower']);L=[];H=[]
 for j in range(R):
  l=max(lo[j],x0[j]-U);u=min(hi[j],x0[j]+U)
  if 1+h[j]>0:l=max(l,x0[j]-G/(1+h[j]))
  if 1-h[j]>0:u=min(u,x0[j]+G/(1-h[j]))
  if q[j]>0:u=min(u,lo[j]+G/q[j])
  if q[j]<0:l=max(l,hi[j]+G/q[j])
  L.append(float(l));H.append(float(u))
 for rec in certs:
  if rec['key']!=key:continue
  j=ids.index(rec['coordinate']);v=float(F(rec['upper']))
  if rec['direction']==1:H[j]=min(H[j],np.nextafter(v,np.inf))
  else:L[j]=max(L[j],np.nextafter(-v,-np.inf))
 L=np.array(L);H=np.array(H);origL=L.copy();origH=H.copy();print('order',rev,'initial interval width sum',sum(H-L),flush=True)
 for iteration in range(100):
  changes=0;largest=0.
  for row in range(M):
   off,end=A.indptr[row:row+2];jj=A.indices[off:end];cc=A.data[off:end]
   if len(jj)<2:continue
   l=L[jj];u=H[jj];mns=np.minimum(cc*l,cc*u);mxs=np.maximum(cc*l,cc*u);smn=mns.sum();smx=mxs.sum()
   for z,j in enumerate(jj):
    c=cc[z];a=-(smx-mxs[z])/c;b=-(smn-mns[z])/c
    if a>b:a,b=b,a
    a-=1e-7;b+=1e-7
    if a>L[j]+1e-11:largest=max(largest,a-L[j]);L[j]=a;changes+=1
    if b<H[j]-1e-11:largest=max(largest,H[j]-b);H[j]=b;changes+=1
  print('iteration',iteration,'changes',changes,'largest',largest,'width sum',sum(H-L),flush=True)
  assert np.all(L<=H+1e-8)
  if not changes or largest<1e-9:break
 m['L']=L;m['H']=H;r=solve(m,[]);print('propagated root',rev,r['status'],r.get('upper'),'tightened coords',int(((L>origL+1e-8)|(H<origH-1e-8)).sum()),flush=True);out.append({'order':rev,'upper':r.get('upper'),'L':L.tolist(),'H':H.tolist(),'iterations':iteration+1})
(here/'interval_propagation_retry_numeric.json').write_text(json.dumps({'status':'NUMERICAL ONLY, NOT CERTIFIED','results':out},indent=2)+'\n')
