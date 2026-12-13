#!/usr/bin/env python3
"""Symbolic checks for the synthetic global-stability theorem."""
import json
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
P, S = sp.symbols("P S", positive=True)
A, B, C = sp.symbols("A B C")
V = P - 1 - sp.log(P) + S - 3 - 3 * sp.log(S / 3)
dV = sp.simplify((1 - 1/P) * (3 - P*S) + (1 - 3/S) * (P - 1) * S)
assert sp.simplify(dV + 3 * (P - 1)**2 / P) == 0

z1, z2, z3 = sp.symbols("z1 z2 z3")
z = sp.Matrix([z1, z2, z3])
R = sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
mean_zero = sp.Matrix([1, 1, 1]).dot(z)
ident = sp.simplify((z.T * R * z)[0] + (z.T * z)[0] / 2)
assert sp.simplify(ident.subs(z3, -z1 - z2)) == 0

out = {
    "status": "PASS symbolic global-stability identities",
    "lyapunov_derivative": str(sp.factor(dV)),
    "cyclic_identity": "z^T R z = -||z||^2/2 on mean-zero subspace",
    "limit": "(P,A,B,C) -> (1,1,1,1)",
    "biological": False,
}
(HERE / "global_stability_results.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out, indent=2))
