"""Numerical exploration of a stronger first-anchor global outer relaxation.
Secant and triangle upper envelopes are jointly constrained by the first-stage
L1 budget. No exact dual verification is performed in this exploratory script.
"""
from pathlib import Path
from fractions import Fraction as F
import json,gzip,time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack,hstack,eye,diags
P=Path(__file__).resolve().parent;ROOT=P.parent;ns={'__file__':str(ROOT/'optimality_certificates/build_dual_gaps.py')};src=(ROOT/'optimality_certificates/build_dual_gaps.py').read_text().split('\nresults=[];keys=')[0];exec(compile(src,'model_setup','exec'),ns)
R,M,S,box,flux,repaired,x0,ids,met,cols=[ns[k] for k in ('R','M','S','box','flux','repaired','x0','ids','met','columns')];bio=ids.index('Ec_biomass_iML1515_core_75p37M');D={(x['key'],x['stage']):x for x in json.loads(gzip.decompress((ROOT/'optimality_certificates/dual_candidates.json.gz').read_bytes()))['results']};Q={(x['key'],x['direction']):x for x in json.loads(gzip.decompress((ROOT/'optimality_certificates/range_duals.json.gz').read_bytes()))['results']};I=eye(R,format='csr');Z=csr_matrix((R,R));Ze=csr_matrix((M,R));Aeq=hstack([S,Ze,Ze],format='csr');budget=csr_matrix(np.r_[np.zeros(R),np.ones(R),np.zeros(R)][None,:]);out=[]
for pair in [('b1852','b2029')]:
 for es in ['0.125']:
  for rev in [0,1]:
   t=time.time();key='_'.join(pair)+'_eps'+es+'_rev'+str(rev);e=F(es);first=pair[rev];lo,hi=box([first],e);jlo,jhi=box(pair,e);a=x0;y0=flux(repaired[key,2]);d=D[key,1];h1=[F(d['dual_h'].get(i,'0')) for i in ids];lm1={i:F(v) for i,v in d['dual_lambda'].items()};q1=[h1[j]+sum((lm1.get(met[i],F(0))*c for i,c in cols[j]),F(0)) for j in range(R)];U=F(d['primal_upper'])+F(1,100000);G=U-F(d['dual_lower']);assert G>0;L=[];H=[]
   for j in range(R):
    l=max(lo[j],a[j]-U);u=min(hi[j],a[j]+U);h=h1[j];q=q1[j]
    if 1+h>0:l=max(l,a[j]-G/(1+h))
    if 1-h>0:u=min(u,a[j]+G/(1-h))
    if q>0:u=min(u,lo[j]+G/q)
    if q<0:l=max(l,hi[j]+G/q)
    assert l<=u;L.append(l);H.append(u)
   fv=json.loads((P/('fva_'+key+'.json')).read_text())
   for z in fv:
    j=z['index'];L[j]=max(L[j],F(str(z['numeric_min']-1e-7)));H[j]=min(H[j],F(str(z['numeric_max']+1e-7)));assert L[j]<=H[j]
   direction=1 if rev==0 else -1;f=Q[key,direction];rho=F(f['rho']);h=[F(f['dual_h'].get(i,'0')) for i in ids];lm={i:F(v) for i,v in f['dual_lambda'].items()};q=[(F(direction) if j==bio else F(0))-h[j]+sum((lm.get(met[i],F(0))*c for i,c in cols[j]),F(0)) for j in range(R)]
   slope=[];intercept=[]
   for j in range(R):
    l,u=L[j],H[j];z=y0[j];sl=(abs(u-z)-abs(l-z))/(u-l) if u>l else F(0);slope.append(sl);intercept.append(abs(l-z)-sl*l)
   const=sum((max(q[j]*jlo[j],q[j]*jhi[j]) for j in range(R)),F(0))+rho*F(1,100000)
   aa=np.array([float(v) for v in a]);vv=np.array([float(v) for v in y0]);slope=np.array([float(v) for v in slope]);intercept=np.array([float(v) for v in intercept]);Aub=vstack([hstack([I,-I,Z]),hstack([-I,-I,Z]),budget,hstack([-diags(slope),Z,I]),hstack([Z,-I,I])],format='csr');rhs=np.r_[aa,-aa,float(U),intercept,np.abs(aa-vv)];obj=np.r_[-np.array([float(z) for z in h]),np.zeros(R),-float(rho)*np.ones(R)];bounds=list(zip(map(float,L),map(float,H)))+[(0,None)]*(2*R)
   res=linprog(obj,A_ub=Aub,b_ub=rhs,A_eq=Aeq,b_eq=np.zeros(M),bounds=bounds,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
   if not res.success:print('FAIL',key,res.message,flush=True);continue
   # Save numerical extremal first anchor and a joint-stage nearest point as
   # an additional candidate competitor for a separate, unverified relaxation.
   aa2=res.x[:R];B2=list(zip(map(float,jlo),map(float,jhi)))+[(0,None)]*R
   second=linprog(ns['obj'],A_ub=ns['Aub'],b_ub=np.r_[aa2,-aa2],A_eq=ns['Aeq'],b_eq=np.zeros(M),bounds=B2,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
   if not second.success:raise RuntimeError(second.message)
   np.savez_compressed(P/('competitor_'+key+'.npz'),anchor=aa2,joint=second.x[:R])
   bd=float(const)-float(res.fun);z={'key':key,'direction':direction,'outer_readout_upper_numeric':bd,'max_anchor_distance_candidate':float(np.linalg.norm(res.x[:R]-np.array(list(map(float,flux(repaired[key,1])))),1)),'rho':float(rho),'z_sum':float(sum(res.x[2*R:])), 'competitor_distance_actual':float(np.linalg.norm(res.x[:R]-vv,1)), 'first_objective':float(np.linalg.norm(res.x[:R]-aa,1)), 'solver_budget':float(U), 'seconds':time.time()-t};out.append(z);print(json.dumps(z),flush=True)
  if len(out)>=2 and out[-2]['key'].endswith('rev0') and out[-1]['key'].endswith('rev1'):print('numeric global difference upper',pair,es,out[-2]['outer_readout_upper_numeric']+out[-1]['outer_readout_upper_numeric'],flush=True)
(P/'fva_global_bound_results.json').write_text(json.dumps({'notes':'Exploratory numeric outer LP; not independently dual-certified. Covers all 1e-5-nearopt first and second selections in exact derivation, if inputs and LP bounds are certified.','results':out},indent=2)+'\n')
