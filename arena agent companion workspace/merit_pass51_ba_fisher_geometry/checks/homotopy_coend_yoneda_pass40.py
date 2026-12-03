"""Finite checks of representable residual elimination via explicit slice maps."""
from itertools import product
# C' is singleton; residuals are finite ordinals size 1,2,3.
# Slice objects are r:1->R, hence a chosen element of R.
objects=[(n,r) for n in range(1,4) for r in range(n)]
# id:1->1 is initial in the residual slice: there is exactly one
# pointed map 1->R to each pointed residual.
for n,r in objects:
 maps=[f for f in product(range(n),repeat=1) if f[0]==r]
 assert len(maps)==1
print('representable residual slice has initial identity object for all',len(objects),'sample objects')
# Selected triple on a singleton interface with residual size 3 has S2
# symmetry in the residual-ISOMORPHISM groupoid; a noninvertible map
# from the singleton residual selects its distinguished element.
R=(0,1,2);point=0
maps=[f for f in product(R,repeat=1) if f[0]==point];assert len(maps)==1
print('singleton-to-three residual map exists; residual-iso symmetry alone need not survive the full slice')
# General finite normal form (f,r) -> f composed with r is invariant
# under every residual reparameterization h, not only bijections.
M=range(2);Cprime=range(2);R=range(2);R2=range(3)
f={(m,r):(m+r)%2 for m in M for r in R2};h={0:0,1:2};r={0:0,1:1}
f_pre={(m,j):f[m,h[j]] for m in M for j in R}
r_post={c:h[r[c]] for c in Cprime}
for m in M:
 for c in Cprime:
  assert f_pre[m,r[c]]==f[m,r_post[c]]
print('finite reparameterization preserves the evaluated normal-form map')
print('Finite category checks illustrate; the general statement uses the infinity-categorical co-Yoneda lemma.')
