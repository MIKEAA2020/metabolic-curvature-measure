#!/usr/bin/env python3
"""Check outer-vertex attainment over each finite-direction cell.

For every 24-support-plane environmental cell, define the exact-Fraction
outer polygon P(q) as the intersection of the dual support halfplanes. Each
pair of nonparallel support planes defines an affine candidate vertex z_ij(q).
The script constructs the exact environmental region where that intersection
is a feasible P(q) vertex. At every vertex of each positive-area pair region,
it solves in the sum direction d_i+d_j and checks whether the primal projected
witness matches z_ij(q), with primal residuals recorded. Since z_ij is affine
in q, convex combinations of the vertex witnesses provide a cellwise lower
witness on each pair region, up to declared solver tolerances.

This is a numerical/tolerance proof attempt for the solver-pinned affine
primary face. It does not establish exact-rational primary optimality, and
floating primal residuals are not an exact feasibility proof.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import sys
import time
from fractions import Fraction
from pathlib import Path
from typing import Any

import scipy

HERE = Path(__file__).resolve().parent
SOURCE_PATH = HERE / "certify_ijo1366_projected_environmental_fan.py"
BASE_PATH = HERE / "IJO1366_PGI_G6PDH2R_ENVIRONMENTAL_FAN_2026-12-07.json"
ROUND2_PATH = HERE / "IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND2_2026-12-07.json"
OUTPUT_PATH = HERE / "IJO1366_PGI_G6PDH2R_OUTER_VERTEX_ATTAINMENT_2026-12-07.json"
PARTIAL_PATH = HERE / "IJO1366_PGI_G6PDH2R_OUTER_VERTEX_ATTAINMENT_PROGRESS.json"
VERTEX_MATCH_TOLERANCE = 1e-6
PRIMAL_RESIDUAL_TOLERANCE = 2e-7


def load_runner():
    spec = importlib.util.spec_from_file_location("ijo1366_projected_fan_runner", SOURCE_PATH)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load runner at {SOURCE_PATH}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def affine_intersection_planes(
    direction_i: tuple[Fraction, Fraction], plane_i: tuple[Fraction, Fraction, Fraction],
    direction_j: tuple[Fraction, Fraction], plane_j: tuple[Fraction, Fraction, Fraction],
) -> tuple[tuple[Fraction, Fraction, Fraction],
           tuple[Fraction, Fraction, Fraction]] | None:
    ai, bi = direction_i
    aj, bj = direction_j
    determinant = ai * bj - bi * aj
    if determinant == 0:
        return None
    x_plane = tuple((plane_i[k] * bj - bi * plane_j[k]) / determinant
                    for k in range(3))
    y_plane = tuple((ai * plane_j[k] - plane_i[k] * aj) / determinant
                    for k in range(3))
    return x_plane, y_plane


def pair_vertex_region(
    runner,
    domain: list[tuple[Fraction, Fraction]],
    directions: list[tuple[Fraction, Fraction]],
    planes: list[tuple[Fraction, Fraction, Fraction]],
    i: int,
    j: int,
) -> tuple[list[tuple[Fraction, Fraction]],
           tuple[Fraction, Fraction, Fraction],
           tuple[Fraction, Fraction, Fraction]] | None:
    intersection = affine_intersection_planes(
        directions[i], planes[i], directions[j], planes[j])
    if intersection is None:
        return None
    x_plane, y_plane = intersection
    region = list(domain)
    for k, (normal, upper) in enumerate(zip(directions, planes)):
        if k == i or k == j:
            continue
        # d_k . z_ij(q) <= U_k(q), clipped in environmental q-space.
        line = tuple(normal[0] * x_plane[t] + normal[1] * y_plane[t] - upper[t]
                     for t in range(3))
        values = [runner.plane_value(line, point) for point in region]
        if values and min(values) > 0:
            return None
        region = runner.clip_halfplane(region, line)
        if len(region) < 3 or runner.polygon_area2(region) == 0:
            return None
    return region, x_plane, y_plane


def main() -> None:
    t0 = time.time()
    for path in (SOURCE_PATH, BASE_PATH, ROUND2_PATH):
        if not path.is_file():
            raise FileNotFoundError(path)
    runner = load_runner()
    base = json.loads(BASE_PATH.read_text())
    round2 = json.loads(ROUND2_PATH.read_text())
    solver = runner.ParametricFBA()
    old_cells = {
        (int(cell["primary_triangle_index"]),
         int(cell["candidate_cell_index_within_triangle"])): cell
        for cell in base["candidate_environmental_support_cells"]
    }
    region_rows: list[dict[str, Any]] = []
    triangle_summaries: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    progress_start = time.time()
    completed_triangles: set[int] = set()
    if PARTIAL_PATH.exists():
        partial = json.loads(PARTIAL_PATH.read_text())
        if (partial.get("inputs", {}).get(BASE_PATH.name) == sha256(BASE_PATH)
                and partial.get("inputs", {}).get(ROUND2_PATH.name) == sha256(ROUND2_PATH)
                and partial.get("inputs", {}).get(SOURCE_PATH.name) == sha256(SOURCE_PATH)):
            completed_triangles = set(map(int, partial.get("completed_primary_triangles", [])))
            region_rows = list(partial.get("pair_vertex_regions", []))
            triangle_summaries = list(partial.get("triangle_summaries", []))
            failures = list(partial.get("failures", []))

    for triangle_index in range(len(base["primary_triangles"])):
        if triangle_index in completed_triangles:
            continue
        triangle = base["primary_triangles"][triangle_index]
        phi = tuple(Fraction(value) for value in
                    triangle["solver_primal_value_plane_exact_binary_fraction"])
        triangle_cells = [cell for cell in round2["refined_candidate_environmental_cells"]
                          if int(cell["primary_triangle_index"]) == triangle_index]
        cell_region_count = 0
        cell_vertex_checks = 0
        triangle_max_match = 0.0
        triangle_max_residual = 0.0
        triangle_max_combined_dual_gap = 0.0
        triangle_query_start = len(solver.support_cache)

        for global_cell_index, cell in enumerate(round2["refined_candidate_environmental_cells"]):
            if int(cell["primary_triangle_index"]) != triangle_index:
                continue
            old_index = int(cell["old_candidate_cell_index"])
            base_cell = old_cells[(triangle_index, old_index)]
            support_rows = list(base_cell["candidate_support_halfplanes"])
            support_rows.extend(cell["new_support_planes"])
            if len(support_rows) != 24:
                raise RuntimeError(f"Expected 24 support planes in cell {global_cell_index}")
            directions = [tuple(Fraction.from_float(float(value))
                                for value in support["direction"])
                          for support in support_rows]
            upper_planes = [tuple(Fraction(value) for value in
                                  support["dual_upper_plane_exact_binary_fraction"])
                            for support in support_rows]
            domain = [tuple(Fraction(value) for value in point)
                      for point in cell["environment_polygon_exact_fraction"]]

            for i in range(24):
                for j in range(i + 1, 24):
                    pair_region = pair_vertex_region(
                        runner, domain, directions, upper_planes, i, j)
                    if pair_region is None:
                        continue
                    env_region, x_plane, y_plane = pair_region
                    cell_region_count += 1
                    vertex_witnesses = []
                    for theta in env_region:
                        z = (runner.plane_value(x_plane, theta),
                             runner.plane_value(y_plane, theta))
                        pair_direction_exact = (
                            directions[i][0] + directions[j][0],
                            directions[i][1] + directions[j][1],
                        )
                        pair_direction = tuple(float(value)
                                               for value in pair_direction_exact)
                        try:
                            record = solver.solve_support(theta, phi, pair_direction)
                            projected = (
                                float(record.result.x[solver.projection[0]]),
                                float(record.result.x[solver.projection[1]]),
                            )
                            error = math.hypot(projected[0] - float(z[0]),
                                               projected[1] - float(z[1]))
                            max_residual = max(record.max_equality_residual,
                                               record.max_bound_violation)
                            combined_dual_gap = max(
                                0.0, float(runner.plane_value(record.plane_upper, theta))
                                - record.primal_value)
                            triangle_max_match = max(triangle_max_match, error)
                            triangle_max_residual = max(triangle_max_residual, max_residual)
                            triangle_max_combined_dual_gap = max(
                                triangle_max_combined_dual_gap, combined_dual_gap)
                            cell_vertex_checks += 1
                            passed = (
                                error <= VERTEX_MATCH_TOLERANCE
                                and record.max_equality_residual <= PRIMAL_RESIDUAL_TOLERANCE
                                and record.max_bound_violation <= PRIMAL_RESIDUAL_TOLERANCE
                            )
                            vertex_witnesses.append({
                                "environment_point_exact_fraction": [str(value) for value in theta],
                                "outer_vertex_exact_fraction": [str(z[0]), str(z[1])],
                                "primal_projected_witness": list(projected),
                                "coordinate_match_error": error,
                                "max_equality_residual": record.max_equality_residual,
                                "max_bound_violation": record.max_bound_violation,
                                "combined_direction_primal_dual_gap": combined_dual_gap,
                                "witness_pass_declared_tolerances": passed,
                            })
                            if not passed:
                                failures.append({
                                    "primary_triangle_index": triangle_index,
                                    "candidate_cell_index": global_cell_index,
                                    "support_pair": [i, j],
                                    "environment_point_exact_fraction": [str(value) for value in theta],
                                    "coordinate_match_error": error,
                                    "max_equality_residual": record.max_equality_residual,
                                    "max_bound_violation": record.max_bound_violation,
                                })
                        except Exception as exc:
                            vertex_witnesses.append({
                                "environment_point_exact_fraction": [str(value) for value in theta],
                                "outer_vertex_exact_fraction": [str(z[0]), str(z[1])],
                                "error_type": type(exc).__name__,
                                "error": str(exc),
                                "witness_pass_declared_tolerances": False,
                            })
                            failures.append({
                                "primary_triangle_index": triangle_index,
                                "candidate_cell_index": global_cell_index,
                                "support_pair": [i, j],
                                "environment_point_exact_fraction": [str(value) for value in theta],
                                "error_type": type(exc).__name__,
                                "error": str(exc),
                            })
                    region_rows.append({
                        "primary_triangle_index": triangle_index,
                        "refined_candidate_cell_index": global_cell_index,
                        "old_candidate_cell_index": old_index,
                        "support_pair_indices": [i, j],
                        "support_pair_names": [support_rows[i]["support_name"],
                                                support_rows[j]["support_name"]],
                        "support_pair_directions_exact_binary_fraction": [
                            [str(value) for value in directions[i]],
                            [str(value) for value in directions[j]],
                        ],
                        "combined_direction_for_primal_witness": [
                            float(directions[i][0] + directions[j][0]),
                            float(directions[i][1] + directions[j][1]),
                        ],
                        "outer_vertex_affine_x_exact_fraction": [str(x) for x in x_plane],
                        "outer_vertex_affine_y_exact_fraction": [str(y) for y in y_plane],
                        "environmental_pair_region_exact_fraction": [
                            [str(x), str(y)] for x, y in env_region
                        ],
                        "pair_region_doubled_area_exact_fraction": str(
                            abs(runner.polygon_area2(env_region))),
                        "vertex_witnesses": vertex_witnesses,
                    })

        summary = {
            "primary_triangle_index": triangle_index,
            "refined_environment_cell_count": len(triangle_cells),
            "positive_area_outer_vertex_pair_regions": cell_region_count,
            "pair_region_vertex_witness_checks": cell_vertex_checks,
            "support_lp_cache_entries_added": len(solver.support_cache) - triangle_query_start,
            "max_outer_vertex_coordinate_match_error": triangle_max_match,
            "max_primal_residual": triangle_max_residual,
            "max_combined_direction_primal_dual_gap": triangle_max_combined_dual_gap,
            "all_witness_checks_pass": not any(
                row.get("primary_triangle_index") == triangle_index for row in failures),
        }
        triangle_summaries.append(summary)
        completed_triangles.add(triangle_index)
        partial = {
            "status": "IN_PROGRESS_OUTER_VERTEX_ATTAINMENT",
            "inputs": {
                BASE_PATH.name: sha256(BASE_PATH),
                ROUND2_PATH.name: sha256(ROUND2_PATH),
                SOURCE_PATH.name: sha256(SOURCE_PATH),
            },
            "completed_primary_triangles": sorted(completed_triangles),
            "triangle_summaries": triangle_summaries,
            "pair_vertex_regions": region_rows,
            "failures": failures,
        }
        PARTIAL_PATH.write_text(json.dumps(partial, indent=2) + "\n")
        print(json.dumps({
            "completed_triangle": triangle_index,
            **summary,
            "elapsed_seconds": time.time() - progress_start,
        }), flush=True)

    query_count = sum(row["support_lp_cache_entries_added"] for row in triangle_summaries)
    all_pairs_pass = (len(triangle_summaries) == len(base["primary_triangles"])
                      and not failures
                      and all(row["all_witness_checks_pass"] for row in triangle_summaries))
    max_match = max((row["max_outer_vertex_coordinate_match_error"]
                     for row in triangle_summaries), default=0.0)
    max_residual = max((row["max_primal_residual"] for row in triangle_summaries), default=0.0)
    out = {
        "review_date": "2026-12-07",
        "status": ("NUMERICAL_TOLERANCE_OUTER_VERTEX_ATTAINMENT_PASS_FOR_SOLVER_PINNED_FACE"
                   if all_pairs_pass else
                   "INCOMPLETE_OUTER_VERTEX_ATTAINMENT_WITNESS_CHECKS"),
        "inputs": {
            BASE_PATH.name: sha256(BASE_PATH),
            ROUND2_PATH.name: sha256(ROUND2_PATH),
            SOURCE_PATH.name: sha256(SOURCE_PATH),
        },
        "software": {
            "python": sys.version.split()[0],
            "cobra": runner.cobra.__version__,
            "numpy": runner.np.__version__,
            "scipy": scipy.__version__,
            "outer_vertex_coordinate_match_tolerance": VERTEX_MATCH_TOLERANCE,
            "primal_residual_tolerance": PRIMAL_RESIDUAL_TOLERANCE,
        },
        "scope": {
            "projection": base["projection"]["reaction_coordinates"],
            "environmental_domain": base["environmental_domain"],
            "support_direction_count": 24,
            "primary_face_exact_rationally_certified": False,
            "full_reaction_space_fan_certified": False,
            "support_upper_bounds": "Exact Fraction dual planes for binary-float LP data; exact intersection geometry in environmental and projected coordinates.",
            "lower_witnesses": "Floating-point HiGHS primal solutions, residual checked; their convex interpolation is valid only to the declared solver tolerances.",
            "pair_region_argument": "For each bounded, nonempty 24-halfplane outer polygon P(q), every vertex is defined by at least one nonparallel active support-plane pair. The exact pair-validity regions cover the environmental cell interiors; each region's vertex witnesses are checked, and affine feasibility permits convex interpolation over the region.",
        },
        "coverage": {
            "primary_triangles": len(triangle_summaries),
            "refined_support_environment_cells": len(round2["refined_candidate_environmental_cells"]),
            "outer_vertex_pair_regions": len(region_rows),
            "outer_vertex_pair_region_vertices_checked": sum(
                row["pair_region_vertex_witness_checks"] for row in triangle_summaries),
            "unique_support_lp_cache_entries_added": query_count,
            "failed_witness_checks": len(failures),
            "max_outer_vertex_coordinate_match_error": max_match,
            "max_primal_residual": max_residual,
            "all_pair_region_vertex_witnesses_pass": all_pairs_pass,
            "finite_support_outer_polytope_attainment_tolerance_certified": all_pairs_pass,
            "exact_rational_primary_optimal_set_certified": False,
            "full_environmental_normal_fan_exactly_certified": False,
        },
        "triangle_summaries": triangle_summaries,
        "pair_vertex_regions": region_rows,
        "failures": failures,
        "limitations": [
            "This certifies only the floating-point solver-pinned affine primary face to declared numerical tolerances, not the exact-rational primary-optimal face.",
            "The primal witness vectors are used in the replay and summarized by projection/residual; full 2,583-coordinate vectors are not embedded in this JSON.",
            "Primal feasibility is residual-checked, not proven exact; no rigorous Hoffman correction is applied to convert residuals into an exact feasible flux.",
            "The 24-ray outer polygon is proven equal only up to declared primal witness tolerances and the binary-float LP model.",
            "This remains a 2D projection certificate attempt, not the 2,583-reaction-coordinate fan.",
        ],
        "runtime_seconds": time.time() - t0,
    }
    OUTPUT_PATH.write_text(json.dumps(out, indent=2) + "\n")
    PARTIAL_PATH.unlink(missing_ok=True)
    print(json.dumps({
        "status": out["status"],
        **out["coverage"],
        "runtime_seconds": out["runtime_seconds"],
        "output": str(OUTPUT_PATH),
    }, indent=2))


if __name__ == "__main__":
    main()
