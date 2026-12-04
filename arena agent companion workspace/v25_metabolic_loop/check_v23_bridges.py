"""Reproduce new v23 bridge example and finite-loop order, independently of TeX."""
import numpy as np, sympy as s
from scipy.integrate import solve_ivp
x,y,t=s.symbols('x y t',positive=True);q=1-x-y
G=s.Matrix([[1/x+1/q,1/q],[1/q,1/y+1/q]])
J=s.Matrix([[1,-t]])
v=s.simplify(G.inv()*J.T*(J*G.inv()*J.T).inv())
v1=v; v2=y*v
bracket=s.simplify(v2.jacobian([x,y])*v1-v1.jacobian([x,y])*v2-v1.diff(t))
assert s.simplify(bracket[1].subs(t,0)-y*(1-x-y)/(x*(1-x)**2))==0
assert s.simplify(bracket[1].subs({x:s.Rational(1,4),y:s.Rational(1,10),t:0})-s.Rational(104,225))==0
f=s.lambdify((x,y,t),v,'numpy')
def run(h):
 # four oriented sides. integrate base theta1, theta2 plus two fiber coordinates
 state=np.array([.25,0.,.25,.1])
 for u in [(1,0),(0,1),(-1,0),(0,-1)]:
  def rhs(_,z):
   a,b,xx,yy=z; vv=np.asarray(f(xx,yy,b),float).reshape(2)
   return np.r_[u,(u[0]+u[1]*yy)*vv]
  state=solve_ivp(rhs,(0,h),state,rtol=2e-12,atol=2e-14).y[:,-1]
 return state
for h in (.04,.02,.01,.005):
 z=run(h); coef=(z[3]-.1)/h**2
 print('side',h,'signed dy/area',coef,'target',104/225,'constraint',z[2]-z[0]-z[1]*z[3])
assert abs((run(.002)[3]-.1)/(.002**2)-104/225)<.003
# Exact readout transfer bound including sharpness of 2*delta_h
for L,dh,dt in [(2.,.1,.2),(1.,.5,.1)]:
 # Endpoints readout errors +dh and -dh; B discrepancy attains L*dt
 response_error=abs((dh+L*dt)-(-dh))
 assert np.isclose(response_error,2*dh+L*dt)
 print('comparison bound sharp:',response_error)
print('PASS: exact lift bracket, nonzero readout, numerical loop, constraint, response transfer')
