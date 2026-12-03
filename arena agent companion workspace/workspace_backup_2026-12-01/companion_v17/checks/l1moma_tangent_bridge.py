"""Two-constraint weighted-free L1 adjustment; selected LP sensitivity checks."""
import numpy as np
from scipy.optimize import linprog

def solve(e,anchor,first,second):
 # x1,x2,t1,t2; |x-anchor| <= t, x,t>=0.
 A=np.array([[1,0,-1,0],[-1,0,-1,0],[0,1,0,-1],[0,-1,0,-1]],float);b=np.array([anchor[0],-anchor[0],anchor[1],-anchor[1]],float)
 if first:A=np.vstack([A,[-1,0,0,0]]);b=np.r_[b,-e]
 if second:A=np.vstack([A,[-1,-2,0,0]]);b=np.r_[b,-2*e]
 c=np.array([0,0,1,1]);res=linprog(c,A_ub=A,b_ub=b,bounds=[(0,None)]*4,method='highs');assert res.success
 return res.x[:2],res.fun
for e in [1.,.5,.1,.01,.001]:
 i,_=solve(e,[0,0],True,False);j,_=solve(e,[0,0],False,True)
 ij_i,_=solve(e,i,True,True);ij_j,_=solve(e,j,True,True)
 want=(np.array([e,0]),np.array([0,e]),np.array([e,.5*e]),np.array([e,e]))
 for x,y in zip((i,j,ij_i,ij_j),want):assert np.allclose(x,y,atol=1e-9)
 print('eps',e,'i',i,'j',j,'combined i-first',ij_i,'j-first',ij_j,'chi',np.linalg.norm(ij_i-ij_j,1),'chi/eps',np.linalg.norm(ij_i-ij_j,1)/e)
 assert np.isclose(np.linalg.norm(ij_i-ij_j,1),e/2)
# Degenerate baseline tangent LP: min x1+x2 for x1+2x2=e with nonnegative variables.
# Unique solution x=(0,e/2), despite x1=x2=0 at e=0.
for e in [.2,.02,.002]:
 r=linprog([1,1],A_eq=[[1,2]],b_eq=[e],bounds=[(0,None)]*2,method='highs'); assert r.success and np.allclose(r.x,[0,e/2]);print('degenerate-base tangent',e,r.x/e)
print('all LP checks passed; uniqueness follows analytically, not from solver status')
# Uniform projected LP output despite a nonunique auxiliary solution.
A=np.array([[1,2,0,0],[0,0,1,1]],float);c=np.array([1,1,0,0],float)
for e in [.5,.05,.005]:
 worst=0.
 for z in np.linspace(-.9,1.,51):
  r=linprog(c,A_eq=A,b_eq=[e*(1+z),1],bounds=[(0,None)]*4,method='highs');assert r.success
  worst=max(worst,abs(r.x[1]/e-(1+z)/2))
  w1=np.array([0,e*(1+z)/2,1,0]);w2=np.array([0,e*(1+z)/2,0,1]);assert np.allclose(A@w1,A@w2) and np.isclose(c@w1,c@w2) and not np.array_equal(w1,w2)
 print('nonunique auxiliary eps',e,'uniform output error',worst);assert worst<1e-10
