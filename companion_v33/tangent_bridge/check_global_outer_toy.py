"""Numerical illustration of the two-stage outer inclusion, including tied L1 minimizers."""
import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(142)
# C1={x>=1,y>=0}; C2={x+y>=2,x>=0,y>=0}.
# (1,t) with 0<=t<=? is optimal only at t=0; instead C1={x+y>=1,x,y>=0} has full tie segment.
A1=np.array([[-1.,-1.],[-1,0],[0,-1]]);b1=np.array([-1.,0.,0.]);A2=np.array([[-1.,-1.],[-1,0],[0,-1]]);b2=np.array([-2.,0.,0.])
def projection(anchor,A,b):
 c=np.r_[np.zeros(2),np.ones(4)];eq=np.c_[np.eye(2),-np.eye(2),np.eye(2)];ineq=np.c_[A,np.zeros((len(A),4))]
 r=linprog(c,A_eq=eq,b_eq=anchor,A_ub=ineq,b_ub=b,bounds=[(None,None)]*2+[(0,None)]*4,method='highs');assert r.success;return r.x[:2],r.fun
# Feasible but deliberately not first-stage optimal anchor.
a0=np.array([1.,1.]);_,d0=projection(a0,A2,b2);bound=d0+4*np.linalg.norm(a0,1)
for t in [0.,1.,*rng.random(48)]:
 x=np.array([t,1-t]);y,d=projection(x,A2,b2)
 assert np.all(A1@x<=b1+1e-10) and abs(np.linalg.norm(x,1)-1)<1e-10
 assert np.linalg.norm(y-a0,1)<=bound+1e-10
print('PASS: 50 first-stage selections, feasible nonoptimal a0; outer bound',bound,'distance-to-C2',d0)
print('A finite numerical illustration only; universal inclusion follows from the analytic argument.')
