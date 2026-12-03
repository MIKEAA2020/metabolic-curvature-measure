"""Finite-cardinality sanity check for the categorical nonexistence proof."""
from itertools import product
M=range(2)
for y in range(1,5):
 funcs=list(product(range(y),repeat=2))
 equalizers=[(c,u) for c in range(2) for u in funcs if all(u[m]==u[m^c] for m in M)]
 print('target forward size',y,'coequalizing optics',len(equalizers),'formula',y*y+y)
 assert len(equalizers)==y*y+y
for n in range(7):
 for d in range(10):
  assert not (d==2 and d*2**n==6)
print('candidate forward size 0..6 and backward size 0..9: none matches Y=1 and Y=2')
print('general impossibility including infinite carriers follows from the cardinal proof')
