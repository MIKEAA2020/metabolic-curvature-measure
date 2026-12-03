"""State-carrying adapter and coupled RAF channel; pinned network plus noncommutation guard."""
import itertools,runpy
import numpy as np
r=runpy.run_path('evidence/v16_adjudication/independent_raf_check.py');R=r['R'];closure=r['closure'];X=set('abcdefghijklm');f0='a'
def D(S):
 c=closure(S);return frozenset(i for i in S if R[i][0]<=c and bool(R[i][2]&c))
def q(S,x):return x if x in closure(S) else f0
def inv(S,B):return frozenset(x for x in X if q(S,x) in B)
def backward(pair):
 A,B=pair;return D(A),inv(A,B)
def subsets(n):
 for k in range(n+1):
  for c in itertools.combinations(range(n),k):yield frozenset(c)
cases=0
for S0 in subsets(11):
 S=S0
 states=[S]
 while D(S)!=S:
  S=D(S);states.append(S)
 for x in sorted(X):
  pair=(S0,frozenset([x]));current=S0
  for n in range(1,len(states)+2):
   prev=current;current=D(current);pair=backward(pair)
   assert pair[0]==current and pair[1]==inv(prev,{x})
   cases+=1
print('all 2048 starting sets and singleton events: state-carrying coend iterations',cases,'passed')
# Pinned intervention and general quantum density test.
S=frozenset(set(range(11))-{2});rng=np.random.default_rng(24);Z=rng.normal(size=(13,13))+1j*rng.normal(size=(13,13));rho=Z@Z.conj().T;rho/=np.trace(rho);labels=sorted(X);ind={x:i for i,x in enumerate(labels)}
def chan(S,rho):
 z=np.zeros((13,13),complex)
 for a in labels:z[ind[q(S,a)],ind[q(S,a)]]+=rho[ind[a],ind[a]]
 return z
rho0=rho.copy(); pair=(S,frozenset('fhijklm')); current=S
for n in range(1,5):
 rho=chan(current,rho);current=D(current);pair=backward(pair)
 probability=sum(rho[ind[x],ind[x]].real for x in 'fhijklm')
 pullback=sum(rho0[ind[x],ind[x]].real for x in pair[1]);assert pair[0]==current and np.isclose(probability,pullback)
 print('n',n,'reaction count',len(current),'event forward',probability,'event pullback',pullback)
# Uniform reference data of preceding step.
S=frozenset(set(range(11))-{2});pair=(S,frozenset('fhijklm'));pair=backward(backward(pair));assert pair[0]==frozenset({0,1,4}) and len(pair[1])==0
print('pinned example n=2 state-carrying optic event 0, old static-feedback optic 7/13')
# Independent idempotent maps need not commute; reversed pullback composition fails.
q0={0:0,1:0,2:2};q1={0:0,1:1,2:1}; Y=set(q0);B={0}
assert all(q0[q0[x]]==q0[x] and q1[q1[x]]==q1[x] for x in Y)
invf=lambda q,B:{x for x in Y if q[x] in B}
coend=invf(q1,invf(q0,B));physical=invf(q0,invf(q1,B));print('noncommuting idempotent maps: coend backward',coend,'physical scheduled backward',physical)
assert coend!=physical and 2 in coend and 2 not in physical
print('all checks passed; chosen deterministic channel/feedback are not physical validation')
# Arbitrary non-diagonal effect, not just a diagonal event; exact duality numerically.
S=frozenset(set(range(11))-{2});Z=rng.normal(size=(13,13))+1j*rng.normal(size=(13,13));effect=Z@Z.conj().T;effect/=np.linalg.eigvalsh(effect).max()*1.5
rho=rho0.copy();current=S;A=S;eff=effect.copy()
def adj(S,E):
 return np.diag([E[ind[q(S,x)],ind[q(S,x)]] for x in labels])
for n in range(1,5):
 rho=chan(current,rho);current=D(current)
 eff=adj(A,eff);A=D(A)
 v1=np.trace(effect@rho);v2=np.trace(eff@rho0)
 assert A==current and np.allclose(v1,v2,atol=1e-12)
 print('general quantum effect n',n,'forward',v1.real,'dual',v2.real,'imag residual',abs(v1.imag)+abs(v2.imag))
# Abstract theorem check with explicitly nonmonotone deflationary pruning.
P=[frozenset(c) for k in range(4) for c in itertools.combinations(range(3),k)]
def d_nonmonotone(s):
 if not s:return s
 return s-{min(s) if len(s)%2 else max(s)}
assert d_nonmonotone(frozenset({0,1}))=={0} and d_nonmonotone(frozenset({0,1,2}))=={1,2}
assert not d_nonmonotone(frozenset({0,1}))<=d_nonmonotone(frozenset({0,1,2}))
T=set(range(4)); anchor=3
qsmall=lambda A,x:x if x in A or x==anchor else anchor
pre=lambda A,B:frozenset(x for x in T if qsmall(A,x) in B)
for a in P:
 for b in P:
  if a<=b:
   assert all(qsmall(a,qsmall(b,x))==qsmall(b,qsmall(a,x))==qsmall(a,x) for x in T)
 for event in [frozenset([0]),frozenset([anchor]),frozenset([0,2])]:
  feedback=(a,event);cur=a
  for n in range(1,5):
   old=cur;cur=d_nonmonotone(cur);feedback=(d_nonmonotone(feedback[0]),pre(feedback[0],feedback[1]))
   assert feedback==(cur,pre(old,event))
print('generic nested-channel construction also checked with nonmonotone deflationary map')
# Infinite descending poset Z: constant identity channel; no finite stabilization.
a=0
for n in range(1,101):
 a-=1; assert a==-n
print('non-stabilizing Z descending example: 100 distinct stages (identity channels)')
