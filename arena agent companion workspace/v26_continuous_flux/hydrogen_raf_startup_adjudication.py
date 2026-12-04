"""Exhaustively distinguish RAF (uncatalyzed closure) from catalytic startup.
The 11 listed reactions and disjunctive catalyst sets are transcribed from v22.
"""
from itertools import combinations
F={'a','b'}
rx=[({'a','b'},{'c'},{'d','e'}),({'a','c'},{'d'},{'c'}),({'b','d'},{'e'},{'c','d'}),({'c','d'},{'f'},{'e'}),({'a','d'},{'g'},{'c'}),({'f','g'},{'h'},{'c','e'}),({'b','f'},{'i'},{'d','g'}),({'g','h'},{'j'},{'e','i'}),({'h','i'},{'k'},{'j','c'}),({'j','k'},{'l'},{'f','g'}),({'k','l'},{'m'},{'h','i'})]
def closure(indices,catalytic=False,initial=F):
 c=set(initial); fired=set(); changed=True
 while changed:
  changed=False
  for i in indices:
   react,prod,cat=rx[i]
   if react<=c and (not catalytic or cat&c):
    fired.add(i)
    if not prod<=c:c|=prod;changed=True
 return c,fired
def raf(indices):
 c,_=closure(indices)
 return bool(indices) and all(rx[i][0]<=c and rx[i][2]&c for i in indices)
def caf(indices,initial=F):
 if not indices:return False
 c,fired=closure(indices,True,initial)
 return len(fired)==len(indices)
subsets=[tuple(i for i in range(11) if mask>>i&1) for mask in range(1,2**11)]
rs=[a for a in subsets if raf(a)];cs=[a for a in subsets if caf(a)]
sets=list(map(set,rs));covers=sum(1 for a in sets for b in sets if a<b and not any(a<c<b for c in sets))
print('total nonempty subsets',len(subsets),'RAFs',len(rs),'covers',covers,'catalytically startable subsets',len(cs))
print('all-reaction uncatalyzed closure',''.join(sorted(closure(range(11))[0])),'all-reaction catalytic closure',''.join(sorted(closure(range(11),True)[0])))
ex=(0,1,2,3,4,5,7); print('example r1,r2,r3,r4,r5,r6,r8 RAF',raf(ex),'uncatalyzed closure',''.join(sorted(closure(ex)[0])),'catalytic startup',caf(ex))
for seed in ['c','d','e']:
 initial=F|{seed};print('externally seeded',seed,'full-set catalytically startable',caf(tuple(range(11)),initial),'closure',''.join(sorted(closure(range(11),True,initial)[0])))
assert len(rs)==16 and covers==21 and len(cs)==0 and raf(ex) and caf(tuple(range(11)),F|{'d'}) and caf(tuple(range(11)),F|{'e'})
print('Seed is an explicitly added starting molecule, not a claim of spontaneous startup or changing the original RAF enumeration.')
