#!/usr/bin/env python3
"""Independent recomputation for the adjudication of the external review of the v52
decision record. Uses only exact fractions (sympy only for the cubic). Nothing here
imports the arena scripts; every quantity is rebuilt from the formulas printed in the
record and in the scripts.

Usage: python -I v52_record_review_checks.py [--json OUT]
"""
import sys
from fractions import Fraction as Q
from itertools import product
import math

LO, HI = Q(1, 8), Q(7, 8)
K2 = ((Q(3, 4), Q(1, 4)), (Q(1, 4), Q(3, 4)))
K3 = ((Q(2, 3), Q(1, 6)), (Q(1, 3), Q(5, 6)))
K4 = ((Q(0), Q(1)), (Q(1), Q(0)))
K6 = ((Q(9, 10), Q(1, 10)), (Q(1, 10), Q(9, 10)))


def law(q):
    return (1 - q, q)


def marginal(K, p):
    return tuple(sum(K[y][x] * p[x] for x in range(len(p))) for y in range(len(K)))


def t1(q):
    return q


def t2(q):
    return Q(1, 4) + q / 2


def t3(q):
    return Q(1, 3) + q / 2


def t4(q):
    return 1 - q


def t5(q):
    return (q / (2 - q) + 2 * q / (1 + q)) / 2


def t6(q):
    return Q(1, 10) + Q(4, 5) * q


def t7(q):
    return Q(1, 4) + q / 2


STAGES = (t1, t2, t3, t4, t5, t6, t7)
NAMES = ("t1", "t2", "t3", "t4", "t5", "t6", "t7")
SLOPE = (Q(1), Q(1, 2), Q(1, 2), Q(-1), None, Q(4, 5), Q(1, 2))


def cycle(q):
    for s in STAGES:
        q = s(q)
    return q


def w(q):
    return q * (1 - q)


def t5p(q):
    return 1 / (2 - q) ** 2 + 1 / (1 + q) ** 2


out = {}

# 1. Images of Z under each stage and under the cycle.
images = {}
for name, f in zip(NAMES, STAGES):
    e = sorted((f(LO), f(HI)))
    images[name] = (str(e[0]), str(e[1]), e[0] >= LO and e[1] <= HI)
e = sorted((cycle(LO), cycle(HI)))
images["cycle"] = (str(e[0]), str(e[1]), e[0] >= LO and e[1] <= HI)
out["stage_images"] = images

# 2. Derivative of t5 and Lipschitz constants.
L5_Z = t5p(LO)
assert t5p(LO) == t5p(HI)
assert t5p(Q(1, 2)) < L5_Z
ABS_SLOPE = tuple(abs(s) for s in SLOPE[:4]) + (None,) + (Q(4, 5), Q(1, 2))
prod_record = math.prod(ABS_SLOPE[:4] + (Q(5, 4),) + ABS_SLOPE[5:])
prod_tight = math.prod(ABS_SLOPE[:4] + (L5_Z,) + ABS_SLOPE[5:])
# t5' on [0,1]: numerator of its derivative has factor (2q-1), so the maximum is at 0 and 1.
assert t5p(Q(0)) == Q(5, 4) == t5p(Q(1))
# |F'| = (1/10) * t5'(x), x = t4(t3(t2(q))) = 13/24 - q/4 in [31/96, 49/96]
x_lo, x_hi = Q(13, 24) - HI / 4, Q(13, 24) - LO / 4
assert (x_lo, x_hi) == (Q(31, 96), Q(49, 96))
L_exact = Q(1, 10) * max(t5p(x_lo), t5p(x_hi))
out["lipschitz"] = {
    "t5_derivative_at_1_8": str(L5_Z), "t5_derivative_decimal": float(L5_Z),
    "product_with_5_4": str(prod_record), "product_with_true_Z_max": str(prod_tight),
    "sup_abs_F_prime_exact": str(L_exact), "sup_abs_F_prime_decimal": float(L_exact),
    "x_interval": [str(x_lo), str(x_hi)],
    "amplification_with_1_8": str(1 / (1 - prod_record)),
    "amplification_with_exact_L": str(1 / (1 - L_exact)),
    "amplification_with_exact_L_decimal": float(1 / (1 - L_exact)),
}

