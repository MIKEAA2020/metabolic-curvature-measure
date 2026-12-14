#!/usr/bin/env python3
"""Probe every vertex of the round-two finite-direction partition.

This examines all unique environmental vertices created by the current
24-direction candidate partition. It checks pointwise projected hulls at those
boundary points and compares their edge normals with the 24 candidate rays.
It is a boundary-point audit, not proof of the fan on the boundary segments or
in the environmental cell interiors.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
from typing import Any

import scipy

HERE = Path(__file__).resolve().parent
SOURCE_PATH = HERE / "certify_ijo1366_projected_environmental_fan.py"
BASE_PATH = HERE / "IJO1366_PGI_G6PDH2R_ENVIRONMENTAL_FAN_2026-12-07.json"
ROUND1_PATH = HERE / "IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND1_2026-12-07.json"
ROUND2_PATH = HERE / "IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND2_2026-12-07.json"
OUTPUT_PATH = HERE / "IJO1366_PGI_G6PDH2R_REFINED_BOUNDARY_PROBES_2026-12-07.json"
SUPPORT_TOLERANCE = 1e-7
NOVEL_DIRECTION_DISTANCE_THRESHOLD = 1e-3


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


def main() -> None:
    t0 = time.time()
    for path in (SOURCE_PATH, BASE_PATH, ROUND1_PATH, ROUND2_PATH):
        if not path.is_file():
            raise FileNotFoundError(path)
    runner = load_runner()
    base = json.loads(BASE_PATH.read_text())
    round1 = json.loads(ROUND1_PATH.read_text())
    round2 = json.loads(ROUND2_PATH.read_text())
    solver = runner.ParametricFBA()

    all_directions = {
        **{name: unit(tuple(map(float, direction))) for name, direction in
           base["projection"]["candidate_support_directions"].items()},
        **{f"round1_{name}": unit(tuple(map(float, row["unit_direction"])))
           for name, row in round1["new_integer_direction_hypotheses"].items()},
        **{f"round2_{name}": unit(tuple(map(float, row["unit_direction"])))
           for name, row in round2["new_integer_direction_hypotheses"].items()},
    }

    # Use one incident refined cell to obtain the 24 valid support upper planes
    # at each shared vertex. Closed cells contain their boundaries.
    vertex_refs: dict[tuple[int, tuple[str, str]], dict[str, Any]] = {}
    for cell_index, cell in enumerate(round2["refined_candidate_environmental_cells"]):
        triangle_index = int(cell["primary_triangle_index"])
        for point in cell["environment_polygon_exact_fraction"]:
            key = (triangle_index, tuple(point))
            if key not in vertex_refs:
                vertex_refs[key] = {"cell_index": cell_index, "cell": cell}

    old_candidate_cells = {
        (int(cell["primary_triangle_index"]),
         int(cell["candidate_cell_index_within_triangle"])): cell
        for cell in base["candidate_environmental_support_cells"]
    }
    rows: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    dimension_counts_by_triangle: dict[int, Counter[str]] = defaultdict(Counter)
    novel_normal_count_by_triangle: Counter[int] = Counter()

    for (triangle_index, exact_text), ref in sorted(vertex_refs.items()):
        theta = tuple(Fraction(value) for value in exact_text)
        triangle = base["primary_triangles"][triangle_index]
        phi = tuple(Fraction(value) for value in
                    triangle["solver_primal_value_plane_exact_binary_fraction"])
        cell = ref["cell"]
        base_cell = old_candidate_cells[(triangle_index,
                                         int(cell["old_candidate_cell_index"]))]
        planes = list(base_cell["candidate_support_halfplanes"])
        planes.extend(cell["new_support_planes"])
        try:
            raw_hull = runner.pointwise_projected_fan(
                solver, theta, phi, tolerance=SUPPORT_TOLERANCE)
            hull = raw_hull["hull_vertices_ccw"]
            certs = raw_hull["support_direction_certificates"]
            edge_normals = raw_hull["normal_fan_edge_directions"]
            nearest_distances = []
            for normal in edge_normals:
                d = unit(tuple(map(float, normal)))
                nearest_distances.append(min(
                    math.hypot(d[0] - candidate[0], d[1] - candidate[1])
                    for candidate in all_directions.values()
                ))
            plane_violations = []
            for x, y in hull:
                for support in planes:
                    direction = tuple(map(float, support["direction"]))
                    upper_plane = tuple(Fraction(value) for value in
                                        support["dual_upper_plane_exact_binary_fraction"])
                    upper = float(runner.plane_value(upper_plane, theta))
                    plane_violations.append(direction[0] * x + direction[1] * y - upper)
            novel_count = sum(
                distance > NOVEL_DIRECTION_DISTANCE_THRESHOLD
                for distance in nearest_distances)
            dimension = str(raw_hull["dimension_at_tolerance"])
            dimension_counts_by_triangle[triangle_index][dimension] += 1
            if novel_count:
                novel_normal_count_by_triangle[triangle_index] += 1
            rows.append({
                "primary_triangle_index": triangle_index,
                "round2_partition_vertex_reference_cell": ref["cell_index"],
                "environment_point_exact_fraction": list(exact_text),
                "environment_point": [float(value) for value in theta],
                "dimension_at_declared_tolerance": dimension,
                "numeric_hull_dimension": raw_hull["numeric_hull_dimension"],
                "hull_vertices_ccw": hull,
                "normal_fan_edge_directions": edge_normals,
                "endpoint_support_directions": raw_hull["endpoint_support_directions"],
                "nearest_24_direction_distance_per_edge_normal": nearest_distances,
                "edge_normals_over_1e-3_from_all_24_candidate_directions": novel_count,
                "n_support_directions_queried": raw_hull["n_support_directions_queried"],
                "max_pointwise_dual_excess_over_hull": max((
                    float(c["dual_upper_bound"]) - float(c["hull_support"])
                    for c in certs), default=0.0),
                "max_pointwise_primal_dual_gap": max((
                    float(c["max_primal_dual_gap"]) for c in certs), default=0.0),
                "max_equality_residual": max((
                    float(c.get("max_equality_residual", 0.0)) for c in certs), default=0.0),
                "max_bound_violation": max((
                    float(c.get("max_bound_violation", 0.0)) for c in certs), default=0.0),
                "max_candidate_support_plane_violation_by_hull_vertex": max(
                    plane_violations, default=0.0),
                "support_direction_certificates": certs,
            })
        except Exception as exc:
            failures.append({
                "primary_triangle_index": triangle_index,
                "environment_point_exact_fraction": list(exact_text),
                "error_type": type(exc).__name__,
                "error": str(exc),
            })

    dim_counts = {
        str(triangle): dict(counts)
        for triangle, counts in sorted(dimension_counts_by_triangle.items())
    }
    novel_triangles = [int(ti) for ti, count in sorted(novel_normal_count_by_triangle.items())
                       if count > 0]
    out = {
        "review_date": "2026-12-07",
        "status": "INCOMPLETE_24_DIRECTION_REFINED_BOUNDARY_POINT_AUDIT",
        "inputs": {
            BASE_PATH.name: sha256(BASE_PATH),
            ROUND1_PATH.name: sha256(ROUND1_PATH),
            ROUND2_PATH.name: sha256(ROUND2_PATH),
            SOURCE_PATH.name: sha256(SOURCE_PATH),
        },
        "software": {
            "python": sys.version.split()[0],
            "cobra": runner.cobra.__version__,
            "numpy": runner.np.__version__,
            "scipy": scipy.__version__,
            "support_gap_tolerance": SUPPORT_TOLERANCE,
            "dimension_tolerance": runner.PROJECTED_DIMENSION_TOL,
            "novel_direction_distance_threshold": NOVEL_DIRECTION_DISTANCE_THRESHOLD,
        },
        "coverage": {
            "unique_round2_environment_partition_vertices": len(vertex_refs),
            "successful_pointwise_boundary_hulls": len(rows),
            "failed_pointwise_boundary_hulls": len(failures),
            "dimension_counts_by_primary_triangle": dim_counts,
            "boundary_vertices_with_edge_normal_over_1e-3_from_all_24_directions": sum(
                row["edge_normals_over_1e-3_from_all_24_candidate_directions"] > 0
                for row in rows),
            "primary_triangles_with_at_least_one_such_vertex": novel_triangles,
            "max_pointwise_dual_excess_over_hull": max((
                row["max_pointwise_dual_excess_over_hull"] for row in rows), default=0.0),
            "max_pointwise_primal_dual_gap": max((
                row["max_pointwise_primal_dual_gap"] for row in rows), default=0.0),
            "max_candidate_support_plane_violation": max((
                row["max_candidate_support_plane_violation_by_hull_vertex"]
                for row in rows), default=0.0),
            "full_environmental_normal_fan_certified": False,
        },
        "pointwise_boundary_hulls": rows,
        "failures": failures,
        "limitations": [
            "Only vertices of the current 24-direction candidate partition were sampled; boundary edges are not covered between vertices.",
            "The 24 support directions were selected adaptively from numerical hull probes and are not an exhaustive set of normal rays.",
            "Pointwise hull checks are numerical for a solver-pinned primary face, not exact-rational FBA certificates.",
            "No claim is made that passing vertex probes certifies any two-dimensional environmental cell interior.",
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
