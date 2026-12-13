#!/usr/bin/env python3
"""Independent checks for the binary semantic realization."""
from fractions import Fraction as Q
import json
from pathlib import Path
import sympy as sp

import verify_semantic_cycle as v

HERE = Path(__file__).resolve().parent


def fixed_point_of(F, a=v.LO, b=v.HI, steps=80):
    assert F(a) - a >= 0
    assert F(b) - b <= 0
    for _ in range(steps):
        m = (a + b) / 2
        if F(m) - m > 0:
            a = m
        else:
            b = m
    return a, b


def main():
    q = sp.symbols("q")
    poly = 360*q**3 - 300*q**2 - 14042*q + 6667
    roots = sp.nroots(poly, maxsteps=200)
    real_roots = [r for r in roots if abs(sp.im(r)) < sp.Float("1e-40")]
    roots_in_Z = [r for r in real_roots
                  if float(v.LO) <= float(sp.re(r)) <= float(v.HI)]
    assert len(roots_in_Z) == 1, roots
    lo = Q(558093919701164160581, 1180591620717411303424)
    hi = Q(2232375678804656642327, 4722366482869645213696)
    lo_r = sp.Rational(lo.numerator, lo.denominator)
    hi_r = sp.Rational(hi.numerator, hi.denominator)
    root = (sp.N(lo_r, 40) + sp.N(hi_r, 40)) / 2
    assert poly.subs(q, lo_r) * poly.subs(q, hi_r) < 0

    # Exact Kraus completeness for the depolarizing channel.
    Kstar = sp.Matrix([[1/sp.sqrt(2), 0], [0, 1/sp.sqrt(2)]])
    total = sp.simplify(Kstar.H * Kstar)
    for a in range(2):
        for b in range(2):
            K = sp.Matrix([[sp.Rational(1, 2) if r == a and c == b else 0
                            for c in range(2)] for r in range(2)])
            total += K.H * K
    assert sp.simplify(total - sp.eye(2)) == sp.zeros(2)

    # Perturbation bound |q* - q~| <= eps/(1-Lambda) = 8 eps/7.
    delta = Q(1, 1000)
    F = lambda x: v.cycle(x)
    Ft = lambda x: F(x) + delta
    f_lo, f_hi = F(v.LO), F(v.HI)
    assert f_hi <= f_lo
    assert v.LO <= f_hi + delta and f_lo + delta <= v.HI
    a, b = fixed_point_of(Ft)
    qstar_lo = Q(558093919701164160581, 1180591620717411303424)
    qstar_hi = Q(2232375678804656642327, 4722366482869645213696)
    qtilde = (a + b) / 2
    bound = Q(8, 7) * delta
    assert abs(qstar_lo - qtilde) <= bound
    assert abs(qstar_hi - qtilde) <= bound

    out = {
        "status": "PASS independent semantic-cycle checks",
        "fixed_point_polynomial": "360 q^3 - 300 q^2 - 14042 q + 6667",
        "fixed_point_root_approx": str(root),
        "enclosure": [str(lo), str(hi)],
        "kraus_completeness": "exact",
        "perturbation_delta": str(delta),
        "perturbation_bound": str(bound),
        "perturbed_fixed_point": str(qtilde),
    }
    (HERE / "semantic_cycle_checks.json").write_text(
        json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
