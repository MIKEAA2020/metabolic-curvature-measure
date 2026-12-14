#!/usr/bin/env python3
"""Replay exact pair-region enumeration for the 24-plane outer polygons.

This verifies that every nonempty pair-validity region generated from the 24
stored dual support halfplanes appears in the outer-vertex attainment artifact,
and counts zero-area/line-only regions that would otherwise need separate
boundary handling. The verifier implements its own exact convex clipping,
area, and pair-intersection routines in environmental coordinates, without
importing the attainment runner or its geometry helpers.
"""
from __future__ import annotations

import hashlib
import json
import time
from collections import Counter
from fractions import Fraction
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
SCRIPT_PATH = Path(__file__).resolve()
BASE_PATH = HERE / "IJO1366_PGI_G6PDH2R_ENVIRONMENTAL_FAN_2026-12-07.json"
ROUND2_PATH = HERE / "IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND2_2026-12-07.json"
ATTAINMENT_PATH = HERE / "IJO1366_PGI_G6PDH2R_OUTER_VERTEX_ATTAINMENT_2026-12-07.json"
OUTPUT_PATH = HERE / "IJO1366_PGI_G6PDH2R_OUTER_VERTEX_REGION_ENUMERATION_CHECK_2026-12-07.json"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def plane_value(line: tuple[Fraction, Fraction, Fraction],
                point: tuple[Fraction, Fraction]) -> Fraction:
    """Evaluate an exact affine half-plane boundary in environment space."""
    return line[0] + line[1] * point[0] + line[2] * point[1]


def polygon_area2(points: list[tuple[Fraction, Fraction]]) -> Fraction:
    if len(points) < 3:
        return Fraction(0)
    return sum((points[i][0] * points[(i + 1) % len(points)][1]
                - points[(i + 1) % len(points)][0] * points[i][1]
                for i in range(len(points))), Fraction(0))


def exact_convex_hull(points: list[tuple[Fraction, Fraction]]) -> list[tuple[Fraction, Fraction]]:
    """Return a CCW exact hull, dropping repeated/collinear clipping points."""
    unique = sorted(set(points))
    if len(unique) <= 2:
        return unique

    def cross(origin, a, b):
        return ((a[0] - origin[0]) * (b[1] - origin[1])
                - (a[1] - origin[1]) * (b[0] - origin[0]))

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


def clip_halfplane(polygon: list[tuple[Fraction, Fraction]],
                   line: tuple[Fraction, Fraction, Fraction]) -> list[tuple[Fraction, Fraction]]:
    """Independent exact Sutherland-Hodgman clip followed by an exact hull."""
    if not polygon:
        return []
    clipped: list[tuple[Fraction, Fraction]] = []
    for index, p in enumerate(polygon):
        q = polygon[(index + 1) % len(polygon)]
        fp, fq = plane_value(line, p), plane_value(line, q)
        p_inside, q_inside = fp <= 0, fq <= 0
        if p_inside and q_inside:
            clipped.append(q)
        elif p_inside and not q_inside:
            t = fp / (fp - fq)
            clipped.append((p[0] + t * (q[0] - p[0]),
                            p[1] + t * (q[1] - p[1])))
        elif not p_inside and q_inside:
            t = fp / (fp - fq)
            clipped.append((p[0] + t * (q[0] - p[0]),
                            p[1] + t * (q[1] - p[1])))
            clipped.append(q)
    return exact_convex_hull(clipped)


def affine_intersection(d_i, u_i, d_j, u_j):
    ai, bi = d_i
    aj, bj = d_j
    determinant = ai * bj - bi * aj
    if determinant == 0:
        return None
    x = tuple((u_i[k] * bj - bi * u_j[k]) / determinant for k in range(3))
    y = tuple((ai * u_j[k] - u_i[k] * aj) / determinant for k in range(3))
    return x, y


def canonical_cycle(points: list[tuple[str, str]]) -> tuple[tuple[str, str], ...]:
    if not points:
        return ()
    variants = []
    for row in (points, list(reversed(points))):
        for i in range(len(row)):
            variants.append(tuple(row[i:] + row[:i]))
    return min(variants)


