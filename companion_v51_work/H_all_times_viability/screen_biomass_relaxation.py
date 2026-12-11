#!/usr/bin/env python3
"""Numerical minimum of joint-stage biomass over an outer relaxation
of the pinned v49 selector class (H pass 1).

Relaxation: first-stage x in the exact leaf box with Sx=0 and
||x-ref||_1 <= first_budget; joint y in the exact joint box with Sy=0
and ||y-x||_1 <= S_order + delta_2. The first budget uses the exact
witness distance as an upper bound on the first-stage optimum; the
order-specific S_F/S_R budgets come from the v49 global tracking
certificate. A primal HiGHS objective estimates the relaxation minimum;
it is not a rigorous lower-bound certificate.
"""
import json
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, hstack, vstack, eye, csr_matrix

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent
REL_CANDIDATES = (REPO_ROOT, REPO_ROOT / "companion_v50_release")
REL = next((p for p in REL_CANDIDATES
            if (p / "selector_gap_work" / "build_direct_selector_lp.py").is_file()
            and (p / "companion_v41" / "optimality_certificates" / "verify_certificates.py").is_file()), None)
if REL is None:
    raise FileNotFoundError("Could not locate selector_gap_work and companion_v41 from " + str(REPO_ROOT))
SG = REL / "selector_gap_work"
OC = REL / "companion_v41" / "optimality_certificates"
MODEL = REL / "companion_v41" / "metabolic_loop" / "model_data" / "iML1515.json"
ns = {"__file__": str(OC / "verify_certificates.py")}
src = (OC / "verify_certificates.py").read_text().split("\nstats=[];computed=")[0]
exec(compile(src, "exact_model", "exec"), ns)
ids, mets, cols, bounds, flux = [ns[k] for k in ("ids", "mets", "column", "bounds", "flux")]
R, M = len(ids), len(mets)
bio = ns["bio"]
EPS = Q(1, 8)
DELTA_1 = Q(1, 100000)
DELTA_2 = Q(1, 100)
S_BY_ORDER = {0: Q(3523569, 1000000), 1: Q(1155097, 1000000)}
ref = ns["x0"]  # exact rational WT anchor used by the v49 selector certificates
leaves = json.loads((REL / "companion_v41" / "global_selector_explore" /
                     "adaptive_global_search" / "leaf_exact_intervals.json").read_text())["leaves"]
witness = {r["key"]: r for r in json.loads((SG / "verified_first_stage_witnesses.json").read_text())}

# sparse stoichiometric matrix
rows, cols_i, vals = [], [], []
for j, col in enumerate(cols):
    for met, c in col:
        rows.append(mets.index(met)); cols_i.append(j); vals.append(float(c))
S = coo_matrix((vals, (rows, cols_i)), shape=(M, R)).tocsr()
I = eye(R, format="csr")
Z = csr_matrix

def block_lp(xlo, xhi, jlo, jhi, first_budget, joint_budget):
    # variables x,t,y,v
    Aub = []
    bub = []
    # t >= x-ref and t >= -(x-ref)
    Aub.append(hstack([I, -I, Z((R, 2 * R))], format="csr")); bub.append(ref)
    Aub.append(hstack([-I, -I, Z((R, 2 * R))], format="csr")); bub.append(-np.array(ref))
    # v >= y-x and v >= -(y-x)
    Aub.append(hstack([-I, Z((R, R)), I, -I], format="csr")); bub.append(np.zeros(R))
    Aub.append(hstack([I, Z((R, R)), -I, -I], format="csr")); bub.append(np.zeros(R))
    Aub = vstack(Aub, format="csr")
    bub = np.concatenate(bub)
    # budgets
    trow = csr_matrix(np.concatenate([np.zeros(R), np.ones(R), np.zeros(2 * R)]).reshape(1, -1))
    vrow = csr_matrix(np.concatenate([np.zeros(3 * R), np.ones(R)]).reshape(1, -1))
    Aub = vstack([Aub, trow, vrow], format="csr")
    bub = np.concatenate([bub, [first_budget, joint_budget]])
    Aeq = vstack([hstack([S, Z((M, 3 * R))], format="csr"),
                  hstack([Z((M, 2 * R)), S, Z((M, R))], format="csr")], format="csr")
    beq = np.zeros(2 * M)
    var_bounds = ([(float(l), float(u)) for l, u in zip(xlo, xhi)]
                  + [(0.0, first_budget)] * R
                  + [(float(l), float(u)) for l, u in zip(jlo, jhi)]
                  + [(0.0, joint_budget)] * R)
    return Aub, bub, Aeq, beq, var_bounds

joint = bounds(["b1852", "b2029"], EPS)
jlo = [l for l, _ in joint]
jhi = [u for _, u in joint]
rows_out = []
for leaf in leaves:
    rev = leaf["order"]
    key = f"b1852_b2029_eps0.125_rev{rev}"
    grid = leaf["grid"]
    xlo = [Q(v, grid) for v in leaf["lower_ticks"]]
    xhi = [Q(v, grid) for v in leaf["upper_ticks"]]
    first_budget_q = Q(witness[key]["distance_exact"]) + DELTA_1
    joint_budget_q = S_BY_ORDER[rev] + DELTA_2
    first_budget = float(first_budget_q)
    joint_budget = float(joint_budget_q)
    Aub, bub, Aeq, beq, vb = block_lp(xlo, xhi, jlo, jhi,
                                       first_budget, joint_budget)
    c = np.zeros(4 * R); c[2 * R + bio] = 1.0
    res = linprog(c, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq,
                  bounds=vb, method="highs")
    if res.success:
        np.savez_compressed(
            HERE / f"reference_biomass_dual_leaf{leaf['number']}.npz",
            inequality_marginals=res.ineqlin.marginals,
            equality_marginals=res.eqlin.marginals,
            lower_marginals=res.lower.marginals,
            upper_marginals=res.upper.marginals,
            primal_objective=float(res.fun),
        )
    row = {"leaf": leaf["number"], "order": rev,
           "first_budget_exact": str(first_budget_q),
           "joint_budget_exact": str(joint_budget_q),
           "first_budget": first_budget, "joint_budget": joint_budget,
           "y_bio_min_relaxation": (float(res.fun) if res.success else None),
           "status": res.message}
    rows_out.append(row)
    print(row, flush=True)

out = {"description": ("HiGHS primal objective estimates the minimum y_bio over an "
                       "outer relaxation of the pinned v49 selector class; not a "
                       "certified lower bound."),
       "biomass_cut": 0.43850,
       "rows": rows_out}
(HERE / "reference_biomass_relaxation.json").write_text(json.dumps(out, indent=2) + "\n")
print("wrote", HERE / "reference_biomass_relaxation.json")
