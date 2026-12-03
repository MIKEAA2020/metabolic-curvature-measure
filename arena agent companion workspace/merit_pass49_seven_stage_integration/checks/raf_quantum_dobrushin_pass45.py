"""Check deterministic iterate dichotomy and stochastic Dobrushin bound."""
from itertools import product
import numpy as np
rng=np.random.default_rng(45045)
n=3
maps=list(product(range(n),repeat=n)); count=0
for D in maps:
 # Kraus representation with input labels orthogonal exactly within fibers,
 # sharing environment vectors when possible (may preserve coherences).
 ranks=[];used={}
 for out in D:
  ranks.append(used.get(out,0));used[out]=used.get(out,0)+1
 kraus=[]
 for i in range(max(ranks)+1):
  K=np.zeros((n,n),complex)
  for x in range(n):
   if ranks[x]==i:K[D[x],x]=1
  kraus.append(K)
 assert np.allclose(sum(k.conj().T@k for k in kraus),np.eye(n))
 def E(r):return sum(k@r@k.conj().T for k in kraus)
 for power in range(1,6):
  images=[]
  for x in range(n):
   z=x
   for _ in range(power):z=D[z]
   images.append(z)
  # Check iterates on all matrix units, ensuring the constant case is a reset.
  for x in range(n):
   for y in range(n):
    A=np.zeros((n,n),complex);A[x,y]=1
    for _ in range(power):A=E(A)
    if len(set(images))==1:
     expected=np.zeros((n,n),complex)
     if x==y:expected[images[0],images[0]]=1
     assert np.allclose(A,expected)
  if len(set(images))>1:
   x,y=next((x,y) for x in range(n) for y in range(n) if images[x]!=images[y])
   A=np.zeros((n,n),complex);A[x,x]=1;A[y,y]=-1
   for _ in range(power):A=E(A)
   assert np.isclose(np.abs(np.linalg.eigvalsh(A)).sum()/2,1)
  count+=1
# Classical kernel dephased-channel exact coefficient and sampled inequality.
for _ in range(200):
 P=rng.random((4,5));P/=P.sum(axis=0)
 delta=max(np.abs(P[:,i]-P[:,j]).sum()/2 for i in range(5) for j in range(5))
 for trial in range(15):
  p=rng.dirichlet(np.ones(5));q=rng.dirichlet(np.ones(5))
  assert np.abs(P@(p-q)).sum()/2 <= delta*np.abs(p-q).sum()/2+1e-12
# nonstationary stages individually nonconstant, composite constant
D=np.array([0,0,1]);assert len(set(D))==2 and len(set(D[D]))==1
print(f'{count} deterministic map-iterate cases: reset or orthogonal-output certificate')
print('200 stochastic kernels, 3000 distribution pairs: Dobrushin inequality verified')
print('Two noncontracting exact stages can compose to a reset')
print('Checks illustrate finite algebra, not biological or quantum-predictive semantics.')
