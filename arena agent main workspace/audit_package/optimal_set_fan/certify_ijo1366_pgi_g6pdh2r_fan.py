#!/usr/bin/env python3
"""Numerically certify a fixed 2D projection of the solver-reported FBA face.

The object is the primary-biomass face at one declared environment, pinned to
the returned stage-1 objective value, and projected to (PGI, G6PDH2r). A
support-oracle outer-hull algorithm checks the projected set at the declared
tolerance. This does not enumerate the full 2,583-dimensional flux-space fan
or the environmental fan, and it is not an exact-rational LP certificate.
"""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path

import cobra
import numpy as np
import scipy.sparse as sp
from cobra.util.array import create_stoichiometric_matrix
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
MODEL_PATH = REPO / "data" / "bigg_models" / "iJO1366.json"
PLAN_PATH = HERE / "PROJECTED_FAN_CERTIFICATION_PLAN_2026-12-07.md"
OUT_PATH = HERE / "IJO1366_PGI_G6PDH2R_PROJECTED_FAN_2026-12-07.json"
GLUCOSE_CAP = 5.0
OXYGEN_CAP = 22.0
SUPPORT_TOL = 5e-7
PRIMAL_TOL = 2e-7
DUAL_TOL = 2e-7
MAX_ITER = 100


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def cross(o: np.ndarray, a: np.ndarray, b: np.ndarray) -> float:
    return float((a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]))


def hull_indices(points: list[np.ndarray], tol: float = 1e-10) -> list[int]:
    """Andrew monotone chain; return CCW indices into original point list."""
    order = sorted(range(len(points)), key=lambda i: (float(points[i][0]), float(points[i][1])))
    unique: list[int] = []
    for i in order:
        if not unique or np.linalg.norm(points[i] - points[unique[-1]], ord=np.inf) > tol:
            unique.append(i)
    if len(unique) <= 1:
        return unique
    lower: list[int] = []
    for i in unique:
        while len(lower) >= 2 and cross(points[lower[-2]], points[lower[-1]], points[i]) <= tol:
            lower.pop()
        lower.append(i)
    upper: list[int] = []
    for i in reversed(unique):
        while len(upper) >= 2 and cross(points[upper[-2]], points[upper[-1]], points[i]) <= tol:
            upper.pop()
        upper.append(i)
    return lower[:-1] + upper[:-1]


def exact_fraction_dual_lower_bound(
    c_min: np.ndarray, A_eq: sp.csr_matrix, b_eq: np.ndarray,
    lb: np.ndarray, ub: np.ndarray, y: np.ndarray,
    lower: np.ndarray, upper: np.ndarray,
) -> tuple[float, float, float, float, float]:
    """Evaluate a valid Lagrangian lower bound exactly over binary-float inputs.

    The LP data and dual arrays are treated as exact rationals represented by
    their IEEE-754 values. For any feasible x, c*x = b*y + lower*x + upper*x
    + r*x, with r=c-A.T*y-lower-upper. Taking each term's minimum over the
    finite variable interval yields a lower bound even when dual signs or
    stationarity are imperfect. The returned float bound is rounded downward.
    """
    F = Fraction.from_float
    c = [F(float(v)) for v in c_min]
    rhs = [F(float(v)) for v in b_eq]
    lo = [F(float(v)) for v in lb]
    hi = [F(float(v)) for v in ub]
    eq_dual = [F(float(v)) for v in y]
    lo_dual = [F(float(v)) for v in lower]
    hi_dual = [F(float(v)) for v in upper]
    matrix = A_eq.tocsc()

    dual_objective = sum((rhs[i] * eq_dual[i] for i in range(len(rhs))), Fraction(0))
    for j in range(len(lo)):
        dual_objective += lo[j] * lo_dual[j] + hi[j] * hi_dual[j]

    sign_correction = Fraction(0)
    residual_correction = Fraction(0)
    for j in range(len(lo)):
        start, stop = int(matrix.indptr[j]), int(matrix.indptr[j + 1])
        aty = sum((F(float(matrix.data[k])) * eq_dual[int(matrix.indices[k])]
                   for k in range(start, stop)), Fraction(0))
        residual = c[j] - aty - lo_dual[j] - hi_dual[j]
        width = hi[j] - lo[j]
        if lo_dual[j] < 0:
            sign_correction += -lo_dual[j] * width
        if hi_dual[j] > 0:
            sign_correction += hi_dual[j] * width
        residual_correction += abs(residual) * max(abs(lo[j]), abs(hi[j]))

    exact_lower = dual_objective - sign_correction - residual_correction
    lower_float = float(exact_lower)
    if F(lower_float) > exact_lower:
        lower_float = float(np.nextafter(lower_float, -np.inf))
    outward_conversion_padding = float(exact_lower - F(lower_float))
    return (
        lower_float,
        float(dual_objective),
        float(sign_correction),
        float(residual_correction),
        outward_conversion_padding,
    )


