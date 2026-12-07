"""Build direct endpoint LP relaxations for selected exact branch leaves.

The model includes the joint-stage endpoint y explicitly rather than replacing
its readout by a fixed global range dual. Numerical LP output is only a
multiplier candidate; verify_direct_selector_lp.py reconstructs every exact
coefficient and applies rational weak-duality residual correction.
"""
from pathlib import Path
from fractions import Fraction as F
import json, sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

WORK = Path(__file__).resolve().parent
OUT = WORK.parent / "companion_v41/global_selector_explore/adaptive_global_search"
P = OUT.parent
ROOT = P.parent
MODEL_PATH = ROOT / "optimality_certificates/verify_certificates.py"
src = MODEL_PATH.read_text().split("\nstats=[];computed=")[0]
ns = {"__file__": str(MODEL_PATH)}
exec(compile(src, "independent_model_setup", "exec"), ns)
ids, mets, cols, reference, paths, bounds, flux, check_flux = [
    ns[k] for k in ("ids", "mets", "column", "x0", "paths", "bounds", "flux", "check")
]
R, M = len(ids), len(mets)
met_index = {name: i for i, name in enumerate(mets)}
bio = ns["bio"]
EPS = F(1, 8)
DELTA = F(1, 100000)

witness_rows = json.loads((WORK / "verified_first_stage_witnesses.json").read_text())
witness = {row["key"]: row for row in witness_rows}
competitor_rows = json.loads((P / "rational_competitors.json").read_text())
competitor_rows += json.loads((WORK / "round2_repaired_competitors.json").read_text())
competitor_rows += json.loads((WORK / "round3_repaired_competitors.json").read_text())
leaves = json.loads((OUT / "leaf_exact_intervals.json").read_text())["leaves"]
requested = [int(arg) for arg in sys.argv[1:]] if len(sys.argv) > 1 else [4, 5, 7]
results_path = WORK / "direct_lp_numeric_results.json"
if results_path.exists():
    saved = json.loads(results_path.read_text()).get("results", [])
else:
    saved = []
results_by_leaf = {row["leaf"]: row for row in saved}


def ffloat(q):
    return float(q)


