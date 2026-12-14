#!/usr/bin/env python3
"""Tighter-tolerance recheck of candidate-cell interior normal discrepancies.

The centroid audit flags cells where a centroid polygon edge normal was more
than 1e-3 (Euclidean distance between unit vectors) from every pointwise edge
normal observed at that cell's vertices. This script re-solves those centers
and vertices at a tighter support gap tolerance before treating the flags as
anything more than solver/tolerance artifacts. It remains exploratory; even a
persistent discrepancy does not prove an exact environmental fan transition.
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
CENTROID_PATH = HERE / "IJO1366_PGI_G6PDH2R_INTERIOR_CELL_PROBES_2026-12-07.json"
OUTPUT_PATH = HERE / "IJO1366_PGI_G6PDH2R_INTERIOR_NORMAL_RECHECK_2026-12-07.json"
SUPPORT_TOLERANCE = 1e-7
NORMAL_DISTANCE_THRESHOLD = 1e-3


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


def unit(direction: tuple[float, float]) -> tuple[float, float]:
    norm = math.hypot(*direction)
    if norm == 0:
        raise ValueError("Zero direction")
    return direction[0] / norm, direction[1] / norm


def point_key(triangle_index: int, point: tuple[Fraction, Fraction]):
    return triangle_index, point


def summarize_hull(hull: dict[str, Any]) -> dict[str, Any]:
    certs = hull["support_direction_certificates"]
    return {
        "dimension_at_declared_tolerance": hull["dimension_at_tolerance"],
        "numeric_hull_dimension": hull["numeric_hull_dimension"],
        "hull_vertices_ccw": hull["hull_vertices_ccw"],
        "normal_fan_edge_directions": hull["normal_fan_edge_directions"],
        "endpoint_support_directions": hull["endpoint_support_directions"],
        "n_support_directions_queried": hull["n_support_directions_queried"],
        "max_pointwise_dual_excess_over_hull": max((
            float(cert["dual_upper_bound"]) - float(cert["hull_support"])
            for cert in certs), default=0.0),
        "max_pointwise_primal_dual_gap": max((
            float(cert["max_primal_dual_gap"]) for cert in certs), default=0.0),
        "max_equality_residual": max((
            float(cert.get("max_equality_residual", 0.0)) for cert in certs), default=0.0),
        "max_bound_violation": max((
            float(cert.get("max_bound_violation", 0.0)) for cert in certs), default=0.0),
        "support_direction_certificates": certs,
    }


def main() -> None:
    t0 = time.time()
    for path in (SOURCE_PATH, BASE_PATH, CENTROID_PATH):
        if not path.is_file():
            raise FileNotFoundError(path)
    runner = load_runner()
    base = json.loads(BASE_PATH.read_text())
    centroid_audit = json.loads(CENTROID_PATH.read_text())
    solver = runner.ParametricFBA()

    cache: dict[tuple[int, tuple[Fraction, Fraction]], dict[str, Any]] = {}
    point_failures: list[dict[str, Any]] = []

    def probe(triangle_index: int, theta: tuple[Fraction, Fraction]) -> dict[str, Any] | None:
        key = point_key(triangle_index, theta)
        if key in cache:
            return cache[key]
        phi = tuple(Fraction(value) for value in base["primary_triangles"][triangle_index]
                    ["solver_primal_value_plane_exact_binary_fraction"])
        try:
            raw = runner.pointwise_projected_fan(
                solver, theta, phi, tolerance=SUPPORT_TOLERANCE)
            row = summarize_hull(raw)
            row["environment_point_exact_fraction"] = [str(value) for value in theta]
            row["environment_point"] = [float(value) for value in theta]
            cache[key] = row
            return row
        except Exception as exc:
            point_failures.append({
                "primary_triangle_index": triangle_index,
                "environment_point_exact_fraction": [str(value) for value in theta],
                "error_type": type(exc).__name__,
                "error": str(exc),
            })
            return None

    cell_rows: list[dict[str, Any]] = []
    for flagged in centroid_audit["interior_normal_observations"]:
        cell_index = int(flagged["candidate_cell_index"])
        cell = base["candidate_environmental_support_cells"][cell_index]
        triangle_index = int(cell["primary_triangle_index"])
        center = tuple(Fraction(value) for value in
                       flagged["environment_centroid_exact_fraction"])
        vertices = [tuple(Fraction(x) for x in point)
                    for point in cell["environment_polygon_exact_fraction"]]
        center_hull = probe(triangle_index, center)
        vertex_hulls = [probe(triangle_index, point) for point in vertices]
        if center_hull is None or any(row is None for row in vertex_hulls):
            cell_rows.append({
                "candidate_cell_index": cell_index,
                "primary_triangle_index": triangle_index,
                "center_exact_fraction": [str(value) for value in center],
                "all_points_certified_at_tighter_tolerance": False,
                "boundary_probe_count": len(vertices),
            })
            continue

        center_normals = center_hull["normal_fan_edge_directions"]
        boundary_normals = [
            direction for row in vertex_hulls
            for direction in row["normal_fan_edge_directions"]
        ]
        nearest_boundary_distances: list[float | None] = []
        for direction in center_normals:
            d = unit(tuple(map(float, direction)))
            nearest_boundary_distances.append(min((
                math.hypot(d[0] - unit(tuple(map(float, other)))[0],
                           d[1] - unit(tuple(map(float, other)))[1])
                for other in boundary_normals), default=None))

        boundary_dimensions = sorted({
            str(row["dimension_at_declared_tolerance"]) for row in vertex_hulls
        })
        cell_rows.append({
            "candidate_cell_index": cell_index,
            "primary_triangle_index": triangle_index,
            "center_exact_fraction": [str(value) for value in center],
            "center": [float(value) for value in center],
            "all_points_certified_at_tighter_tolerance": True,
            "support_gap_tolerance": SUPPORT_TOLERANCE,
            "dimension_tolerance": runner.PROJECTED_DIMENSION_TOL,
            "center_hull": center_hull,
            "boundary_vertex_hulls": vertex_hulls,
            "boundary_dimensions_at_declared_tolerance": boundary_dimensions,
            "center_dimension_not_seen_at_boundary_vertices":
                center_hull["dimension_at_declared_tolerance"] not in boundary_dimensions,
            "nearest_boundary_normal_distance_per_center_edge_normal":
                nearest_boundary_distances,
            "center_edge_normals_over_threshold_from_every_boundary_normal": sum(
                distance is not None and distance > NORMAL_DISTANCE_THRESHOLD
                for distance in nearest_boundary_distances),
        })

    valid_cells = [row for row in cell_rows if row.get("all_points_certified_at_tighter_tolerance")]
    discrepancy_cells = [
        row for row in valid_cells
        if row["center_edge_normals_over_threshold_from_every_boundary_normal"] > 0
    ]
    output = {
        "review_date": "2026-12-07",
        "status": "INCOMPLETE_TIGHTER_TOLERANCE_INTERIOR_NORMAL_RECHECK",
        "input_artifacts": {
            BASE_PATH.name: sha256(BASE_PATH),
            CENTROID_PATH.name: sha256(CENTROID_PATH),
            SOURCE_PATH.name: sha256(SOURCE_PATH),
        },
        "software": {
            "python": sys.version.split()[0],
            "cobra": runner.cobra.__version__,
            "numpy": runner.np.__version__,
            "scipy": scipy.__version__,
            "support_gap_tolerance": SUPPORT_TOLERANCE,
            "dimension_tolerance": runner.PROJECTED_DIMENSION_TOL,
            "normal_distance_threshold": NORMAL_DISTANCE_THRESHOLD,
        },
        "scope": {
            "interpretation": "Recheck only of cells flagged by the first centroid audit; not exhaustive over all candidate cells.",
            "primary_face_exact_rationally_certified": False,
            "full_environmental_normal_fan_certified": False,
        },
        "coverage": {
            "candidate_cells_rechecked": len(cell_rows),
            "cells_with_all_center_and_vertex_hulls_certified": len(valid_cells),
            "pointwise_hull_failures": len(point_failures),
            "cells_with_center_edge_normal_farther_than_threshold_from_every_vertex_normal":
                len(discrepancy_cells),
            "cells_with_center_dimension_absent_from_vertex_dimensions": sum(
                row.get("center_dimension_not_seen_at_boundary_vertices", False)
                for row in valid_cells),
            "max_pointwise_dual_excess_over_hull": max((
                max([row["center_hull"]["max_pointwise_dual_excess_over_hull"]]
                    + [h["max_pointwise_dual_excess_over_hull"]
                       for h in row["boundary_vertex_hulls"]])
                for row in valid_cells), default=0.0),
            "max_pointwise_primal_dual_gap": max((
                max([row["center_hull"]["max_pointwise_primal_dual_gap"]]
                    + [h["max_pointwise_primal_dual_gap"]
                       for h in row["boundary_vertex_hulls"]])
                for row in valid_cells), default=0.0),
            "fan_completeness_certified": False,
        },
        "cell_comparisons": cell_rows,
        "pointwise_hull_failures": point_failures,
        "limitations": [
            "The recheck is limited to cells selected by the first centroid diagnostic.",
            "Pointwise hulls use solver-tolerance LPs and do not prove exact-rational primary optimality.",
            "A finite collection of interior and boundary points cannot certify coverage of the full cell interiors.",
            "An edge-normal discrepancy is an indication of possible fan variation, not a formal interior-regime certificate.",
        ],
        "runtime_seconds": time.time() - t0,
    }
    OUTPUT_PATH.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({
        "status": output["status"],
        **output["coverage"],
        "runtime_seconds": output["runtime_seconds"],
        "output": str(OUTPUT_PATH),
    }, indent=2))


if __name__ == "__main__":
    main()
