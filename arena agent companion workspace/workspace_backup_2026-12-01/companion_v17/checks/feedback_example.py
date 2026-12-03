"""Sanity check for the nonlinear feedback example; requires numpy."""
import numpy as np
p, a, success = 0.6, 0.3, 0.7
M = np.diag([0., 1.])
sigma0, sigma1 = np.diag([.7, .3]), np.diag([.1, .9])
def update(rho):
    m = np.trace(M @ rho).real
    target = (1-a*m*m)*sigma0 + a*m*m*sigma1
    return (1-p)*rho + p*target
rho = np.diag([.05, .95])
for _ in range(200):
    rho = update(rho)
print('fixed-state diagonal:', np.diag(rho))
print('trace-norm residual:', np.linalg.norm(update(rho)-rho, ord='nuc'))
print('success probability:', success)
print('analytic Lipschitz upper bound:', 1-p+2*p*a)
