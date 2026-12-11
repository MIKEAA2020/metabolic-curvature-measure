#!/usr/bin/env python3
"""Retry the b0116 optimal-face LP with better-conditioned/solver options."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import vstack, csr_matrix

HERE = Path(__file__).resolve().parent
SRC = HERE / "screen_lex_uniqueness.py"
ns = {"__file__": str(SRC)}
exec(compile(SRC.read_text().split("\ninstances =")[0], "defs", "exec"), ns)
R = ns["R"]
lb, ub = ns["bounds_for"](["b0116"])
base = ns["lex_solve"](lb, ub)
v0, w = base["v"], ns["w"]
norm = float(np.linalg.norm(w))
wrow_full = csr_matrix(np.concatenate([w / norm, np.zeros(2 * R)]).reshape(1, -1))
A_face = vstack([ns["A_EQ"], wrow_full], format="csr")
b_face = np.concatenate([ns["B_EQ"], [float(w @ v0) / norm]])
c = np.random.default_rng(777).normal(size=R)
obj = np.zeros(3 * R); obj[:R] = -c

attempts = []
for name, A2, b2 in (("scaled", A_face, b_face),
                     ("unscaled", vstack([ns["A_EQ"], csr_matrix(
                         np.concatenate([w, np.zeros(2 * R)]).reshape(1, -1))],
                         format="csr"),
                      np.concatenate([ns["B_EQ"], [float(w @ v0)]]))):
    for method in ("highs", "highs-ds", "highs-ipm"):
        for presolve in (True, False):
            opts = {"presolve": presolve,
                    "primal_feasibility_tolerance": 1e-7,
                    "dual_feasibility_tolerance": 1e-7}
            res = linprog(obj, A_ub=ns["PIN_ROW"],
                          b_ub=np.array([base["pin"]]), A_eq=A2, b_eq=b2,
                          bounds=list(zip(base["lo2"], base["hi"])),
                          method=method, options=opts)
            row = {"scaling": name, "method": method, "presolve": presolve,
                   "success": bool(res.success)}
            if res.success:
                v1 = res.x[:R]
                row["l1_change"] = float(np.abs(v1 - v0).sum())
                row["max_abs_change"] = float(np.abs(v1 - v0).max())
            else:
                row["message"] = str(res.message)
            attempts.append(row)

success = [a for a in attempts if a["success"]]
out = {"gene": "b0116", "attempts": attempts,
       "all_successful_changes_below_1e-6": bool(success) and all(
           a["l1_change"] < 1e-6 for a in success),
       "min_l1_change": min(a["l1_change"] for a in success),
       "max_l1_change": max(a["l1_change"] for a in success)}
(HERE / "b0116_retry.json").write_text(json.dumps(out, indent=2) + "\n")
print("successes", len(success), "/", len(attempts),
      "min/max l1", out["min_l1_change"], out["max_l1_change"])
