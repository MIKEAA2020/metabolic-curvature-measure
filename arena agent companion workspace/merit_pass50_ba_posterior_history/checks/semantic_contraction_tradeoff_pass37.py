"""Verify sharp finite-label contraction/semantic-error tradeoff numerically."""
import numpy as np
for k in (2,3,5):
 for q in (0.,.35,.8,1.):
  I=np.eye(k,dtype=complex);tau=I/k
  def T(rho):return q*rho+(1-q)*tau*np.trace(rho)
  labels=[np.diag([int(i==j) for i in range(k)]).astype(complex) for j in range(k)]
  err=max(1-T(r)[j,j].real for j,r in enumerate(labels))
  bound=(1-q)*(1-1/k)
  assert abs(err-bound)<1e-12
  if k>1:
   td=lambda x:np.linalg.svd(x,compute_uv=False).sum()/2
   assert abs(td(T(labels[0])-T(labels[1]))-q)<1e-12
  print('labels',k,'contraction',q,'worst event error',round(err,8),'sharp bound',round(bound,8))
print('Reset mixture realizes equality on the fixed-label sector; not an identified physical seven-stage implementation.')
# Test a nontrivial non-idempotent D and a reset target with two basins.
D=[0,0,1,3,3,4];n=len(D);e0=np.array([1.,0.]);e1=np.array([0.,1.]);env=[e0,e1,e0,e0,e1,e0]
K=[]
for a in range(2):
 m=np.zeros((n,n),complex)
 for s in range(n):m[D[s],s]=env[s][a]
 K.append(m)
E=lambda r:sum(k@r@k.conj().T for k in K)
tau=np.diag(np.array([.1,.1,.1,.2,.2,.3])).astype(complex)
for lam in (.05,.3,1.):
 T=lambda r:(1-lam)*E(r)+lam*tau*np.trace(r)
 r=np.eye(n,dtype=complex)/n
 for i in range(1200):
  new=T(r)
  if np.linalg.norm(new-r)<1e-13:break
  r=new
 assert np.linalg.norm(T(new)-new)<2e-12
 assert abs(np.trace(new[:3,:3])-.3)<1e-10
 assert abs(np.trace(new[3:,3:])-.7)<1e-10
 for s in range(n):
  rho=np.zeros((n,n),complex);rho[s,s]=1
  for b in range(n):
   expected=(1-lam)*int(D[s]==b)+lam*tau[b,b].real
   assert abs(T(rho)[b,b].real-expected)<1e-12
 print('restart',lam,'fixed point basin weights',round(np.trace(new[:3,:3]).real,6),round(np.trace(new[3:,3:]).real,6),'iterations',i+1)
# Abel selection survives period-two ordinary dynamics: phase-flip channel.
tau2=np.array([[.5,.5],[.5,.5]],complex);Z=np.diag([1.,-1.]);A=lambda r:Z@r@Z
for lam in (.2,.02,.002):
 r=np.diag([.5,.5]).astype(complex);r[0,1]=r[1,0]=lam/(2*(2-lam))
 assert np.linalg.norm(r-((1-lam)*A(r)+lam*tau2))<1e-14
 print('oscillatory example restart',lam,'fixed-state coherence',round(r[0,1].real,9))
print('Abel fixed states approach Cesaro projection even when unregularized iterates oscillate')
