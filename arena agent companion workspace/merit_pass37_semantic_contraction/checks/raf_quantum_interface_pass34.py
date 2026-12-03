"""Finite illustrative sanity check of the general exact interface theorem."""
import numpy as np
D=[0,0,2,2]; n=len(D)
# Orthogonal labels inside each fiber, reused across distinct fibers.
env=[np.array([1.,0.]),np.array([0.,1.]),np.array([1.,0.]),np.array([0.,1.])]
K=[]
for a in range(2):
 k=np.zeros((n,n),complex)
 for s in range(n):k[D[s],s]=env[s][a]
 K.append(k)
assert np.allclose(sum(k.conj().T@k for k in K),np.eye(n))
E=lambda z:sum(k@z@k.conj().T for k in K)
for s in range(n):
 for t in range(n):
  z=np.zeros((n,n),complex);z[s,t]=1
  exp=np.zeros_like(z);exp[D[s],D[t]]=np.dot(env[t],env[s])
  assert np.allclose(E(z),exp)
for y in range(n):
 proj=np.diag([int(x==y) for x in range(n)])
 pull=sum(k.conj().T@proj@k for k in K)
 expected=np.diag([int(D[s]==y) for s in range(n)])
 assert np.allclose(pull,expected)
psi=np.array([1,0,1,0])/np.sqrt(2);rho=np.outer(psi,psi.conj());assert np.allclose(E(rho),rho) and abs(rho[0,2])>.49
z=np.zeros((n,n),complex);z[0,1]=1;assert np.allclose(E(z),0)
print('CPTP channel pulls all basis events back to deterministic preimages')
print('Coherence across distinct fixed outputs survives; coherence within one D-fiber is erased')
print('Two distinct fixed pure states obstruct strict contraction on the full state space')
print('Finite example illustrates; theorem applies to every finite deterministic update under its stated hypotheses.')
