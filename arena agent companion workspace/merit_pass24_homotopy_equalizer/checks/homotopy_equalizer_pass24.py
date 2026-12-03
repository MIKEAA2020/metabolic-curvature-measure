"""Elementary sanity checks of fixed versus homotopy-fixed examples."""
from itertools import product
# All continuous paths on a finite discrete space are constant, so its
# homotopy equalizer is its ordinary fixed-point set.
S=(0,1)
for table in product(S,repeat=2):
 fixed=[x for x in S if table[x]==x]
 print('discrete update',table,'homotopy-equalizer points',fixed)
 if table==(0,0):assert fixed==[0]
 if table==(0,1):assert fixed==[0,1]
# T(x)=x+1 has no fixed point; H(x,s)=(1-s)(x+1) is a null-homotopy.
for x in (-10.,0.,3.):
 assert x+1!=x
 assert (1-0)*(x+1)==x+1 and (1-1)*(x+1)==0
print('real translation has no ordinary fixed point but is null-homotopic')
print('discrete examples are sanity checks; full path-space argument is topological')
