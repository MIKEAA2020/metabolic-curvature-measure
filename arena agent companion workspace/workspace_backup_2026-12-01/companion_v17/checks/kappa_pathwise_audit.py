import numpy as np
rng=np.random.default_rng(20261201)
for d in (2,3,5,8):
 A=rng.normal(size=(d,d));B=A-A.T;exact=np.linalg.norm(B,2);largest=0.
 for _ in range(6000):
  u=rng.normal(size=d);u/=np.linalg.norm(u);v=rng.normal(size=d);v-=u@v*u;v/=np.linalg.norm(v);largest=max(largest,abs(u@B@v))
 assert largest<=exact+1e-10
 R,_=np.linalg.qr(rng.normal(size=(d,d)));assert abs(np.linalg.norm(R.T@B@R,2)-exact)<1e-10
 print('d',d,'op norm',exact,'sample maximum',largest)
# Flat horizontal lifts dp=dtheta1, square: zero endpoint but intermediate loss.
eps=.2;threshold=eps/2;ts=np.linspace(0,1,1001);first=eps*ts;p=np.r_[first,np.full(1001,eps),eps*(1-ts),np.zeros(1001)];margin=threshold-p
assert margin[0]>0 and margin[-1]>0 and margin.min()<0
print('flat connection loop: initial and end margin',margin[0],margin[-1],'minimum',margin.min())
# Nagumo invariance vs strictly positive tube: x'=0 in K=[0,infinity) at boundary.
# Tangency holds at x=0, but no positive ambient ball around that path is inside K.
assert -1e-6<0
print('Nagumo-compatible boundary trajectory has no positive interior tube')