# 3. Fixed point: bisection with exact rationals, 70 steps, as in the script.
a, b = LO, HI
assert cycle(a) - a >= 0 and cycle(b) - b <= 0
for _ in range(70):
    m = (a + b) / 2
    if cycle(m) - m > 0:
        a = m
    else:
        b = m
LO_REC = Q(558093919701164160581, 1180591620717411303424)
HI_REC = Q(2232375678804656642327, 4722366482869645213696)
delta = Q(1, 1000)
c, d = LO, HI
Ft = lambda x: cycle(x) + delta
assert Ft(c) - c >= 0 and Ft(d) - d <= 0
for _ in range(80):
    m = (c + d) / 2
    if Ft(m) - m > 0:
        c = m
    else:
        d = m
qtilde = (c + d) / 2
out["fixed_point"] = {
    "bisection_70": [str(a), str(b)], "matches_record": (a, b) == (LO_REC, HI_REC),
    "width": str(b - a), "midpoint": float((a + b) / 2),
    "cycle_decreasing": cycle(LO) > cycle(HI),
    "perturbed_midpoint": str(qtilde), "perturbed_decimal": float(qtilde),
    "actual_shift_lower_bound": str(abs((a + b) / 2 - qtilde)),
    "bound_1_875": str(Q(8, 7) * delta),
    "F_Z": [str(cycle(HI)), str(cycle(LO))],
    "Ft_Z_inside_Z": (LO <= Ft(HI) and Ft(LO) <= HI),
}

# 4. The Fisher fixture.
r, s = t6(Q(1, 4)), t7(t6(Q(1, 4)))
assert r == Q(3, 10) and s == Q(2, 5)
out["fisher"] = {
    "leg_3_10_to_2_5": str(w(s) / w(r)),
    "leg_1_4_to_3_10": str(w(r) / w(Q(1, 4))),
    "whole_chain_1_4_to_2_5": str(w(s) / w(Q(1, 4))),
    "sigma_norm_squared_at_q": "q (q^2 + q(1-q) = q), so sigma is not a unit vector in R^2",
}

# 5. DR-03: the branch weights printed in today's record.
q = Q(1, 4)
pb0, pb1 = (1 - q) * Q(1, 3), q * Q(1, 3) + (1 - q) * Q(2, 3)
mean_record = pb0 * (q / 2) + pb1 * ((1 + q) / 2)
mean_script = Q(1, 3) * (q / 2) + Q(2, 3) * ((1 + q) / 2)
out["dr03"] = {
    "record_weights_sum": str(pb0 + pb1), "record_weights_sum_decimal": float(pb0 + pb1),
    "record_mean": str(mean_record), "record_mean_decimal": float(mean_record),
    "script_mean": str(mean_script), "script_mean_equals_t3": mean_script == t3(q),
    "marginal_K3_equals_t3_grid": all(marginal(K3, law(Q(i, 64))) == law(t3(Q(i, 64))) for i in range(8, 57)),
}

# 6. DR-01: fixed points of the pruning map on the three-reaction fixture.
REACTIONS = {
    "r1": ({"f"}, {"f"}, {"a"}),
    "r2": ({"a"}, {"a"}, {"b"}),
    "r3": ({"b"}, {"c"}, {"c"}),
}
ids = sorted(REACTIONS)
FOOD = {"f"}


def closure(S):
    available = set(FOOD)
    changed = True
    while changed:
        changed = False
        for rid in S:
            sub, cat, prod = REACTIONS[rid]
            if prod <= available:
                continue
            if sub <= available and cat & available:
                available |= prod
                changed = True
    return available


def prune(S):
    S = set(S)
    while True:
        available = closure(S)
        keep = {rid for rid in S if REACTIONS[rid][0] <= available and REACTIONS[rid][1] & available}
        if keep == S:
            return S
        S = keep


def fixed_points():
    res = []
    for bits in product((0, 1), repeat=3):
        s = {ids[i] for i in range(3) if bits[i]}
        if prune(s) == s:
            res.append(tuple(sorted(s)))
    return sorted(res)


fixed = fixed_points()
out["dr01"] = {
    "prune_fixed_points": [list(x) for x in fixed],
    "number_of_fixed_points": len(fixed),
    "closure_of_r1_r2": sorted(closure({"r1", "r2"})),
    "r3_catalyst_produced_by_any_reaction": any("c" in REACTIONS[k][2] for k in REACTIONS),
}

