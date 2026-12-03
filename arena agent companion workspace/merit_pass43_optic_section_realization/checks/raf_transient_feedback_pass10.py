"""Finite checks of non-adapter criterion and eventwise preimage condition."""
from itertools import product
U=7; sets=range(8)
subs=lambda s:[a for a in sets if a & ~s == 0]
monotone=0; nonadapter=0
for vals in product(*(subs(s) for s in sets)):
    D=lambda s: vals[s]
    if any(D(a)&~D(b) for a in sets for b in sets if a&~b==0):continue
    monotone+=1
    depends=any(D(s&a)!=D(s&b) for s in sets for a in sets for b in sets)
    assert depends == (D(U)!=0)
    nonadapter+=depends
print('monotone deflationary maps:',monotone,'non-adapters:',nonadapter)
# a->b catalyzed by c; a->c catalyzed by d; a->d catalyzed by z.
react=[({'a'},{'b'},{'c'}),({'a'},{'c'},{'d'}),({'a'},{'d'},{'z'})]
def closure(S):
    c={'a'}
    while True:
        new=c|set().union(*(p for j,(r,p,k) in enumerate(react) if j in S and r<=c))
        if new==c:return c
        c=new
def prune(S):
    c=closure(S);return {j for j in S if react[j][0]<=c and react[j][2]&c}
s={0,1,2}; stages=[s]
for _ in range(3):s=prune(s);stages.append(s)
assert stages==[{0,1,2},{0,1},{0},set()]
print('no-RAF transient pruning stages:',stages)
X=set(range(4));anchor=0;count=0
for c0 in (set(s) for n in range(16) for s in [[i for i in X if n>>i&1]] if anchor in s):
 for c in (set(s) for n in range(16) for s in [[i for i in X if n>>i&1]] if anchor in s and set(s)<=c0):
  L=c0-c
  def pre(C,B):return {x for x in X if (x if x in C else anchor) in B}
  for bmask in range(16):
   B={i for i in X if bmask>>i&1}
   symmetric=pre(c0,B)^pre(c,B)
   assert symmetric==(B&L if anchor not in B else L-B)
   count+=1
print('nested closures/event checks:',count)
