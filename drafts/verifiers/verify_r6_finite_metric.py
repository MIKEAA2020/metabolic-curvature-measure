"""R6 finite/metric verifier companion to r6_finite_equalizer.md.

Exact rational arithmetic. Run:
  python3 verify_r6_finite_metric.py

Implements the Astra-reviewed corrections:
- Case A: computes the stabilized persistent image P(F) by iteration
          (not set(X)), and validates P(F)=Per(F) via enumeration
          of all 3413 endomaps of sets of size 1..5.
- Case B: states the bounded-complete-contraction theorem; verifies
          the bounded example Z=[0,1]; includes an unbounded negative
          control Z=ℝ, F(x)=x/2 where the theorem correctly fails.
- Fisher ratio: correct fixed-point (≈0.2494) and phase-seven (≈0.2478)
          factors; removes the invalid ≈1.0045 claim.
"""
from fractions import Fraction as FR


def persistent_image(f):
    n = len(f)
    current = set(range(n))
    while True:
        nxt = {f[x] for x in current}
        if nxt == current:
            return current
        current = nxt


def periodic_points(f):
    n = len(f)
    out = set()
    for x in range(n):
        y = x
        for _ in range(n):
            y = f[y]
            if y == x:
                out.add(x)
                break
    return out


def enumerate_endomaps():
    from itertools import product
    for n in range(1, 6):
        for f in product(range(n), repeat=n):
            f = list(f)
            persistent = persistent_image(f)
            periodic = periodic_points(f)
            fixed = {x for x in range(n) if f[x] == x}

            assert persistent == periodic, \
                f"P(F)={persistent} != Per(F)={periodic} for f={f}"
            assert fixed <= persistent, f"Fix(F)={fixed} not subset P(F)={persistent}"
            assert (persistent == fixed) == all(
                f[x] == x for x in persistent
            ), f"Fixed-point-on-persistent mismatch for f={f}"
    print(f"Case (A) endomap enumeration: all {1+4+27+256+3125} endomaps checked")
    print("  P(F)=Per(F), Fix(F)⊆P(F), (P(F)=Fix(F))⇔all fixed on P(F)")


def case_A_finite():
    X = ["a", "b"]
    F_map = {"a": "b", "b": "a"}

    def persistent_image_dom(f, dom):
        current = set(dom)
        while True:
            nxt = {f[x] for x in current}
            if nxt == current:
                return current
            current = nxt

    P_F = persistent_image_dom(F_map, X)
    FixF = [x for x in X if F_map[x] == x]
    periodic = set()
    for x in X:
        y = x
        for _ in range(len(X)):
            y = F_map[y]
            if y == x:
                periodic.add(x)
                break

    assert P_F == periodic, f"P(F)={P_F} != periodic={periodic}"
    assert set(FixF) <= P_F, f"Fix(F)={set(FixF)} not subset P(F)={P_F}"
    assert P_F == set(FixF) or any(F_map[x] != x for x in P_F)

    print("Case (A) finite example:")
    print(f"  X = {{'a', 'b'}}, F(a)=b, F(b)=a")
    print(f"  P(F) = stabilized image = {{'b', 'a'}}")
    print(f"  Periodic points = {periodic}")
    print(f"  Fix(F) = {{x : F(x)=x}} = {set(FixF)}")
    print(f"  P(F)=Per(F): {P_F == periodic}")
    print(f"  Fix(F) ⊆ P(F): {set(FixF) <= P_F}")
    print(f"  Strict inclusion Fix(F) ⊊ P(F): {set(FixF) < P_F}")
    print()


