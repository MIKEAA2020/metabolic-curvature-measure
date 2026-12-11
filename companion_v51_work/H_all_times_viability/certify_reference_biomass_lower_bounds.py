#!/usr/bin/env python3
"""Exact weak-duality certificates for the H reference-biomass relaxations.

The solver supplies candidate marginals only. This script reconstructs
all LP coefficients, right-hand sides, and finite variable bounds as
Fractions from the exact model/leaf inputs, interprets the stored binary64
marginals as exact rationals, clips them to the required LP dual signs,
and adds an exact finite-box residual correction. The resulting values
are rigorous lower bounds for each leaf LP over the reconstructed
rational relaxation. Leaf coverage is checked separately by
companion_v41/global_selector_explore/adaptive_global_search/
verify_leaf_intervals.py.
"""
import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent
BASE41_CANDIDATES = (REPO_ROOT / "companion_v41",
                     REPO_ROOT / "companion_v50_release" / "companion_v41")
BASE41 = next((p for p in BASE41_CANDIDATES
               if (p / "optimality_certificates" / "verify_certificates.py").is_file()), None)
if BASE41 is None:
    raise FileNotFoundError("Could not locate companion_v41 exact model data from " + str(REPO_ROOT))

MODEL_SETUP = BASE41 / "optimality_certificates" / "verify_certificates.py"
model_source = MODEL_SETUP.read_text().split("\nstats=[];computed=")[0]
ns = {"__file__": str(MODEL_SETUP)}
exec(compile(model_source, "exact_model_setup", "exec"), ns)
ids, mets, cols, ref, bounds, bio = [ns[k] for k in
                                      ("ids", "mets", "column", "x0", "bounds", "bio")]
R, M = len(ids), len(mets)
met_index = {name: i for i, name in enumerate(mets)}
EPS = F(1, 8)
DELTA_1 = F(1, 100000)
DELTA_2 = F(1, 100)
S_BY_ORDER = {0: F(3523569, 1000000), 1: F(1155097, 1000000)}
CUT_CONSERVATIVE = F("0.43850")
TARGET_MARGIN = F(41, 100)
archived_half_wt_cut = ns["refq"][bio] / 2
if CUT_CONSERVATIVE < archived_half_wt_cut:
    raise AssertionError("0.43850 is not conservative relative to the exact archived-WT half-cut")

witness_path = REPO_ROOT / "selector_gap_work" / "verified_first_stage_witnesses.json"
witness = {row["key"]: row for row in json.loads(witness_path.read_text())}
leaf_path = BASE41 / "global_selector_explore" / "adaptive_global_search" / "leaf_exact_intervals.json"
leaves = json.loads(leaf_path.read_text())["leaves"]
if len(leaves) != 16:
    raise AssertionError(f"expected 16 exact leaf boxes, found {len(leaves)}")

# Confirm the order-specific displacement caps dominate the recorded exact
# v49 leaf smax values used to establish the global tracking bounds.
direct_path = REPO_ROOT / "selector_gap_work" / "verified_direct_selector_lp_joint_1e-2_replay_v49.json"
direct = json.loads(direct_path.read_text())
recorded_smax = {0: F(0), 1: F(0)}
for row in direct["leaves"]:
    recorded_smax[row["order"]] = max(recorded_smax[row["order"]], F(row["smax"]))
for order in (0, 1):
    if not recorded_smax[order] < S_BY_ORDER[order]:
        raise AssertionError((order, recorded_smax[order], S_BY_ORDER[order]))


def f64(value):
    value = float(value)
    if not math.isfinite(value):
        raise ValueError(f"nonfinite multiplier: {value}")
    return F.from_float(value)


