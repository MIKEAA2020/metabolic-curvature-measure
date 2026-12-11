#!/usr/bin/env python3
"""Exact finite-depth handoff audit for the historical tangent pairs.

Declared exact tangent problem
--------------------------------
Base point x0 is the deposited rational WT reconstruction
(companion_v41/exact_reference/wt_rational_reconstruction.json), which
satisfies S x0 = 0 exactly. Stage bound functions are the affine
functions used by the finite-depth sequential-intervention experiment,
but scaled from the rational base point x0 (so x0 is feasible at
eps = 0 for every stage):

  disabled reaction, x0_i > 0 : lb(eps) = (1-eps) lb_model,
                                ub(eps) = (1-eps) x0_i
  disabled reaction, x0_i < 0 : lb(eps) = (1-eps) x0_i,
                                ub(eps) = (1-eps) ub_model
  disabled reaction, x0_i = 0 : lb(eps) = (1-eps) lb_model,
                                ub(eps) = (1-eps) ub_model
  otherwise                   : lb, ub = model bounds.

Disabled sets use an independent AST GPR evaluation (the same semantics
as companion_v41/selected_repair/verify_selected_exact.py).

For each stored floating tangent history (tangent_states.npz), the
stored vectors are interpreted as exact binary rationals. We compute,
in exact rational arithmetic:

  * exact tangent-box feasibility (active rows at x0);
  * exact stoichiometric residuals S z_j;
  * the exact path-specific bound-lift radius eps_* of
    Proposition prop:finite-tangent-lift-v28 (bound constraints only),
    with the first crossing (reaction, side, slacks).

eps_* < 1/8 rigorously implies that the stored history does not lift
to depth 1/8. eps_* >= 1/8 is reported as bound-wise lift data only;
a positive exact handoff additionally requires exact mass balance and
tangent optimality, which this audit does not claim for the stored
floating vectors.
"""
import ast
import decimal
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent
BASE41_CANDIDATES = (REPO_ROOT / "companion_v41",
                     REPO_ROOT / "companion_v50_release" / "companion_v41")
BASE41 = next((p for p in BASE41_CANDIDATES
               if (p / "metabolic_loop" / "model_data" / "iML1515.json").is_file()), None)
if BASE41 is None:
    raise FileNotFoundError("Could not locate companion_v41 model data from " + str(REPO_ROOT))
MODEL = BASE41 / "metabolic_loop" / "model_data" / "iML1515.json"
REFNPY = BASE41 / "metabolic_loop" / "model_data" / "m1_wt_reference.npy"
WTJSON = BASE41 / "exact_reference" / "wt_rational_reconstruction.json"
STATES = BASE41 / "tangent_bridge" / "tangent_states.npz"
NUMERIC = BASE41 / "tangent_bridge" / "tangent_experiment.json"
OUT = HERE / "handoff_audit_v51.json"
TARGET = Q(1, 8)

model_bytes = MODEL.read_bytes()
ref_bytes = REFNPY.read_bytes()
m = json.loads(model_bytes, parse_float=decimal.Decimal)
rx = m["reactions"]
ids = [r["id"] for r in rx]
mets = [r["id"] for r in m["metabolites"]]
wt = json.loads(WTJSON.read_text())
assert hashlib.sha256(model_bytes).hexdigest() == wt["model_sha256"]
assert hashlib.sha256(ref_bytes).hexdigest() == wt["reference_sha256"]
x0 = [Q(wt["nonzero_fluxes"].get(rid, "0")) for rid in ids]
ref_float = np.load(REFNPY)
R = len(rx)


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
    if r["gene_reaction_rule"].strip()
    else None
    for r in rx
]


def frac(v):
    return Q(str(v))


def stage_bounds(genes):
    """Exact affine stage bounds at eps=0 plus derivatives dl, du."""
    ko = set(genes)
    lb0, ub0, dl, du, disabled = [], [], [], [], []
    for j, r in enumerate(rx):
        lmod, umod, w = frac(r["lower_bound"]), frac(r["upper_bound"]), x0[j]
        dis = gpr[j] is not None and not evaluate(gpr[j], ko)
        disabled.append(dis)
        if dis:
            if w > 0:
                lb, ub, dlo, dup = lmod, w, -lmod, -w
            elif w < 0:
                lb, ub, dlo, dup = w, umod, -w, -umod
            else:
                lb, ub, dlo, dup = lmod, umod, -lmod, -umod
        else:
            lb, ub, dlo, dup = lmod, umod, Q(0), Q(0)
        assert lb <= x0[j] <= ub, (r["id"], genes)
        lb0.append(lb); ub0.append(ub); dl.append(dlo); du.append(dup)
    return lb0, ub0, dl, du, disabled


# stoichiometric coefficients as exact rationals (sparse rows)
stoich = []
for r in rx:
    stoich.append({k: frac(v) for k, v in r["metabolites"].items()})


def mass_residual_max(z):
    res = {mid: Q(0) for mid in mets}
    for j, x in enumerate(z):
        if x:
            for mid, c in stoich[j].items():
                res[mid] += c * x
    return max(abs(v) for v in res.values())


