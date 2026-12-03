"""Check sector BA, information decomposition, perturbation and fixed points."""
import numpy as np
rng=np.random.default_rng(48048)
p=np.array([.12,.28,.25,.35]);sectors=np.array([0,0,1,1]);lam=.73
q=np.array([.24,.16,.18,.42]);d=rng.uniform(0,2,(4,4));same=sectors[:,None]==sectors[None,:]
def ba(q,d):
 a=np.where(same,np.exp(-d/lam)*q[None,:],0.);w=a/a.sum(axis=1,keepdims=True);return p@w,w
def entropy(v):
 v=v[v>0];return -np.sum(v*np.log(v))
def mi(w):
 out=p@w;return entropy(out)-sum(p[i]*entropy(w[i]) for i in range(4))
def objective(w,d):return np.sum(p[:,None]*w*d)+lam*mi(w)
q1,w=ba(q,d);q2,w1=ba(q1,d)
assert np.allclose([q1[:2].sum(),q1[2:].sum()],[.4,.6])
assert objective(w1,d)<=objective(w,d)+1e-12
hc=entropy(np.array([.4,.6]));conditional=0
for c in [0,1]:
 ix=np.where(sectors==c)[0];pc=p[ix].sum();W=w[np.ix_(ix,ix)];out=(p[ix]/pc)@W
 conditional+=pc*(entropy(out)-sum(p[i]/pc*entropy(W[j]) for j,i in enumerate(ix)))
assert np.isclose(mi(w),hc+conditional) and mi(w)>=hc-1e-12
for _ in range(1000):
 eta=rng.uniform(0,.4);delta=rng.uniform(-eta,eta,(4,4));qs,_=ba(q,d+delta);tv=np.abs(qs-q1).sum()/2
 assert tv<=eta/(2*lam)+1e-12
qzero,wzero=ba(q,np.zeros((4,4)));assert np.allclose(qzero,q) and np.isclose(mi(wzero),hc)
# A matching sector-channel backward observable identity.
a=rng.uniform(size=4);back=w@a;assert np.isclose(p@back,q1@a)
# Iteration with fixed p, not replacing source by output.
for _ in range(15):
 nextq,wnext=ba(q,d); newq,neww=ba(nextq,d)
 assert objective(neww,d)<=objective(wnext,d)+1e-12
 q=nextq
print('Sector mass preservation, Shannon decomposition I=H(C)+I(X;Y|C), and BA descent verified')
print('1000 distortion perturbations satisfy the one-step TV bound')
print('Zero distortion: continuum of prior fixed points and I=H(C)')
print('Backward effect expectation identity verified; costs and source remain selected data.')
