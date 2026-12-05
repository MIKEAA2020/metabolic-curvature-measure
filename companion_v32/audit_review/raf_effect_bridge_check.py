"""Numerical sanity check for the food-anchor channel and effect pullback; not proof."""
import numpy as np
rng=np.random.default_rng(31); n=6;q=np.array([0,1,0,3,0,5]);assert np.array_equal(q[q],q)
ks=[np.eye(n)[:,q[i]][:,None]@np.eye(n)[i:i+1,:] for i in range(n)]
assert np.allclose(sum(k.conj().T@k for k in ks),np.eye(n))
for _ in range(20):
 a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));rho=a@a.conj().T;rho/=np.trace(rho)
 b=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));eff=b@b.conj().T;eff/=2*np.linalg.eigvalsh(eff).max()
 ch=lambda z:sum(k@z@k.conj().T for k in ks)
 adj=lambda e:sum(k.conj().T@e@k for k in ks)
 assert np.allclose(ch(ch(rho)),ch(rho))
 assert np.allclose(np.trace(eff@ch(rho)),np.trace(adj(eff)@rho))
 B=np.array([0,3]);pi=np.diag(np.isin(np.arange(n),B).astype(float));pull=np.diag(np.isin(q,B).astype(float));assert np.allclose(adj(pi),pull)
print('PASS: 20 random density/effect checks; channel trace preservation, idempotence and event pullback; numerical sanity only.')
