"""Independent regression checks of v17 step-3 softmin and RAF claims."""
import itertools,numpy as np
from scipy.special import logsumexp,expit
rng=np.random.default_rng(20261201)
for _ in range(100):
 centers=rng.normal(size=(7,3)); lengths=np.arange(1,8);x=rng.normal(size=3);tau=rng.uniform(.2,2);beta=rng.uniform(.1,2);D=rng.uniform(0,2);scale=rng.uniform(.1,1)
 def calc(x):
  diff=x-centers; dist=np.sum(diff**2,axis=1);z=dist-D; psi=scale*np.logaddexp(0,z/scale);cost=lengths*np.log(2)+beta*psi**2
  weights=np.exp(-cost/tau-logsumexp(-cost/tau)); grad=np.sum(weights[:,None]*2*beta*psi[:,None]*expit(z/scale)[:,None]*(2*diff),axis=0)
  return -tau*logsumexp(-cost/tau),grad,cost
 val,g,c=calc(x); assert min(c)-tau*np.log(7)-1e-12<=val<=min(c)+1e-12
 h=1e-6;numeric=np.array([(calc(x+np.eye(3)[i]*h)[0]-calc(x-np.eye(3)[i]*h)[0])/(2*h) for i in range(3)])
 assert np.max(abs(numeric-g))<1e-7
print('softmin gradient and sandwich: 100 random cases passed')
# Enumerate all subsets of finite toy networks and check fixed-point characterization.
for z in range(200):
 food={0};rx=[]
 for j in range(4):rx.append((set(rng.choice(5,2,replace=False)),{int(rng.integers(5))},{int(rng.integers(5))}))
 def closure(S):
  c=set(food)
  while True:
   new=c|set().union(*(rx[i][1] for i in S if rx[i][0]<=c))
   if new==c:return c
   c=new
 def D(S):
  c=closure(S);return frozenset(i for i in S if rx[i][0]<=c and rx[i][2]&c)
 subsets=[frozenset(a) for k in range(5) for a in itertools.combinations(range(4),k)]
 for S in subsets:
  c=closure(S);raf=bool(S) and all(rx[i][0]<=c and rx[i][2]&c for i in S)
  assert (D(S)==S)==(raf or not S)
  if all(rx[i][0]<=c for i in S):assert c==food|set().union(*(rx[i][1] for i in S))
 x=frozenset(range(4))
 while D(x)!=x:x=D(x)
 assert all(S<=x for S in subsets if D(S)==S)
print('RAF equivalence and greatest fixed point: 200 random networks passed')
