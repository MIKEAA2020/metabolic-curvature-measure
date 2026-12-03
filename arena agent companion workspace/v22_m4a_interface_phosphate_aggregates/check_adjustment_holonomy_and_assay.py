"""Check selected bridge and coupled repair examples, not general proofs."""
import numpy as np
from scipy.integrate import solve_ivp

def t1(v,e):
 x,y,p=v;return np.array([x+e,y,p])
def t2(v,e):
 x,y,p=v;return np.array([x,y+e,p+e*x])
for e in [0.3,0.1,0.03,0.01]:
 v=np.array([.4,.2,.1]);A=t2(t1(v,e),e);B=t1(t2(v,e),e);loop=t2(t1(A,-e),-e)
 assert np.allclose(A-B,[0,0,e*e],atol=1e-14)
 assert np.allclose(loop-v,[0,0,e*e],atol=1e-14)
 print('epsilon',e,'open mismatch',A-B,'closed shift',loop-v)
def f(t,u):x,y=u;return [2*y/(1+y)-x,2*x/(1+x)-y]
def knock(t,u):x,y=u;return [-x,2*x/(1+x)-y]
a=solve_ivp(knock,(0,.1),[1,1],rtol=1e-11,atol=1e-13);b=solve_ivp(f,(0,20),a.y[:,-1],rtol=1e-11,atol=1e-13)
print('knockout',a.y[:,-1],'restored',b.y[:,-1], 'distance',np.linalg.norm(b.y[:,-1]-1))
assert a.y[0,-1]<.95 and np.linalg.norm(b.y[:,-1]-1)<1e-5
# General affine noncommuting fields, including arbitrary second-order terms.
rng=np.random.default_rng(648);n=3;I=np.eye(n);Mi=rng.normal(size=(n,n));Mj=rng.normal(size=(n,n));Ni=rng.normal(size=(n,n));Nj=rng.normal(size=(n,n));bi=rng.normal(size=n);bj=rng.normal(size=n);ci=rng.normal(size=n);cj=rng.normal(size=n);x=rng.normal(size=n)
xi=Mi@x+bi;xj=Mj@x+bj;bracket=Mj@xi-Mi@xj
prev=None
for e in [.08,.04,.02,.01]:
 Ai=I+e*Mi+e*e*Ni; Aj=I+e*Mj+e*e*Nj; ui=e*bi+e*e*ci;uj=e*bj+e*e*cj
 A=Aj@(Ai@x+ui)+uj; B=Ai@(Aj@x+uj)+ui
 returned=np.linalg.solve(Aj,np.linalg.solve(Ai,A-ui)-uj)
 err=np.linalg.norm((A-B)-e*e*bracket);err_loop=np.linalg.norm(returned-x-e*e*bracket)
 print('affine e',e,'open error',err,'closed error',err_loop,'ratio',prev/err if prev else float('nan'))
 assert err<100*e**3 and err_loop<100*e**3
 prev=err
