"""Test CPTP dual effect pullback and event intertwining."""
import numpy as np
rng=np.random.default_rng(418)
for n in range(2,9):
 for _ in range(60):
  reachable=np.flatnonzero(rng.integers(2,size=n));reachable=np.unique(np.r_[reachable,0]);f=np.array([i if i in reachable else 0 for i in range(n)])
  ks=[]
  for i in range(n):
   k=np.zeros((n,n),complex);k[f[i],i]=1;ks.append(k)
  z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));rho=z@z.conj().T;rho/=np.trace(rho)
  z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));H=z@z.conj().T;E=H/(1.1*np.linalg.eigvalsh(H).max())
  channel=sum(k@rho@k.conj().T for k in ks);dual=sum(k.conj().T@E@k for k in ks)
  assert np.linalg.eigvalsh(dual).min()>-1e-10 and np.linalg.eigvalsh(dual).max()<1+1e-10
  assert abs(np.trace(E@channel)-np.trace(dual@rho))<1e-10
  b=rng.integers(2,size=n);proj=np.diag(b);pre=sum(k.conj().T@proj@k for k in ks)
  assert np.allclose(pre,np.diag(b[f]))
print('420 effect pullback, trace duality, and event intertwining checks passed')
