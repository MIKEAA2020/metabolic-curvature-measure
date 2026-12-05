from pathlib import Path
import json,decimal,numpy as np,sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy import QQ
from scipy.optimize import linprog
import sys
P=Path(__file__).resolve().parent;D=P.parent/'metabolic_loop/model_data';sys.path.insert(0,str(P.parent/'metabolic_loop'))
from lp_engine_m4 import _parse_dnf,disabled_reactions
m=json.loads((D/'iML1515.json').read_text(),parse_float=decimal.Decimal);x=np.load(D/'m1_wt_reference.npy');rx=m['reactions'];active=np.flatnonzero(abs(x)>1e-12); met={v['id']:i for i,v in enumerate(m['metabolites'])};touched=sorted({met[k] for j in active for k in rx[int(j)]['metabolites']});rr={i:j for j,i in enumerate(touched)}
A=sp.MutableSparseMatrix(len(touched),len(active),{(rr[met[k]],i):sp.Rational(str(v)) for i,j in enumerate(active) for k,v in rx[int(j)]['metabolites'].items()});a,p=DomainMatrix.from_Matrix(A).convert_to(QQ).rref();a=a.to_Matrix();free=[i for i in range(len(active)) if i not in p];Q=np.zeros((len(rx),len(free)))
for i,j in enumerate(free):Q[active[j],i]=1
for i,j in enumerate(p):Q[active[j],:]=[-float(a[i,k]) for k in free]
dnf={r['id']:(_parse_dnf(r['gene_reaction_rule']) if r['gene_reaction_rule'].strip() else []) for r in rx};lo=np.array([float(r['lower_bound']) for r in rx]);hi=np.array([float(r['upper_bound']) for r in rx]);bio=[r['id'] for r in rx].index('Ec_biomass_iML1515_core_75p37M')
for pair in [('b0722','b2283'),('b1852','b2029')]:
 l=lo.copy();u=hi.copy();disable=disabled_reactions(dnf,list(pair))
 for j,r in enumerate(rx):
  if r['id'] in disable:
   if x[j]>0:u[j]=.875*x[j];l[j]=.875*lo[j]
   elif x[j]<0:l[j]=.875*x[j];u[j]=.875*hi[j]
   else:l[j]=.875*lo[j];u[j]=.875*hi[j]
 l[bio]=.5*x[bio]
 norm=np.max(np.abs(Q),axis=1); slack=np.where((norm>1e-12)&(u-l>1e-12), 1e-7*norm,0.); ans=linprog(np.zeros(len(free)),A_ub=np.r_[Q,-Q],b_ub=np.r_[u-slack,-l-slack],bounds=[(None,None)]*len(free),method='highs',options={'primal_feasibility_tolerance':1e-9})
 print(pair,'4-dim support-restricted joint feasibility:',ans.status,ans.message,flush=True)
