"""Second-order matrix holonomy for piecewise-C1 noncommuting SO(3) data."""
import numpy as np
from scipy.linalg import expm, norm
from scipy.integrate import solve_ivp
X=np.array([[0.,0.,0.],[0.,0.,-1.],[0.,1.,0.]])
Y=np.array([[0.,0.,1.],[0.,0.,0.],[-1.,0.,0.]])
Z=np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,0.]])
C=.4*Z
# Ax=C+c*y*Z, Ay=b*Y: tangential Ax agrees at y=0;
# Fxy=-c*Z+[C,bY], so curvature matrices have noncommuting terms.
def curvature(c,b): return -c*Z+C@(b*Y)-(b*Y)@C
Fp=curvature(.7,.8); Fm=curvature(-.2,-.5)
def transport(a,b,plus):
 a,b=np.array(a),np.array(b);delta=b-a;c,beta=(.7,.8) if plus else (-.2,-.5)
 def rhs(t,u):
  x,y=a+t*delta; A=(C+c*y*Z)*delta[0]+beta*Y*delta[1]
  return (-A@u.reshape(3,3)).ravel()
 return solve_ivp(rhs,[0,1],np.eye(3).ravel(),rtol=2e-12,atol=2e-14).y[:,-1].reshape(3,3)
def hol(h):
 pts=[(-h/2,0),(-h/2,-h/2),(h/2,-h/2),(h/2,0),(h/2,h/2),(-h/2,h/2),(-h/2,0)]
 U=np.eye(3)
 for i,(a,b) in enumerate(zip(pts,pts[1:])): U=transport(a,b,i>=3)@U
 return U
coefficient=-(Fp+Fm)/2
for h in [.2,.1,.05,.025,.0125]:
 u=hol(h); err=norm((u-np.eye(3))/h**2-coefficient)
 print(f'h={h:.4f} scaled_coefficient_error={err:.8g} raw_remainder={err*h*h:.8g}')
 assert err<.05
print('coefficient matrix:\n',coefficient)
print('commutator norm:',norm(C@Y-Y@C))
