"""Checks finite basin reset, equivalent-metric contraction and global oscillation."""
import numpy as np
D=[0,0,1,3,3,4]; n=len(D)
e0=np.array([1.,0.]);e1=np.array([0.,1.]);env=[e0,e1,e0,-e0,e1,e0]
ks=[]
for a in range(2):
 k=np.zeros((n,n),complex)
 for s in range(n):k[D[s],s]=env[s][a]
 ks.append(k)
assert np.allclose(sum(k.conj().T@k for k in ks),np.eye(n))
E=lambda x:sum(k@x@k.conj().T for k in ks)
e=lambda i:np.eye(n,dtype=complex)[:,i]
pure=lambda v:np.outer(v,v.conj())
norm=lambda x:np.linalg.svd(x,compute_uv=False).sum()
assert np.allclose(E(E(pure((e(0)+e(1)+e(2))/np.sqrt(3)))),pure(e(0)))
assert np.allclose(E(E(pure((e(3)+e(4)+e(5))/np.sqrt(3)))),pure(e(3)))
a=pure(e(1));b=pure(e(2));assert abs(norm(E(a)-E(b))-norm(a-b))<1e-10
weighted=lambda x,y:norm(x-y)+2*norm(E(x)-E(y))
assert weighted(E(a),E(b))<=weighted(a,b)/2+1e-10
psi=(e(0)+e(3))/np.sqrt(2);rho=pure(psi)
assert not np.allclose(E(rho),rho) and np.allclose(E(E(rho)),rho)
print('two deterministic RAF-like basins reset after two steps')
print('one-step trace distance unchanged for distinct pre-reset states')
print('weighted equivalent metric contracts by factor at most 1/2 within each basin')
print('inter-basin coherence can oscillate with period two')
