#!/usr/bin/env python3
"""Exact checks for the synthetic precursor-repair dynamic closure."""
import json
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
P, A, B, C = sp.symbols("P A B C", positive=True)
u = sp.Integer(3)
v = sp.Matrix([P * C, P * A, P * B])
# N columns for R_A, R_B, R_C; degradation and food are separate.
N = sp.Matrix([[-1, -1, -1], [1, 0, 0], [0, 1, 0], [0, 0, 1]])
D = sp.diag(0, 1, 1, 1)
food = sp.Matrix([3, 0, 0, 0])
state = sp.Matrix([P, A, B, C])
x_star = sp.Matrix([1, 1, 1, 1])
v_star = sp.Matrix([1, 1, 1])
residual = N * v_star - D * x_star + food
rates_at_star = sp.Matrix([v[0].subs({P: 1, A: 1, B: 1, C: 1}),
                           v[1].subs({P: 1, A: 1, B: 1, C: 1}),
                           v[2].subs({P: 1, A: 1, B: 1, C: 1})])
assert rates_at_star == v_star
assert list(residual) == [0, 0, 0, 0]
assert all(x_star[i] > sp.Rational(1, 2) for i in (1, 2, 3))
f = sp.Matrix([u - P * (A + B + C), P * C - A, P * A - B, P * B - C])
assert all(sp.simplify(z) == 0 for z in f - (N * v - D * state + food))
J = f.jacobian(sp.Matrix([P, A, B, C]))
J0 = J.subs({P: 1, A: 1, B: 1, C: 1})
char = sp.factor(J0.charpoly().as_expr())
eigs = J0.eigenvals()
assert char == (sp.Symbol("lambda")**2 + 3 * sp.Symbol("lambda") + 3)**2
assert all(sp.re(e) < 0 for e in eigs)

out = {
    "status": "PASS",
    "steady_state": {"P": 1, "A": 1, "B": 1, "C": 1},
    "flux": {"v_A": 1, "v_B": 1, "v_C": 1},
    "food": 3,
    "balance_residual": [str(r) for r in residual],
    "jacobian": [[str(J0[i, j]) for j in range(4)] for i in range(4)],
    "characteristic_polynomial": str(char),
    "eigenvalues": {str(k): v for k, v in eigs.items()},
    "essential_threshold": "1/2",
    "maintenance_cycle": "C -> A -> B -> C",
    "biological": False,
    "note": "Synthetic template only; not measured biological kinetics.",
}
(HERE / "verified_synthetic_closure.json").write_text(json.dumps(out, indent=2) + "\n")
print("PASS exact dynamic realization, balance, threshold, charpoly")
print("eigenvalues", eigs)