def build_problem(leaf):
    order = leaf["order"]
    key = f"b1852_b2029_eps0.125_rev{order}"
    first_gene = "b1852" if order == 0 else "b2029"
    first_budget = F(witness[key]["distance_exact"]) + DELTA_1
    joint_budget = S_BY_ORDER[order] + DELTA_2
    xlo = [F(v, leaf["grid"]) for v in leaf["lower_ticks"]]
    xhi = [F(v, leaf["grid"]) for v in leaf["upper_ticks"]]
    joint_box = bounds(["b1852", "b2029"], EPS)
    jlo = [lo for lo, _ in joint_box]
    jhi = [hi for _, hi in joint_box]
    if not (len(xlo) == len(xhi) == R and all(l <= u for l, u in zip(xlo, xhi))):
        raise AssertionError((leaf["number"], "invalid leaf box"))

    # Independently check the exact first-stage witness that defines the
    # enlarged near-optimality budget.
    witness_flux = ns["flux"](witness[key]["nonzero_fluxes"])
    ns["check"](witness_flux, bounds([first_gene], EPS))
    exact_distance = ns["objective"](witness_flux, ref)
    if exact_distance != F(witness[key]["distance_exact"]):
        raise AssertionError((key, "witness distance mismatch"))

    # Variable order is x, t, y, v. Rows match screen_biomass_relaxation.py.
    ix, it, iy, iv = 0, R, 2 * R, 3 * R
    nvar = 4 * R
    aub, bub = [], []

    # t >= |x-ref|.
    for j in range(R):
        aub.append({ix + j: F(1), it + j: F(-1)})
        bub.append(ref[j])
    for j in range(R):
        aub.append({ix + j: F(-1), it + j: F(-1)})
        bub.append(-ref[j])

    # v >= |y-x|.
    for j in range(R):
        aub.append({ix + j: F(-1), iy + j: F(1), iv + j: F(-1)})
        bub.append(F(0))
    for j in range(R):
        aub.append({ix + j: F(1), iy + j: F(-1), iv + j: F(-1)})
        bub.append(F(0))

    aub.append({it + j: F(1) for j in range(R)})
    bub.append(first_budget)
    aub.append({iv + j: F(1) for j in range(R)})
    bub.append(joint_budget)

    # Exact stoichiometric equations Sx=0 and Sy=0.
    s_rows = [{} for _ in range(M)]
    for j, column in enumerate(cols):
        for met, coefficient in column:
            if coefficient:
                s_rows[met_index[met]][j] = coefficient
    aeq = s_rows + [{iy + j: coefficient for j, coefficient in row.items()}
                    for row in s_rows]
    beq = [F(0)] * (2 * M)

    lower = xlo + [F(0)] * R + jlo + [F(0)] * R
    upper = xhi + [first_budget] * R + jhi + [joint_budget] * R
    if len(aub) != 4 * R + 2 or len(aeq) != 2 * M:
        raise AssertionError((len(aub), len(aeq), 4 * R + 2, 2 * M))
    return key, first_budget, joint_budget, aub, bub, aeq, beq, lower, upper, nvar


def exact_lower_bound(problem, dual_file):
    key, first_budget, joint_budget, aub, bub, aeq, beq, lower, upper, nvar = problem
    raw = np.load(dual_file)
    raw_ub = raw["inequality_marginals"]
    raw_eq = raw["equality_marginals"]
    raw_lo = raw["lower_marginals"]
    raw_hi = raw["upper_marginals"]
    if (len(raw_ub), len(raw_eq), len(raw_lo), len(raw_hi)) != (len(aub), len(aeq), nvar, nvar):
        raise AssertionError((dual_file, len(raw_ub), len(raw_eq), len(raw_lo), len(raw_hi)))

    # For min c^T x with A_ub x <= b, SciPy RHS marginals are <=0;
    # lower-bound marginals are >=0 and upper-bound marginals <=0.
    y_ub = [min(F(0), f64(v)) for v in raw_ub]
    y_eq = [f64(v) for v in raw_eq]
    y_lo = [max(F(0), f64(v)) for v in raw_lo]
    y_hi = [min(F(0), f64(v)) for v in raw_hi]

    dual_value = sum((y * b for y, b in zip(y_ub, bub)), F(0))
    dual_value += sum((y * b for y, b in zip(y_eq, beq)), F(0))
    dual_value += sum((y * b for y, b in zip(y_lo, lower)), F(0))
    dual_value += sum((y * b for y, b in zip(y_hi, upper)), F(0))

    residual = [F(0)] * nvar
    residual[2 * R + bio] = F(1)
    for row, multiplier in zip(aub, y_ub):
        if multiplier:
            for j, coefficient in row.items():
                residual[j] -= multiplier * coefficient
    for row, multiplier in zip(aeq, y_eq):
        if multiplier:
            for j, coefficient in row.items():
                residual[j] -= multiplier * coefficient
    for j in range(nvar):
        residual[j] -= y_lo[j] + y_hi[j]

    correction = sum((min(r * lo, r * hi)
                      for r, lo, hi in zip(residual, lower, upper)), F(0))
    certified_lower = dual_value + correction
    return certified_lower, dual_value, correction, float(raw["primal_objective"])


