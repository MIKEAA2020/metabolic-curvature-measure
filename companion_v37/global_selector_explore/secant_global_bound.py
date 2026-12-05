"""Exploratory outer bound for variable first anchors: rational secant formulas,
then floating-point LP. NOT an exact certificate unless LP dual is checked.
"""
from pathlib import Path
from fractions import Fraction as F
import json,gzip,time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack
P=Path(__file__).resolve().parent;ROOT=P.parent;ns={'__file__':str(ROOT/'optimality_certificates/build_dual_gaps.py')};src=(ROOT/'optimality_certificates/build_dual_gaps.py').read_text().split('\nresults=[];keys=')[0];exec(compile(src,'model_setup','exec'),ns)
R,M,Aeq,Aub,obj,box,flux,repaired,x0,ids,met,cols=[ns[k] for k in ('R','M','Aeq','Aub','obj','box','flux','repaired','x0','ids','met','columns')];bio=ids.index('Ec_biomass_iML1515_core_75p37M');D={(x['key'],x['stage']):x for x in json.loads(gzip.decompress((ROOT/'optimality_certificates/dual_candidates.json.gz').read_bytes()))['results']};Q={(x['key'],x['direction']):x for x in json.loads(gzip.decompress((ROOT/'optimality_certificates/range_duals.json.gz').read_bytes()))['results']};firstA=vstack([Aub,csr_matrix(obj.reshape(1,-1))],format='csr');out=[]
for pair in [('b0722','b2283'),('b1852','b2029')]:
 for es in ['0.125','0.03125']:
  for rev in [0,1]:
   t=time.time();key='_'.join(pair)+'_eps'+es+'_rev'+str(rev);e=F(es);first=pair[rev];lo,hi=box([first],e);jlo,jhi=box(pair,e);a=x0;y0=flux(repaired[key,2]);d=D[key,1];h1=[F(d['dual_h'].get(i,'0')) for i in ids];lm1={i:F(v) for i,v in d['dual_lambda'].items()};q1=[h1[j]+sum((lm1.get(met[i],F(0))*c for i,c in cols[j]),F(0)) for j in range(R)];U=F(d['primal_upper'])+F(1,100000);G=U-F(d['dual_lower']);assert G>0;L=[];H=[]
   for j in range(R):
    l=max(lo[j],a[j]-U);u=min(hi[j],a[j]+U);h=h1[j];q=q1[j]
    if 1+h>0:l=max(l,a[j]-G/(1+h))
    if 1-h>0:u=min(u,a[j]+G/(1-h))
    if q>0:u=min(u,lo[j]+G/q)
    if q<0:l=max(l,hi[j]-G/(-q))
    assert l<=u,(key,j,float(l-u));L.append(l);H.append(u)
   direction=1 if rev==0 else -1;f=Q[key,direction];rho=F(f['rho']);h=[F(f['dual_h'].get(i,'0')) for i in ids];lm={i:F(v) for i,v in f['dual_lambda'].items()};q=[(F(direction) if j==bio else F(0))-h[j]+sum((lm.get(met[i],F(0))*c for i,c in cols[j]),F(0)) for j in range(R)]
   slope=[];intercept=[]
   for j in range(R):
    l,u=L[j],H[j];z=y0[j]
    sl=(abs(u-z)-abs(l-z))/(u-l) if u>l else F(0);inter=abs(l-z)-sl*l;slope.append(sl);intercept.append(inter)
   amb=[j for j in range(R) if L[j]<y0[j]<H[j]];print('ambiguous',key,len(amb),'secant intercept approx',float(sum((intercept[j] for j in amb),F(0))),flush=True)
   weight=[h[j]+rho*slope[j] for j in range(R)];constant=sum((max(q[j]*jlo[j],q[j]*jhi[j])+rho*intercept[j] for j in range(R)),F(0))+rho*F(1,100000)
   aa=np.array([float(v) for v in a]);c=np.r_[-np.array([float(z) for z in weight]),np.zeros(R)];bounds=list(zip(map(float,L),map(float,H)))+[(0,None)]*R
   res=linprog(c,A_ub=firstA,b_ub=np.r_[aa,-aa,float(U)],A_eq=Aeq,b_eq=np.zeros(M),bounds=bounds,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
   if not res.success:print('FAIL',key,res.message,flush=True);continue
   bd=float(constant)-float(res.fun);z={'key':key,'direction':direction,'outer_readout_upper_numeric':bd,'max_anchor_distance_candidate':float(np.linalg.norm(res.x[:R]-np.array(list(map(float,flux(repaired[key,1])))),1)),'rho':float(rho),'seconds':time.time()-t};out.append(z);print(json.dumps(z),flush=True)
  if len(out)>=2 and out[-2]['key'].endswith('rev0') and out[-1]['key'].endswith('rev1'):print('numeric global difference upper',pair,es,out[-2]['outer_readout_upper_numeric']+out[-1]['outer_readout_upper_numeric'],flush=True)
(P/'secant_global_bound_results.json').write_text(json.dumps({'notes':'Exploratory numeric outer LP; rational coefficients but floating solver, no certificate. First stage all 1e-5-nearopt, second 1e-5-nearopt; secant upper may be loose.','results':out},indent=2)+'\n')
