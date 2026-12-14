#!/usr/bin/env python3
"""Probe relative interiors of the finite-direction environmental cells.

This is a follow-up diagnostic to the candidate-support audit. It tests one
exact-Fraction vertex-average point in each closed candidate environmental
cell, then records the pointwise projected hull and compares its tolerance-level
dimension and support values with the cell's boundary probes and 12 candidate
support planes. Centroids are exploration points only: this does not prove that
the normal fan is constant on any cell interior or certify an exact-rational
primary-optimal face.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import sys
import time

import scipy
from fractions import Fraction
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
SOURCE_PATH = HERE / "certify_ijo1366_projected_environmental_fan.py"
INPUT_PATH = HERE / "IJO1366_PGI_G6PDH2R_ENVIRONMENTAL_FAN_2026-12-07.json"
OUTPUT_PATH = HERE / "IJO1366_PGI_G6PDH2R_INTERIOR_CELL_PROBES_2026-12-07.json"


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


def polygon_centroid_vertex_average(polygon: list[list[str]]) -> tuple[Fraction, Fraction]:
    points = [(Fraction(x), Fraction(y)) for x, y in polygon]
    if len(points) < 3:
        raise ValueError("Expected a nondegenerate environmental polygon")
    return (
        sum((point[0] for point in points), Fraction(0)) / len(points),
        sum((point[1] for point in points), Fraction(0)) / len(points),
    )


def unit(vector: tuple[float, float]) -> tuple[float, float]:
    norm = math.hypot(*vector)
    if norm == 0:
        raise ValueError("Zero direction")
    return vector[0] / norm, vector[1] / norm


def main() -> None:
    t0 = time.time()
    if not SOURCE_PATH.is_file() or not INPUT_PATH.is_file():
        raise FileNotFoundError("The projected-fan runner or its environmental audit is missing")
    runner = load_runner()
    source = json.loads(INPUT_PATH.read_text())
    solver = runner.ParametricFBA()

    boundary_dimension: dict[tuple[int, tuple[str, str]], str] = {}
    boundary_hull: dict[tuple[int, tuple[str, str]], dict[str, Any]] = {}
    for record in source["pointwise_projected_hulls_at_candidate_cell_vertices"]:
        key = (int(record["primary_triangle_index"]),
               tuple(record["environment_point_exact_fraction"]))
        boundary_dimension[key] = str(record["dimension_at_tolerance"])
        boundary_hull[key] = record

    candidate_directions = {
        name: unit(tuple(map(float, direction)))
        for name, direction in source["projection"]["candidate_support_directions"].items()
    }
    audit_rows: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    centroids_seen: set[tuple[int, tuple[Fraction, Fraction]]] = set()

    for cell_index, cell in enumerate(source["candidate_environmental_support_cells"]):
        triangle_index = int(cell["primary_triangle_index"])
        polygon_exact = cell["environment_polygon_exact_fraction"]
        theta = polygon_centroid_vertex_average(polygon_exact)
        dedupe_key = (triangle_index, theta)
        if dedupe_key in centroids_seen:
            continue
        centroids_seen.add(dedupe_key)
        phi = tuple(Fraction(x) for x in source["primary_triangles"][triangle_index]
                    ["solver_primal_value_plane_exact_binary_fraction"])
        vertex_keys = {
            (triangle_index, tuple(point)) for point in polygon_exact
        }
        boundary_dimensions = sorted({
            boundary_dimension[key] for key in vertex_keys if key in boundary_dimension
        })
        try:
            hull = runner.pointwise_projected_fan(
                solver, theta, phi, tolerance=runner.SUPPORT_GAP_TOL)
            vertices = hull["hull_vertices_ccw"]
            support_plane_violations: list[float] = []
            for vertex in vertices:
                x, y = float(vertex[0]), float(vertex[1])
                for support in cell["candidate_support_halfplanes"]:
                    direction = tuple(map(float, support["direction"]))
                    plane = tuple(Fraction(value) for value in
                                  support["dual_upper_plane_exact_binary_fraction"])
                    upper = float(runner.plane_value(plane, theta))
                    support_plane_violations.append(direction[0] * x + direction[1] * y - upper)
            certificates = hull["support_direction_certificates"]
            max_pointwise_dual_excess = max(
                (float(cert["dual_upper_bound"]) - float(cert["hull_support"])
                 for cert in certificates), default=0.0)
            max_pointwise_primal_dual_gap = max(
                (float(cert["max_primal_dual_gap"]) for cert in certificates), default=0.0)
            polygon_normals = (
                hull["normal_fan_edge_directions"]
                if hull["dimension_at_tolerance"] == "polygon" else []
            )
            boundary_normals = [
                direction
                for key in vertex_keys if key in boundary_hull
                for direction in boundary_hull[key]["normal_fan_edge_directions"]
            ]
            nearest_candidate_distances = []
            nearest_boundary_distances = []
            for direction in polygon_normals:
                d = unit(tuple(map(float, direction)))
                nearest_candidate_distances.append(min(
                    math.hypot(d[0] - candidate[0], d[1] - candidate[1])
                    for candidate in candidate_directions.values()
                ))
                nearest_boundary_distances.append(
                    min((math.hypot(d[0] - unit(tuple(map(float, other)))[0],
                                    d[1] - unit(tuple(map(float, other)))[1])
                         for other in boundary_normals), default=None)
                )
            center_dimension = str(hull["dimension_at_tolerance"])
            audit_rows.append({
                "primary_triangle_index": triangle_index,
                "candidate_cell_index": cell_index,
                "environment_centroid_exact_fraction": [str(x) for x in theta],
                "environment_centroid": [float(x) for x in theta],
                "boundary_vertex_dimensions_at_declared_tolerance": boundary_dimensions,
                "center_dimension_at_declared_tolerance": center_dimension,
                "center_dimension_not_seen_at_cell_vertices": center_dimension not in boundary_dimensions,
                "numeric_hull_dimension": hull["numeric_hull_dimension"],
                "hull_vertices_ccw": vertices,
                "n_support_directions_queried": hull["n_support_directions_queried"],
                "pointwise_support_direction_certificates": certificates,
                "max_pointwise_dual_excess_over_hull": max_pointwise_dual_excess,
                "max_pointwise_primal_dual_gap": max_pointwise_primal_dual_gap,
                "max_candidate_plane_violation_by_center_hull_vertex": max(
                    support_plane_violations, default=0.0),
                "polygon_edge_normal_count": len(polygon_normals),
                "polygon_edge_normal_directions": polygon_normals,
                "nearest_candidate_direction_distance_per_polygon_normal":
                    nearest_candidate_distances,
                "nearest_cell_boundary_edge_normal_distance_per_polygon_normal":
                    nearest_boundary_distances,
                "interior_edge_normals_far_from_all_boundary_normals": sum(
                    distance is not None and distance > 1e-3
                    for distance in nearest_boundary_distances),
                "support_gap_tolerance": runner.SUPPORT_GAP_TOL,
                "dimension_tolerance": runner.PROJECTED_DIMENSION_TOL,
            })
        except Exception as exc:
            failures.append({
                "primary_triangle_index": triangle_index,
                "candidate_cell_index": cell_index,
                "environment_centroid_exact_fraction": [str(x) for x in theta],
                "error_type": type(exc).__name__,
                "error": str(exc),
            })

    dimension_counts: dict[str, int] = {}
    for row in audit_rows:
        name = str(row["center_dimension_at_declared_tolerance"])
        dimension_counts[name] = dimension_counts.get(name, 0) + 1
    interior_only_dimensions = [
        row for row in audit_rows if row["center_dimension_not_seen_at_cell_vertices"]
    ]
    interior_normal_findings = [
        row for row in audit_rows
        if row["interior_edge_normals_far_from_all_boundary_normals"] > 0
    ]
    out = {
        "review_date": "2026-12-07",
        "status": "INCOMPLETE_CANDIDATE_CELL_INTERIOR_CENTROID_PROBES_ONLY",
        "input_artifact": INPUT_PATH.name,
        "input_artifact_sha256": sha256(INPUT_PATH),
        "runner_sha256": sha256(SOURCE_PATH),
        "software": {
            "python": sys.version.split()[0],
            "cobra": runner.cobra.__version__,
            "numpy": runner.np.__version__,
            "scipy": scipy.__version__,
            "boundary_normal_novelty_distance_threshold": 1e-3,
        },
        "scope": {
            "model": source["model_id"],
            "projection": source["projection"]["reaction_coordinates"],
            "environmental_domain": source["environmental_domain"],
            "primary_face_exact_rationally_certified": False,
            "coverage_method": "One exact-Fraction arithmetic mean of polygon vertices per positive-area candidate support cell; no claim of interior coverage.",
            "fan_completeness_certified": False,
        },
        "coverage": {
            "candidate_cells_in_input": len(source["candidate_environmental_support_cells"]),
            "unique_cell_centroid_probes": len(audit_rows) + len(failures),
            "successful_pointwise_hulls": len(audit_rows),
            "failed_pointwise_hulls": len(failures),
            "center_dimension_counts": dimension_counts,
            "centers_with_dimension_absent_from_the_cell_vertices": len(interior_only_dimensions),
            "centers_with_polygon_edge_normal_over_1e-3_from_every_cell_boundary_normal":
                len(interior_normal_findings),
            "max_candidate_plane_violation": max((
                float(row["max_candidate_plane_violation_by_center_hull_vertex"])
                for row in audit_rows), default=0.0),
            "max_pointwise_dual_excess_over_hull": max((
                float(row["max_pointwise_dual_excess_over_hull"])
                for row in audit_rows), default=0.0),
            "max_pointwise_primal_dual_gap": max((
                float(row["max_pointwise_primal_dual_gap"])
                for row in audit_rows), default=0.0),
            "fan_completeness_certified": False,
        },
        "interior_dimension_observations": interior_only_dimensions,
        "interior_normal_observations": interior_normal_findings,
        "cell_centroid_probes": audit_rows,
        "failures": failures,
        "limitations": [
            "A finite set of centroid probes does not cover the environmental cell interiors or their boundaries.",
            "Pointwise projected hulls are still numerical support-oracle results for a solver-pinned affine primary face.",
            "The 12 candidate support planes are not a proof that no other projected vertex or normal-cone regime exists.",
            "This result is not an exact-rational primary-optimal-set or full environmental normal-fan certificate.",
        ],
        "runtime_seconds": time.time() - t0,
    }
    OUTPUT_PATH.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "status": out["status"],
        **out["coverage"],
        "runtime_seconds": out["runtime_seconds"],
        "output": str(OUTPUT_PATH),
    }, indent=2))


if __name__ == "__main__":
    main()