rows = []
for leaf in leaves:
    problem = build_problem(leaf)
    key, first_budget, joint_budget = problem[:3]
    dual_file = HERE / f"reference_biomass_dual_leaf{leaf['number']}.npz"
    if not dual_file.is_file():
        raise FileNotFoundError(f"Missing dual candidate {dual_file}; rerun screen_biomass_relaxation.py")
    lower, dual, correction, primal = exact_lower_bound(problem, dual_file)
    row = {
        "leaf": leaf["number"], "order": leaf["order"], "key": key,
        "first_budget_exact": str(first_budget),
        "joint_budget_exact": str(joint_budget),
        "dual_value_exact": str(dual),
        "residual_correction_exact": str(correction),
        "certified_y_bio_lower_exact": str(lower),
        "certified_y_bio_lower": float(lower),
        "solver_primal_objective": primal,
        "dual_gap_bound_approx": primal - float(lower),
        "exceeds_cut_plus_0.41": lower > CUT_CONSERVATIVE + TARGET_MARGIN,
    }
    if not row["exceeds_cut_plus_0.41"]:
        raise AssertionError((leaf["number"], lower, CUT_CONSERVATIVE + TARGET_MARGIN))
    rows.append(row)
    print("PASS exact leaf", leaf["number"], "order", leaf["order"],
          "certified y_bio >=", str(lower), "~", float(lower), flush=True)

order_min = {
    str(order): min(F(row["certified_y_bio_lower_exact"])
                    for row in rows if row["order"] == order)
    for order in (0, 1)
}
minimum = min(order_min.values())
min_first_stage_bio = min(F(leaf["lower_ticks"][bio], leaf["grid"]) for leaf in leaves)
baseline_bio = ref[bio]
uniform_endpoint_bio = min(minimum, min_first_stage_bio, baseline_bio)
uniform_reference_margin = uniform_endpoint_bio - CUT_CONSERVATIVE
assert minimum > CUT_CONSERVATIVE + TARGET_MARGIN
assert min_first_stage_bio > CUT_CONSERVATIVE + TARGET_MARGIN
assert baseline_bio > CUT_CONSERVATIVE + TARGET_MARGIN
assert uniform_reference_margin > TARGET_MARGIN
inputs = [MODEL_SETUP, witness_path, leaf_path, direct_path]
summary = {
    "status": "PASS exact rational weak-duality lower bounds",
    "method": "exact reconstruction + binary64 duals as exact rationals + finite-box residual correction",
    "cut_conservative_exact": str(CUT_CONSERVATIVE),
    "archived_half_wt_cut_exact": str(archived_half_wt_cut),
    "required_margin_exact": str(TARGET_MARGIN),
    "reference_biomass_threshold_exact": str(CUT_CONSERVATIVE + TARGET_MARGIN),
    "minimum_certified_y_bio_exact": str(minimum),
    "minimum_certified_y_bio": float(minimum),
    "minimum_first_stage_x_bio_lower_exact": str(min_first_stage_bio),
    "baseline_x0_bio_exact": str(baseline_bio),
    "uniform_endpoint_bio_lower_exact": str(uniform_endpoint_bio),
    "uniform_reference_margin_lower_exact": str(uniform_reference_margin),
    "uniform_reference_margin_lower": float(uniform_reference_margin),
    "order_minima_exact": {k: str(v) for k, v in order_min.items()},
    "first_stage_witness_budget_delta_exact": str(DELTA_1),
    "joint_stage_outer_budget_by_order_exact": {str(k): str(v + DELTA_2) for k, v in S_BY_ORDER.items()},
    "recorded_exact_v49_smax_by_order": {str(k): str(v) for k, v in recorded_smax.items()},
    "leaf_count": len(rows),
    "leaves": rows,
    "input_sha256": {str(p.relative_to(REPO_ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                      for p in inputs},
    "scope": [
        "The outer LP uses exact leaf boxes and order-specific S bounds; it contains the declared near-optimal reference class if the v49 S certificate is accepted.",
        "The exact leaf-cover replay is a separate verifier; run verify_leaf_intervals.py.",
        "This certifies the biomass coordinate only and does not establish biological kinetics or any semantic claim.",
    ],
}
output = HERE / "reference_biomass_exact_certificates_v51.json"
output.write_text(json.dumps(summary, indent=2) + "\n")
print("PASS all", len(rows), "exact leaf lower bounds exceed cut + 0.41")
print("uniform reference biomass margin >=", str(uniform_reference_margin),
      "~", float(uniform_reference_margin))
print("wrote", output)
