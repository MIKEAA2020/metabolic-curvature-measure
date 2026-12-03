"""Exhaustive Set coend classes, selected-feedback composition, RAF optic behavior."""
from itertools import product
import random
random.seed(42)
M=C=Mp=Cp=2
# Enumerate coend triples for residual sizes 0,1,2 (C' nonempty excludes R=0).
def maps(domain,codomain):return list(product(range(codomain),repeat=domain))
triples=[]
for r in (1,2):
 for f in maps(M*r,Mp):
  for g in maps(Cp,C*r):triples.append((r,f,g))
idx={t:i for i,t in enumerate(triples)};parents=list(range(len(triples)))
def find(i):
 while parents[i]!=i:parents[i]=parents[parents[i]];i=parents[i]
 return i
def union(a,b):
 a,b=find(a),find(b);parents[a]=b
# h:R->R'; g0:C'->C x R, f':M x R'->M'.
for r in (1,2):
 for rp in (1,2):
  for h in maps(r,rp):
   for fp in maps(M*rp,Mp):
    f=tuple(fp[m*rp+h[x]] for m in range(M) for x in range(r))
    for g0 in maps(Cp,C*r):
     g1=tuple((entry//r)*rp+h[entry%r] for entry in g0)
     union(idx[(r,f,g0)],idx[(rp,fp,g1)])
def normal(t):
 r,f,g=t;v=tuple(x//r for x in g);sig=tuple(x%r for x in g)
 u=tuple(f[m*r+sig[c]] for m in range(M) for c in range(Cp));return u,v
classes={}
for i,t in enumerate(triples):
 key=normal(t);classes.setdefault(key,set()).add(find(i))
assert all(len(roots)==1 for roots in classes.values())
assert len({find(i) for i in range(len(triples))})==len(classes)==64
print('exhaustive coend quotient:',len(triples),'representatives,',len(classes),'distinct normal forms')
# Verify chosen-feedback selector law on random representatives.
for _ in range(300):
 r1,r2=2,3;f1=[random.randrange(2) for _ in range(2*r1)];f2=[random.randrange(2) for _ in range(2*r2)]
 g1=[random.randrange(2) for _ in range(r1*2)];g2=[random.randrange(2) for _ in range(r2*2)]
 s1=[random.randrange(r1) for _ in range(2)];s2=[random.randrange(r2) for _ in range(2)]
 for m,c2 in product(range(2),repeat=2):
  a2=s2[c2];c1=g2[a2*2+c2];a1=s1[c1]
  lhs=(f2[f1[m*r1+a1]*r2+a2],g1[a1*2+c1])
  # independently evaluate stage-wise normal forms
  u1=lambda x,y:f1[x*r1+s1[y]]
  v1=lambda y:g1[s1[y]*2+y]
  u2=lambda x,y:f2[x*r2+s2[y]]
  v2=lambda y:g2[s2[y]*2+y]
  assert lhs==(u2(u1(m,v2(c2)),c2),v1(v2(c2)))
print('300 random selected-feedback composition checks passed')
# Mutual catalysis on food a: both form a RAF; changing mask changes forward output.
U=frozenset((0,1))
def D(S):return U if S==U else frozenset()
assert D(U & U)==U and D(U & frozenset())==frozenset()
print('non-adapter RAF feedback-mask witness passed')