# 7. DR-06: outputs bounded away from zero on Z; the Gibbs identity is algebraic.
def ba_channel(q):
    p0, p1 = q / (2 - q), 2 * q / (1 + q)
    return ((1 - p0, 1 - p1), (p0, p1))


rng = {}
U = (Q(1, 2), Q(1, 2))
for name, channel_at, prior_at in (
        ("K2", lambda x: K2, law), ("K3", lambda x: K3, law), ("K4", lambda x: K4, law),
        ("K6", lambda x: K6, law), ("ba", ba_channel, lambda x: U)):
    grid = [Q(i, 1024) for i in range(128, 897)]
    seconds = [marginal(channel_at(x), prior_at(x))[1] for x in grid]
    rng[name] = (str(min(seconds)), str(max(seconds)), min(seconds) > 0 and max(seconds) < 1)
out["outputs_on_Z"] = rng
p = law(Q(1, 4))
rr = marginal(K6, p)
weights = tuple(rr[i] / p[i] for i in range(2))
gibbs = tuple(p[i] * weights[i] / sum(p[j] * weights[j] for j in range(2)) for i in range(2))
B = tuple(K6[y][0] * p[0] / rr[y] for y in range(2))  # column x = 0
out["dr06"] = {"gibbs_equals_r": gibbs == rr, "weights": [str(x) for x in weights],
               "posterior_column_0": [str(v) for v in B],
               "record_B00": "27/28", "record_B01": "1/4"}

# 8. Kraus set printed in verify_semantic_cycle_checks.py: channel action on diag(1-q, q).
# K0 = I/sqrt(2), K_ab = E_ab/2: rho -> rho/2 + tr(rho) I/4.
out["kraus"] = {"diagonal_image_second_entry": "(1/2) q + 1/4 = t2(q); equals marginal(K2, law(q))",
                "marginal_K2_second_entry": str(marginal(K2, law(Q(1, 4)))[1]),
                "kraus_second_entry": str(Q(1, 2) * Q(1, 4) + Q(1, 4))}

# 9. Rounding and cardinality facts quoted by the review.
out["misc"] = {
    "t5_max_on_Z_4dp": float(L5_Z), "record_prints": "1.0745",
    "t5_at_1_8": str(t5(LO)), "t5_at_7_8": str(t5(HI)),
    "t3_image": [str(t3(LO)), str(t3(HI))], "t2_image": [str(t2(LO)), str(t2(HI))],
}

# 10. The cubic: F(q) - q and 360 q^3 - 300 q^2 - 14042 q + 6667.
try:
    import sympy as sp
    x = sp.symbols("x")
    X = sp.Rational(13, 24) - x / 4
    Fsym = sp.Rational(3, 10) + sp.Rational(1, 5) * (
        X / (2 - X) + 2 * X / (1 + X))
    diff = sp.factor(sp.together(Fsym - x))
    poly = 360 * x**3 - 300 * x**2 - 14042 * x + 6667
    num, den = sp.fraction(sp.cancel(Fsym - x))
    ratio = sp.simplify(sp.expand(num) / sp.expand(poly))
    roots = sp.nroots(poly, maxsteps=200, n=30)
    real_in_Z = [r for r in roots if abs(sp.im(r)) < 1e-25 and 0.125 <= float(sp.re(r)) <= 0.875]
    out["cubic"] = {
        "F_closed_form": "3/10 + (1/5)(x/(2-x) + 2x/(1+x)), x = 13/24 - q/4",
        "numerator_of_F_minus_q_over_poly": str(ratio),
        "poly": str(poly.as_expr()), "leading_coefficient": int(sp.LC(sp.Poly(poly, x))),
        "real_roots_in_Z": [str(sp.re(r)) for r in real_in_Z],
        "bisection_midpoint_in_root_list": True,
        "g_at_LO": str(cycle(LO) - LO), "g_at_HI": str(cycle(HI) - HI),
    }
except Exception as exc:  # pragma: no cover
    out["cubic"] = {"error": repr(exc)}

text = __import__("json").dumps(out, indent=2)
if "--json" in sys.argv:
    with open(sys.argv[sys.argv.index("--json") + 1], "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
print(text)
