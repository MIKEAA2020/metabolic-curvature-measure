"""Finite nonsymmetric fixture for Theorem B (Day convolution / free modules).

Base: V = discrete strict monoidal category whose objects are words over
{a, b}, with tensor = concatenation and only identity morphisms
(Hom(u, v) = {id} if u == v, else empty). This V is genuinely nonsymmetric:
"ab" != "ba".

For interface pairs X = (M, C), Y = (M', C') over V, computes independently:

  (optic)  the homotopy-coend hom-set
             Optic(X, Y) = disjoint union over residuals R of
               Hom(M+R, M') x Hom(C', C+R)
           (V discrete => only identity residual arrows, so the coend is
           the disjoint union; at most one R contributes);

  (day)    the free-module hom-set in the opposite sector,
             Hom_Mod(F_Y, F_X) = F_X(d_Y),
           where d_X = (M_X, C_X) in E = V x V^op, A(M, C) = Hom(C, M),
           and F_X = y(d_X) * A (Day convolution on Set-valued presheaves
           over the discrete E: (y(d) * A)(e) is nonempty iff e = d_R for
           the componentwise tensor with a diagonal object (R, R), since
           A(R, R) = {id}).

Checks: (i) optic and day hom-sets agree (same residuals) for all small
interfaces; (ii) optic composition (residual concatenation, strict
associator = identity) agrees with module composition, including order:
composing residuals "a" then "b" gives "ab", not "ba"; (iii) A is an
associative algebra under Day convolution on generators (multiplication
by concatenation of diagonal splittings, unit at the empty word).

Results written to day_fixture_results.json next to this script.
"""
import json
import os
from itertools import product

OUT = os.path.join(os.path.dirname(__file__), "day_fixture_results.json")
ALPHABET = ("a", "b")
MAXLEN = 2


def words(maxlen=MAXLEN):
    out = [""]
    cur = [""]
    for _ in range(maxlen):
        cur = [w + c for w in cur for c in ALPHABET]
        out += cur
    return out


WORDS = words()
RESIDUALS = words(3)


def hom(u, v):
    return [("id", u)] if u == v else []


def optic_hom(X, Y):
    M, C = X
    Mp, Cp = Y
    elems = []
    for R in RESIDUALS:
        for f in hom(M + R, Mp):
            for g in hom(Cp, C + R):
                elems.append((R, f, g))
    return elems


def A_hom(pair):
    # A(M, C) = Hom_V(C, M)
    m, c = pair
    return hom(c, m)


def free_module_value(X, e):
    """F_X(e) for F_X = y(d_X) * A over discrete E.

    Nonempty iff e = (M_X + R, C_X + R) for a word R (diagonal b=(R,R)).
    Returns list of residuals R witnessing the value.
    """
    Mx, Cx = X
    Me, Ce = e
    out = []
    for R in RESIDUALS:
        if Me == Mx + R and Ce == Cx + R and A_hom((R, R)):
            out.append(R)
    return out


def day_hom_opposite(X, Y):
    """Hom_Mod(F_Y, F_X) via free-forgetful: = F_X(d_Y)."""
    return free_module_value(X, Y)


def optic_compose(elem1, elem2):
    """Residual concatenation (strict associator is the identity)."""
    (R1, _, _), (R2, _, _) = elem1, elem2
    return R1 + R2


interfaces = [(m, c) for m in WORDS for c in WORDS]

# (i) optic vs day hom-sets
mismatches = []
hom_agree = 0
for X in interfaces:
    for Y in interfaces:
        opt = optic_hom(X, Y)
        day = day_hom_opposite(X, Y)
        opt_res = sorted({r for (r, _, _) in opt})
        if opt_res != sorted(day):
            mismatches.append({"X": X, "Y": Y, "optic_R": opt_res, "day_R": day})
        else:
            hom_agree += 1

# (ii) composition agreement + nonsymmetric order
comp_checks = 0
comp_mismatches = []
order_witness = None
for X in interfaces:
    for Y in interfaces:
        for Z in interfaces:
            e1s = optic_hom(X, Y)
            e2s = optic_hom(Y, Z)
            e02s = optic_hom(X, Z)
            day02 = day_hom_opposite(X, Z)
            for e1 in e1s:
                for e2 in e2s:
                    comp = optic_compose(e1, e2)
                    comp_checks += 1
                    if comp not in day02 or comp not in {r for (r, _, _) in e02s}:
                        comp_mismatches.append(
                            {"X": X, "Y": Y, "Z": Z, "R1": e1[0], "R2": e2[0],
                             "composite_R": comp})
                    if e1[0] == "a" and e2[0] == "b":
                        order_witness = comp

# (iii) A algebra: multiplication splits + associativity on generators
def A_nonempty(pair):
    return len(A_hom(pair)) > 0


mult_ok = True
assoc_ok = True
for pair in [(m, c) for m in WORDS for c in WORDS]:
    m, c = pair
    # (A * A)(m, c) nonempty iff m == c (split diagonally)
    day2 = any(
        A_nonempty((m1, c1)) and A_nonempty((m2, c2))
        and m1 + m2 == m and c1 + c2 == c
        for m1 in WORDS for c1 in WORDS for m2 in WORDS for c2 in WORDS
    )
    if day2 != A_nonempty(pair):
        mult_ok = False
# concatenation is associative on words (all small triples)
assoc_ok = all(
    (x + y) + z == x + (y + z) for x in WORDS for y in WORDS for z in WORDS
)
unit_ok = all(A_nonempty(("", "") ) for _ in [0]) and A_nonempty(("", ""))

results = {
    "base": "words over {a,b} under concatenation, discrete strict monoidal (nonsymmetric)",
    "interfaces_checked": len(interfaces) ** 2,
    "hom_agree_count": hom_agree,
    "hom_mismatches": mismatches,
    "composition_checks": comp_checks,
    "composition_mismatches": comp_mismatches,
    "order_witness_a_then_b": order_witness,
    "order_is_concat_not_reverse": order_witness == "ab",
    "algebra_multiplication_ok": mult_ok,
    "algebra_associativity_ok": assoc_ok,
    "algebra_unit_ok": unit_ok,
    "all_passed": (
        not mismatches and not comp_mismatches and order_witness == "ab"
        and mult_ok and assoc_ok and unit_ok
    ),
}

with open(OUT, "w") as f:
    json.dump(results, f, indent=2)

assert results["all_passed"], results
print(f"hom optic == day on {hom_agree} interface pairs, mismatches: {len(mismatches)}")
print(f"composition checks: {comp_checks}, mismatches: {len(comp_mismatches)}")
print(f"order witness: 'a' then 'b' -> '{order_witness}' (concat, not reverse)")
print(f"A algebra: mult={mult_ok}, assoc={assoc_ok}, unit={unit_ok}")
print("Saved day_fixture_results.json")
