"""Construct exact feasible nonselected joint-control flux witnesses.
Search is numerical; only the independent rational verifier is certification.
Intervention parameters are exactly the archived binary64 WT values, not the
new rational WT witness. Input model decimals are interpreted exactly.
"""
from pathlib import Path
from fractions import Fraction as F
import json,decimal,sys
import numpy as np,sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy import QQ
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,eye,hstack,vstack
P=Path(__file__).resolve().parent;D=P.parent/'metabolic_loop/model_data';sys.path.insert(0,str(P.parent/'metabolic_loop'))
from lp_engine_m4 import _parse_dnf,disabled_reactions
m=json.loads((D/'iML1515.json').read_text(),parse_float=decimal.Decimal);ref=np.load(D/'m1_wt_reference.npy');rx=m['reactions'];ids=[r['id'] for r in rx];active=np.flatnonzero(abs(ref)>1e-12);met={v['id']:i for i,v in enumerate(m['metabolites'])};touched=sorted({met[k] for j in active for k in rx[int(j)]['metabolites']});row={v:i for i,v in enumerate(touched)}
A=sp.MutableSparseMatrix(len(touched),len(active),{(row[met[k]],i):sp.Rational(str(v)) for i,j in enumerate(active) for k,v in rx[int(j)]['metabolites'].items() if v});red,piv=DomainMatrix.from_Matrix(A).convert_to(QQ).rref();red=red.to_Matrix();free=[i for i in range(len(active)) if i not in piv];basis=[[F(0)]*len(free) for i in rx]
for k,j in enumerate(free):basis[int(active[j])][k]=F(1)
for i,j in enumerate(piv):
 for k,f in enumerate(free):basis[int(active[j])][k]=F(str(-red[i,f]))
num=np.array([[float(x) for x in row] for row in basis]);norm=np.max(np.abs(num),axis=1)
dnf={r['id']:(_parse_dnf(r['gene_reaction_rule']) if r['gene_reaction_rule'].strip() else []) for r in rx}
bio=ids.index('Ec_biomass_iML1515_core_75p37M');results=[]
r0=json.loads((P/'wt_rational_reconstruction.json').read_text())['nonzero_fluxes']; reference=np.array([float(F(r0.get(ids[int(j)],'0'))) for j in active]); N=len(active); k=len(free)
Qfull=csr_matrix(num); Qactive=csr_matrix(num[active]); Z=csr_matrix((len(rx),N)); I=eye(N,format='csr'); Aub=vstack([hstack([Qfull,Z]),hstack([-Qfull,Z]),hstack([Qactive,-I]),hstack([-Qactive,-I])],format='csr'); objective=np.r_[np.zeros(k),np.ones(N)]
for pair in [('b0722','b2283'),('b1852','b2029')]:
 for e in [F(1,8),F(1,16),F(1,32)]:
  disabled=set(disabled_reactions(dnf,list(pair)));lb=[];ub=[]
  for j,r in enumerate(rx):
   l,u=F(r['lower_bound']),F(r['upper_bound']);w=F.from_float(float(ref[j]))
   if r['id'] in disabled:
    if w>0:l,u=(1-e)*l,(1-e)*w
    elif w<0:l,u=(1-e)*w,(1-e)*u
    else:l,u=(1-e)*l,(1-e)*u
   lb.append(l);ub.append(u)
  lb[bio]=max(lb[bio],F.from_float(float(ref[bio]))/2)
  l=np.array([float(q) for q in lb]);u=np.array([float(q) for q in ub]);slack=np.where((norm>1e-12)&(u-l>1e-12),1e-7*norm,0.)
  result=linprog(objective,A_ub=Aub,b_ub=np.r_[u-slack,-l-slack,reference,-reference],bounds=[(None,None)]*k+[(0,None)]*N,method='highs',options={'primal_feasibility_tolerance':1e-9})
  if not result.success:raise RuntimeError((pair,str(e),result.message))
  coeff=[F(str(v)) for v in result.x[:k]];flux=[sum((b*c for b,c in zip(row,coeff)),F(0)) for row in basis]
  bad=[ids[i] for i,v in enumerate(flux) if not lb[i]<=v<=ub[i]]
  if bad:raise RuntimeError(('exact bound failure',pair,str(e),bad[:10]))
  entries={ids[i]:str(v) for i,v in enumerate(flux) if v};row={'genes':list(pair),'epsilon':str(e),'disabled_reaction_count':len(disabled),'biomass':str(flux[bio]),'nonzero_fluxes':entries}
  results.append(row);print(pair,'eps',str(e),'nonzero',len(entries),'biomass',float(flux[bio]),'PASS exact bounds (mass check independent)',flush=True)
out={'meaning':'Constructed feasible joint-control witnesses; not selected L1 optima or measured biology. Decimal coefficients and bounds exact, archived binary64 reference exact; cap multiplication exact.','results':results}
(P/'joint_control_witnesses.json').write_text(json.dumps(out,indent=2)+'\n')
