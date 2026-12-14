#!/usr/bin/env python3
"""Second adaptive support-direction refinement from round-one hulls.

Round one produced clusters of numerical polygon edge normals whose slopes
were within small error of eight low-denominator integer rays. This script
adds those rays as hypotheses, resolves their support envelopes on every
primary triangle, overlays them with the existing 16-direction cells, and
probes each refined-cell centroid. It is an exploratory finite-direction
refinement; neither the inferred rays nor the full fan are certified.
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
ROUND1_PATH = HERE / "IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND1_2026-12-07.json"
OUTPUT_PATH = HERE / "IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND2_2026-12-07.json"
CENTROID_SUPPORT_TOLERANCE = 1e-7
NOVEL_DIRECTION_DISTANCE_THRESHOLD = 1e-3
NEW_RAYS = {
    "normal_m9_m5": (-9, -5),
    "normal_9_10": (9, 10),
    "normal_m9_m17": (-9, -17),
    "normal_9_7": (9, 7),
    "normal_3_5": (3, 5),
    "normal_m3_5": (-3, 5),
    "normal_m3_m5": (-3, -5),
    "normal_6_5": (6, 5),
}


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


def vertex_average(poly: list[tuple[Fraction, Fraction]]) -> tuple[Fraction, Fraction]:
    if len(poly) < 3:
        raise ValueError("Expected a positive-area polygon")
    return (
        sum((p[0] for p in poly), Fraction(0)) / len(poly),
        sum((p[1] for p in poly), Fraction(0)) / len(poly),
    )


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
            float(c["dual_upper_bound"]) - float(c["hull_support"])
            for c in certs), default=0.0),
        "max_pointwise_primal_dual_gap": max((
            float(c["max_primal_dual_gap"]) for c in certs), default=0.0),
        "max_equality_residual": max((
            float(c.get("max_equality_residual", 0.0)) for c in certs), default=0.0),
        "max_bound_violation": max((
            float(c.get("max_bound_violation", 0.0)) for c in certs), default=0.0),
        "support_direction_certificates": certs,
    }


def main() -> None:
    t0 = time.time()
    for path in (SOURCE_PATH, BASE_PATH, ROUND1_PATH):
        if not path.is_file():
            raise FileNotFoundError(path)
    runner = load_runner()
    base = json.loads(BASE_PATH.read_text())
    round1 = json.loads(ROUND1_PATH.read_text())
    solver = runner.ParametricFBA()
    added_directions = {
        name: unit((float(raw[0]), float(raw[1]))) for name, raw in NEW_RAYS.items()
    }
    all_directions = {
        **{name: tuple(map(float, d))
           for name, d in base["projection"]["candidate_support_directions"].items()},
        **{f"round1_{name}": tuple(map(float, row["unit_direction"]))
           for name, row in round1["new_integer_direction_hypotheses"].items()},
        **added_directions,
    }

    envelopes: list[dict[str, Any]] = []
    refined_cells: list[dict[str, Any]] = []
    triangle_summaries: list[dict[str, Any]] = []
    support_failures: list[dict[str, Any]] = []
    pointwise_failures: list[dict[str, Any]] = []

    for triangle_index, triangle in enumerate(base["primary_triangles"]):
        domain = [tuple(Fraction(value) for value in point)
                  for point in triangle["environment_triangle_exact_fraction"]]
        phi = tuple(Fraction(value) for value in
                    triangle["solver_primal_value_plane_exact_binary_fraction"])
        resolved_new: list[list[dict[str, Any]]] = []
        new_partitions: list[list[dict[str, Any]]] = []
        for name, direction in added_directions.items():
            try:
                result = runner.resolve_envelope(
                    solver, domain, "support", phi=phi, direction=direction,
                    tolerance=runner.SUPPORT_GAP_TOL)
            except Exception as exc:
                support_failures.append({
                    "primary_triangle_index": triangle_index,
                    "support_name": name,
                    "direction": list(direction),
                    "error_type": type(exc).__name__,
                    "error": str(exc),
                })
                continue
            resolved_new.append(result["cells"])
            new_partitions.append([{"polygon": cell["polygon"]}
                                   for cell in result["cells"]])
            envelopes.append({
                "primary_triangle_index": triangle_index,
                "support_name": name,
                "direction": list(direction),
                "iterations": result["iterations"],
                "n_dual_planes": result["n_dual_planes"],
                "n_cells": result["n_cells"],
                "domain_area_exact_fraction": result["domain_area_exact_fraction"],
                "max_primal_dual_gap": max(
                    float(cell["max_primal_dual_gap"]) for cell in result["cells"]),
                "cells": [runner.serialize_cell_certificate(cell)
                          for cell in result["cells"]],
            })
        if len(new_partitions) != len(added_directions):
            continue

        # Round-one cells are the common refinement for the original 16 rays.
        old16 = [cell for cell in round1["refined_candidate_environmental_cells"]
                 if int(cell["primary_triangle_index"]) == triangle_index]
        if not old16:
            raise RuntimeError(f"Round-one cells missing for primary triangle {triangle_index}")
        round1_local = {id(cell): index for index, cell in enumerate(old16)}
        refined_for_triangle: list[dict[str, Any]] = []
        split_increments = 0
        for old16_index, old_cell in enumerate(old16):
            base_poly = [tuple(Fraction(value) for value in point)
                         for point in old_cell["environment_polygon_exact_fraction"]]
            pieces = runner.overlay_partitions(base_poly, new_partitions)
            split_increments += max(0, len(pieces) - 1)
            old_candidate_index = int(old_cell["old_candidate_cell_index"])
            base_candidate = next(
                cell for cell in base["candidate_environmental_support_cells"]
                if int(cell["primary_triangle_index"]) == triangle_index
                and int(cell["candidate_cell_index_within_triangle"]) == old_candidate_index
            )
            for piece in pieces:
                selected_new = [resolved_new[k][piece["indices"][k]]
                                for k in range(len(added_directions))]
                planes = list(base_candidate["candidate_support_halfplanes"])
                planes.extend(old_cell["new_support_planes"])
                planes.extend([
                    {
                        "support_name": name,
                        "direction": list(added_directions[name]),
                        "dual_upper_plane_exact_binary_fraction": runner.plane_to_json(
                            selected_new[k]["dual_upper_plane"]),
                        "max_primal_dual_gap": selected_new[k]["max_primal_dual_gap"],
                    } for k, name in enumerate(added_directions)
                ])
                theta = vertex_average(piece["polygon"])
                try:
                    raw_hull = runner.pointwise_projected_fan(
                        solver, theta, phi, tolerance=CENTROID_SUPPORT_TOLERANCE)
                    hull = summarize_hull(raw_hull)
                    violations = []
                    for x, y in hull["hull_vertices_ccw"]:
                        for support in planes:
                            direction = tuple(map(float, support["direction"]))
                            plane = tuple(Fraction(value) for value in
                                          support["dual_upper_plane_exact_binary_fraction"])
                            upper = float(runner.plane_value(plane, theta))
                            violations.append(direction[0] * x + direction[1] * y - upper)
                    nearest = []
                    for normal in hull["normal_fan_edge_directions"]:
                        d = unit(tuple(map(float, normal)))
                        nearest.append(min(
                            math.hypot(d[0] - candidate[0], d[1] - candidate[1])
                            for candidate in all_directions.values()
                        ))
                    centroid_probe = {
                        "environment_centroid_exact_fraction": [str(value) for value in theta],
                        **hull,
                        "maximum_candidate_support_plane_violation_by_hull_vertex":
                            max(violations, default=0.0),
                        "nearest_24_direction_distance_per_edge_normal": nearest,
                        "edge_normals_over_1e-3_from_all_24_candidate_directions": sum(
                            value > NOVEL_DIRECTION_DISTANCE_THRESHOLD for value in nearest),
                    }
                except Exception as exc:
                    centroid_probe = None
                    pointwise_failures.append({
                        "primary_triangle_index": triangle_index,
                        "old_round1_cell_index": old16_index,
                        "environment_centroid_exact_fraction": [str(value) for value in theta],
                        "error_type": type(exc).__name__,
                        "error": str(exc),
                    })
                refined_for_triangle.append({
                    "primary_triangle_index": triangle_index,
                    "old_round1_cell_index": old16_index,
                    "old_candidate_cell_index": old_candidate_index,
                    "round1_new_support_cell_indices": old_cell["new_support_cell_indices"],
                    "round2_new_support_cell_indices": list(piece["indices"]),
                    "environment_polygon": runner.polygon_to_json(piece["polygon"]),
                    "environment_polygon_exact_fraction": runner.polygon_to_exact_json(
                        piece["polygon"]),
                    "new_support_planes": [
                        {
                            "support_name": support["support_name"],
                            "direction": support["direction"],
                            "dual_upper_plane_exact_binary_fraction":
                                support["dual_upper_plane_exact_binary_fraction"],
                            "max_primal_dual_gap": support["max_primal_dual_gap"],
                        } for support in planes[12:]
                    ],
                    "centroid_probe": centroid_probe,
                })
        area2 = sum((abs(runner.polygon_area2(
            [tuple(Fraction(value) for value in point)
             for point in cell["environment_polygon_exact_fraction"]]))
                     for cell in refined_for_triangle), Fraction(0))
        target_area2 = abs(runner.polygon_area2(domain))
        triangle_summaries.append({
            "primary_triangle_index": triangle_index,
            "round1_cell_count": len(old16),
            "round2_cell_count": len(refined_for_triangle),
            "additional_cells_from_splitting": split_increments,
            "cell_area_sum_exact_fraction": str(area2 / 2),
            "domain_area_exact_fraction": str(target_area2 / 2),
            "exact_area_cover_pass": area2 == target_area2,
        })
        if area2 != target_area2:
            raise RuntimeError(
                f"Round-two exact area coverage failed on primary triangle {triangle_index}")
        refined_cells.extend(refined_for_triangle)

    successful_probes = [cell["centroid_probe"] for cell in refined_cells
                         if cell["centroid_probe"] is not None]
    novel_cells = [cell for cell in refined_cells
                   if cell["centroid_probe"] is not None
                   and cell["centroid_probe"][
                       "edge_normals_over_1e-3_from_all_24_candidate_directions"] > 0]
    dimension_counts: dict[str, int] = {}
    for row in successful_probes:
        dimension = str(row["dimension_at_declared_tolerance"])
        dimension_counts[dimension] = dimension_counts.get(dimension, 0) + 1

    out = {
        "review_date": "2026-12-07",
        "status": "INCOMPLETE_ADAPTIVE_SUPPORT_DIRECTION_REFINEMENT_ROUND2",
        "inputs": {
            BASE_PATH.name: sha256(BASE_PATH),
            ROUND1_PATH.name: sha256(ROUND1_PATH),
            SOURCE_PATH.name: sha256(SOURCE_PATH),
        },
        "software": {
            "python": sys.version.split()[0],
            "cobra": runner.cobra.__version__,
            "numpy": runner.np.__version__,
            "scipy": scipy.__version__,
            "new_directions_are_inferred_integer_ray_hypotheses_not_proven_exact_normals": True,
            "centroid_support_gap_tolerance": CENTROID_SUPPORT_TOLERANCE,
            "novel_direction_distance_threshold": NOVEL_DIRECTION_DISTANCE_THRESHOLD,
        },
        "scope": {
            "projection": base["projection"]["reaction_coordinates"],
            "environmental_domain": base["environmental_domain"],
            "primary_face_exact_rationally_certified": False,
            "full_environmental_normal_fan_certified": False,
        },
        "new_integer_direction_hypotheses": {
            name: {"raw_integer_ray": list(raw),
                  "unit_direction": list(added_directions[name])}
            for name, raw in NEW_RAYS.items()
        },
        "coverage": {
            "primary_triangle_count": len(base["primary_triangles"]),
            "new_support_envelope_count": len(envelopes),
            "new_support_envelope_failures": len(support_failures),
            "round2_environment_cell_count": len(refined_cells),
            "successful_round2_cell_centroid_hulls": len(successful_probes),
            "round2_centroid_hull_failures": len(pointwise_failures),
            "centroid_projection_dimension_counts": dimension_counts,
            "round2_centers_with_edge_normal_over_1e-3_from_all_24_directions":
                len(novel_cells),
            "max_centroid_candidate_plane_violation": max((
                float(row["maximum_candidate_support_plane_violation_by_hull_vertex"])
                for row in successful_probes), default=0.0),
            "max_centroid_pointwise_dual_excess_over_hull": max((
                float(row["max_pointwise_dual_excess_over_hull"])
                for row in successful_probes), default=0.0),
            "all_triangle_exact_area_cover_pass": (
                len(triangle_summaries) == len(base["primary_triangles"])
                and not support_failures
                and all(row["exact_area_cover_pass"] for row in triangle_summaries)),
            "full_environmental_normal_fan_certified": False,
        },
        "triangle_partition_summaries": triangle_summaries,
        "new_support_envelopes": envelopes,
        "refined_candidate_environmental_cells": refined_cells,
        "new_support_envelope_failures": support_failures,
        "pointwise_hull_failures": pointwise_failures,
        "limitations": [
            "Only eight integer-ray hypotheses were added based on clusters of numerical edge normals.",
            "Finite direction envelopes do not certify the whole projected normal fan.",
            "A centroid probe in each refined cell does not establish interior coverage or rule out further regimes.",
            "Support geometry is numerical for a solver-pinned affine primary face, not an exact-rational FBA proof.",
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
