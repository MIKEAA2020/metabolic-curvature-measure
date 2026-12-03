"""Sanity checks for path-convexity and threshold occupation statements."""
import numpy as np
# Controlled x'=u on [0,1], fixed endpoints, viability [-2,2].
t=np.linspace(0,1,10001);x1=t; x2=t+0.2*np.sin(2*np.pi*t)
for lam in np.linspace(0,1,11):
 x=(1-lam)*x1+lam*x2
 assert np.isclose(x[0],0) and np.isclose(x[-1],1) and np.max(abs(x))<=2
print('convex path example preserves endpoints and viability')
# Tie counterexample: actual below threshold but limiting orbit on threshold.
t=np.linspace(0,20,10000);theta=2.;actual=theta-np.exp(-t);orbit=np.full_like(t,theta)
assert np.mean(actual>=theta)==0 and np.mean(orbit>=theta)==1
# Continuous sine orbit has zero-measure threshold ties, decaying perturbation.
t=np.linspace(0,2000*np.pi,1000000);x=np.sin(t)+np.exp(-t)
print('sin orbit fraction',np.mean(x>=0),'reference .5')
assert abs(np.mean(x>=0)-.5)<.002
print('threshold tie counterexample and transverse convergence checks passed')
