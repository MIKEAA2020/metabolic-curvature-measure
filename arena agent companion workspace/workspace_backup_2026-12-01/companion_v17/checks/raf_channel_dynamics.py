"""Random coupled-pruning/channel trajectories converge to stated fixed pairs."""
import itertools
import numpy as np
rng=np.random.default_rng(225)
for k in range(150):
 n=6;nr=5;F={0,1};R=[]
 for _ in range(nr):R.append((set(rng.choice(n,2,replace=False)),{int(rng.integers(n))},{int(rng.integers(n))}))
 def cl(A):
  c=set(F)
  while True:
   d=c|set().union(*(R[i][1] for i in A if R[i][0]<=c))
   if d==c:return c
   c=d
 def D(A):
  c=cl(A);return frozenset(i for i in A if R[i][0]<=c and R[i][2]&c)
 def channel(A,rho):
  c=cl(A);f=[i if i in c else 0 for i in range(n)];out=np.zeros((n,n),complex)
  for i,j in enumerate(f):out[j,j]+=rho[i,i]
  return out
 A=frozenset(i for i in range(nr) if rng.integers(2));A0=A
 z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));rho=z@z.conj().T;rho/=np.trace(rho);rho0=rho.copy()
 for step in range(nr+2):
  nextA=D(A);nextRho=channel(A,rho)
  assert np.allclose(nextRho,channel(A,rho0))
  if nextA==A and np.allclose(nextRho,rho):break
  A,rho=nextA,nextRho
 else:raise AssertionError('no stabilization')
 assert D(A)==A and np.allclose(rho,channel(A,rho0))
 assert np.allclose(channel(A,rho),rho)
 # distinct persistent food states
 for x in F:
  basis=np.zeros((n,n));basis[x,x]=1;assert np.allclose(channel(A,basis),basis)
print('150 random coupled trajectories: nested formula, finite convergence and multiple fixed states passed')
