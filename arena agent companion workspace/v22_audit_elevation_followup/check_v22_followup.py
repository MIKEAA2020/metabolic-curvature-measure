"""Finite checks of the new RAF witness construction and normalization bounds.
Tests examples only, not proofs or empirical validation.
"""
import random, itertools, numpy as np
random.seed(318)
def close(F,rs):
 s=set(F)
 while 1:
  nxt=s|set().union(*(prod for react,prod,cat in rs if react<=s)) if rs else s
  if nxt==s:return s
  s=nxt
def raf(F,rs):
 if not rs:return False
 s=close(F,rs)
 return all(re<=s and bool(cat&s) for re,pr,cat in rs)
nraf=0
for trial in range(1000):
 X=list(range(5));F={0};R=[]
 for j in range(7):
  react=set(random.sample(X,random.randint(1,2)));prod=set(random.sample(X,random.randint(1,2)));cat=set(random.sample(X,random.randint(1,2)));R.append((react,prod,cat))
 if not raf(F,R):continue
 nraf+=1;Z=close(F,R)-F;witness=[]
 for z in Z:
  for k in range(8):
   candidate=next((c for c in itertools.combinations(range(7),k) if z in close(F,[R[i] for i in c])),None)
   if candidate is not None: witness.extend(candidate);break
 for r0 in range(7):
  rf=[R[i] for i in set(witness)|{r0}];assert raf(F,rf)
print('RAF finite-witness construction passed for',nraf,'random RAFs x 7 selected singleton targets')
# Depolarizing map supported on a half-rank subspace: q=.85, L=.7, mu=.7/.85.
p=.3;r=.5;q=1-p+p*r;L=1-p;mu=L/q
assert mu<1 and 2*L/q>1
print('Constant-success example: q=',q,'L=',L,'L/q=',mu,'old 2L/q=',2*L/q)
# Pairwise numerical validation of normalization inequality for arbitrary positive matrices.
rng=np.random.default_rng(77)
for _ in range(1000):
 A=rng.normal(size=(3,3));A=A@A.T; B=rng.normal(size=(3,3));B=B@B.T
 a=np.trace(A);b=np.trace(B);norm=lambda M:np.linalg.norm(M,ord='nuc')
 assert norm(A/a-B/b)<= (norm(A-B)+abs(a-b))/a+1e-12
print('Positive-matrix normalization inequality passed on 1000 random pairs')
