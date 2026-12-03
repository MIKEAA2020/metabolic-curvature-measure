"""Check finite prefixes and eventually constant cocones of the idempotent chain."""
from itertools import product
for Y in range(1,4):
 maps=list(product(range(Y),repeat=2));prefix=0;stable=0
 for c in (0,1):
  for seq in product(maps,repeat=4):
   def e(m):return m if c==0 else 0
   if all(seq[n][m]==seq[n+1][e(m)] for n in range(3) for m in (0,1)):
    prefix+=1
    if all(seq[-1][m]==seq[-1][e(m)] for m in (0,1)):
     stable+=1
     assert all(u==seq[0] for u in seq)
     if c==1:assert seq[0][0]==seq[0][1]
 assert prefix==2*Y*Y and stable==Y*Y+Y
 print('target size',Y,'finite-prefix cocones',prefix,'extendible stable-tail cocones',stable)
print('finite prefixes have a terminal stage; the proof treats the full infinite chain')
