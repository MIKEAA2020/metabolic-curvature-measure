#!/usr/bin/env python3
"""Refine candidate support partitions with newly observed projected normals.

The prior interior recheck found two cells where tighter-tolerance centroid
hulls had edge normals not seen at that cell's vertices. The new integer rays
(3,2) and (-3,-7), plus their antipodes, are rational-direction hypotheses
reconstructed from those floating-point normals. This script resolves their
support envelopes across all ten primary triangles, overlays them with the
existing 12-direction candidate partition, and probes the new cell centroids.
It is an adaptive numerical audit, not a complete fan certificate.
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
INPUT_PATH = HERE / "IJO1366_PGI_G6PDH2R_ENVIRONMENTAL_FAN_2026-12-07.json"
NORMAL_RECHECK_PATH = HERE / "IJO1366_PGI_G6PDH2R_INTERIOR_NORMAL_RECHECK_2026-12-07.json"
OUTPUT_PATH = HERE / "IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND1_2026-12-07.json"
CENTROID_SUPPORT_TOLERANCE = 1e-7
NOVEL_DIRECTION_DISTANCE_THRESHOLD = 1e-3
NEW_RAYS = {
    "normal_3_2": (3, 2),
    "normal_m3_m7": (-3, -7),
    "normal_m3_m2": (-3, -2),
    "normal_3_7": (3, 7),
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


def polygon_vertex_average(poly: list[tuple[Fraction, Fraction]]) -> tuple[Fraction, Fraction]:
    if len(poly) < 3:
        raise ValueError("Expected a positive-area convex polygon")
    return (
        sum((p[0] for p in poly), Fraction(0)) / len(poly),
        sum((p[1] for p in poly), Fraction(0)) / len(poly),
    )


def summarize_pointwise(hull: dict[str, Any]) -> dict[str, Any]:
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
    for path in (SOURCE_PATH, INPUT_PATH, NORMAL_RECHECK_PATH):
        if not path.is_file():
            raise FileNotFoundError(path)
    runner = load_runner()
    source = json.loads(INPUT_PATH.read_text())
    prior_recheck = json.loads(NORMAL_RECHECK_PATH.read_text())
    solver = runner.ParametricFBA()
    new_directions = {
        name: unit((float(raw[0]), float(raw[1]))) for name, raw in NEW_RAYS.items()
    }

    envelopes: list[dict[str, Any]] = []
    new_partitions_by_triangle: dict[int, list[list[dict[str, Any]]]] = {}
    new_cells_by_triangle: dict[int, list[dict[str, Any]]] = {}
    partition_summaries: list[dict[str, Any]] = []
    support_failures: list[dict[str, Any]] = []

    # Resolve the four added support directions over every primary triangle.
    for triangle_index, triangle in enumerate(source["primary_triangles"]):
        domain = [tuple(Fraction(value) for value in point)
                  for point in triangle["environment_triangle_exact_fraction"]]
        phi = tuple(Fraction(value) for value in
                    triangle["solver_primal_value_plane_exact_binary_fraction"])
        partitions: list[list[dict[str, Any]]] = []
        resolved_cells: list[dict[str, Any]] = []
        for name, direction in new_directions.items():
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
            partitions.append([{"polygon": cell["polygon"]} for cell in result["cells"]])
            resolved_cells.append(result["cells"])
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
        if len(partitions) != len(new_directions):
            new_partitions_by_triangle[triangle_index] = partitions
            continue
        new_partitions_by_triangle[triangle_index] = partitions
        new_cells_by_triangle[triangle_index] = resolved_cells

        # Intersect the new four support partitions with each old common cell.
        old_cells = [cell for cell in source["candidate_environmental_support_cells"]
                     if int(cell["primary_triangle_index"]) == triangle_index]
        refined: list[dict[str, Any]] = []
        split_count = 0
        for old_index, old_cell in enumerate(old_cells):
            base_poly = [tuple(Fraction(value) for value in point)
                         for point in old_cell["environment_polygon_exact_fraction"]]
            pieces = runner.overlay_partitions(base_poly, partitions)
            split_count += max(0, len(pieces) - 1)
            for piece in pieces:
                selected_new = [resolved_cells[k][piece["indices"][k]]
                                for k in range(len(new_directions))]
                refined.append({
                    "old_candidate_cell_index": int(
                        old_cell["candidate_cell_index_within_triangle"]),
                    "polygon": piece["polygon"],
                    "new_support_cell_indices": list(piece["indices"]),
                    "new_support_planes": [
                        {
                            "support_name": name,
                            "direction": list(new_directions[name]),
                            "dual_upper_plane_exact_binary_fraction": runner.plane_to_json(
                                selected_new[k]["dual_upper_plane"]),
                            "max_primal_dual_gap": selected_new[k]["max_primal_dual_gap"],
                        } for k, name in enumerate(new_directions)
                    ],
                })
        area2 = sum((abs(runner.polygon_area2(row["polygon"])) for row in refined),
                    Fraction(0))
        domain_area2 = abs(runner.polygon_area2(domain))
        partition_summaries.append({
            "primary_triangle_index": triangle_index,
            "old_candidate_cell_count": len(old_cells),
            "refined_cell_count": len(refined),
            "additional_cells_from_splitting": split_count,
            "area_exact_fraction": str(area2 / 2),
            "domain_area_exact_fraction": str(domain_area2 / 2),
            "exact_area_cover_pass": area2 == domain_area2,
        })
        if area2 != domain_area2:
            raise RuntimeError(
                f"Refined support cells fail exact area coverage on triangle {triangle_index}")

        # Probe one exact-rational centroid in each refined cell. These probes
        # can reveal additional directions but are not a cell-interior proof.
        for refined_index, cell in enumerate(refined):
            theta = polygon_vertex_average(cell["polygon"])
            phi = tuple(Fraction(value) for value in
                        triangle["solver_primal_value_plane_exact_binary_fraction"])
            try:
                raw_hull = runner.pointwise_projected_fan(
                    solver, theta, phi, tolerance=CENTROID_SUPPORT_TOLERANCE)
                hull = summarize_pointwise(raw_hull)
                all_planes = list(old_cells[cell["old_candidate_cell_index"]]
                                  ["candidate_support_halfplanes"])
                all_planes.extend(cell["new_support_planes"])
                violations = []
                for x, y in hull["hull_vertices_ccw"]:
                    for support in all_planes:
                        direction = tuple(map(float, support["direction"]))
                        plane = tuple(Fraction(value) for value in
                                      support["dual_upper_plane_exact_binary_fraction"])
                        upper = float(runner.plane_value(plane, theta))
                        violations.append(direction[0] * x + direction[1] * y - upper)
                center_normals = hull["normal_fan_edge_directions"]
                nearest = []
                for normal in center_normals:
                    d = unit(tuple(map(float, normal)))
                    nearest.append(min(
                        math.hypot(d[0] - cand[0], d[1] - cand[1])
                        for cand in [*source["projection"]["candidate_support_directions"].values(),
                                     *new_directions.values()]
                    ))
                cell["centroid_probe"] = {
                    "environment_centroid_exact_fraction": [str(value) for value in theta],
                    **hull,
                    "maximum_candidate_support_plane_violation_by_hull_vertex":
                        max(violations, default=0.0),
                    "nearest_existing_or_added_direction_distance_per_edge_normal": nearest,
                    "edge_normals_over_1e-3_from_all_16_candidate_directions": sum(
                        value > NOVEL_DIRECTION_DISTANCE_THRESHOLD for value in nearest),
                }
            except Exception as exc:
                cell["centroid_probe_failure"] = {
                    "error_type": type(exc).__name__,
                    "error": str(exc),
                }
        new_cells_by_triangle[triangle_index] = refined

    refined_cells_internal = [
        {"primary_triangle_index": ti, **cell}
        for ti, rows in sorted(new_cells_by_triangle.items())
        for cell in rows
    ]
    refined_cells = [
        {
            **{key: value for key, value in cell.items() if key != "polygon"},
            "environment_polygon": runner.polygon_to_json(cell["polygon"]),
            "environment_polygon_exact_fraction": runner.polygon_to_exact_json(
                cell["polygon"]),
        }
        for cell in refined_cells_internal
    ]
    successful_centroids = [cell["centroid_probe"] for cell in refined_cells_internal
                            if "centroid_probe" in cell]
    centroid_failures = [cell for cell in refined_cells_internal
                         if "centroid_probe_failure" in cell]
    novel_center_cells = [cell for cell in refined_cells_internal
                          if cell.get("centroid_probe", {}).get(
                              "edge_normals_over_1e-3_from_all_16_candidate_directions", 0) > 0]
    dimension_counts: dict[str, int] = {}
    for row in successful_centroids:
        dimension = row["dimension_at_declared_tolerance"]
        dimension_counts[dimension] = dimension_counts.get(dimension, 0) + 1

    out = {
        "review_date": "2026-12-07",
        "status": "INCOMPLETE_ADAPTIVE_SUPPORT_DIRECTION_REFINEMENT_ROUND1",
        "inputs": {
            INPUT_PATH.name: sha256(INPUT_PATH),
            NORMAL_RECHECK_PATH.name: sha256(NORMAL_RECHECK_PATH),
            SOURCE_PATH.name: sha256(SOURCE_PATH),
        },
        "software": {
            "python": sys.version.split()[0],
            "cobra": runner.cobra.__version__,
            "numpy": runner.np.__version__,
            "scipy": scipy.__version__,
            "new_directions_are_rational_hypotheses_not_proven_exact_normals": True,
            "centroid_support_gap_tolerance": CENTROID_SUPPORT_TOLERANCE,
            "novel_direction_distance_threshold": NOVEL_DIRECTION_DISTANCE_THRESHOLD,
        },
        "scope": {
            "projection": source["projection"]["reaction_coordinates"],
            "environmental_domain": source["environmental_domain"],
            "primary_face_exact_rationally_certified": False,
            "full_environmental_normal_fan_certified": False,
        },
        "new_integer_direction_hypotheses": {
            name: {"raw_integer_ray": list(raw),
                  "unit_direction": list(new_directions[name])}
            for name, raw in NEW_RAYS.items()
        },
        "coverage": {
            "primary_triangle_count": len(source["primary_triangles"]),
            "new_support_envelope_count": len(envelopes),
            "new_support_envelope_failures": len(support_failures),
            "refined_environment_cell_count": len(refined_cells),
            "successful_refined_cell_centroid_hulls": len(successful_centroids),
            "refined_cell_centroid_hull_failures": len(centroid_failures),
            "centroid_projection_dimension_counts": dimension_counts,
            "refined_cell_centers_with_edge_normal_over_1e-3_from_all_16_directions":
                len(novel_center_cells),
            "max_centroid_candidate_plane_violation": max((
                float(row["maximum_candidate_support_plane_violation_by_hull_vertex"])
                for row in successful_centroids), default=0.0),
            "max_centroid_pointwise_dual_excess_over_hull": max((
                float(row["max_pointwise_dual_excess_over_hull"])
                for row in successful_centroids), default=0.0),
            "all_triangle_exact_area_cover_pass": (
                len(partition_summaries) == len(source["primary_triangles"])
                and not support_failures
                and all(row["exact_area_cover_pass"] for row in partition_summaries)),
            "full_environmental_normal_fan_certified": False,
        },
        "triangle_partition_summaries": partition_summaries,
        "new_support_envelopes": envelopes,
        "refined_candidate_environmental_cells": refined_cells,
        "new_support_envelope_failures": support_failures,
        "limitations": [
            "Only four new integer-ray direction hypotheses were added; their ratios were inferred from floating-point pointwise hulls.",
            "The refined partitions are exact-area overlays for a finite set of support directions, not the full projected normal fan.",
            "Centroid checks are finite samples and do not rule out other regimes within the refined cell interiors.",
            "The primary face and primal witnesses are still solver-tolerance numerical objects, not an exact-rational FBA certificate.",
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
