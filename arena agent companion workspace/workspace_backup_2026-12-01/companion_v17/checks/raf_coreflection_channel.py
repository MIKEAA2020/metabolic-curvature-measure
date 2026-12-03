"""Exhaustive finite coreflection checks and numerical RAF--CPTP bridge checks."""
import itertools
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(921)

def subsets(n):
 return [frozenset(c) for k in range(n+1) for c in itertools.combinations(range(n),k)]
sets=subsets(4)
for trial in range(80):
 X=5; F={0}; R=[(set(rng.choice(X,2,replace=False)),{int(rng.integers(X))},{int(rng.integers(X))}) for _ in range(4)]
 def cl(A):
  x=set(F)
  while True:
   z=x|set().union(*(R[i][1] for i in A if R[i][0]<=x))
   if z==x:return x
   x=z
 def D(A):
  c=cl(A);return frozenset(i for i in A if R[i][0]<=c and R[i][2]&c)
 def P(A):
  while True:
   b=D(A)
   if A==b:return A
   A=b
 fixed=[a for a in sets if D(a)==a]
 for a in sets:
  p=P(a); assert p<=a and D(p)==p and P(p)==p
  for q in fixed:assert (q<=a)==(q<=p)
  for b in sets:
   if a<=b:assert P(a)<=P(b)
 # random full quantum density matrices, channels and event pullbacks
 z=rng.normal(size=(X,X))+1j*rng.normal(size=(X,X));rho=z@z.conj().T;rho/=np.trace(rho)
 maps={a:np.array([i if i in cl(a) else 0 for i in range(X)]) for a in sets}
 def channel(a,rho):
  out=np.zeros((X,X),complex)
  for i,j in enumerate(maps[a]):out[j,j]+=rho[i,i]
  return out
 for a in sets:
  out=channel(a,rho);assert np.allclose(channel(a,out),out)
  assert np.isclose(np.trace(out),1) and np.min(np.linalg.eigvalsh(out))>=-1e-12
  event=set(np.flatnonzero(rng.integers(2,size=X)));lhs=sum(out[i,i] for i in event);rhs=sum(rho[i,i] for i in range(X) if maps[a][i] in event);assert np.allclose(lhs,rhs)
  for b in sets:
   if a<=b:
    assert np.allclose(channel(a,channel(b,rho)),out)
    assert np.allclose(channel(b,channel(a,rho)),out)
print('80 random networks: coreflection adjunction, idempotence, monotonicity, nested channels and event pullbacks passed')
# Explicit cascading non-idempotence and cooperative union
R=[({0},{1},{2}),({0},{2},{3}),({0},{3},{4})]
def closure(A):
 x={0}
 while True:
  y=x|set().union(*(R[i][1] for i in A if R[i][0]<=x))
  if y==x:return x
  x=y
def D(A):
 c=closure(A);return frozenset(i for i in A if R[i][0]<=c and R[i][2]&c)
a=frozenset(range(3));assert D(a)=={0,1} and D(D(a))=={0}
print('three-stage non-idempotence counterexample passed')
# Semigroup formula and generator spectrum for an idempotent population channel
mapping=[0,1,0,0,4];n=5;E=np.zeros((n*n,n*n))
for i,j in enumerate(mapping):E[j*n+j,i*n+i]=1
for gamma in [.02,1.7]:
 L=gamma*(E-np.eye(n*n));t=1.3
 assert np.allclose(expm(t*L),np.exp(-gamma*t)*np.eye(n*n)+(1-np.exp(-gamma*t))*E)
 assert np.allclose(sorted(set(np.round(np.linalg.eigvals(L).real,10))),[-gamma,0])
print('channel semigroup and adjustable spectral gap checks passed')
