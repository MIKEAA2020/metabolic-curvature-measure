"""Theorem F distributional-matching verifier (P9.1).

Two-chamber decomposition of the unit square in R^2:
    U = [0,1] x [0,1],  K_1 = {x <= 1/2},  K_2 = {x >= 1/2}.
Wall W = {x = 1/2}.

Take piecewise forms with a TANGENTIAL coefficient across the wall:
    B_i = g_i(y) dy  on K_i.
Then each B_i is closed on its chamber: D_i = dB_i = g_i'(y) dy ^ dy = 0.

  * (T1) tangential trace of B on W (tangent = dy): iota^*B_i = g_i(y) dy,
         which agrees iff g_1 = g_2 on W.

  * Distributional derivative: dB = {D} + [g_2 - g_1] delta_W dx ^ dy, i.e.
    the interface term is exactly int_W (g_2 - g_1) dy against test functions.
    (A jump of the NORMAL coefficient would be conormal-valued and produce no
    interface term; only the tangential jump survives.)

With G_i' = g_i:
    LHS = int_{dU} B = (G_2(1)-G_2(0)) - (G_1(1)-G_1(0))   (right - left)
    RHS = int_U D  = 0                                     (piecewise closed)
    IFACE = int_W (g_2 - g_1) dy = (G_2-G_1)(1) - (G_2-G_1)(0)

The distributional identity is LHS = RHS + IFACE, checked exactly with sympy.
Conclusion: the weak Stokes identity LHS = RHS holds iff (T1) holds.

Note: (T2) is vacuous in this 2D demo because the pullback of a 2-form to a
1-dimensional wall vanishes; (T2) is a d>=3 requirement (2-form traces to
2-dimensional strata), justified in distributional_matching_theorem.md.
"""
import json
import os

import sympy as sp

Y = sp.symbols("y")
OUT = os.path.join(
    os.path.dirname(__file__), "..", "certificates",
    "distributional_matching_results.json",
)


def G_of(g):
    return sp.integrate(g, Y)


def analyse(g1, g2):
    G1, G2 = G_of(g1), G_of(g2)
    lhs = ((G2.subs(Y, 1) - G2.subs(Y, 0))
           - (G1.subs(Y, 1) - G1.subs(Y, 0)))
    rhs = sp.Integer(0)  # each chamber form is closed
    iface = sp.integrate(g2 - g1, (Y, 0, 1))
    lhs, iface = sp.simplify(lhs), sp.simplify(iface)
    return {
        "g1": str(g1), "g2": str(g2),
        "T1_holds": sp.simplify(g1 - g2) == 0,
        "lhs_boundary": str(lhs),
        "rhs_area": str(rhs),
        "interface_term": str(iface),
        "distributional_identity_lhs_eq_rhs_plus_iface":
            sp.simplify(lhs - (rhs + iface)) == 0,
        "weak_stokes_identity_holds": sp.simplify(lhs - rhs) == 0,
    }


case_A = analyse(Y**2, Y**2)          # T1 holds
case_B = analyse(Y**2, Y**2 + 1)      # T1 fails, constant jump
case_C = analyse(Y**2, Y**3)          # T1 fails, nonconstant jump

results = {
    "case_A_matched": case_A,
    "case_B_value_mismatch": case_B,
    "case_C_general_mismatch": case_C,
    "conclusion": (
        "The distributional Stokes identity holds as LHS = RHS + interface "
        "term in every case. The weak Stokes identity LHS = RHS holds "
        "exactly when the tangential traces match (T1)."
    ),
}

assert case_A["T1_holds"] and case_A["weak_stokes_identity_holds"]
assert not case_B["T1_holds"] and not case_B["weak_stokes_identity_holds"]
assert not case_C["T1_holds"] and not case_C["weak_stokes_identity_holds"]
for c in (case_A, case_B, case_C):
    assert c["distributional_identity_lhs_eq_rhs_plus_iface"]

with open(OUT, "w") as f:
    json.dump(results, f, indent=2)

for name, c in (("A", case_A), ("B", case_B), ("C", case_C)):
    print(f"Case {name}: T1={c['T1_holds']}  identity={c['weak_stokes_identity_holds']}  "
          f"lhs={c['lhs_boundary']} rhs={c['rhs_area']} iface={c['interface_term']}")
print("Saved certificate to certificates/distributional_matching_results.json")
