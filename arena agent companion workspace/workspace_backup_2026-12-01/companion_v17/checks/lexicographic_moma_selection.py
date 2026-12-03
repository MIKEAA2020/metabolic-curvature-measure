"""Toy checks: exact-primary then secondary LP versus fixed scalarization."""
import numpy as np
from scipy.optimize import linprog
# v=(x,y), S=(1,-1), anchor=(eps,0); x,y in [0,2], |v-a| via p,m.
Aeq=np.array([[1,-1,0,0,0,0],[1,0,-1,0,1,0],[0,1,0,-1,0,1]],float)
c=np.array([0,0,1,1,1,1],float);limits=[(0,2),(0,2)]+[(0,5)]*4
for eps in [1,.2,.01,.0001]:
 b=np.array([0,eps,0]);primary=linprog(c,A_eq=Aeq,b_eq=b,bounds=limits,method='highs');assert primary.success
 for w,expected in [(np.array([1.,2.]),np.array([0.,0.])),(np.array([-1.,-2.]),np.array([eps,eps]))]:
  d=np.r_[w,np.zeros(4)]; A=np.vstack([Aeq,c]); bb=np.r_[b,primary.fun]
  lex=linprog(d,A_eq=A,b_eq=bb,bounds=limits,method='highs')
  scalar=linprog(c+.1*d,A_eq=Aeq,b_eq=b,bounds=limits,method='highs')
  assert lex.success and scalar.success and np.allclose(lex.x[:2],expected,atol=1e-10) and np.allclose(scalar.x[:2],expected,atol=1e-10)
  assert abs(c@scalar.x-primary.fun)<1e-9
  print('eps',eps,'weights',w.tolist(),'primary',primary.fun,'selected flux',lex.x[:2].tolist(),'tangent',(lex.x[:2]/eps).tolist())
# Too-large scalar weight can sacrifice primary optimum (weight -3,-3; eta 1).
b=np.array([0,1,0]);d=np.array([-3,-3,0,0,0,0]);r=linprog(c+d,A_eq=Aeq,b_eq=b,bounds=limits,method='highs');assert r.success and c@r.x>1
print('large eta changes primary optimum, objective',c@r.x,'flux',r.x[:2].tolist())
print('toy checks passed; weights are chosen examples, not archived M4a solver selection')
