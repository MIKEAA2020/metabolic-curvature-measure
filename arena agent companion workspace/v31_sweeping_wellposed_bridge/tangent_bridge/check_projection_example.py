"""Independent 2D Euclidean projection example; checks feasibility and optimality via SLSQP."""
import numpy as np
from scipy.optimize import minimize
for eps in [1.,.1,.01,.001]:
 C1=[{'type':'ineq','fun':lambda x,e=eps:x[0]-e}]
 C2=[{'type':'ineq','fun':lambda x,e=eps:x.sum()-e}]
 def project(x,cons):
  r=minimize(lambda y:.5*np.sum((y-x)**2),x,jac=lambda y:y-x,constraints=cons,method='SLSQP',options={'ftol':1e-13,'maxiter':300})
  if not r.success:raise RuntimeError(r.message)
  return r.x
 f=project(project(np.zeros(2),C1),C1+C2);r=project(project(np.zeros(2),C2),C1+C2)
 assert np.max(np.abs(f-np.array([eps,0])))<1e-7 and np.max(np.abs(r-np.array([eps,eps/2])))<1e-7
 print(eps,'forward',f,'reverse',r,'signed difference',f-r)
print('PASS: numerical check of the analytically derived unique Euclidean projections')
