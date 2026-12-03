"""Independent seeded finite-grid check of chord-closed linear and area terms."""
import numpy as np
rng=np.random.default_rng(20261201)
paths,steps=12000,1000;dt=1/steps
w1=np.zeros(paths);w2=np.zeros(paths);G=np.zeros(paths);area=np.zeros(paths)
for k in range(steps):
 t=k*dt;d1=rng.normal(0,np.sqrt(dt),paths);d2=rng.normal(0,np.sqrt(dt),paths)
 G+=-np.sin(2*np.pi*t)*d1+(np.cos(2*np.pi*t)-.5)*d2
 area+=.5*(w1*d2-w2*d1)
 w1+=d1;w2+=d2
Gc=G-.5*w2
vopen=np.var(G,ddof=1);vclosed=np.var(Gc,ddof=1);varea=np.var(area,ddof=1)
assert abs(vopen-1.25)<.08 and abs(vclosed-2)<.12 and abs(varea-.25)<.025
print('paths',paths,'steps',steps,'open linear variance',vopen,'target 1.25')
print('chord linear variance',vclosed,'target 2; area variance',varea,'target 0.25')
print('sample covariance closed linear/area',np.cov(Gc,area,ddof=1)[0,1])
print('finite-grid Monte Carlo check; exact result proved analytically')
