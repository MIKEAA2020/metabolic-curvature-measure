"""Check sharp projected-vs-sector discrepancy and a selected BA subchain."""
import numpy as np
rng=np.random.default_rng(49049); k=3; mu=.6; s=.3
Pi=[np.diag([1,1,0]),np.diag([0,0,1])]; ranks=np.array([2,1]);r=ranks/3
I=np.eye(k);trdist=lambda a,b: .5*np.abs(np.linalg.eigvalsh(a-b)).sum()
weight=lambda a:np.array([np.trace(P@a).real for P in Pi])
def psi(a):return mu*a+(1-mu)*I/k
def reset(a):return sum(weight(a)[i]*Pi[i]/ranks[i] for i in range(2))
def repair(a):return mu*a+(1-mu)*reset(a)
def sector_stage(a):return s*a+(1-s)*reset(a)
for _ in range(100):
 A=rng.normal(size=(k,k))+1j*rng.normal(size=(k,k));rho=A@A.conj().T;rho/=np.trace(rho)
 expected=(1-mu)*np.abs(weight(rho)-r).sum()/2
 assert np.isclose(trdist(psi(rho),repair(rho)),expected)
 assert np.allclose(weight(psi(rho)),mu*weight(rho)+(1-mu)*r)
 assert np.allclose(weight(sector_stage(psi(rho))),weight(psi(rho)))
small=np.diag([0.,0.,1.]);expected=(1-mu)*(1-r.min())
assert np.isclose(trdist(psi(small),repair(small)),expected)
fiber=I/3;assert np.allclose(psi(fiber),repair(fiber))
# Choice of fine-grained sector measurement; full-rank Ψ ensures positive law.
p=np.real(np.diag(sector_stage(psi(small))));assert np.all(p>0) and np.isclose(p.sum(),1)
sector=np.array([0,0,1]);mask=sector[:,None]==sector[None,:]
d=np.array([[0.,1.,0.],[.3,0.,0.],[0.,0.,0.]])
lam=.7
def step(q):
 A=np.where(mask,q[None,:]*np.exp(-d/lam),0);W=A/A.sum(axis=1,keepdims=True)
 return p@W,W
q=p.copy();q1,W0=step(q);q2,W1=step(q1)
assert np.allclose([q1[:2].sum(),q1[2]],[p[:2].sum(),p[2]])
assert np.allclose([q2[:2].sum(),q2[2]],[p[:2].sum(),p[2]])
a=np.array([0.,1.,.5]);assert not np.allclose(W0@a,W1@a)
print('100 quantum states: exact pointwise trace discrepancy')
print('Smallest-sector pure state attains sharp worst-case discrepancy',expected)
print('Selected projected -> sector repair -> measurement -> BA chain has positive law and preserves post-Ψ sector masses')
print('Changed BA prior changes backward effect; stored-prior synchronization is nontrivial')
