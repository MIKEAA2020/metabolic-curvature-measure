"""Sanity checks of exact global asymptotics for deterministic interface channels."""
import numpy as np
D=[0,0,2,2];n=4

def channel(env):
 K=[]
 for a in range(len(env[0])):
  k=np.zeros((n,n),complex)
  for s in range(n): k[D[s],s]=env[s][a]
  K.append(k)
 assert np.allclose(sum(k.conj().T@k for k in K),np.eye(n))
 return lambda z:sum(k@z@k.conj().T for k in K)
e0=np.array([1.,0.]);e1=np.array([0.,1.]);psi=np.array([1,0,1,0])/np.sqrt(2);rho=np.outer(psi,psi)
E=channel([e0,e1,-e0,e1]);a=E(rho);b=E(a);assert np.allclose(b,rho) and not np.allclose(a,rho)
avg=(rho+a)/2;assert np.allclose(E(avg),avg) and abs(avg[0,2])<1e-12
v=np.array([.5,np.sqrt(3)/2]);vp=np.array([-np.sqrt(3)/2,.5]);F=channel([e0,e1,v,vp]);x=rho.copy()
for k in range(10):x=F(x)
assert abs(x[0,2]-.5*(.5**10))<1e-12
assert np.allclose(np.diag(x),np.diag(rho))
G=channel([e0,e1,e0,e1]);assert np.allclose(G(rho),rho)
print('unit-modulus negative phase: iterates oscillate; Cesaro average is fixed')
print('modulus one half: inter-basin coherence decays geometrically; basin weights are invariant')
print('Gram factor one: inter-basin fixed coherence survives')
print('Finite illustration only; theorem covers all finite RAF pruning channels of the exact interface class.')
