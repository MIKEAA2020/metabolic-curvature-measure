"""Explicit state-dependent predictor + feedback + genuine Zeno projections.
Tests the draft theorem in a rank-2 subspace of a 3-level system.
Dependencies: numpy, scipy.
"""
import numpy as np
from scipy.linalg import expm, eigvalsh, norm
from scipy.integrate import solve_ivp
H=np.array([[0,.6,0],[.6,0,.7],[0,.7,0]],complex)
HZ=H[:2,:2]; rate=1.0; a=.35
s0=np.diag([.8,.2]).astype(complex); s1=np.diag([.15,.85]).astype(complex)
E0=np.diag([1.,0.]);E1=np.diag([0.,1.]); init=np.diag([.05,.95]).astype(complex)
def target(rho):
 p0=np.trace(E0@rho).real
 r0=p0*p0/2
 return (1-a)*s0+a*(r0*s0+(1-r0)*s1)
def vector_field(rho): return -1j*(HZ@rho-rho@HZ)+rate*(target(rho)-rho)
def flow(rho,t):
 # solve_ivp works with complex states; the target uses the real POVM probability.
 sol=solve_ivp(lambda _t,y: vector_field(y.reshape(2,2)).reshape(4),
               (0,t),rho.reshape(4),rtol=1e-11,atol=1e-13)
 if not sol.success: raise RuntimeError(sol.message)
 return sol.y[:,-1].reshape(2,2)
def step(rho,tau):
 p=-np.expm1(-rate*tau); b=(1-p)*rho+p*target(rho)
 K=expm(-1j*H*tau)[:2,:2];q=K@b@K.conj().T; prob=np.trace(q).real
 return q/prob,prob
T=2.;exact=flow(init,T);star=flow(init,100.)
print('generator stationary residual:',norm(vector_field(star)))
print('limiting fixed point eigenvalues:',eigvalsh(star))
for n in [20,40,80,160,320]:
 rho=init.copy();prob=1.
 for _ in range(n):
  rho,s=step(rho,T/n);prob*=s
 err=norm(rho-exact,ord='nuc')/2
 delta=norm(H,2)**2*(T/n)**2
 bound=(1+delta)/(1-delta)*(a+(1-a)*np.exp(-rate*T/n))
 print(f'N={n:3} trace_distance_to_Zeno_flow={err:.8g} survival={prob:.8g} step_bound={bound:.8g}')
