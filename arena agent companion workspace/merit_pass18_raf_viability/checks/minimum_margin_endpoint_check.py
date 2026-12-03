"""Exact arithmetic sanity check: active tie, inactive risk, and branch switch."""
from fractions import Fraction as Q
h0 = [Q(2), Q(2), Q(3)]
d = [Q(-1), Q(2), Q(-100)]  # vertical derivatives on F=1
active = [j for j,h in enumerate(h0) if h == min(h0)]
active_coefficient = max(max(-d[j], Q(0)) for j in active) / min(h0)
full_bound = max(abs(d[j])/h0[j] for j in range(3))  # F=+/-1
assert active_coefficient == Q(1,2) and full_bound == Q(100,3)
for n in (20, 40, 80):
    eps=Q(1,n)
    end=min(h + eps*eps*v for h,v in zip(h0,d))
    loss=max(Q(0), min(h0)-end)/min(h0)
    assert loss == eps*eps*active_coefficient
    print(f'eps=1/{n}: loss={loss}, active coefficient={active_coefficient}, full-family bound={full_bound}')
# A larger (not asymptotic) displacement switches the inactive branch.
eps=Q(1,5)
assert min(range(3),key=lambda j:h0[j]+eps*eps*d[j])==2
print('eps=1/5: initially inactive third margin becomes smallest')
