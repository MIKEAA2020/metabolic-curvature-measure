#!/usr/bin/env python3
"""Compare 24-direction dual outer polygons with pointwise projected hulls.

For every stored round-two cell centroid and every vertex of the 24-direction
partition, this constructs the exact-Fraction intersection of the 24 dual
support halfplanes at that environment point. It then measures the distance
from every outer-polygon vertex to the stored numerical pointwise hull. This
checks whether the chosen directions give a tight outer polygon at the sampled
points; it does not prove witness attainment throughout environmental cells.
"""
from __future__ import annotations

import hashlib
import json
import math
import sys
import time
from collections import Counter
from fractions import Fraction
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
BASE_PATH = HERE / "IJO1366_PGI_G6PDH2R_ENVIRONMENTAL_FAN_2026-12-07.json"
ROUND2_PATH = HERE / "IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND2_2026-12-07.json"
BOUNDARY_PATH = HERE / "IJO1366_PGI_G6PDH2R_REFINED_BOUNDARY_PROBES_2026-12-07.json"
OUTPUT_PATH = HERE / "IJO1366_PGI_G6PDH2R_OUTER_POLYGON_SAMPLE_CHECK_2026-12-07.json"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fraction_plane_at(plane: list[str], theta: tuple[Fraction, Fraction]) -> Fraction:
    a0, ag, ao = (Fraction(value) for value in plane)
    return a0 + ag * theta[0] + ao * theta[1]


def exact_convex_hull(points: list[tuple[Fraction, Fraction]]) -> list[tuple[Fraction, Fraction]]:
    unique = sorted(set(points))
    if len(unique) <= 2:
        return unique

    def cross(o, a, b):
        return ((a[0] - o[0]) * (b[1] - o[1])
                - (a[1] - o[1]) * (b[0] - o[0]))

    lower: list[tuple[Fraction, Fraction]] = []
    for point in unique:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], point) <= 0:
            lower.pop()
        lower.append(point)
    upper: list[tuple[Fraction, Fraction]] = []
    for point in reversed(unique):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], point) <= 0:
            upper.pop()
        upper.append(point)
    return lower[:-1] + upper[:-1]


def outer_polygon_at(theta: tuple[Fraction, Fraction],
                     supports: list[dict[str, Any]]) -> tuple[list[tuple[Fraction, Fraction]], float]:
    halfplanes = []
    for support in supports:
        dx, dy = (Fraction.from_float(float(value)) for value in support["direction"])
        upper = fraction_plane_at(support["dual_upper_plane_exact_binary_fraction"], theta)
        halfplanes.append((dx, dy, upper))
    intersections = []
    for i in range(len(halfplanes)):
        a, b, r = halfplanes[i]
        for j in range(i + 1, len(halfplanes)):
            c, d, s = halfplanes[j]
            determinant = a * d - b * c
            if determinant == 0:
                continue
            x = (r * d - b * s) / determinant
            y = (a * s - r * c) / determinant
            if all(nx * x + ny * y <= ub for nx, ny, ub in halfplanes):
                intersections.append((x, y))
    polygon = exact_convex_hull(intersections)
    if not polygon:
        return [], 0.0
    maximum_violation = max((
        float(nx * x + ny * y - upper)
        for x, y in polygon for nx, ny, upper in halfplanes), default=0.0)
    return polygon, maximum_violation


def point_segment_distance(p: tuple[float, float], a: tuple[float, float],
                           b: tuple[float, float]) -> float:
    dx, dy = b[0] - a[0], b[1] - a[1]
    den = dx * dx + dy * dy
    if den == 0:
        return math.hypot(p[0] - a[0], p[1] - a[1])
    t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / den))
    return math.hypot(p[0] - (a[0] + t * dx), p[1] - (a[1] + t * dy))


def distance_to_convex_hull(p: tuple[float, float],
                            hull: list[list[float]]) -> float:
    if not hull:
        return math.inf
    if len(hull) == 1:
        return math.hypot(p[0] - hull[0][0], p[1] - hull[0][1])
    if len(hull) >= 3:
        crosses = []
        for i, a in enumerate(hull):
            b = hull[(i + 1) % len(hull)]
            crosses.append((b[0] - a[0]) * (p[1] - a[1])
                           - (b[1] - a[1]) * (p[0] - a[0]))
        if all(value >= -1e-12 for value in crosses):
            return 0.0
    return min(point_segment_distance(p, hull[i], hull[(i + 1) % len(hull)])
               for i in range(len(hull) if len(hull) >= 3 else 1))


