#!/usr/bin/env python3
"""Native-interface checks: RAF pruning, IFS branches, symmetry, BA."""
from fractions import Fraction as Q
import json
from pathlib import Path
import sympy as sp

import verify_semantic_cycle as v

HERE = Path(__file__).resolve().parent

FOOD = {"f"}
REACTIONS = {
    "r1": {"substrates": {"f"}, "catalysts": {"f"}, "products": {"a"}},
    "r2": {"substrates": {"a"}, "catalysts": {"a"}, "products": {"b"}},
    "r3": {"substrates": {"b"}, "catalysts": {"c"}, "products": {"c"}},
}


def closure(S):
    available = set(FOOD)
    changed = True
    while changed:
        changed = False
        for rid in S:
            r = REACTIONS[rid]
            if r["products"] <= available:
                continue
            if r["substrates"] <= available and r["catalysts"] & available:
                available |= r["products"]
                changed = True
    return available


def prune(S):
    S = set(S)
    while True:
        available = closure(S)
        keep = {rid for rid in S
                if REACTIONS[rid]["substrates"] <= available
                and REACTIONS[rid]["catalysts"] & available}
        if keep == S:
            return S
        S = keep
def raf_checks():
    assert prune(set()) == set()
    assert prune({"r1", "r2"}) == {"r1", "r2"}
    assert prune({"r1", "r2", "r3"}) == {"r1", "r2"}
    assert prune({"r1", "r3"}) == {"r1"}
    return {
        "empty_fixed": True,
        "certified_closure": ["r1", "r2"],
        "pruned_outside_support": sorted(set(REACTIONS) - prune(set(REACTIONS))),
    }


def ifs_checks():
    out = []
    for q in (v.LO, Q(1, 4), Q(1, 2), Q(3, 4), v.HI):
        # Mean semiconjugacy for the two affine branch maps.
        mean_image = Q(1, 3) * (q / 2) + Q(2, 3) * ((1 + q) / 2)
        assert mean_image == v.t3(q)
        # Branch-history joint on (incoming state, branch), mean outgoing.
        joint = []
        for x, px in zip((0, 1), v.law(q)):
            for branch, pb in ((0, Q(1, 3)), (1, Q(2, 3))):
                z = q / 2 if branch == 0 else (1 + q) / 2
                joint.append((x, branch, z, px * pb))
        assert sum(w for _, _, _, w in joint) == 1
        mean_z = sum(z * w for _, _, z, w in joint)
        assert mean_z == v.t3(q)
        # Conditional channel realization and posterior normalization.
        p = v.law(q)
        K = v.K3
        r = v.marginal(K, p)
        assert r == v.law(v.t3(q))
        B = v.posterior(p, K, r)
        assert not isinstance(B, str)
        out.append({"q": str(q), "mean_image": str(mean_image),
                    "channel_output": str(r[1])})
    return out


def noether_checks():
    q, t, a, b = sp.symbols("q t a b", real=True)
    X = sp.Matrix([[0, 1], [1, 0]])
    I = sp.eye(2)
    U = sp.cos(t) * I - sp.I * sp.sin(t) * X
    rho = sp.diag(1 - q, q)
    Uhalf = sp.simplify(U.subs(t, sp.pi / 2))
    assert sp.simplify(Uhalf + sp.I * X) == sp.zeros(2)
    swapped = sp.simplify(Uhalf * rho * Uhalf.H)
    assert sp.simplify(swapped - sp.diag(q, 1 - q)) == sp.zeros(2)
    A = a * I + b * X
    assert sp.simplify(U.H * A * U - A) == sp.zeros(2)
    conserved = sp.simplify(sp.trace(A * U * rho * U.H) - sp.trace(A * rho))
    assert sp.simplify(conserved) == 0
    return {"swap_at_pi_over_2": True, "conserved_algebra": "aI+bX"}


def ba_derivative_checks():
    q = sp.symbols("q", real=True)
    T = (q / (2 - q) + 2 * q / (1 + q)) / 2
    deriv = sp.simplify(sp.diff(T, q))
    expected = 1 / (2 - q)**2 + 1 / (1 + q)**2
    assert sp.simplify(deriv - expected) == 0
    numer = sp.factor(sp.together(sp.diff(expected, q)).as_numer_denom()[0])
    assert sp.simplify(numer - 2 * (2*q - 1) * (q**2 - q + 7)) == 0
    assert sp.simplify(expected.subs(q, 0) - sp.Rational(5, 4)) == 0
    assert sp.simplify(expected.subs(q, 1) - sp.Rational(5, 4)) == 0
    return {"derivative": str(expected), "endpoint_max": "5/4"}


def main():
    out = {
        "status": "PASS native interface checks",
        "raf": raf_checks(),
        "ifs_samples": ifs_checks(),
        "noether": noether_checks(),
        "ba": ba_derivative_checks(),
    }
    (HERE / "native_interface_results.json").write_text(
        json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