def exact_pair_region(domain, directions, upper_planes, i, j):
    intersection = affine_intersection(directions[i], upper_planes[i],
                                       directions[j], upper_planes[j])
    if intersection is None:
        return None, "parallel"
    x_plane, y_plane = intersection
    polygon = list(domain)
    for k, (normal, upper) in enumerate(zip(directions, upper_planes)):
        if k in (i, j):
            continue
        line = tuple(normal[0] * x_plane[n] + normal[1] * y_plane[n] - upper[n]
                     for n in range(3))
        values = [plane_value(line, point) for point in polygon]
        if values and min(values) > 0:
            return None, "empty"
        polygon = clip_halfplane(polygon, line)
        if not polygon:
            return None, "empty"
    if polygon_area2(polygon) != 0:
        return polygon, "positive_area"
    if polygon:
        return polygon, "degenerate_nonempty"
    return None, "empty"


def main() -> None:
    t0 = time.time()
    for path in (BASE_PATH, ROUND2_PATH, ATTAINMENT_PATH):
        if not path.is_file():
            raise FileNotFoundError(path)
    base = json.loads(BASE_PATH.read_text())
    round2 = json.loads(ROUND2_PATH.read_text())
    attainment = json.loads(ATTAINMENT_PATH.read_text())

    old_cells = {
        (int(cell["primary_triangle_index"]),
         int(cell["candidate_cell_index_within_triangle"])): cell
        for cell in base["candidate_environmental_support_cells"]
    }
    recorded = {}
    for row in attainment["pair_vertex_regions"]:
        key = (int(row["refined_candidate_cell_index"]),
               tuple(map(int, row["support_pair_indices"])))
        recorded[key] = canonical_cycle(row["environmental_pair_region_exact_fraction"])

    counts = Counter()
    missing_records = []
    geometry_mismatches = []
    positive_count = 0
    cells_seen = Counter()
    for cell_index, cell in enumerate(round2["refined_candidate_environmental_cells"]):
        triangle_index = int(cell["primary_triangle_index"])
        base_cell = old_cells[(triangle_index, int(cell["old_candidate_cell_index"]))]
        support_rows = list(base_cell["candidate_support_halfplanes"])
        support_rows.extend(cell["new_support_planes"])
        if len(support_rows) != 24:
            raise ValueError(f"Expected 24 directions at cell {cell_index}")
        directions = [tuple(Fraction.from_float(float(value))
                            for value in row["direction"])
                      for row in support_rows]
        upper_planes = [tuple(Fraction(value) for value in
                              row["dual_upper_plane_exact_binary_fraction"])
                        for row in support_rows]
        domain = [tuple(Fraction(value) for value in point)
                  for point in cell["environment_polygon_exact_fraction"]]
        for i in range(24):
            for j in range(i + 1, 24):
                polygon, category = exact_pair_region(
                    domain, directions, upper_planes, i, j)
                counts[category] += 1
                if category != "positive_area":
                    continue
                positive_count += 1
                cells_seen[triangle_index] += 1
                key = (cell_index, (i, j))
                text_polygon = [[str(x), str(y)] for x, y in polygon]
                if key not in recorded:
                    missing_records.append({
                        "refined_candidate_cell_index": cell_index,
                        "support_pair_indices": [i, j],
                    })
                elif canonical_cycle(text_polygon) != recorded[key]:
                    geometry_mismatches.append({
                        "refined_candidate_cell_index": cell_index,
                        "support_pair_indices": [i, j],
                        "replayed_polygon": text_polygon,
                        "recorded_polygon": [list(point) for point in recorded[key]],
                    })

    # Counts are summarized separately from record equality; the outer artifact
    # has one record for each positive-area pair region and no other records.
    record_row_count = len(attainment["pair_vertex_regions"])
    record_key_count_matches = positive_count == len(recorded)
    region_record_counts_match = (
        record_row_count == len(recorded)
        == attainment["coverage"]["outer_vertex_pair_regions"])
    triangle_area_pass = bool(
        round2["coverage"]["all_triangle_exact_area_cover_pass"]
        and all(row["exact_area_cover_pass"]
                for row in round2["triangle_partition_summaries"]))
    witness_rows = [witness for region in attainment["pair_vertex_regions"]
                    for witness in region.get("vertex_witnesses", [])]
    recorded_witness_count = len(witness_rows)
    witness_count_matches = (
        recorded_witness_count
        == attainment["coverage"]["outer_vertex_pair_region_vertices_checked"])
    individual_witness_flags_pass = all(
        witness.get("witness_pass_declared_tolerances") is True
        and "error" not in witness
        for witness in witness_rows)
    attainment_witnesses_pass = bool(
        attainment["coverage"]["all_pair_region_vertex_witnesses_pass"]
        and attainment["coverage"]["failed_witness_checks"] == 0
        and witness_count_matches
        and individual_witness_flags_pass)
    passed = (
        counts["degenerate_nonempty"] == 0
        and not missing_records
        and not geometry_mismatches
        and record_key_count_matches
        and region_record_counts_match
        and triangle_area_pass
        and attainment_witnesses_pass
    )
    out = {
        "review_date": "2026-12-07",
        "status": "PASS_EXACT_PAIR_REGION_ENUMERATION_AND_WITNESS_LINKAGE" if passed
                  else "FAIL_PAIR_REGION_ENUMERATION_OR_WITNESS_LINKAGE",
        "inputs": {
            SCRIPT_PATH.name: sha256(SCRIPT_PATH),
            BASE_PATH.name: sha256(BASE_PATH),
            ROUND2_PATH.name: sha256(ROUND2_PATH),
            ATTAINMENT_PATH.name: sha256(ATTAINMENT_PATH),
        },
        "coverage": {
            "refined_environment_cell_count": len(
                round2["refined_candidate_environmental_cells"]),
            "support_plane_pair_tests": sum(counts.values()),
            "pair_region_geometry_class_counts": dict(counts),
            "positive_area_pair_regions_replayed": positive_count,
            "attainment_artifact_pair_region_records": record_row_count,
            "pair_region_record_count_matches": record_key_count_matches,
            "attainment_region_record_counts_consistent": region_record_counts_match,
            "triangle_exact_area_cover_pass": triangle_area_pass,
            "nonempty_zero_area_pair_regions": counts["degenerate_nonempty"],
            "missing_pair_region_records": len(missing_records),
            "pair_region_geometry_mismatches": len(geometry_mismatches),
            "attainment_vertex_witnesses_pass": attainment_witnesses_pass,
            "recorded_witness_count": recorded_witness_count,
            "witness_count_matches_attainment_summary": witness_count_matches,
            "all_individual_witness_pass_flags": individual_witness_flags_pass,
            "independent_geometry_kernel_used": True,
            "witness_lp_solves_rerun_by_verifier": False,
            "environmental_pair_region_enumeration_pass": passed,
            "full_exact_rational_primary_face_certified": False,
        },
        "positive_area_pair_regions_by_primary_triangle": {
            str(ti): count for ti, count in sorted(cells_seen.items())
        },
        "missing_records": missing_records,
        "geometry_mismatches": geometry_mismatches,
        "limitations": [
            "The halfplane geometry is exact for stored binary-float directions and Fraction dual planes.",
            "This verifies the finite 24-plane outer-polytope pair enumeration, not the exact-rational primary-optimal set.",
            "The verifier links each serialized witness flag/count but does not rerun the LP witness solves.",
            "Primal witness attainment remains tolerance-based as recorded in the linked attainment artifact.",
        ],
        "runtime_seconds": time.time() - t0,
    }
    OUTPUT_PATH.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "status": out["status"],
        **out["coverage"],
        "positive_area_pair_regions_by_primary_triangle": out[
            "positive_area_pair_regions_by_primary_triangle"],
        "runtime_seconds": out["runtime_seconds"],
        "output": str(OUTPUT_PATH),
    }, indent=2))


if __name__ == "__main__":
    main()
