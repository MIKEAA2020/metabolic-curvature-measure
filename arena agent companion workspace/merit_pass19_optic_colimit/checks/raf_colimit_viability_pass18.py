"""Exact checks for two directed-limit caveats and a two-reaction RAF model."""
from fractions import Fraction as Q
food={'a'}
reactions=[({'a'},{'x'},{'a'}),({'x'},{'a'},{'a'})]
def closure(S):
 c=food.copy()
 while True:
  nxt=c|set().union(*(reactions[j][1] for j in S if reactions[j][0]<=c))
  if nxt==c:return c
  c=nxt
def raf(S):
 c=closure(S)
 return bool(S) and all(reactions[j][0]<=c and bool(reactions[j][2]&c) for j in S)
assert raf({0}) and raf({0,1})
steady1,steady2=Q(1),Q(1,2)
assert 1-steady1==0 and 1-2*steady2==0
threshold=Q(3,4);assert steady1>threshold>steady2
print('nested RAFs:',raf({0}),raf({0,1}),'steady concentrations:',steady1,steady2,'threshold:',threshold)
for n in (1,10,1000):
 v=Q(1,n);assert v>0;print('stage',n,'strict positive V',v)
print('limit of V_n=1/n is 0; no common positive lower bound')
print('conditional finite examples, not a biological viability measurement')