def build_numeric(leaf):
    rev = leaf["order"]
    key = f"b1852_b2029_eps0.125_rev{rev}"
    xlo = [F(v, leaf["grid"]) for v in leaf["lower_ticks"]]
    xhi = [F(v, leaf["grid"]) for v in leaf["upper_ticks"]]
    assert all(a <= b for a, b in zip(xlo, xhi))
    joint_box = bounds(["b1852", "b2029"], EPS)
    joint_lo = [lo for lo, _ in joint_box]
    joint_hi = [hi for _, hi in joint_box]
    ys = [flux(paths[key, 2])]
    ys += [flux(row["nonzero_fluxes"]) for row in competitor_rows
           if row.get("key") == key and row.get("status") == "OK"]
    for y in ys:
        check_flux(y, list(zip(joint_lo, joint_hi)))
    n = len(ys)
    first_budget = F(witness[key]["distance_exact"]) + DELTA
    # Variable block offsets: x, t, z[n,R], s, y, v.
    ix, it = 0, R
    iz = 2 * R
    is_ = iz + n * R
    iy = is_ + 1
    iv = iy + R
    nvar = iv + R

    caps = [[max(abs(xlo[j] - y[j]), abs(xhi[j] - y[j])) for j in range(R)]
            for y in ys]
    smax = min(sum(row, F(0)) for row in caps)
    vcap = [max(abs(joint_lo[j] - xhi[j]), abs(joint_hi[j] - xlo[j]))
            for j in range(R)]

    row_i, col_i, val_i, rhs = [], [], [], []
    def add_ub(entries, b):
        row = len(rhs)
        for j, value in entries.items():
            if value:
                row_i.append(row); col_i.append(j); val_i.append(float(value))
        rhs.append(float(b))

    # t >= |x-reference| and the first-stage near-optimality budget.
    for j in range(R):
        add_ub({ix+j: F(1), it+j: F(-1)}, reference[j])
        add_ub({ix+j: F(-1), it+j: F(-1)}, -reference[j])
    add_ub({it+j: F(1) for j in range(R)}, first_budget)

    # For each feasible joint competitor, z is bounded above by both the
    # coordinate secant and the triangle inequality; s is below every sum z.
    for k, y in enumerate(ys):
        for j in range(R):
            width = xhi[j] - xlo[j]
            slope = ((abs(xhi[j] - y[j]) - abs(xlo[j] - y[j])) / width
                     if width else F(0))
            intercept = abs(xlo[j] - y[j]) - slope * xlo[j]
            zj = iz + k * R + j
            add_ub({ix+j: -slope, zj: F(1)}, intercept)
            add_ub({it+j: F(-1), zj: F(1)}, abs(reference[j] - y[j]))
        entries = {is_: F(1)}
        entries.update({iz+k*R+j: F(-1) for j in range(R)})
        add_ub(entries, F(0))

    # Explicit joint endpoint y and v >= |y-x|, with sum v <= s+delta.
    for j in range(R):
        add_ub({ix+j: F(-1), iy+j: F(1), iv+j: F(-1)}, F(0))
        add_ub({ix+j: F(1), iy+j: F(-1), iv+j: F(-1)}, F(0))
    entries = {is_: F(-1)}
    entries.update({iv+j: F(1) for j in range(R)})
    add_ub(entries, DELTA)
    Aub = csr_matrix((val_i, (row_i, col_i)), shape=(len(rhs), nvar))

    # Two independent mass-balance copies, one for x and one for y.
    eq_i, eq_j, eq_v = [], [], []
    for j, column in enumerate(cols):
        for metabolite, coefficient in column:
            i = met_index[metabolite]
            eq_i.append(i); eq_j.append(ix+j); eq_v.append(float(coefficient))
            eq_i.append(M+i); eq_j.append(iy+j); eq_v.append(float(coefficient))
    Aeq = csr_matrix((eq_v, (eq_i, eq_j)), shape=(2*M, nvar))

    objective = np.zeros(nvar)
    direction = 1 if rev == 0 else -1
    objective[iy + bio] = -direction  # linprog minimizes
    var_bounds = (
        list(zip(map(float, xlo), map(float, xhi)))
        + [(0.0, float(first_budget))] * R
        + [(0.0, float(caps[k][j])) for k in range(n) for j in range(R)]
        + [(0.0, float(smax))]
        + list(zip(map(float, joint_lo), map(float, joint_hi)))
        + [(0.0, float(vcap[j])) for j in range(R)]
    )
    assert len(var_bounds) == nvar
    return key, n, nvar, Aub, np.array(rhs), Aeq, objective, var_bounds, ys


for leaf_number in requested:
    leaf = leaves[leaf_number]
    key, n, nvar, Aub, rhs, Aeq, objective, var_bounds, ys = build_numeric(leaf)
    result = linprog(
        objective, A_ub=Aub, b_ub=rhs, A_eq=Aeq, b_eq=np.zeros(2*M),
        bounds=var_bounds, method="highs",
        options={"primal_feasibility_tolerance": 1e-9,
                 "dual_feasibility_tolerance": 1e-9, "presolve": False},
    )
    if not result.success:
        raise RuntimeError((leaf_number, result.status, result.message))
    filename = f"direct_dual_{leaf_number}.npz"
    np.savez_compressed(
        WORK / filename,
        inequality_marginals=result.ineqlin.marginals,
        equality_marginals=result.eqlin.marginals,
        numerical_objective=-float(result.fun),
        numerical_endpoint=result.x[-2*R:-R],
    )
    row = {
        "leaf": leaf_number, "order": leaf["order"], "key": key,
        "competitors": n, "variables": nvar, "inequalities": Aub.shape[0],
        "equalities": Aeq.shape[0], "numerical_upper": -float(result.fun),
        "candidate_file": filename,
    }
    results_by_leaf[leaf_number] = row
    print(json.dumps(row), flush=True)
    results_path.write_text(json.dumps({
        "status": "numerical direct-endpoint LP candidates only",
        "results": [results_by_leaf[i] for i in sorted(results_by_leaf)],
    }, indent=2) + "\n")
print("Direct LP candidates saved; exact verification is required.")
