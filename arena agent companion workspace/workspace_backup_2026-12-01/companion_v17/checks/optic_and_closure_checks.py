"""Independent finite-dimensional checks of the selected adapter and scope counterexamples."""
import numpy as np
rng=np.random.default_rng(20261201)
for d in [2,3,5,10,20]:
 W=[];b=[]
 for _ in range(6):
  m=rng.normal(size=(d,d));W.append(.8*m/np.linalg.norm(m,2));b.append(rng.normal(size=d))
 def F(x):
  j=0
  for i in range(7):
   if i==1: x=1.15*x
   else: x=.6*x+.4*np.tanh(W[j]@x+b[j]);j+=1
  return x
 X=rng.uniform(-1.5,1.5,size=(300,d));Y=rng.uniform(-1.5,1.5,size=(300,d))
 for x,y in zip(X,Y):
  assert np.max(np.abs(F(x)))<=1.5+1e-12
  assert np.linalg.norm(F(x)-F(y)) <= .92**6*1.15*np.linalg.norm(x-y)+1e-12
 x=X[0]
 for _ in range(150): x=F(x)
 assert np.linalg.norm(F(x)-x)<1e-12
print('selected seven-map adapter: invariant-box, Lipschitz and fixed-point sanity checks passed')
# Endpoint recovery does not imply all-coordinate or pathwise viability.
t=np.linspace(0,1,1001);x1=1+2*(t-.5)**2-.4;x2=np.full_like(t,.5);threshold=.9
assert x1[-1]>threshold and np.min(x1)<threshold and x2[-1]<threshold
# A locally Lipschitz stable ODE has asymptotic but not finite exact capture.
assert np.exp(-100)>0 and np.exp(-100)<1e-40
print('endpoint/pathwise and asymptotic/exact capture counterexamples passed')
