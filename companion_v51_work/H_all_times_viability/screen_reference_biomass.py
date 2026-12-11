#!/usr/bin/env python3
"""Numerical reference-biomass range over the pinned selector class.

Reuses the direct selector-LP construction (which includes the joint
endpoint y explicitly) but changes the objective to min/max y_bio.
This is a numerical LP screen for the H all-times viability
hypothesis, not an exact certificate.
"""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent
REL_CANDIDATES = (REPO_ROOT, REPO_ROOT / "companion_v50_release")
REL = next((p for p in REL_CANDIDATES
            if (p / "selector_gap_work" / "build_direct_selector_lp.py").is_file()), None)
if REL is None:
    raise FileNotFoundError("Could not locate selector_gap_work from " + str(REPO_ROOT))
SG = REL / "selector_gap_work"
BUILD = SG / "build_direct_selector_lp.py"
sys.argv = [str(BUILD)]
ns = {"__file__": str(BUILD)}
src = BUILD.read_text()
exec(compile(src.split("\nfor leaf_number in requested")[0], "direct_lp_defs", "exec"), ns)

rows = []
for leaf in ns["leaves"]:
    key, n, nvar, Aub, rhs, Aeq, _, var_bounds, _ = ns["build_numeric"](leaf)
    R = ns["R"]
    iy = (n + 2) * R + 1
    bio = ns["bio"]
    xlo = [float(v) for v in leaf["lower_ticks"]]
    xhi = [float(v) for v in leaf["upper_ticks"]]
    grid = leaf["grid"]
    row = {"leaf": leaf["number"], "order": leaf["order"],
           "x_bio_lower": xlo[bio] / grid, "x_bio_upper": xhi[bio] / grid}
    for label, sign in (("min", 1.0), ("max", -1.0)):
        c = np.zeros(nvar); c[iy + bio] = sign
        res = linprog(c, A_ub=Aub, b_ub=rhs, A_eq=Aeq,
                      b_eq=np.zeros(2 * ns["M"]),
                      bounds=var_bounds, method="highs",
                      options={"primal_feasibility_tolerance": 1e-9,
                               "dual_feasibility_tolerance": 1e-9,
                               "presolve": False})
        if not res.success:
            row[f"y_bio_{label}"] = None
            row[f"y_bio_{label}_status"] = str(res.message)
        else:
            row[f"y_bio_{label}"] = sign * float(res.fun)
    rows.append(row)
    print("leaf", row["leaf"], "order", row["order"],
          "x_bio", (row["x_bio_lower"], row["x_bio_upper"]),
          "y_bio min/max", (row.get("y_bio_min"), row.get("y_bio_max")),
          flush=True)

out = {"description": ("Numerical min/max of joint-stage biomass over "
                       "the direct-LP relaxation of the pinned selector "
                       "class; not exact."),
       "biomass_cut": 0.43850,
       "rows": rows}
(HERE / "reference_biomass_screen.json").write_text(json.dumps(out, indent=2) + "\n")
print("wrote", HERE / "reference_biomass_screen.json")
