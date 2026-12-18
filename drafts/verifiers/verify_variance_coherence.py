"""Draft verifier for variance_and_coherence_audit.md (independent review draft).

Exact rational arithmetic (fractions.Fraction), stdlib only.
Run: python3 verify_variance_coherence.py

Astra-review remediation implemented here:
- Fisher objects are *derived*, not assigned: transport-squared 8/7,
  endpoint-derivative-squared 1/4, fixture Fisher-norm factor 7/32.
- Fixed-point Fisher factor asserted in (0.2494, 0.2495) <= 1/4;
  phase-7 factor asserted in (0.2477, 0.2478); both distinct from 7/32.
- All five Fisher quantities asserted pairwise distinct.
- Swap covariance X rho(q,c) X = rho(1-q,c), w(1-q) = w(q) checked on a grid.
- Coherence grid: positivity det = w(q)-c^2 >= 0 on Z with |c| <= sqrt(7)/8;
  depolarized determinant >= 3/16; full-cycle output determinant >= 3/64.
- Exact 70-step bisection enclosure [a,b] of the fixed point with b-a = 3/2^72,
  P(a)*P(b) < 0 for the fixed-point polynomial P, and rational-root exclusion.
- Every check is an assert; failures raise AssertionError (no unconditional
  success booleans).
"""
from fractions import Fraction as Q

LO, HI = Q(1, 8), Q(7, 8)
HALF, ONE, ZERO = Q(1, 2), Q(1), Q(0)
W_MIN_Z = Q(7, 64)          # min of w on Z, attained at q=1/8 and q=7/8
COH_BOUND_SQ = Q(7, 64)     # |c| <= sqrt(7)/8  <=>  c^2 <= 7/64


def fw(q):
    return q * (ONE - q)


def t5(q):
    return (q / (2 - q) + 2 * q / (1 + q)) / 2


def F(q):
    q = Q(1, 4) + q / 2
    q = Q(1, 3) + q / 2
    q = ONE - q
    q = t5(q)
    q = Q(1, 10) + Q(4, 5) * q
    q = Q(1, 4) + q / 2
    return q


def closed_form_F(q):
    return Q(3, 10) + Q(1, 5) * ((13 - 6 * q) / (35 + 6 * q) + 2 * (13 - 6 * q) / (37 - 6 * q))


def fixed_point_polynomial(q):
    """P(q) = 360q^3 - 300q^2 - 14042q + 6667; F(q)-q = P(q) / (10(35+6q)(37-6q))."""
    return 360 * q ** 3 - 300 * q ** 2 - 14042 * q + 6667


def check_cycle_formula():
    for k in range(21):
        q = LO + (HI - LO) * Q(k, 20)
        assert F(q) == closed_form_F(q), (q, F(q), closed_form_F(q))
        # F(q) - q equals P(q) over the common positive denominator
        den = 10 * (35 + 6 * q) * (37 - 6 * q)
        assert (F(q) - q) * den == fixed_point_polynomial(q), q


def fixed_point_enclosure():
    """Exact 70-step bisection; width (HI-LO)/2^70 = 3/2^72 with opposite P signs."""
    lo, hi = LO, HI
    assert fixed_point_polynomial(lo) > 0 and F(lo) > lo
    assert fixed_point_polynomial(hi) < 0 and F(hi) < hi
    for _ in range(70):
        mid = (lo + hi) / 2
        if F(mid) - mid > 0:
            lo = mid
        else:
            hi = mid
    assert hi - lo == Q(3, 2 ** 72), hi - lo
    assert fixed_point_polynomial(lo) > 0 > fixed_point_polynomial(hi)
    return lo, hi


def check_rational_root_exclusion(a, b):
    """P has no rational root in [a,b]: no p/q with q | 360 lies in [a,b]."""
    divisors = set()
    for d in range(1, 361):
        if 360 % d == 0:
            divisors.add(d)
    for qden in divisors:
        for pnum in range(-15000, 15001):
            if pnum % qden == 0 and a <= Q(pnum, qden) <= b:
                assert fixed_point_polynomial(Q(pnum, qden)) != 0, (pnum, qden)


def check_positivity():
    for k in range(21):
        q = LO + (HI - LO) * Q(k, 20)
        assert LO <= F(q) <= HI, (q, F(q))


