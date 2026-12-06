"""Check the analytic moving-cap witness and an independent integration of free lag."""
import numpy as np
from scipy.integrate import solve_ivp
k=3.;delta=.1;star=-np.log(1-k*delta)/k
T=1.;t=np.linspace(0,T,1001)
free=solve_ivp(lambda t,x:-k*(x-(1-t-delta)),(0,T),[1-delta],rtol=1e-12,atol=1e-14,dense_output=True).sol(t)[0]
efree=(1-np.exp(-k*t))/k
assert np.max(np.abs(free-(1-t-delta+efree)))<1e-10
swept=1-t-delta+np.minimum(efree,delta)
assert np.max(swept-(1-t))<1e-14
assert np.all(np.minimum(efree,delta)<=efree+1e-15)
assert free[-1]-(1-T)>0
assert abs((-1)-(-k*delta-(1-k*delta)))<1e-15
print('PASS scalar witness; activation time',star,'free cap violation at 1',free[-1]-(1-T),'normal reaction',1-k*delta)
print('Analytic construction and independent free ODE simulation; not a metabolic dynamical validation.')