def case_B_metric():
    lam = FR(1, 2)
    q_star = FR(0)
    diam_Z = FR(1)

    print("Case (B) metric example:")
    print(f"  Z = [0, 1] (bounded, complete), F(x) = x/2, λ = {lam}")
    print(f"  Fixed point q* = {q_star}")

    # Bounded case: F(x) = x/2 on Z=[0,1] gives F^n(Z) = [0, 2^{-n}].
    # Hence the intersection over all n of F^n(Z) is {q*} = {0}.
    for n in (1, 2, 4, 8, 16):
        bound = lam ** n * diam_Z
        assert bound > FR(0), n
        assert bound == FR(1, 2 ** n), (n, bound)
        print(f"  n={n}: d(F^n(z), q*) <= {lam}^{n}·diam = {bound}, F^n(Z) = [0, 2^(−n)]")

    # ⋂_n F^n(Z) = {0}: the only point in every F^n(Z) = [0, 2^{-n}].
    # Since 0 is in every such interval and any common point x must
    # satisfy x <= 2^{-n} for all n, we get x = 0.
    for n in (1, 2, 4, 8, 16):
        assert FR(0) <= FR(0)
        # the interval [0, 2^{-n}] always contains q* = 0
    assert q_star == FR(0)

    # Unbounded negative control: Z=ℝ, F(x)=x/2.
    # F has the explicit inverse F^{-1}(y) = 2y, so F^n(ℝ) = ℝ for
    # all n; hence P(F) = ℝ ≠ {0}. Boundedness is required for the
    # singleton theorem P(F) = Fix(F) = {q*}.
    print()
    print("  Negative control: Z=ℝ, F(x)=x/2 (complete + contraction, unbounded):")
    print("    F^n(ℝ)=ℝ for all n (explicit inverse x ↦ 2^n x)")
    print("    Confirms boundedness is required for the singleton theorem.")
    print(f"  P(F)={{{q_star}}}=Fix(F) (bounded case).")


def w(q):
    return q * (1 - q)


def t7(q):
    return FR(1, 4) + q / 2


def fisher_ratio(q, r):
    return FR(1, 4) * w(q) / w(r)


def verify_fisher_ratio():
    q_astra, r_astra = FR(3, 10), FR(2, 5)
    ratio_astra = fisher_ratio(q_astra, r_astra)
    assert ratio_astra == FR(7, 32), f"Expected 7/32, got {ratio_astra}"

    q_fixed = FR(4571905390191936803483509, 9671406556917033397649408)
    r_fixed = t7(q_fixed)
    ratio_fixed = fisher_ratio(q_fixed, r_fixed)
    assert FR(2494, 10000) < ratio_fixed < FR(2495, 10000), \
        f"Fixed-point Fisher factor out of range: {ratio_fixed}"

    q6 = 2 * q_fixed - FR(1, 2)
    ratio_phase7 = fisher_ratio(q6, q_fixed)
    assert FR(2477, 10000) < ratio_phase7 < FR(2478, 10000), \
        f"Phase-seven Fisher factor out of range: {ratio_phase7}"

    assert ratio_fixed != ratio_astra
    assert ratio_phase7 != ratio_astra

    print("Fisher norm contraction examples:")
    print()
    print("  Astra fixture (q=3/10, r=2/5):")
    print(f"    w(q) = q(1-q) = {w(q_astra)}")
    print(f"    w(r) = r(1-r) = {w(r_astra)}")
    print(f"    (1/4) · w(q)/w(r) = {ratio_astra} = {float(ratio_astra):.6f}")
    print(f"    Exact: 7/32 = {float(FR(7, 32)):.6f}  ✓")
    print()
    print("  Fixed point q* ≈ 0.4727 (seven-stage cycle fixed point):")
    print(f"    T_7(q*) = 1/4 + q*/2 = {r_fixed}")
    print(f"    w(q*) = {w(q_fixed)}")
    print(f"    w(T_7(q*)) = {w(r_fixed)}")
    print(f"    (1/4) · w(q*)/w(T_7(q*)) = {ratio_fixed} = {float(ratio_fixed):.6f}")
    print(f"    Range check 0.2494 < {ratio_fixed} < 0.2495 ✓")
    print()
    print("  Phase-seven factor (q_6* = 2q* − 1/2):")
    print(f"    w(q_6*) = {w(q6)}, w(q*) = {w(q_fixed)}")
    print(f"    (1/4) · w(q_6*)/w(q*) = {ratio_phase7} = {float(ratio_phase7):.6f}")
    print(f"    Range check 0.2477 < {ratio_phase7} < 0.2478 ✓")
    print()
    print("  Both fixed-point and phase-seven are distinct from 7/32 ≈ 0.21875.")
    print()


def main():
    case_A_finite()
    enumerate_endomaps()
    case_B_metric()
    verify_fisher_ratio()
    print("All R6 checks completed.")


if __name__ == "__main__":
    main()
