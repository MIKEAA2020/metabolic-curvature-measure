import numpy as np
from scipy.optimize import linprog
# A square has nonunique minimum for a fixed weight; a continuous
# generic weight selects one vertex. Zero width for x alone doesn't
# determine the full pair (x,y).
V=np.array([[0.,0.],[0.,1.],[1.,0.],[1.,1.]])
w=np.array([1.,0.]); values=V@w
assert sum(values==values.min())==2
rng=np.random.default_rng(83)
for w in rng.uniform(.5,1.5,(1000,2)):
 values=V@w; assert sum(np.isclose(values,values.min(),rtol=0,atol=1e-12))==1
r1=linprog([0,1],bounds=[(0,0),(0,1)],method='highs')
r2=linprog([0,-1],bounds=[(0,0),(0,1)],method='highs')
assert r1.success and r2.success and r1.x[0]==r2.x[0] and r1.x[1]!=r2.x[1]
print('1000 generic square tests pass; fixed tie and one-coordinate FVA counterexamples verified')