def main() -> None:
    t0 = time.time()
    for path in (BASE_PATH, ROUND2_PATH, BOUNDARY_PATH):
        if not path.is_file():
            raise FileNotFoundError(path)
    base = json.loads(BASE_PATH.read_text())
    round2 = json.loads(ROUND2_PATH.read_text())
    boundary = json.loads(BOUNDARY_PATH.read_text())
    old_cells = {
        (int(cell["primary_triangle_index"]),
         int(cell["candidate_cell_index_within_triangle"])): cell
        for cell in base["candidate_environmental_support_cells"]
    }
    refined_cells = round2["refined_candidate_environmental_cells"]

    samples: dict[tuple[int, tuple[str, str]], dict[str, Any]] = {}
    for cell_index, cell in enumerate(refined_cells):
        probe = cell.get("centroid_probe")
        if probe is None:
            continue
        theta_text = tuple(probe["environment_centroid_exact_fraction"])
        key = int(cell["primary_triangle_index"]), theta_text
        samples.setdefault(key, {
            "sample_kind": "refined-cell-centroid",
            "cell_index": cell_index,
            "cell": cell,
            "pointwise_hull": probe,
        })
    for probe in boundary["pointwise_boundary_hulls"]:
        theta_text = tuple(probe["environment_point_exact_fraction"])
        key = int(probe["primary_triangle_index"]), theta_text
        cell_index = int(probe["round2_partition_vertex_reference_cell"])
        samples.setdefault(key, {
            "sample_kind": "refined-partition-vertex",
            "cell_index": cell_index,
            "cell": refined_cells[cell_index],
            "pointwise_hull": probe,
        })

    rows = []
    missing_outer_polygons = []
    for (triangle_index, theta_text), row in sorted(samples.items()):
        theta = tuple(Fraction(value) for value in theta_text)
        cell = row["cell"]
        old = old_cells[(triangle_index, int(cell["old_candidate_cell_index"]))]
        supports = list(old["candidate_support_halfplanes"])
        supports.extend(cell["new_support_planes"])
        if len(supports) != 24:
            raise ValueError(f"Expected 24 support planes, found {len(supports)}")
        outer, halfplane_violation = outer_polygon_at(theta, supports)
        if not outer:
            missing_outer_polygons.append({
                "primary_triangle_index": triangle_index,
                "environment_point_exact_fraction": list(theta_text),
                "cell_index": row["cell_index"],
            })
            continue
        hull = row["pointwise_hull"]["hull_vertices_ccw"]
        distances = [distance_to_convex_hull((float(x), float(y)), hull)
                     for x, y in outer]
        rows.append({
            "primary_triangle_index": triangle_index,
            "sample_kind": row["sample_kind"],
            "cell_index": row["cell_index"],
            "environment_point_exact_fraction": list(theta_text),
            "pointwise_dimension_at_declared_tolerance":
                row["pointwise_hull"]["dimension_at_declared_tolerance"],
            "pointwise_hull_vertex_count": len(hull),
            "outer_polygon_vertex_count": len(outer),
            "max_outer_vertex_distance_to_pointwise_hull": max(distances, default=0.0),
            "max_candidate_halfplane_violation_by_outer_vertex": halfplane_violation,
            "pointwise_hull_max_candidate_plane_violation": row["pointwise_hull"].get(
                "maximum_candidate_support_plane_violation_by_hull_vertex",
                row["pointwise_hull"].get(
                    "max_candidate_support_plane_violation_by_hull_vertex", 0.0)),
        })

    distances = [row["max_outer_vertex_distance_to_pointwise_hull"] for row in rows]
    out = {
        "review_date": "2026-12-07",
        "status": "INCOMPLETE_FINITE_SAMPLE_OUTER_POLYGON_TIGHTNESS_CHECK",
        "inputs": {
            BASE_PATH.name: sha256(BASE_PATH),
            ROUND2_PATH.name: sha256(ROUND2_PATH),
            BOUNDARY_PATH.name: sha256(BOUNDARY_PATH),
        },
        "scope": {
            "candidate_direction_count": 24,
            "exact_halfplane_arithmetic": "Fraction arithmetic using stored binary-float directions and exact Fraction dual affine planes",
            "comparison": "At each sampled point, compare vertices of the 24-halfplane outer polygon with the numerical pointwise projected hull.",
            "fan_completeness_certified": False,
        },
        "coverage": {
            "unique_centroid_and_partition_vertex_samples": len(samples),
            "successful_outer_polygon_comparisons": len(rows),
            "samples_without_bounded_outer_polygon": len(missing_outer_polygons),
            "max_outer_vertex_distance_to_pointwise_hull": max(distances, default=0.0),
            "median_outer_vertex_distance_to_pointwise_hull": (
                sorted(distances)[len(distances) // 2] if distances else None),
            "outer_vertices_with_distance_over_1e-6": sum(value > 1e-6 for value in distances),
            "outer_vertices_with_distance_over_1e-5": sum(value > 1e-5 for value in distances),
            "max_candidate_halfplane_violation_by_outer_vertex": max((
                row["max_candidate_halfplane_violation_by_outer_vertex"]
                for row in rows), default=0.0),
            "max_pointwise_hull_candidate_plane_violation": max((
                float(row["pointwise_hull_max_candidate_plane_violation"])
                for row in rows), default=0.0),
            "fan_completeness_certified": False,
        },
        "samples": rows,
        "missing_outer_polygons": missing_outer_polygons,
        "limitations": [
            "Pointwise hull comparisons are numerical at finitely many environmental points.",
            "Outer polygon tightness at samples does not establish that primal witnesses attain every outer vertex throughout a cell.",
            "The primary face remains solver-pinned, not exact-rationally certified.",
            "No exact environmental coverage of all normal-cone regimes is claimed.",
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
