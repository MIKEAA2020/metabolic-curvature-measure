"""Search for exact KKT multipliers for the reconstructed first-stage candidates.
Numerical solve proposes rational multipliers; exact checks determine success.
"""
from pathlib import Path
from fractions import Fraction as F
import json,numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
W=Path('/home/user/selector_gap_work');ROOT=Path('/home/user/companion_v41');p=ROOT/'optimality_certificates/verify_certificates.py';s=p.read_text().split('\nstats=[];computed=')[0];ns={'__file__':str(p)};exec(compile(s,'exact_model','exec'),ns)
ids,mets,cols,a,bounds,check,flux=[ns[k] for k in ('ids','mets','column','x0','bounds','check','flux')];mid={m:i for i,m in enumerate(mets)};M=len(mets); rows=json.loads((W/'active_set_first_stage.json').read_text());out=[]
for rev,r in enumerate(rows):
 if r['status']!='candidate':continue
 x=flux(r['nonzero_fluxes']);bb=bounds([['b1852','b2029'][rev]],F(1,8));check(x,bb);eq=[];erhs=[];ineq=[];irhs=[]
 for j,(l,u) in enumerate(bb):
  if l==u:continue
  islo=x[j]==l;ishi=x[j]==u;delta=x[j]-a[j];z=1 if delta>0 else -1 if delta<0 else None
  col={mid[m]:float(c) for m,c in cols[j]};base=csr_matrix(([float(v) for v in col.values()],([0]*len(col),list(col))),shape=(1,M))
  if z is not None:
   if islo:ineq.append(-base);irhs.append(z)
   elif ishi:ineq.append(base);irhs.append(-z)
   else:eq.append(base);erhs.append(-z)
  else:
   if not ishi:ineq.append(-base);irhs.append(1.)
   if not islo:ineq.append(base);irhs.append(1.)
 from scipy.sparse import vstack
 print('order',rev,'eq',len(eq),'ineq',len(ineq),flush=True)
 sol=linprog(np.zeros(M),A_ub=vstack(ineq),b_ub=irhs,A_eq=vstack(eq) if eq else None,b_eq=erhs if eq else None,bounds=[(None,None)]*M,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
 print('status',sol.status,sol.message,flush=True)
 if not sol.success:out.append({'key':r['key'],'status':'numerical KKT infeasible or failed','message':sol.message});continue
 import sympy as sp
 from sympy.polys.matrices import DomainMatrix
 from sympy import QQ
 eqm=vstack(eq).tocsr();ineqm=vstack(ineq).tocsr();act=np.flatnonzero(np.abs(np.asarray(irhs)-ineqm@sol.x)<1e-8);C=vstack([eqm,ineqm[act]]).tocoo();rhs=np.r_[erhs,np.array(irhs)[act]]
 entries={(int(i),int(j)):sp.Rational(str(v)) for i,j,v in zip(C.row,C.col,C.data) if v};entries.update({(i,M):sp.Rational(str(v)) for i,v in enumerate(rhs) if v});A=sp.MutableSparseMatrix(C.shape[0],M+1,entries);print('dual active rref shape',A.shape,flush=True)
 rr,piv=DomainMatrix.from_Matrix(A).convert_to(QQ).rref();rr=rr.to_Matrix();print('dual active rank',len(piv),'inconsistent',M in piv,flush=True)
 candidates=[]
 if M not in piv:
  free=[j for j in range(M) if j not in piv];lam=[F(float(v)).limit_denominator(1000000) for v in sol.x]
  for i,j in enumerate(piv):
   z=F(str(rr[i,M]));z-=sum((F(str(rr[i,k]))*lam[k] for k in free if rr[i,k]),F(0));lam[j]=z
  candidates.append(('exact-active-rref',lam))
 for maxden in (100,10000,1000000,100000000):candidates.append((str(maxden),[F(float(v)).limit_denominator(maxden) for v in sol.x]))
 for maxden,lam in candidates:
  st=[sum((lam[mid[m]]*c for m,c in col),F(0)) for col in cols];h=[];bad=[]
  for j,(l,u) in enumerate(bb):
   delta=x[j]-a[j];z=F(1) if delta>0 else F(-1) if delta<0 else None
   if z is None:z=max(F(-1),min(F(1),-st[j]))
   h.append(z);q=z+st[j]
   if x[j]==l==u:continue
   if (x[j]==l and q<0) or (x[j]==u and q>0) or (x[j]!=l and x[j]!=u and q!=0):bad.append((ids[j],str(q),float(q)))
  print('den',maxden,'bad',len(bad),'examples',bad[:3],flush=True)
  if not bad:
   obj=sum((abs(v-aa) for v,aa in zip(x,a)),F(0));bound=sum((min((h[j]+st[j])*l,(h[j]+st[j])*u)-h[j]*a[j] for j,(l,u) in enumerate(bb)),F(0));assert obj==bound
   out.append({'key':r['key'],'status':'exact KKT verified','objective':str(obj),'lambda':{m:str(v) for m,v in zip(mets,lam) if v},'h':{i:str(v) for i,v in zip(ids,h) if v},'flux':r['nonzero_fluxes']});break
 else:out.append({'key':r['key'],'status':'rationalized numerical KKT failed exact check','best_bad':len(bad),'bad_examples':bad[:10]})
(W/'exact_optimality_rref_search.json').write_text(json.dumps(out,indent=2)+'\n')
