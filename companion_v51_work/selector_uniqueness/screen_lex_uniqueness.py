#!/usr/bin/env python3
"""Numerical selector-face probes and tolerance sensitivity (E, pass 1).

Reimplements the deposited 3-stage lexicographic pFBA selector
(max biomass; min sum |v|; min w.v with seeded weights) on the deposited
model with HiGHS (no cobra). After solving, it fixes the selected
stage-3 weighted objective, optimizes two fresh generic linear
functionals over that numerical face, and reports the largest observed
L1 change. A different flux is a direct numerical non-uniqueness
witness. No difference found by these two probes is not a uniqueness
certificate or an upper bound on the optimal-face diameter.

This is a float screen, not an exact certificate. Exact certification
requires rational stage objectives and a complete face test, such as
exact coordinate ranges or a proved face/edge criterion.

Tolerance sensitivity reruns the selector with stage tolerances
(mu_tol, pin_rel) scaled by 10/100/1000 and compares the selected flux
in L1 to the base run.
"""
import ast
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, csr_matrix, eye, hstack, vstack

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent
BASE41_CANDIDATES = (REPO_ROOT / "companion_v41",
                     REPO_ROOT / "companion_v50_release" / "companion_v41")
BASE41 = next((p for p in BASE41_CANDIDATES
               if (p / "metabolic_loop" / "model_data" / "iML1515.json").is_file()), None)
if BASE41 is None:
    raise FileNotFoundError("Could not locate companion_v41 model data from " + str(REPO_ROOT))
MODEL = BASE41 / "metabolic_loop" / "model_data" / "iML1515.json"
OUT = HERE / "lex_uniqueness_screen_v51.json"
BIO_ID = "Ec_biomass_iML1515_core_75p37M"
ATOL = 1e-7

m = json.loads(MODEL.read_text())
rx = m["reactions"]
ids = [r["id"] for r in rx]
idx = {rid: i for i, rid in enumerate(ids)}
mets = {r["id"]: i for i, r in enumerate(m["metabolites"])}
R, M = len(rx), len(mets)
bio = idx[BIO_ID]
rows, cols, data = [], [], []
for j, r in enumerate(rx):
    for k, v in r["metabolites"].items():
        rows.append(mets[k]); cols.append(j); data.append(float(v))
S = coo_matrix((data, (rows, cols)), shape=(M, R)).tocsr()
lb0 = np.array([float(r["lower_bound"]) for r in rx])
ub0 = np.array([float(r["upper_bound"]) for r in rx])


def evaluate(node, ko):
    if isinstance(node, ast.Name):
        return node.id not in ko
    if isinstance(node, ast.BoolOp):
        if isinstance(node.op, ast.And):
            return all(evaluate(v, ko) for v in node.values)
        if isinstance(node.op, ast.Or):
            return any(evaluate(v, ko) for v in node.values)
    raise ValueError(ast.dump(node))


gpr = [
    ast.parse(r["gene_reaction_rule"], mode="eval").body
    if r["gene_reaction_rule"].strip() else None
    for r in rx
]


def bounds_for(ko_genes):
    ko = set(ko_genes)
    lb, ub = lb0.copy(), ub0.copy()
    for j in range(R):
        if gpr[j] is not None and not evaluate(gpr[j], ko):
            lb[j] = 0.0; ub[j] = 0.0
    return lb, ub


I = eye(R, format="csr")
Z = csr_matrix((M, 2 * R))
A_EQ = vstack([hstack([S, Z]), hstack([I, -I, I])], format="csr")
B_EQ = np.zeros(M + R)
PIN_ROW = csr_matrix(np.concatenate([np.zeros(R), np.ones(2 * R)]).reshape(1, -1))
OPTS = {"primal_feasibility_tolerance": 1e-9, "dual_feasibility_tolerance": 1e-9}
w = np.random.default_rng(20240901).uniform(0.5, 1.5, R)
W_SHA = hashlib.sha256(w.tobytes()).hexdigest()


def var_bounds(lb, ub):
    fub = np.maximum(ub, 0.0)
    rub = np.maximum(-lb, 0.0)
    lo = np.concatenate([lb, np.zeros(R), np.zeros(R)])
    hi = np.concatenate([ub, fub, rub])
    return lo, hi


def lex_solve(lb, ub, mu_tol=1e-9, pin_rel=1e-9):
    lo, hi = var_bounds(lb, ub)
    c1 = np.zeros(3 * R); c1[bio] = -1.0
    r1 = linprog(c1, A_eq=A_EQ, b_eq=B_EQ, bounds=list(zip(lo, hi)),
                 method="highs", options=OPTS)
    if not r1.success:
        return None
    mu = float(r1.x[bio])
    lo2 = lo.copy()
    lo2[bio] = min(max(lo2[bio], mu - mu_tol * max(1.0, abs(mu))), hi[bio])
    c2 = np.concatenate([np.zeros(R), np.ones(2 * R)])
    r2 = linprog(c2, A_eq=A_EQ, b_eq=B_EQ, bounds=list(zip(lo2, hi)),
                 method="highs", options=OPTS)
    if not r2.success:
        return None
    s2 = float(r2.fun)
    pin = s2 + pin_rel * max(1.0, abs(s2))
    c3 = np.zeros(3 * R); c3[:R] = w
    r3 = linprog(c3, A_ub=PIN_ROW, b_ub=np.array([pin]), A_eq=A_EQ,
                 b_eq=B_EQ, bounds=list(zip(lo2, hi)), method="highs",
                 options=OPTS)
    if not r3.success:
        return None
    x3 = r3.x
    return {"v": x3[:R].copy(), "x": x3, "mu": mu, "s2": s2, "pin": pin,
            "lo2": lo2, "hi": hi}


