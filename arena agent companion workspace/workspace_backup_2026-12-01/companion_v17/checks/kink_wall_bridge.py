"""Sanity checks of the chosen translation connection and kink bridge."""
import numpy as np
from scipy.special import ndtr
left=np.array([.4,-.8,1.2]); right=np.array([1.1,.3,-.2]); J=right-left
ell=np.array([.8,-.4,.2]); v0=np.array([.3,.1,.5]);b=2.
def v(x):return v0+(right if x>=0 else left)*x
def deriv(x):return right if x>0 else left
for eps in [.2,.1,.05,.025]:
 D=v(eps)-2*v(0)+v(-eps)
 p=-eps*(deriv(eps)-deriv(-eps))
 assert np.allclose(-p,D) and np.isclose(np.sum(abs(D)),eps*np.sum(abs(J)))
 print('epsilon',eps,'kink L1',np.linalg.norm(D,1),'translation L1',np.linalg.norm(p,1),'margin delta',ell@p,'fractional loss',max(-ell@p,0)/b)
# A different connection scaling gives different holonomy with identical v.
eps=.1
for c in [0,.5,2]:
 p=-c*eps*J;assert np.allclose(p,-c*(v(eps)-2*v(0)+v(-eps)))
 print('scale',c,'wall transport norm',np.linalg.norm(p,1))
# Smooth one kink v=(x)_+ convolved with a Gaussian; v_sigma' = Phi(x/sigma).
sig=.3
f=lambda x:x*ndtr(x/sig)+sig*np.exp(-x*x/(2*sig*sig))/np.sqrt(2*np.pi)
g=lambda x:ndtr(x/sig)
for e in [.06,.03,.015,.0075]:
 D=f(e)-2*f(0)+f(-e); H=e*(g(e)-g(-e));print('smooth eps',e,'H / D',H/D);assert abs(H/D-2)<.02
print('smooth limit expected H/D=2 for height epsilon and width 2 epsilon')
