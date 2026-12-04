"""Check engineered exchange rates, exact lift, loop response, safety, estimator."""
import numpy as np
import sympy as s
from scipy.integrate import solve_ivp
x,y,t=s.symbols('x y t', real=True);z=1-x-y
G=s.Matrix([[1/x+1/z,1/z],[1/z,1/y+1/z]])
J=s.Matrix([[1,-t]])
v=s.simplify(G.inv()*J.T*(J*G.inv()*J.T).inv())
lift=s.lambdify((x,y,t),v,'numpy')
M=50.
def calc(theta,p,u):
 vv=np.asarray(lift(p[0],p[1],theta[1]),dtype=float).ravel()*(u[0]+u[1]*p[1]);v3=np.r_[vv,-sum(vv)]
 q=np.tile((M*p+v3)[:,None],(1,3));np.fill_diagonal(q,0.)
 flux=q*p[None,:];dv=flux.sum(axis=1)-flux.sum(axis=0)
 return dv,v3,q,flux
rng=np.random.default_rng(8271); err=0.; minrate=1e9
for _ in range(1000):
 p=rng.uniform(.15,.8,size=3);p=p/p.sum();theta=[p[0],rng.uniform(-.1,.1)];u=rng.uniform(-1,1,size=2)
 dv,expected,q,flux=calc(theta,p,u); err=max(err,np.max(np.abs(dv-expected)));minrate=min(minrate,q[~np.eye(3,dtype=bool)].min())
assert err<2e-14 and minrate>0
print('1000 interior points; max kinetic-lift mismatch',err,'minimum rate',minrate)
p=np.array([.25,.1,.65]); dv,_,q,flux=calc([.25,0],p,[0,0]);print('rest max net',max(abs(dv)),'minimum directed turnover',flux[~np.eye(3,dtype=bool)].min())
assert np.allclose(dv,0) and np.min(flux[~np.eye(3,dtype=bool)])>0

def run(h,reverse=False):
 state=np.array([.25,0.,.25,.1,.65]); rmin=1e9; pmin=1e9
 sides=[(1.,0.),(0.,1.),(-1.,0.),(0.,-1.)]
 if reverse:sides=[(0.,1.),(1.,0.),(0.,-1.),(-1.,0.)]
 for u in sides:
  def rhs(_,z):
   out,_,_,_=calc(z[:2],z[2:],u);return np.r_[u,out]
  sol=solve_ivp(rhs,(0,h),state,rtol=2e-12,atol=2e-14,max_step=h/10)
  for z in sol.y.T:
   _,_,q,_=calc(z[:2],z[2:],u);rmin=min(rmin,np.min(q[~np.eye(3,dtype=bool)]));pmin=min(pmin,z[3])
  state=sol.y[:,-1]
 return state,rmin,pmin
for h in [.04,.02,.01,.005,.002]:
 a=h*h; plus,rate1,pmin1=run(h);minus,rate2,pmin2=run(h,True)
 cp=(plus[3]-.1)/a;cm=(minus[3]-.1)/a;est=(plus[3]-minus[3])/(2*a)
 print('h',h,'plus',cp,'minus',cm,'paired',est,'min rate',min(rate1,rate2),'min margin',min(pmin1,pmin2)-.05,'mass error',max(abs(sum(plus[2:])-1),abs(sum(minus[2:])-1)))
 assert min(rate1,rate2)>0 and min(pmin1,pmin2)>.05
assert abs(est-104/225)<.003
print('PASS: actual ODE uses six nonnegative state/control-dependent rates; selected-model test only')
