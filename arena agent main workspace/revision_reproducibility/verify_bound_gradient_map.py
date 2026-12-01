#!/usr/bin/env python3
"""Check the lower/upper-bound dual gradient map on a small LP.

For max c^T x with affine bounds ell=ell0+L theta, u=u0+U theta,
the negative value is an active maximum of affine dual objectives with
gradient -U^T w+ + L^T w-. The toy problem has one active upper bound
and one active lower bound, allowing independent finite-difference and
solver-marginal checks.
"""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog

OUT=Path(__file__).resolve().parent/'download'/'alexandrov_bridge'
OUT.mkdir(parents=True,exist_ok=True)

# max x-y, subject to 0<=x<=theta_1 and theta_2<=y<=10.
# Phi(theta)=theta_1-theta_2; g=-Phi has gradient (-1,+1).
theta=np.array([2.0,3.0])
c=np.array([1.0,-1.0])
res=linprog(-c,bounds=[(0.0,theta[0]),(theta[1],10.0)],method='highs')
if not res.success: raise RuntimeError(res.message)
phi=float(c@res.x)
wplus=-np.asarray(res.upper.marginals)
wminus=np.asarray(res.lower.marginals)
U=np.array([[1.0,0.0],[0.0,0.0]])
L=np.array([[0.0,0.0],[0.0,1.0]])
grad_map=-U.T@wplus+L.T@wminus

def value(th):
 rr=linprog(-c,bounds=[(0.0,float(th[0])),(float(th[1]),10.0)],method='highs')
 if not rr.success: raise RuntimeError(rr.message)
 return float(c@rr.x)
h=1e-5
fd=np.array([-(value(theta+np.eye(2)[j]*h)-value(theta-np.eye(2)[j]*h))/(2*h) for j in range(2)])
result={'lp_solution':res.x.tolist(),'theta':theta.tolist(),'phi':phi,
 'wplus_upper_prices':wplus.tolist(),'wminus_lower_prices':wminus.tolist(),
 'gradient_g_from_dual_map':grad_map.tolist(),'gradient_g_finite_difference':fd.tolist(),
 'max_abs_error':float(np.max(np.abs(grad_map-fd))),
 'expected_gradient':[-1.0,1.0],
 'interpretation':'Both parameterized upper and lower bounds are active; the corrected map gives the exact finite-difference gradient. This is a local gradient check, not a 2D Monge-Ampere atom test.'}
(OUT/'bound_gradient_map_check.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
assert result['max_abs_error']<1e-8