def solve_stats(res, c_min: np.ndarray, A_eq: sp.csr_matrix, b_eq: np.ndarray,
                lb: np.ndarray, ub: np.ndarray) -> dict[str, float | bool | str]:
    x = np.asarray(res.x)
    y = np.asarray(res.eqlin.marginals)
    lower = np.asarray(res.lower.marginals)
    upper = np.asarray(res.upper.marginals)
    stationarity = np.asarray(c_min - A_eq.T @ y - lower - upper).ravel()
    (residual_adjusted_dual_lower_bound, dual_obj, sign_correction,
     residual_correction, roundoff_padding) = exact_fraction_dual_lower_bound(
        c_min, A_eq, b_eq, lb, ub, y, lower, upper
    )
    bound_violation = max(
        float(np.max(np.maximum(lb - x, 0.0), initial=0.0)),
        float(np.max(np.maximum(x - ub, 0.0), initial=0.0)),
    )
    row_residual = float(np.max(np.abs(A_eq @ x - b_eq), initial=0.0))
    return {
        "max_primal_bound_violation": bound_violation,
        "max_equality_residual": row_residual,
        "max_dual_stationarity_residual": float(np.max(np.abs(stationarity), initial=0.0)),
        "max_lower_dual_sign_violation": float(np.max(np.maximum(-lower, 0.0), initial=0.0)),
        "max_upper_dual_sign_violation": float(np.max(np.maximum(upper, 0.0), initial=0.0)),
        "primal_dual_objective_gap": abs(float(res.fun) - dual_obj),
        "reconstructed_dual_objective_for_minimization": dual_obj,
        "dual_sign_violation_bound_correction": sign_correction,
        "stationarity_residual_bound_correction": residual_correction,
        "outward_float_conversion_padding": roundoff_padding,
        "dual_bound_evaluation": "exact Fraction arithmetic on the binary-float LP inputs and dual multipliers; result converted to float rounded downward",
        "residual_adjusted_dual_lower_bound_for_minimization": residual_adjusted_dual_lower_bound,
        "solver_success": bool(res.success),
    }


