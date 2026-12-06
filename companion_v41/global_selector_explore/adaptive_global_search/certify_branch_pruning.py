"""Construct exact dual coordinate candidates for numerical branch pruning.
Certificate validity is established only by the independent checker.
"""
from pathlib import Path
from fractions import Fraction as F
import json,gzip,time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import vstack,csr_matrix
OUT=Path(__file__).resolve().parent;P=OUT.parent;ROOT=P.parent;src=(ROOT/'optimality_certificates/build_dual_gaps.py').read_text().split('\nresults=[];keys=')[0];N={'__file__':str(ROOT/'optimality_certificates/build_dual_gaps.py')};exec(compile(src,'numeric_candidate','exec'),N)
R,M,S,box,x0,ids,met,cols=[N[k] for k in ('R','M','S','box','x0','ids','met','columns')];D={(x['key'],x['stage']):x for x in json.loads(gzip.decompress((ROOT/'optimality_certificates/dual_candidates.json.gz').read_bytes()))['results']};key='b1852_b2029_eps0.125_rev1';lo,hi=box(['b2029'],F(1,8));d=D[key,1];h1=[F(d['dual_h'].get(i,'0')) for i in ids];lm1={i:F(v) for i,v in d['dual_lambda'].items()};q1=[h1[j]+sum((lm1.get(met[i],F(0))*c for i,c in cols[j]),F(0)) for j in range(R)];U=F(d['primal_upper'])+F(1,100000);G=U-F(d['dual_lower']);L=[];H=[]
for j in range(R):
 l=max(lo[j],x0[j]-U);u=min(hi[j],x0[j]+U)
 if 1+h1[j]>0:l=max(l,x0[j]-G/(1+h1[j]))
 if 1-h1[j]>0:u=min(u,x0[j]+G/(1-h1[j]))
 if q1[j]>0:u=min(u,lo[j]+G/q1[j])
 if q1[j]<0:l=max(l,hi[j]+G/q1[j])
 assert l<=u;L.append(l);H.append(u)
A=vstack([N['Aub'],csr_matrix(np.r_[np.zeros(R),np.ones(R)][None,:])],format='csr');b=np.r_[list(map(float,x0)),-np.array(list(map(float,x0))),float(U)];bb=list(zip(map(float,L),map(float,H)))+[(0,None)]*R;records=[]
for reaction,direction in [('ADK1',1),('FACOAE160',-1)]:
 j=ids.index(reaction);c=np.zeros(2*R);c[j]=-direction;ans=linprog(c,A_ub=A,b_ub=b,A_eq=N['Aeq'],b_eq=np.zeros(M),bounds=bb,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9});assert ans.success,ans.message
 rho=F.from_float(max(0.,-float(ans.ineqlin.marginals[-1])));raw=-ans.ineqlin.marginals[:R]+ans.ineqlin.marginals[R:2*R];h=[max(-rho,min(rho,F.from_float(float(v)))) for v in raw];lam=[F.from_float(float(v)) for v in ans.eqlin.marginals];q=[(F(direction) if i==j else F(0))-h[i]+sum((lam[k]*z for k,z in cols[i]),F(0)) for i in range(R)];upper=rho*U+sum((max(q[i]*L[i],q[i]*H[i])+h[i]*x0[i] for i in range(R)),F(0));records.append({'key':key,'coordinate':reaction,'direction':direction,'upper':str(upper),'dual_h':{ids[i]:str(v) for i,v in enumerate(h) if v},'dual_lambda':{met[i]:str(v) for i,v in enumerate(lam) if v},'rho':str(rho),'numerical_upper':-float(ans.fun)});print(reaction,'direction',direction,'candidate exact upper',float(upper),'numerical',-float(ans.fun),flush=True)
(OUT/'pruning_coordinate_duals.json.gz').write_bytes(gzip.compress((json.dumps(records)+'\n').encode(),9,mtime=0));print('Exact candidate inequalities require independent verification.')
