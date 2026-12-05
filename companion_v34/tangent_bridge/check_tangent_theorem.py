"""Finite numerical checks of the local sequential L1 scaling theorem, not a proof."""
import numpy as np
from scipy.optimize import linprog
# Box x_i in [-1,1], plus staged lower affine constraints.
A0=np.array([[1.,0.],[-1.,0.],[0.,1.],[0.,-1.]])
b0=np.ones(4)
stages=[(np.vstack([A0,[-1.,0.]]),np.r_[b0,0.],np.array([0,0,0,0,-1.])),(np.vstack([A0,[-1.,0.],[-1.,-1.]]),np.r_[b0,0.,0.],np.array([0,0,0,0,-1.,-1.])),(A0,b0,np.zeros(4))]
def solve(A,b,anchor):
 # z plus positive/negative deviations, no bounds on z
 c=np.r_[np.zeros(2),np.ones(4)];aeq=np.c_[np.eye(2),-np.eye(2),np.eye(2)];aub=np.c_[A,np.zeros((len(A),4))]
 r=linprog(c,A_ub=aub,b_ub=b,A_eq=aeq,b_eq=anchor,bounds=[(None,None)]*2+[(0,None)]*4,method='highs')
 assert r.success,r.message
 return r.x[:2],r.fun
for eps in [.5,.1,.01,.001]:
 zprev=np.zeros(2); xprev=np.zeros(2)
 for stage,(A,b,c) in enumerate(stages):
  active=np.isclose(b,0.,atol=1e-15); z,tan=solve(A[active],c[active],zprev);x,orig=solve(A,b+eps*c,xprev)
  assert abs(orig-eps*tan)<1e-9
  assert np.all(A@(eps*z)<=b+eps*c+1e-9)
  assert abs(np.linalg.norm(eps*z-xprev,1)-orig)<1e-9
  zprev=z; xprev=eps*z
  print('epsilon',eps,'stage',stage+1,'tangent objective',tan,'original objective',orig,'lifted tangent',eps*z)
print('PASS: sampled numerical objectives and lifted selections; set-valued equality is proved separately.')
