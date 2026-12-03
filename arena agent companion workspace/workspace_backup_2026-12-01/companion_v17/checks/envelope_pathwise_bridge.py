"""Tests for the branchwise loop certificate; examples, not formal verification."""
import numpy as np

def loop(eps,alpha,B,n=1001):
 t=np.linspace(0.,1.,n)
 # p increments along dp=alpha dx+B x dy: bottom/right/top/left
 x=np.r_[eps*t,np.full(n,eps),eps*(1-t),np.zeros(n)]
 y=np.r_[np.zeros(n),eps*t,np.full(n,eps),eps*(1-t)]
 p=np.r_[alpha*eps*t,alpha*eps+B*eps**2*t,alpha*eps*(1-t)+B*eps**2,np.full(n,B*eps**2)]
 return x,y,p
# E=max(p,-p); both active at base. Nonzero curvature and explicit bound.
eps=.05;alpha=1.;B=2.;b=.5;rho=.1
x,y,p=loop(eps,alpha,B); margin=b-np.abs(p); h0=b;M=max(abs(alpha),abs(B)*rho)
kappa=abs(B)/b; bound=h0-4*M*eps; pred_eps=eps**2*kappa
assert np.min(margin)>=bound-1e-14 and bound>0
assert np.isclose((h0-margin[-1])/h0,pred_eps)
print('curved tie example: min path margin',min(margin),'bound',bound,'end relative loss',(h0-margin[-1])/h0,'curvature bound',pred_eps)
# Flat connection and inactive branch creates safety failure during path.
eps=.2;alpha=1.;B=0.;b=.1;delta=.05
x,y,p=loop(eps,alpha,B);r1=np.zeros_like(p);r2=p-delta;h=b-np.maximum(r1,r2)
assert r1[0]>r2[0] and np.isclose(h[0],b) and np.isclose(h[-1],b) and min(h)<0
# Initially active r1 has no horizontal change; tracking it alone gives false safety.
active_only_bound=b;full_lower=min(b,b+delta-4*eps)
print('flat inactive-switch: initially active r1; active-only alleged lower bound',active_only_bound,'actual min',min(h),'end',h[-1],'valid full-family lower bound',full_lower)
assert active_only_bound>0 and full_lower<0 and abs(h[-1]-h[0])<1e-15
# Varying auxiliary z; |d_z r_j|=1 and total variation .01.
eps=.05;alpha=1.;B=2.;b=.5
x,y,p=loop(eps,alpha,B);z=np.linspace(0,.01,len(p));E=np.maximum(p+z,-p-z);h=b-E
M=1.;L=1.;variation=.01;lower=b-4*M*eps-L*variation
endpoint_bound=eps**2*(2/b)+L*abs(z[-1]-z[0])/b
loss=max(b-h[-1],0)/b
assert np.min(h)>=lower-1e-14 and loss<=endpoint_bound+1e-14
print('auxiliary z: min path margin',min(h),'lower bound',lower,'endpoint relative loss',loss,'bound',endpoint_bound)
print('all toy checks passed')
