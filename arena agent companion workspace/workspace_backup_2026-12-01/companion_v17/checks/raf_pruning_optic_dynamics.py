"""Exhaustive structural/event checks using manuscript's pinned 11-reaction RAF network."""
import itertools, runpy
from pathlib import Path
p=Path('evidence/v16_adjudication/independent_raf_check.py')
r=runpy.run_path(str(p));R=r['R'];closure=r['closure'];food=set(r['FOOD']);X=set('abcdefghijklm');food_anchor='a'
def D(S):
 c=closure(S);return frozenset(i for i in S if R[i][0]<=c and bool(R[i][2]&c))
def q(S,x):return x if x in closure(S) else food_anchor
def inverse(S,B):return {x for x in X if q(S,x) in B}
def subsets(s):
 s=sorted(s)
 for k in range(len(s)+1):
  for c in itertools.combinations(s,k):yield frozenset(c)
# Check matched dynamics and fixed coend feedback at every S and singleton event.
count=0; strict=0
for S0 in subsets(range(11)):
 S=[S0]
 while D(S[-1])!=S[-1]: S.append(D(S[-1]))
 C=[X]+[closure(s) for s in S];assert all(C[i+1]<=C[i] for i in range(len(C)-1))
 for b in X:
  B={b};prev=set(B)
  for k,s in enumerate(S):
   pre=inverse(s,B)
   if food_anchor not in B:assert pre==B&C[k+1] and prev-pre==B&(C[k]-C[k+1])
   else:assert pre==X-(C[k+1]-B) and pre-prev==(C[k]-C[k+1])-B
   # Direct backward composition through all selected stages.
   comp=set(B)
   for stage in reversed(S[:k+1]):comp=inverse(stage,comp)
   assert comp==pre
   prev=pre;count+=1
 if closure(S0)!=closure(D(S0)):strict+=1
print('exhaustive 11-reaction initial subsets',2**11,'singleton/stage checks',count,'initial sets with strict first closure shrink',strict)
# Pinned network intervention: remove reaction r3 before pruning.
S0=frozenset(set(range(11))-{2});S=[S0]
while D(S[-1])!=S[-1]:S.append(D(S[-1]))
expected=[{1,2,4,5,6,7,8,9,10,11},{1,2,5,6,7,8,9,10,11},{1,2,5}]
assert [{i+1 for i in s} for s in S]==expected
cs=[closure(s) for s in S];assert cs==[set('abcdfghijklm'),set('abcdg'),set('abcdg')]
B=set('fhijklm'); mu=lambda B:len(B)/len(X)
print('intervention remove r3; stages',[[i+1 for i in sorted(s)] for s in S]);print('food closures', [''.join(sorted(c)) for c in cs]);print('lost reachability layer', ''.join(sorted(cs[0]-cs[1])))
print('uniform initial-label event B', ''.join(sorted(B)),'pre-update',mu(B),'matched n=1',mu(inverse(S[0],B)),'matched n=2',mu(inverse(S[1],B)),'static coend square',mu(inverse(S[0],B)))
assert mu(inverse(S[0],B))==7/13 and mu(inverse(S[1],B))==0
print('the coend-square and reselected-feedback event pullbacks differ; model channel is an artificial encoding')
# Direct Set normal-form composition, not merely the claimed simplified formula.
import random
rng=random.Random(20261203)
def v(c):
 A,B=c;return A,frozenset(inverse(A,B))
def u(S,c):
 A,B=c;return D(S&A)
def nfold(S,c,n):
 if n==1:return u(S,c),v(c)
 first,_=nfold(S,v(c),n-1);_,back=nfold(S,v(c),n-1)
 return u(first,c),back
for trial in range(150):
 S=frozenset(i for i in range(11) if rng.randrange(2));A=frozenset(i for i in range(11) if rng.randrange(2));B=frozenset(x for x in X if rng.randrange(2))
 for n in range(1,5):
  f,b=nfold(S,(A,B),n);target=S&A
  for _ in range(n):target=D(target)
  assert f==target and b==(A,frozenset(inverse(A,B)))
print('direct coend normal-form compositions checked: 150 random S,A,B cases, n=1..4')
