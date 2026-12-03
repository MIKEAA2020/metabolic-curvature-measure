"""Rational checks of projection-induced fixed-point displacement."""
from fractions import Fraction as Q
# X=R, K={0}, T(x)=rho*x+(1-rho)*a, rho=1/2, a=2.
rho, a = Q(1, 2), Q(2)
for lam in [Q(0), Q(1,4), Q(1,2), Q(1)]:
    fixed = (1-lam)*(1-rho)*a/(1-(1-lam)*rho)
    displacement=abs(a-fixed)
    bound=lam*abs(a)/(1-rho)
    assert displacement <= bound
    assert (fixed == a) == (lam == 0)
    print(f'lambda={lam}, fixed={fixed}, displacement={displacement}, bound={bound}')
# If x* belongs to K, both maps share x*=0 even at full projection.
assert (1-Q(1))*rho*Q(0) == 0
