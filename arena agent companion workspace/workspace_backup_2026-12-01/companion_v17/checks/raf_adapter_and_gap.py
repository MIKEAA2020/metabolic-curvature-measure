"""Finite exhaustive RAF-adapter limit test and depolarizing gap counterexample."""
from itertools import combinations, product
import numpy as np
from scipy.linalg import eigvals, expm
R=[frozenset((0,1)),frozenset((1,2)),frozenset((0,1,2,3))]
assert all(any(a|b <= c for c in R) for a,b in product(R,repeat=2))
def powerset(S):
 S=list(S);return [frozenset(x) for n in range(len(S)+1) for x in combinations(S,n)]
U=frozenset.union(*R);compatible=[]
for Bs in product(*(powerset(a) for a in R)):
 if all(Bs[j]&R[i]==Bs[i] for i,j in product(range(len(R)),repeat=2) if R[i]<=R[j]):compatible.append(Bs)
images={tuple(B&a for a in R) for B in powerset(U)}
assert len(compatible)==2**len(U) and set(compatible)==images
print('all',len(compatible),'compatible backward families biject with subsets of the union')
# Qubit depolarization on vec matrices: generator lambda(P-I), P(rho)=trace(rho) I/2
for rate in [1.,1e-3,1e-8]:
 I=np.eye(2);v=I.reshape(4);P=np.outer(v,v)/2;L=rate*(P-np.eye(4)); vals=eigvals(L); nonzero=sorted(-z.real for z in vals if z.real < -rate/2)
 assert len(nonzero)==3 and np.allclose(nonzero,[rate]*3,rtol=1e-7,atol=1e-18)
 S=expm(L);rho=np.array([[.8,.1],[.1,.2]]);out=(S@rho.reshape(4)).reshape(2,2)
 assert np.allclose(out,np.exp(-rate)*rho+(1-np.exp(-rate))*I/2)
 print('gap',rate,'eigenvalue check passed')
print('count-only positive gap bound disproved by rate rescaling')