def direction_test(sol, lb, ub):
    """Optimize fresh generic functionals over the stage-3 optimal face.

    A different flux optimum is a direct witness of non-uniqueness.
    """
    v0 = sol["v"]
    pin_active = float(np.sum(sol["x"][R:] )) >= sol["pin"] - 1e-7 * max(1.0, abs(sol["pin"]))
    wrow = csr_matrix(np.concatenate([w, np.zeros(2 * R)]).reshape(1, -1))
    A_face = vstack([A_EQ, wrow], format="csr")
    b_face = np.concatenate([B_EQ, [float(w @ v0)]])
    best = {"l1_change": 0.0, "max_abs_change": 0.0, "seed": None}
    for seed in (777, 778):
        c = np.random.default_rng(seed).normal(size=R)
        obj = np.zeros(3 * R); obj[:R] = -c
        res = None
        for method, opts in (("highs", OPTS),
                             ("highs-ds", {"primal_feasibility_tolerance": 1e-9,
                                          "dual_feasibility_tolerance": 1e-9,
                                          "presolve": False}),
                             ("highs-ipm", {"primal_feasibility_tolerance": 1e-9,
                                           "dual_feasibility_tolerance": 1e-9,
                                           "presolve": False})):
            res = linprog(obj, A_ub=PIN_ROW, b_ub=np.array([sol["pin"]]),
                          A_eq=A_face, b_eq=b_face,
                          bounds=list(zip(sol["lo2"], sol["hi"])),
                          method=method, options=opts)
            if res.success:
                break
        if res is None or not res.success:
            return {"status": "face LP failed: " + str(res.message if res is not None else "no solve"),
                    "pin_active": bool(pin_active),
                    "nonzero_direction": False, "l1_change": 0.0,
                    "max_abs_change": 0.0}
        v1 = res.x[:R]
        d1 = float(np.sum(np.abs(v1 - v0)))
        dm = float(np.max(np.abs(v1 - v0)))
        if d1 > best["l1_change"]:
            best = {"l1_change": d1, "max_abs_change": dm, "seed": seed}
    best.update({"status": "optimal", "pin_active": bool(pin_active),
                 "nonzero_direction": bool(best["l1_change"] > 1e-6)})
    return best


instances = [[], ["b1852"], ["b2029"], ["b1852", "b2029"],
             ["b0722"], ["b2283"], ["b0722", "b2283"]]
results = []
for ko in instances:
    lb, ub = bounds_for(ko)
    base = lex_solve(lb, ub)
    if base is None:
        results.append({"ko": ko, "status": "lex infeasible"})
        print("INFEASIBLE", ko, flush=True)
        continue
    dt = direction_test(base, lb, ub)
    tol_rows = []
    for scale in (10.0, 100.0, 1000.0):
        alt = lex_solve(lb, ub, mu_tol=1e-9 * scale, pin_rel=1e-9 * scale)
        if alt is None:
            tol_rows.append({"scale": scale, "status": "infeasible"})
        else:
            tol_rows.append({"scale": scale,
                             "l1_change_vs_base": float(np.sum(np.abs(alt["v"] - base["v"]))),
                             "max_abs_change": float(np.max(np.abs(alt["v"] - base["v"])))})
    alternate_found = (None if dt.get("status") != "optimal"
                       else bool(dt.get("nonzero_direction", True)))
    row = {"ko": ko, "mu": base["mu"], "s2": base["s2"],
           "biomass_selected": float(base["v"][bio]),
           "direction_test": dt,
           "alternate_witness_found_in_two_probes": alternate_found,
           "no_alternate_found_in_two_probes": (
               None if alternate_found is None else not alternate_found),
           "probe_threshold_l1": 1e-6,
           "tolerance_stability": tol_rows}
    results.append(row)
    print("SCREEN", ko, "mu=", round(base["mu"], 6), "s2=", round(base["s2"], 4),
          "probe_l1=", dt.get("l1_change"),
          "alternate_found_in_two_probes=", alternate_found, flush=True)

out = {"description": ("Numerical two-probe search for alternate witnesses on the "
                       "stage-3 lexicographic face, plus tolerance sensitivity; "
                       "no witness found is not a uniqueness certificate."),
       "weights_sha256": W_SHA, "weights_seed": 20240901,
       "instances": results,
       "notes": ["Float HiGHS screening only; exact coordinate face ranges or another complete certificate are not provided.",
                 "Complete KO modelled by lb=ub=0 on GPR-disabled reactions."]}
OUT.write_text(json.dumps(out, indent=2) + "\n")
print("wrote", OUT)
