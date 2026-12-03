"""Regression checks for simplex-tangent Fisher KKT lift."""
import numpy as np
p=np.array([.5,.5]);G=np.diag(1/p);D=np.array([[1.],[-1.]])
G_y=D.T@G@D; J=np.array([[1.,0.]])@D; Jtheta=np.array([[-1.]])
vy=-np.linalg.inv(G_y)@J.T@np.linalg.inv(J@np.linalg.inv(G_y)@J.T)@Jtheta@np.array([1.]);v=D@vy
assert np.allclose(v,[1,-1]) and abs(sum(v))<1e-12
rng=np.random.default_rng(2026)
for _ in range(100):
 n=5;m=2;p=rng.dirichlet(np.ones(n));D=np.vstack([np.eye(n-1),-np.ones(n-1)]);Gy=D.T@np.diag(1/p)@D;J=rng.normal(size=(m,n-1));rhs=rng.normal(size=m);Gi=np.linalg.inv(Gy);v=Gi@J.T@np.linalg.solve(J@Gi@J.T,rhs)
 assert np.max(abs(J@v-rhs))<1e-9 and abs(sum(D@v))<1e-9
 _,_,vt=np.linalg.svd(J); null=vt[m:].T
 assert np.max(abs(null.T@Gy@v))<1e-8
print('simplex KKT: counterexample repaired; 100 random tangent, constraint and stationarity checks passed')
