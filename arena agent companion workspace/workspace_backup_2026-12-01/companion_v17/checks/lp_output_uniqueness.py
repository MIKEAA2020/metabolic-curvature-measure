"""Finite toy checks of the cone test; not a certificate for the metabolic LP."""
import numpy as np
from scipy.optimize import linprog

def test(A,c,w,L,expected):
 A=np.array(A,float);c=np.array(c,float);w=np.array(w,float);L=np.array(L,float)
 eq=np.vstack((A,c)); signs=[(0,None) if abs(x)<1e-12 else (None,None) for x in w]
 for v in L:
  for sign in [-1,1]:
   r=linprog(np.zeros(len(w)),A_eq=eq,b_eq=np.zeros(len(eq)),A_ub=[-sign*v],b_ub=[-1],bounds=signs,method='highs')
   if r.success:
    assert not expected;print('nonunique output: witness',r.x);return
 assert expected; print('unique output: all coordinate cone problems infeasible')
# min x1+x2 with x1+2*x2=1 unique at (0,1/2)
test([[1,2]],[1,1],[0,.5],[[1,0],[0,1]],True)
# min x1+x2 with x1+x2=1, output x1 not unique
test([[1,1]],[1,1],[1,0],[[1,0]],False)
# Same nonunique optimizer, but its sum is constant: unique declared output
test([[1,1]],[1,1],[1,0],[[1,1]],True)
# optimal ray with nonunique output: does not require a bounded face
test([[1,0]],[1,0],[1,0],[[0,1]],False)