numeric = json.loads(NUMERIC.read_text())
num_radius = {
    (tuple(row["pair"]), row["reverse"]): row["radius_tolerance_classified"]
    for row in numeric["rows"]
}
states = np.load(STATES)

pairs = [("b0722", "b2283"), ("b1852", "b2029")]
histories = []
for pair in pairs:
    for rev in (0, 1):
        key = f"{pair[0]}_{pair[1]}_rev{rev}"
        arr = states[key]
        assert arr.shape == (5, R), (key, arr.shape)
        a, b = (pair[1], pair[0]) if rev else pair
        stage_genes = [(), (a,), pair, (b,), ()]
        zseq = [[Q.from_float(float(v)) for v in row] for row in arr]
        assert all(v == 0 for v in zseq[0])
        best = None  # (eps_star, stage, reaction, side, s, g)
        stage_reports = []
        for sj in range(1, 5):
            genes = stage_genes[sj]
            lb0, ub0, dl, du, disabled = stage_bounds(genes)
            z = zseq[sj]
            act_lo = act_up = 0
            viol_lo = viol_up = Q(0)
            n_viol_rows = 0
            s_best = None
            for j in range(R):
                slo = x0[j] - lb0[j]
                sup = ub0[j] - x0[j]
                assert slo >= 0 and sup >= 0
                if x0[j] == lb0[j]:
                    act_lo += 1
                    if z[j] < dl[j]:
                        viol_lo = max(viol_lo, dl[j] - z[j]); n_viol_rows += 1
                if x0[j] == ub0[j]:
                    act_up += 1
                    if z[j] > du[j]:
                        viol_up = max(viol_up, z[j] - du[j]); n_viol_rows += 1
                glo = z[j] - dl[j]
                if glo < 0:
                    val = slo / (-glo)
                    if s_best is None or val < s_best[0]:
                        s_best = (val, ids[j], "lower", slo, glo)
                gup = du[j] - z[j]
                if gup < 0:
                    val = sup / (-gup)
                    if s_best is None or val < s_best[0]:
                        s_best = (val, ids[j], "upper", sup, gup)
            mr = mass_residual_max(z)
            if s_best is not None and (best is None or s_best[0] < best[0]):
                best = (s_best[0], sj) + s_best[1:]
            stage_reports.append({
                "stage": sj,
                "genes": list(genes),
                "disabled_reactions": int(sum(disabled)),
                "exact_active_lower": act_lo,
                "exact_active_upper": act_up,
                "tangent_box_violation_lower": str(viol_lo),
                "tangent_box_violation_upper": str(viol_up),
                "tangent_box_violating_rows": n_viol_rows,
                "mass_residual_max_abs": str(mr),
                "mass_residual_max_abs_float": float(mr),
                "stage_eps_star": (str(s_best[0]) if s_best else None),
                "stage_eps_star_float": (float(s_best[0]) if s_best else None),
                "stage_first_crossing": (
                    {"reaction": s_best[1], "side": s_best[2],
                     "slack": str(s_best[3]), "g": str(s_best[4])}
                    if s_best else None),
            })
        eps_star = best[0] if best else None
        histories.append({
            "pair": list(pair),
            "reverse": bool(rev),
            "key": key,
            "numeric_radius_tolerance_classified":
                num_radius[(pair, bool(rev))],
            "eps_star_exact": (str(eps_star) if eps_star is not None else None),
            "eps_star_float": (float(eps_star) if eps_star is not None else None),
            "first_crossing": (
                {"stage": best[1], "reaction": best[2], "side": best[3],
                 "slack": str(best[4]), "g": str(best[5])}
                if best else None),
            "bound_lift_to_1_8": (eps_star is None or eps_star >= TARGET),
            "stored_history_exactly_feasible_in_tangent_sets": all(
                s["tangent_box_violating_rows"] == 0
                and s["mass_residual_max_abs"] == "0"
                for s in stage_reports),
            "stages": stage_reports,
        })
        print("PASS audit", key, "eps_*=", histories[-1]["eps_star_float"],
              "lift_to_1/8(bound-wise)=", histories[-1]["bound_lift_to_1_8"],
              "crossing=", histories[-1]["first_crossing"], flush=True)

out = {
    "description": ("Exact bound-lift radii and tangent-feasibility audit of "
                    "the stored floating tangent histories for the historical "
                    "pairs, under the declared rational-WT tangent problem."),
    "base_point": "rational WT reconstruction (S x0 = 0 exactly)",
    "bound_scaling": "disabled bounds scaled from rational x0",
    "target_depth": "1/8",
    "model_sha256": wt["model_sha256"],
    "reference_sha256": wt["reference_sha256"],
    "wt_nonzero_count": len(wt["nonzero_fluxes"]),
    "histories": histories,
    "notes": [
        "Stored tangent vectors are interpreted as exact binary rationals.",
        "eps_* is exact for the bound constraints of the declared problem; "
        "the stored vectors have nonzero exact mass residuals, so no "
        "positive exact handoff is claimed from them.",
        "eps_* < 1/8 rigorously refutes lifting those stored histories to "
        "depth 1/8.",
    ],
}
OUT.write_text(json.dumps(out, indent=2) + "\n")
print("wrote", OUT)
