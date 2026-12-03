"""Check selected strict feedback composition and ordinary coend comparison."""
import numpy as np
rng=np.random.default_rng(39039)
def arr(m,c,n,d,r):
 return {'m':m,'c':c,'n':n,'d':d,'R':r,'f':rng.integers(0,n,(m,r)), 'g':rng.integers(0,c,(r,d)), 'sel':rng.integers(0,r,d)}
def comp(a,b):
 assert a['n']==b['m'] and a['d']==b['c']
 r1,r2=a['R'],b['R'];R=r1*r2
 f=np.array([[b['f'][a['f'][m,i],j] for i in range(r1) for j in range(r2)] for m in range(a['m'])])
 g=np.array([[a['g'][i,b['g'][j,c]] for c in range(b['d'])] for i in range(r1) for j in range(r2)])
 sel=np.array([a['sel'][b['g'][b['sel'][c],c]]*r2+b['sel'][c] for c in range(b['d'])])
 return dict(m=a['m'],c=a['c'],n=b['n'],d=b['d'],R=R,f=f,g=g,sel=sel)
def normal(a):
 return (np.array([[a['f'][m,a['sel'][c]] for c in range(a['d'])] for m in range(a['m'])]),np.array([a['g'][a['sel'][c],c] for c in range(a['d'])]))
for trial in range(100):
 a=arr(2,3,3,2,2);b=arr(3,2,2,3,3);c=arr(2,3,3,2,2)
 left=comp(comp(a,b),c);right=comp(a,comp(b,c))
 for field in ('f','g','sel'): assert np.array_equal(left[field],right[field])
 u1,v1=normal(a);u2,v2=normal(b);uab,vab=normal(comp(a,b))
 assert all(uab[m,z]==u2[u1[m,v2[z]],z] for m in range(2) for z in range(3))
 assert all(vab[z]==v1[v2[z]] for z in range(3))
print('100 random finite examples: selected associativity and coend-normal-form composition pass')
# One-object feedback: R={0,1,2}, chosen residual 0, all f and g constant.
# Exactly two residual permutations preserve selector: identity and (1 2).
from itertools import permutations
perms=[p for p in permutations(range(3)) if p[0]==0];assert len(perms)==2
print('selected singleton-interface residual 3: automorphism group has order',len(perms),'while ordinary coend target is singleton')