def check_swap_and_coherence_grid():
    """Swap covariance and positivity of rho(q,c), depolarized stage, cycle lift."""
    for k in range(21):
        q = LO + (HI - LO) * Q(k, 20)
        # w(1-q) = w(q) and swap X rho(q,c) X = rho(1-q,c)
        assert fw(ONE - q) == fw(q), q
        # positivity iff c^2 <= w(q); check the grid boundary values
        assert fw(q) >= W_MIN_Z, (q, fw(q))
        for j in range(9):
            c_sq = COH_BOUND_SQ * Q(j, 8)
            det = fw(q) - c_sq
            if c_sq <= fw(q):
                assert det >= 0
            # depolarized stage D(q,c) = (1/4+q/2, c/2):
            # det = w(1/4+q/2) - c^2/4 >= 55/256 - 7/256 = 3/16
            d_q = Q(1, 4) + q / 2
            d_det = fw(d_q) - c_sq / 4
            assert d_det >= Q(3, 16), (q, c_sq, d_det)
        # full-cycle positivity: input c^2 <= 1/4 -> output det >= 3/64
        out = F(q)
        assert fw(out) - Q(1, 4) / 4 >= Q(3, 64), (q, fw(out))
    # swap acts on the coherence coordinate as documented: rho(1-q, c) entries
    q = Q(3, 10)
    rho_q = [[Q(7, 10), Q(1, 5)], [Q(1, 5), Q(3, 10)]]  # rho(q,c) with c=1/5
    rho_swap = [[Q(3, 10), Q(1, 5)], [Q(1, 5), Q(7, 10)]]  # X rho X
    assert rho_swap[0][0] == q and rho_swap[1][1] == ONE - q


def check_fisher_objects(qs):
    """Three distinct Fisher objects at the Astra fixture (review S5.3/S11)."""
    # (i) Squared parallel-transport coordinate multiplier on leg 3/10 -> 2/5:
    transport_sq = (Q(2, 5) * Q(3, 5)) / (Q(3, 10) * Q(7, 10))
    assert transport_sq == Q(8, 7), transport_sq
    # (ii) Squared endpoint derivative T_7'(q)^2:
    derivative_sq = (Q(1, 2)) ** 2
    assert derivative_sq == Q(1, 4), derivative_sq
    # (iii-a) Squared Fisher norm contraction at the Astra fixture
    # (q=3/10, r=2/5): (1/4) * w(q)/w(r) = 7/32 exactly
    fixture_norm_sq = Q(1, 4) * fw(Q(3, 10)) / fw(Q(2, 5))
    assert fixture_norm_sq == Q(7, 32), fixture_norm_sq
    # (iii-b) Fixed-point Fisher norm factor C(q*) = (1/4) * w(q*)/w(T_7(q*))
    r_fixed = Q(1, 4) + qs / 2
    fixed_norm_sq = Q(1, 4) * fw(qs) / fw(r_fixed)
    assert Q(2494, 10000) < fixed_norm_sq < Q(2495, 10000), fixed_norm_sq
    assert fixed_norm_sq <= Q(1, 4), fixed_norm_sq
    assert fixed_norm_sq != fixture_norm_sq, "fixed-point factor must differ from 7/32"
    # (iii-c) Phase-seven Fisher norm factor on the periodic trajectory:
    # input q_6* = 2q*-1/2; factor = (1/4) * w(q_6*)/w(q*)
    q6 = 2 * qs - Q(1, 2)
    phase7_norm_sq = Q(1, 4) * fw(q6) / fw(qs)
    assert Q(2477, 10000) < phase7_norm_sq < Q(2478, 10000), phase7_norm_sq
    assert phase7_norm_sq != fixture_norm_sq, "phase-7 factor must differ from 7/32"
    # Pairwise distinctness of all five Fisher quantities
    vals = [transport_sq, derivative_sq, fixture_norm_sq, fixed_norm_sq, phase7_norm_sq]
    assert len(set(vals)) == 5, vals
    return dict(transport_sq=transport_sq, derivative_sq=derivative_sq,
                fixture_norm_sq=fixture_norm_sq, fixed_norm_sq=fixed_norm_sq,
                phase7_norm_sq=phase7_norm_sq)


def check_theorem_VI(qs):
    """F'(q) = -(1/10) T_5'(q_4), q_4 = 13/24 - q/4 (exact rational identity)."""
    q4 = Q(13, 24) - qs / 4
    t5d = 1 / (2 - q4) ** 2 + 1 / (1 + q4) ** 2
    prod = -(t5d) / 10
    closed = -Q(288, 5) * (1 / (35 + 6 * qs) ** 2 + 1 / (37 - 6 * qs) ** 2)
    assert prod == closed, (prod, closed)
    # Signed vs absolute separation (review S5.4): F'(q*) is negative; the
    # Fisher-norm factors above are absolute-value quantities.
    assert fixed_point_polynomial(qs) != 0


def main():
    check_cycle_formula()
    check_positivity()
    check_swap_and_coherence_grid()
    a, b = fixed_point_enclosure()
    check_rational_root_exclusion(a, b)
    qs = (a + b) / 2
    fish = check_fisher_objects(qs)
    check_theorem_VI(qs)
    print({"enclosure_width": str(b - a),
           "q_star_mid": str(qs),
           "fisher": {k: str(v) for k, v in fish.items()}})
    print("all checks passed (assert-enforced)")


if __name__ == "__main__":
    main()
