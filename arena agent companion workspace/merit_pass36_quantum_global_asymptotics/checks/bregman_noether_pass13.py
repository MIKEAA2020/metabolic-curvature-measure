"""Symbolic and numerical sanity checks for Bregman/metric distinction."""
import sympy as s
q,p,t=s.symbols('q p t',real=True)
phi=lambda q:q*s.atan(q)-s.log(1+q*q)/2
xi=lambda q:s.sqrt(1+q*q)
g=s.diff(phi(q),q,2)
assert s.simplify(g-1/(1+q*q))==0
assert s.simplify(xi(q)*s.diff(g,q)+2*g*s.diff(xi(q),q))==0
D=phi(p)-phi(q)-s.diff(phi(q),q)*(p-q)
derivative=s.simplify(s.diff(D,p)*xi(p)+s.diff(D,q)*xi(q))
at=derivative.subs({p:1,q:0})
assert s.simplify(at-(s.pi*s.sqrt(2)/4-1))==0
assert float(at)>0
assert s.diff(q**4,q,2).subs(q,0)==0
print('phi Hessian:',g)
print('metric Lie derivative:',0)
print('divergence change at (1,0):',at,'=',float(at))
print('q^4 Hessian at zero:',0)
# Quadratic phi and affine A=-1,b=2 have an affine generator increment.
a=s.symbols('a',real=True); quad=lambda v:v*v/2; transformed=s.expand(quad(-a+2)-quad(a))
assert s.diff(transformed,a,2)==0
print('affine symmetry generator increment:',transformed)
