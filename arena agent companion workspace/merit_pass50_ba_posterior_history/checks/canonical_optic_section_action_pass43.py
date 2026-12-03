"""Exact finite functorial checks and numerical illustration of section action."""
from itertools import product
import numpy as np
# Every normal-form endo-optic on (2,2); test composition on all sections.
optics=[(u,v) for u in product(range(2),repeat=4) for v in product(range(2),repeat=2)]
sections=list(product(range(2),repeat=2))
def apply(o,h):
 u,v=o;return tuple(u[2*h[v[c]]+c] for c in range(2))
def compose(a,b):
 u1,v1=a;u2,v2=b
 return (tuple(u2[2*u1[2*m+v2[c]]+c] for m in range(2) for c in range(2)),tuple(v1[v2[c]] for c in range(2)))
for a in optics:
 for b in optics:
  ab=compose(a,b)
  for h in sections:assert apply(ab,h)==apply(b,apply(a,h))
print('4096 optic pairs, all four sections: representable action respects composition')
# Example within the declared illustrative parameter family, d=2, Wi=.8 I,
# all biases 0; compare the composite on sampled sections.
def F(x):
 for i in range(1,8):
  x=1.15*x if i==2 else .6*x+.4*np.tanh(.8*x)
 return x
q=1.15*.92**6;rng=np.random.default_rng(43043)
h=rng.uniform(-1.5,1.5,(100,2));j=rng.uniform(-1.5,1.5,(100,2));dh=np.max(np.linalg.norm(h-j,axis=1));out=np.max(np.linalg.norm(F(h)-F(j),axis=1))
assert out<=q*dh+1e-12 and np.max(np.abs(F(h)))<=1.5
x=np.array([.8,-.9]);const=np.repeat(x[None,:],100,axis=0);assert np.allclose(F(const),np.repeat(F(x)[None,:],100,axis=0))
print('selected-family numerical illustration: sup-distance ratio',out/dh,'analytic bound',q,'constant sections intertwine')
print('Finite and numerical checks illustrate the functorial and analytic proofs, not semantic domain identification.')
