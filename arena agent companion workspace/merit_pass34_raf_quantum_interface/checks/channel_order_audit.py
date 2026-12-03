"""Classical diagonal subspace checks of channel-order theorem; not a proof."""
import itertools
import numpy as np

def channel(q):
 m=np.zeros((3,3),dtype=int)
 for i,j in enumerate(q):m[j,i]=1
 return m
maps=list(itertools.product(range(3),repeat=3)); pairs=0;fails=0;commutes=0
for q0,q1 in itertools.product(maps,repeat=2):
 a,b=channel(q0),channel(q1)
 for n in range(1,6):
  orbit=[a]+[b]*(n-1)
  actual=np.eye(3,dtype=int);optic=np.eye(3,dtype=int)
  for t in orbit:
   actual=t@actual
   optic=optic@t
  # adapter adjoint equals actual adjoint iff reversed Schrödinger products equal.
  assert np.array_equal(optic.T, actual.T)==np.array_equal(optic,actual)
  if np.array_equal(a@b,b@a):
   assert np.array_equal(optic,actual);commutes+=1
  else:fails+=int(not np.array_equal(optic,actual))
  pairs+=1
print('map-orbit cases',pairs,'commuting cases',commutes,'noncommuting mismatches',fails)
a,b=channel((0,0,2)),channel((0,1,1))
assert np.array_equal(a@a,a) and np.array_equal(b@b,b)
e=np.array([1,0,0]);backward=b.T@a.T@e;actual=a.T@b.T@e
assert np.array_equal(backward,[1,1,1]) and np.array_equal(actual,[1,1,0])
print('idempotent counterexample: adapter',backward.tolist(),'coupled',actual.tolist())
# Commuting non-idempotent CPTP stochastic channels: convex mixtures of identity and uniform reset.
i=np.eye(3);j=np.ones((3,3))/3;a=.7*i+.3*j;b=.4*i+.6*j
assert np.allclose(a@b,b@a) and not np.allclose(a@a,a) and not np.allclose(b@b,b)
assert np.allclose((a@b).T,(b@a).T)
print('non-idempotent commuting channel example verified')