def main() -> None:
    if not MODEL_PATH.exists() or not PLAN_PATH.exists():
        raise SystemExit("Model input or frozen plan not found")
    model = cobra.io.load_json_model(str(MODEL_PATH))
    rxns = list(model.reactions)
    ids = [r.id for r in rxns]
    ridx = {rid: i for i, rid in enumerate(ids)}
    for required in ("EX_glc__D_e", "EX_o2_e", "PGI", "G6PDH2r"):
        if required not in ridx:
            raise RuntimeError(f"Required reaction missing from model: {required}")
    objective = np.asarray([float(r.objective_coefficient) for r in rxns])
    if np.count_nonzero(objective) != 1:
        raise RuntimeError(f"Expected one biomass objective reaction, got {np.count_nonzero(objective)}")
    stoich = create_stoichiometric_matrix(model, array_type="lil").tocsr()
    lb = np.asarray([float(r.lower_bound) for r in rxns])
    ub = np.asarray([float(r.upper_bound) for r in rxns])
    lb[ridx["EX_glc__D_e"]] = -GLUCOSE_CAP
    lb[ridx["EX_o2_e"]] = -OXYGEN_CAP
    if not (np.isfinite(lb).all() and np.isfinite(ub).all()):
        raise RuntimeError("This certificate implementation requires finite reaction bounds")
    bounds = list(zip(lb, ub))
    options = {
        "presolve": True,
        "primal_feasibility_tolerance": 1e-9,
        "dual_feasibility_tolerance": 1e-9,
    }
    zero = np.zeros(stoich.shape[0])

    # Stage 1: primary biomass optimum.
    first = linprog(-objective, A_eq=stoich, b_eq=zero, bounds=bounds,
                    method="highs", options=options)
    if not first.success:
        raise RuntimeError(f"Primary FBA failed: {first.message}")
    mu_star = float(objective @ first.x)
    stage1_stats = solve_stats(first, -objective, stoich, zero, lb, ub)
    mu_dual_upper = -float(stage1_stats["residual_adjusted_dual_lower_bound_for_minimization"])
    stage1_primal_dual_gap = mu_dual_upper - mu_star
    stage1_pass = bool(
        stage1_stats["max_primal_bound_violation"] <= PRIMAL_TOL
        and stage1_stats["max_equality_residual"] <= PRIMAL_TOL
        and stage1_stats["max_dual_stationarity_residual"] <= DUAL_TOL
        and stage1_stats["max_lower_dual_sign_violation"] <= DUAL_TOL
        and stage1_stats["max_upper_dual_sign_violation"] <= DUAL_TOL
        and stage1_stats["primal_dual_objective_gap"] <= DUAL_TOL
        and stage1_primal_dual_gap >= -DUAL_TOL
        and stage1_primal_dual_gap <= DUAL_TOL
    )

    # The projected set is the returned primary-optimal face, not a pFBA face.
    face_eq = sp.vstack([stoich, sp.csr_matrix(objective.reshape(1, -1))], format="csr")
    face_rhs = np.r_[zero, mu_star]
    projection = [ridx["PGI"], ridx["G6PDH2r"]]
    flux_reactions = ["PGI", "G6PDH2r"]
    support_cache: dict[tuple[float, float], dict[str, object]] = {}

    def support(w: np.ndarray) -> dict[str, object]:
        norm = float(np.linalg.norm(w))
        if norm == 0:
            raise ValueError("Readout direction must be nonzero")
        w = np.asarray(w, dtype=float) / norm
        key = (float(w[0]), float(w[1]))
        if key in support_cache:
            return support_cache[key]
        objective_max = np.zeros(len(rxns))
        objective_max[projection[0]] = w[0]
        objective_max[projection[1]] = w[1]
        c_min = -objective_max
        res = linprog(c_min, A_eq=face_eq, b_eq=face_rhs, bounds=bounds,
                      method="highs", options=options)
        if not res.success:
            raise RuntimeError(f"Support LP failed for direction {key}: {res.message}")
        point = np.asarray(res.x)[projection]
        primal_value = float(w @ point)
        stats = solve_stats(res, c_min, face_eq, face_rhs, lb, ub)
        # For the minimization objective -w·P, the reconstructed dual objective
        # is a lower bound; negating it gives an upper bound on max w·P.
        dual_value = -float(stats["residual_adjusted_dual_lower_bound_for_minimization"])
        ok = (
            stats["max_primal_bound_violation"] <= PRIMAL_TOL
            and stats["max_equality_residual"] <= PRIMAL_TOL
            and stats["max_dual_stationarity_residual"] <= DUAL_TOL
            and stats["max_lower_dual_sign_violation"] <= DUAL_TOL
            and stats["max_upper_dual_sign_violation"] <= DUAL_TOL
            and stats["primal_dual_objective_gap"] <= DUAL_TOL
        )
        record: dict[str, object] = {
            "direction": [float(w[0]), float(w[1])],
            "point": [float(point[0]), float(point[1])],
            "support_primal": primal_value,
            "support_dual_upper": dual_value,
            "primal_dual_support_gap": float(dual_value - primal_value),
            "residuals": stats,
            "passes_solver_tolerance_checks": bool(ok),
        }
        support_cache[key] = record
        return record

    # Support samples in both signs of the coordinate axes and diagonals.
    directions = [
        np.array([1.0, 0.0]), np.array([-1.0, 0.0]),
        np.array([0.0, 1.0]), np.array([0.0, -1.0]),
        np.array([1.0, 1.0]), np.array([1.0, -1.0]),
        np.array([-1.0, 1.0]), np.array([-1.0, -1.0]),
    ]
    sampled: list[dict[str, object]] = [support(w) for w in directions]
    points: list[np.ndarray] = [np.asarray(r["point"], dtype=float) for r in sampled]
    completion_iterations = []
    complete = False
    singleton_bounds = []
    final_edges = []
    fans = []
    hi = hull_indices(points)
    singleton_case = len(hi) == 1

    # A support upper bound in +e_j and -e_j bounds the entire projected set's
    # coordinate width. If both widths are below tolerance, certify a singleton
    # at this declared numerical resolution (not an exact-arithmetic dimension).
    if len(hi) == 1:
        singleton_point = np.mean(np.asarray(points, dtype=float), axis=0)
        singleton_residuals_pass = True
        for axis, label in enumerate(flux_reactions):
            e = np.zeros(2)
            e[axis] = 1.0
            upper_record = support(e)
            lower_record = support(-e)
            lower_bound = -float(lower_record["support_dual_upper"])
            upper_bound = float(upper_record["support_dual_upper"])
            width_bound = upper_bound - lower_bound
            checks_pass = bool(
                upper_record["passes_solver_tolerance_checks"]
                and lower_record["passes_solver_tolerance_checks"]
                and width_bound >= -DUAL_TOL
                and width_bound <= SUPPORT_TOL
            )
            singleton_residuals_pass = singleton_residuals_pass and checks_pass
            singleton_bounds.append({
                "projected_coordinate": label,
                "lower_bound_from_negative_direction_dual": lower_bound,
                "upper_bound_from_positive_direction_dual": upper_bound,
                "certified_width_upper_bound": width_bound,
                "positive_direction_support_certificate": upper_record,
                "negative_direction_support_certificate": lower_record,
                "passes_tolerance_check": checks_pass,
            })
        complete = singleton_residuals_pass
        completion_iterations.append({
            "iteration": 1,
            "classification": "singleton_at_declared_support_tolerance" if complete else "singleton_unresolved",
            "n_initial_support_points": len(points),
            "n_distinct_support_points_at_1e-10": len(hi),
            "max_coordinate_width_upper_bound": max(
                (x["certified_width_upper_bound"] for x in singleton_bounds), default=float("inf")
            ),
        })
        polygon = [singleton_point]
        area = 0.0
        fans = [{
            "vertex_index": 0,
            "projected_flux_vertex_representative": [float(singleton_point[0]), float(singleton_point[1])],
            "normal_cone": "R^2 at the singleton scale resolved by the declared tolerance",
            "fan_type": "single full-dimensional normal cone; no polygon edges",
        }]
        max_support_gap = max(
            (x["certified_width_upper_bound"] for x in singleton_bounds), default=float("inf")
        )
        all_checks = stage1_pass and complete and all(
            x["positive_direction_support_certificate"]["passes_solver_tolerance_checks"]
            and x["negative_direction_support_certificate"]["passes_solver_tolerance_checks"]
            for x in singleton_bounds
        )
    else:
        if len(hi) < 3:
            raise RuntimeError(
                "Projected set appears one-dimensional at current tolerance; "
                "this runner does not silently treat a segment as a polygon"
            )
        for iteration in range(1, MAX_ITER + 1):
            hi = hull_indices(points)
            candidates: list[tuple[np.ndarray, dict[str, object], float]] = []
            edge_checks = []
            for pos, i in enumerate(hi):
                j = hi[(pos + 1) % len(hi)]
                a, b = points[i], points[j]
                edge = b - a
                normal = np.array([edge[1], -edge[0]], dtype=float)
                normal /= np.linalg.norm(normal)
                result = support(normal)
                hull_value = float(normal @ a)
                primal_excess = float(result["support_primal"]) - hull_value
                dual_excess = float(result["support_dual_upper"]) - hull_value
                edge_checks.append({
                    "edge_start": [float(a[0]), float(a[1])],
                    "edge_end": [float(b[0]), float(b[1])],
                    "outward_unit_normal": [float(normal[0]), float(normal[1])],
                    "hull_support": hull_value,
                    "oracle_primal_support": result["support_primal"],
                    "oracle_dual_upper": result["support_dual_upper"],
                    "primal_excess_over_hull": primal_excess,
                    "dual_upper_excess_over_hull": dual_excess,
                    "oracle_residuals_pass": result["passes_solver_tolerance_checks"],
                })
                if primal_excess > SUPPORT_TOL:
                    candidates.append((np.asarray(result["point"], dtype=float), result, dual_excess))
            completion_iterations.append({
                "iteration": iteration,
                "n_hull_vertices": len(hi),
                "n_edge_queries": len(edge_checks),
                "max_primal_edge_excess": max(x["primal_excess_over_hull"] for x in edge_checks),
                "max_dual_upper_edge_excess": max(x["dual_upper_excess_over_hull"] for x in edge_checks),
                "n_new_support_points": len(candidates),
            })
            if not candidates:
                final_edges = edge_checks
                complete = (
                    max(x["dual_upper_excess_over_hull"] for x in edge_checks) <= SUPPORT_TOL
                    and all(x["oracle_residuals_pass"] for x in edge_checks)
                )
                break
            added = 0
            for point, result, _ in candidates:
                if all(np.linalg.norm(point - old, ord=np.inf) > 1e-9 for old in points):
                    points.append(point)
                    sampled.append(result)
                    added += 1
            if added == 0:
                # A primal point did not expand the hull but its dual bound did; this is
                # unresolved at the current tolerance, not a successful completion.
                final_edges = edge_checks
                break
        else:
            final_edges = []

        hi = hull_indices(points)
        polygon = [points[i] for i in hi]
        area = 0.5 * abs(sum(
            polygon[i][0] * polygon[(i + 1) % len(polygon)][1]
            - polygon[(i + 1) % len(polygon)][0] * polygon[i][1]
            for i in range(len(polygon))
        ))
        edge_normals = []
        for i, a in enumerate(polygon):
            b = polygon[(i + 1) % len(polygon)]
            edge = b - a
            n = np.array([edge[1], -edge[0]], dtype=float)
            n /= np.linalg.norm(n)
            edge_normals.append(n)
        for i, a in enumerate(polygon):
            outgoing = edge_normals[i]
            incoming = edge_normals[(i - 1) % len(edge_normals)]
            angle = float(np.degrees(np.arctan2(outgoing[1], outgoing[0])) % 360.0)
            fans.append({
                "vertex_index": i,
                "projected_flux_vertex": [float(a[0]), float(a[1])],
                "incoming_edge_normal": [float(incoming[0]), float(incoming[1])],
                "outgoing_edge_normal": [float(outgoing[0]), float(outgoing[1])],
                "outgoing_edge_normal_angle_degrees": angle,
                "normal_cone_is_conic_hull_of_incident_edge_normals": True,
            })
        # Re-evaluate every final outward edge normal after the final hull is fixed.
        final_edges = []
        for i, a in enumerate(polygon):
            b = polygon[(i + 1) % len(polygon)]
            edge = b - a
            n = np.array([edge[1], -edge[0]], dtype=float)
            n /= np.linalg.norm(n)
            result = support(n)
            hull_value = float(n @ a)
            final_edges.append({
                "edge_index": i,
                "edge_start": [float(a[0]), float(a[1])],
                "edge_end": [float(b[0]), float(b[1])],
                "outward_unit_normal": [float(n[0]), float(n[1])],
                "hull_support": hull_value,
                "oracle_primal_support": result["support_primal"],
                "oracle_dual_upper": result["support_dual_upper"],
                "dual_upper_excess_over_hull": float(result["support_dual_upper"] - hull_value),
                "residuals": result["residuals"],
                "passes_solver_tolerance_checks": result["passes_solver_tolerance_checks"],
            })
        max_support_gap = max((r["dual_upper_excess_over_hull"] for r in final_edges), default=float("inf"))
        all_checks = stage1_pass and complete and max_support_gap <= SUPPORT_TOL and all(r["passes_solver_tolerance_checks"] for r in final_edges)

    status = (
        "PASS_SINGLETON_AT_DECLARED_NUMERICAL_TOLERANCE"
        if all_checks and singleton_case
        else "PASS_NUMERICAL_PROJECTED_FAN_CERTIFICATE"
        if all_checks
        else "INCOMPLETE_OR_TOLERANCE_FAILURE"
    )
    out = {
        "review_date": "2026-12-07",
        "status": status,
        "certification_scope": "projection of the solver-reported primary-biomass face onto PGI/G6PDH2r at one fixed environment; no claim about the exact-rational primary-optimal set, full reaction-space fan, or environmental fan",
        "fan_certificate_interpretation": "the computed normal fan is for this fixed 2D readout projection of the solver-reported biomass face; support widths are resolved at the stated tolerance, and exact affine dimension or exact LP optimality is not claimed",
        "model_id": model.id,
        "model_path_from_repository_root": "data/bigg_models/iJO1366.json",
        "model_sha256": sha256(MODEL_PATH),
        "model_n_reactions": len(rxns),
        "model_n_metabolites": stoich.shape[0],
        "environment": {
            "glucose_uptake_capacity": GLUCOSE_CAP,
            "oxygen_uptake_capacity": OXYGEN_CAP,
            "glucose_exchange_id": "EX_glc__D_e",
            "oxygen_exchange_id": "EX_o2_e",
            "all_other_bounds": "unchanged from model JSON",
        },
        "primary_biomass_objective_reactions": [ids[i] for i in np.flatnonzero(objective)],
        "optimal_set_definition": "The numerical support LPs pin c^T v to the stage-1 solver-reported objective value at this environment; this is a floating-point face slice, not an exact-rational primary optimum.",
        "primary_biomass_objective_at_solver_primal": mu_star,
        "primary_biomass_dual_upper_bound_for_binary_float_lp_data": mu_dual_upper,
        "primary_biomass_solver_primal_to_dual_upper_gap": stage1_primal_dual_gap,
        "stage1_primal_dual_residuals": stage1_stats,
        "stage1_primal_dual_checks_pass": stage1_pass,
        "projection_reactions": flux_reactions,
        "projected_coordinate_width_certificates": singleton_bounds,
        "projection_indices_in_model_order": projection,
        "projection_ambient_dimension": 2,
        "projection_affine_dimension_at_declared_tolerance": 0 if singleton_case else 2,
        "projection_dimension_interpretation": "singleton resolved at coordinate-support tolerance" if singleton_case else "two-dimensional polygon",
        "polygon_vertex_count": len(polygon),
        "polygon_edge_count": 0 if singleton_case else len(polygon),
        "projected_polygon_vertices_ccw_or_singleton_representative": [[float(p[0]), float(p[1])] for p in polygon],
        "polygon_area": float(area),
        "normal_fan_vertex_cones": fans,
        "initial_support_queries": len(directions),
        "unique_support_queries_cached": len(support_cache),
        "support_oracle_certificates": list(support_cache.values()),
        "completion_iterations": completion_iterations,
        "final_edge_support_certificates": final_edges,
        "max_projected_width_or_edge_support_excess": float(max_support_gap),
        "support_tolerance": SUPPORT_TOL,
        "primal_residual_tolerance": PRIMAL_TOL,
        "dual_residual_tolerance": DUAL_TOL,
        "all_projected_set_support_checks_pass": bool(all_checks),
        "numerical_method": "SciPy linprog with HiGHS; dual lower bounds are re-evaluated with exact Fraction arithmetic on the binary-float LP inputs and solver multipliers, then converted downward; primal feasibility, model construction, and the stage-1 face pin remain floating-point",
        "limits": [
            "This is not a full fan in all reaction coordinates.",
            "It does not certify the environmental fan over a 2D glucose–oxygen domain.",
            "The projected set is the solver-reported primary-biomass face, not the exact-rational primary-optimal set, pFBA face, or tolerance-banded lexicographic set.",
            "Exact rational evaluation of the dual residual correction does not make primal feasibility or stage-1 optimality exact; this remains a solver-tolerance numerical certificate.",
        ],
    }
    OUT_PATH.write_text(json.dumps(out, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": out["status"],
        "primary_biomass_objective_at_solver_primal": mu_star,
        "primary_biomass_dual_upper_bound_for_binary_float_lp_data": mu_dual_upper,
        "projection_reactions": flux_reactions,
        "polygon_vertex_count": len(polygon),
        "polygon_area": area,
        "max_projected_width_or_edge_support_excess": max_support_gap,
        "all_projected_set_support_checks_pass": bool(all_checks),
        "output": str(OUT_PATH),
    }, indent=2))


if __name__ == "__main__":
    main()
