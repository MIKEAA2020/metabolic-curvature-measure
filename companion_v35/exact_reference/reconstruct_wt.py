"""Reconstruct a rational flux vector on archived WT support via exact RREF.
Interpret JSON numeric tokens as exact decimal rationals, stored floats as their
round-trip decimal rationals. No numerical LP optimality certificate is claimed.
"""
from pathlib import Path
import json,decimal,time,hashlib
import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy import QQ
P=Path(__file__).resolve().parent;D=P.parent/'metabolic_loop/model_data'
m=json.loads((D/'iML1515.json').read_text(),parse_float=decimal.Decimal)
x=np.load(D/'m1_wt_reference.npy');active=np.flatnonzero(abs(x)>1e-12); met={v['id']:i for i,v in enumerate(m['metabolites'])};r=m['reactions']; touched=sorted({met[k] for j in active for k,v in r[int(j)]['metabolites'].items() if v}); rowid={z:i for i,z in enumerate(touched)}
def rational(z):return sp.Rational(str(z))
entries={(rowid[met[k]],c):rational(v) for c,j in enumerate(active) for k,v in r[int(j)]['metabolites'].items() if v}
A=sp.MutableSparseMatrix(len(touched),len(active),entries)
print('shape',A.shape,'nonzeros',len(entries),flush=True);t=time.time()
dm=DomainMatrix.from_Matrix(A).convert_to(QQ);rr,piv=dm.rref();print('RREF rank',len(piv),'seconds',time.time()-t,flush=True)
free=[i for i in range(len(active)) if i not in piv];print('free',[(int(active[i]),r[int(active[i])]['id'],float(x[active[i]])) for i in free],flush=True)
R=rr.to_Matrix();z=[sp.Rational(0)]*len(active)
for j in free:z[j]=rational(float(x[active[j]]))
# Enforce two active model bounds exactly, retaining the other two free
# coordinates as round-trip decimal rationals. Solve the 2x2 rational system.
ids=[r[int(j)]['id'] for j in active]; targets=[('EX_glc__D_e',sp.Rational(-10)),('ATPM',sp.Rational(343,50))]
variable=[free[1],free[3]]; fixed=[j for j in free if j not in variable]
def coeff(i,j):
 if i==j:return sp.Integer(1)
 if i in piv:return -R[piv.index(i),j]
 return sp.Integer(0)
mat=sp.Matrix([[coeff(ids.index(name),j) for j in variable] for name,value in targets])
rhs=sp.Matrix([value-sum(coeff(ids.index(name),j)*z[j] for j in fixed) for name,value in targets])
assert mat.det()!=0
solution=mat.inv()*rhs
for j,v in zip(variable,solution):z[j]=v
print('exactly pinned EX_glc__D_e=-10 and ATPM=343/50; free solve det',mat.det(),flush=True)
for i,pivot in enumerate(piv):z[pivot]=-sum(R[i,j]*z[j] for j in free)
assert all(v==0 for v in A*sp.Matrix(z));print('EXACT Sx=0 verified on active support',flush=True)
full=[sp.Rational(0)]*len(r)
for i,j in enumerate(active):full[int(j)]=z[i]
viol=[]
for i,(v,rx) in enumerate(zip(full,r)):
 lo,hi=rational(rx['lower_bound']),rational(rx['upper_bound'])
 if v<lo or v>hi:viol.append((rx['id'],str(v),str(lo),str(hi),float(max(lo-v,v-hi))))
print('exact bound violations',len(viol),'first',viol[:15],flush=True)
print('distance L1',sum(abs(float(v)-x[i]) for i,v in enumerate(full)),'max',max(abs(float(v)-x[i]) for i,v in enumerate(full)),flush=True)
print('largest denominator bits',max(v.q.bit_length() for v in full),flush=True)
out={'description':'Exact rational mass balance, JSON decimal coefficients; bounds must be verified separately','model_sha256':hashlib.sha256((D/'iML1515.json').read_bytes()).hexdigest(),'reference_sha256':hashlib.sha256((D/'m1_wt_reference.npy').read_bytes()).hexdigest(),'support_size':len(active),'rank':len(piv),'free_indices':[int(active[i]) for i in free],'nonzero_fluxes':{r[i]['id']:str(v) for i,v in enumerate(full) if v},'bound_violations':viol}
if viol: raise RuntimeError('Rational reconstruction is mass-balanced but violates model bounds')
(P/'wt_rational_reconstruction.json').write_text(json.dumps(out,indent=2)+'\n')
