#!/usr/bin/env python3
"""Check regenerated fan stages, LP traces, and write run provenance records."""
from __future__ import annotations

import collections
import hashlib
import importlib.metadata
import json
import os
import platform
import re
import sys
from pathlib import Path

SOURCE_COMMIT = "2f87a11d09e32b7bef72526feafd4b28a55551c2"
MODEL_SHA256 = "2ae842782a7321a29389eb668eb397939a048c7d1e1aa27958375e8ecb61871f"
SOURCE_ARCHIVE_SHA256 = "5cd1ff4d00526c22759f3730d80fb9e8bfaa7789e7350aceaad291f658a56c98"
EXPECTED_VERSIONS = {"cobra": "0.32.1", "numpy": "2.4.6", "scipy": "1.17.1"}
EXPECTED_BASE_COUNTS = {
    "primary_value_envelope_cells": 5,
    "primary_triangle_count": 10,
    "candidate_support_direction_count": 12,
    "candidate_environmental_support_cells": 101,
    "pointwise_hull_probe_count": 212,
    "pointwise_hull_failure_count": 0,
}
EXPECTED_INTERIOR_PROBE_COUNTS = {
    "candidate_cells_in_input": 101,
    "unique_cell_centroid_probes": 101,
    "successful_pointwise_hulls": 101,
    "failed_pointwise_hulls": 0,
}
EXPECTED_NORMAL_RECHECK_COUNTS = {
    "candidate_cells_rechecked": 10,
    "cells_with_all_center_and_vertex_hulls_certified": 10,
    "pointwise_hull_failures": 0,
    "cells_with_center_edge_normal_farther_than_threshold_from_every_vertex_normal": 2,
}
EXPECTED_ROUND1_COUNTS = {
    "primary_triangle_count": 10,
    "new_support_envelope_count": 40,
    "new_support_envelope_failures": 0,
    "refined_environment_cell_count": 131,
    "successful_refined_cell_centroid_hulls": 131,
    "refined_cell_centroid_hull_failures": 0,
}
EXPECTED_ROUND2_COUNTS = {
    "primary_triangle_count": 10,
    "new_support_envelope_count": 80,
    "new_support_envelope_failures": 0,
    "round2_environment_cell_count": 187,
    "successful_round2_cell_centroid_hulls": 187,
    "round2_centroid_hull_failures": 0,
}
EXPECTED_AUDIT_COUNTS = {
    "closed_environmental_support_cell_count": 187,
    "unique_primary_triangle_environment_vertex_pairs": 384,
    "successful_zero_direction_feasibility_witnesses": 384,
    "failed_or_out_of_tolerance_witnesses": 0,
    "primary_triangles": 10,
    "refined_support_environment_cells": 187,
    "outer_vertex_pair_regions": 2101,
    "outer_vertex_pair_region_vertices_checked": 8323,
    "unique_support_lp_cache_entries_added": 4645,
    "failed_witness_checks": 0,
    "support_plane_pair_tests": 51612,
    "positive_area_pair_regions_replayed": 2101,
    "missing_pair_region_records": 0,
    "pair_region_geometry_mismatches": 0,
    "refined_environment_cell_count": 187,
    "positive_area_vertex_validity_regions": 2101,
}
EXPECTED_AUDIT_LP_CALLS = 5029  # 384 feasibility + 4,645 attainment calls.
PINNED_SCRIPT_NAMES = (
    "certify_ijo1366_projected_environmental_fan.py",
    "audit_ijo1366_candidate_cell_interiors.py",
    "audit_ijo1366_candidate_normal_changes.py",
    "refine_ijo1366_candidate_directions_round1.py",
    "refine_ijo1366_candidate_directions_round2.py",
    "verify_ijo1366_solver_pinned_face_cell_feasibility.py",
    "certify_ijo1366_outer_vertex_attainment.py",
    "verify_ijo1366_outer_vertex_region_enumeration.py",
    "enumerate_ijo1366_projected_normal_fan.py",
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"REPLAY OUTPUT CHECK FAILED: {message}")


def check_output_inputs(obj: dict, fan_dir: Path, model_root: Path) -> None:
    input_map = obj.get("inputs", obj.get("input_artifacts", {}))
    for name, expected_hash in input_map.items():
        path = model_root / name if name == "data/bigg_models/iJO1366.json" else fan_dir / name
        require(path.is_file(), f"output input exists: {name}")
        require(sha256(path) == expected_hash, f"output input hash: {name}")


def trace_summary(path: Path, expected_count: int | None, strict: bool) -> dict:
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    methods = collections.Counter(row.get("method") for row in rows)
    outcomes = collections.Counter((row.get("status"), row.get("success")) for row in rows)
    option_sets = collections.Counter(
        json.dumps(row.get("options", {}), sort_keys=True, separators=(",", ":"))
        for row in rows
    )
    exceptions = [row for row in rows if row.get("exception") or row.get("exception_type")]
    require(expected_count is None or len(rows) == expected_count,
            f"LP trace call count ({len(rows)} != {expected_count})")
    require(not exceptions, "no linprog calls raised an exception")
    expected_options = json.dumps({
        "presolve": True,
        "primal_feasibility_tolerance": 1e-10,
        "dual_feasibility_tolerance": 1e-10,
    }, sort_keys=True, separators=(",", ":"))
    if strict:
        require(methods == {"highs": len(rows)},
                f"only method='highs' used, got {dict(methods)}")
        require(outcomes == {(0, True): len(rows)},
                f"all LPs optimal/successful, got {dict(outcomes)}")
        require(option_sets == {expected_options: len(rows)},
                f"all LPs use pinned explicit HiGHS options, got {dict(option_sets)}")
    fallback_count = sum(row.get("method") == "highs-ds" or
                         row.get("options", {}).get("presolve") is False
                         for row in rows)
    return {
        "calls": len(rows),
        "methods": dict(methods),
        "outcomes": {f"status={key[0]},success={key[1]}": value
                     for key, value in outcomes.items()},
        "explicit_option_sets": {key: value for key, value in option_sets.items()},
        "fallback_calls": fallback_count,
        "total_solver_seconds": sum(float(row.get("elapsed_seconds", 0.0)) for row in rows),
    }


def check_coverage(obj: dict, expected: dict, label: str) -> None:
    coverage = obj.get("coverage", {})
    for key, value in expected.items():
        require(coverage.get(key) == value, f"{label} coverage {key}: {coverage.get(key)!r}")


def main() -> None:
    if len(sys.argv) != 5:
        raise SystemExit(
            "usage: check_replay_outputs.py BUNDLE_ROOT RUN_DIR PINNED_INPUT_DIR REGEN_FAN_DIR"
        )
    root, run_dir, pinned_input_dir, regen_fan_dir = (Path(value).resolve() for value in sys.argv[1:])
    model_root = regen_fan_dir.parents[2]
    model_path = model_root / "data/bigg_models/iJO1366.json"
    names = {
        "base": "IJO1366_PGI_G6PDH2R_ENVIRONMENTAL_FAN_2026-12-07.json",
        "interior_probes": "IJO1366_PGI_G6PDH2R_INTERIOR_CELL_PROBES_2026-12-07.json",
        "normal_recheck": "IJO1366_PGI_G6PDH2R_INTERIOR_NORMAL_RECHECK_2026-12-07.json",
        "round1": "IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND1_2026-12-07.json",
        "round2": "IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND2_2026-12-07.json",
        "face_feasibility": "IJO1366_PGI_G6PDH2R_SOLVER_PINNED_FACE_CELL_FEASIBILITY_2026-12-07.json",
        "attainment": "IJO1366_PGI_G6PDH2R_OUTER_VERTEX_ATTAINMENT_2026-12-07.json",
        "region_replay": "IJO1366_PGI_G6PDH2R_OUTER_VERTEX_REGION_ENUMERATION_CHECK_2026-12-07.json",
        "projected_fan": "IJO1366_PGI_G6PDH2R_COMPLETE_PROJECTED_NORMAL_FAN_2026-12-07.json",
    }
    out = {key: load(regen_fan_dir / name) for key, name in names.items()}

    require(sys.version_info[:3] == (3, 11, 2), "Python 3.11.2")
    versions = {name: importlib.metadata.version(name) for name in ("cobra", "numpy", "scipy")}
    require(versions == EXPECTED_VERSIONS, f"software versions {versions}")
    require(sha256(model_path) == MODEL_SHA256, "regeneration model SHA-256")

    # The initial model-based fan and both adaptive refinements were regenerated.
    require(out["base"].get("status") == "INCOMPLETE_PROJECTED_NORMAL_FAN_ADAPTIVE_SUPPORT_PROBES_ONLY",
            "base-fan generation status remains correctly incomplete")
    require(out["base"].get("model_sha256") == MODEL_SHA256, "base-fan/model linkage")
    check_coverage(out["base"], EXPECTED_BASE_COUNTS, "base-fan regeneration")
    require(out["base"].get("coverage", {}).get("primary_rectangle_cover_pass_exact_area") is True,
            "regenerated primary rectangle cover")
    require(out["base"].get("coverage", {}).get("candidate_support_partition_cover_pass_exact_area") is True,
            "regenerated candidate partition cover")
    require(out["base"].get("coverage", {}).get("full_environmental_normal_fan_complete") is False,
            "initial support-probe artifact is not overstated as complete")

    require(out["interior_probes"].get("status") ==
            "INCOMPLETE_CANDIDATE_CELL_INTERIOR_CENTROID_PROBES_ONLY",
            "interior-centroid probe status")
    check_coverage(out["interior_probes"], EXPECTED_INTERIOR_PROBE_COUNTS,
                   "interior-centroid probe regeneration")
    require(out["interior_probes"].get("input_artifact_sha256") ==
            sha256(regen_fan_dir / names["base"]),
            "interior-centroid probes link to regenerated base artifact")
    require(out["interior_probes"].get("runner_sha256") ==
            sha256(root / "scripts/certify_ijo1366_projected_environmental_fan.py"),
            "interior-centroid probes link to pinned runner")

    require(out["normal_recheck"].get("status") ==
            "INCOMPLETE_TIGHTER_TOLERANCE_INTERIOR_NORMAL_RECHECK",
            "tighter-tolerance interior-normal recheck status")
    check_coverage(out["normal_recheck"], EXPECTED_NORMAL_RECHECK_COUNTS,
                   "interior-normal recheck regeneration")
    require(out["normal_recheck"].get("coverage", {}).get("fan_completeness_certified") is False,
            "interior-normal recheck remains marked incomplete")

    require(out["round1"].get("status") == "INCOMPLETE_ADAPTIVE_SUPPORT_DIRECTION_REFINEMENT_ROUND1",
            "round-one status")
    check_coverage(out["round1"], EXPECTED_ROUND1_COUNTS, "round-one regeneration")
    require(out["round1"].get("coverage", {}).get("all_triangle_exact_area_cover_pass") is True,
            "round-one exact area cover")
    require(out["round1"].get("coverage", {}).get("full_environmental_normal_fan_certified") is False,
            "round-one artifact remains marked incomplete")

    require(out["round2"].get("status") == "INCOMPLETE_ADAPTIVE_SUPPORT_DIRECTION_REFINEMENT_ROUND2",
            "round-two status")
    check_coverage(out["round2"], EXPECTED_ROUND2_COUNTS, "round-two regeneration")
    require(out["round2"].get("coverage", {}).get("all_triangle_exact_area_cover_pass") is True,
            "round-two exact area cover")
    require(out["round2"].get("coverage", {}).get("full_environmental_normal_fan_certified") is False,
            "round-two artifact remains marked incomplete")

    expected_statuses = {
        "face_feasibility": "NUMERICAL_TOLERANCE_CELL_VERTEX_FACE_FEASIBILITY_PASS",
        "attainment": "NUMERICAL_TOLERANCE_OUTER_VERTEX_ATTAINMENT_PASS_FOR_SOLVER_PINNED_FACE",
        "region_replay": "PASS_EXACT_PAIR_REGION_ENUMERATION_AND_WITNESS_LINKAGE",
        "projected_fan": "NUMERICAL_TOLERANCE_COMPLETE_2D_PROJECTED_NORMAL_FAN_FOR_SOLVER_PINNED_AFFINE_FACE",
    }
    for key, expected in expected_statuses.items():
        require(out[key].get("status") == expected, f"{key} status")
    for result_key in ("face_feasibility", "attainment", "region_replay", "projected_fan"):
        coverage = out[result_key].get("coverage", {})
        for key, expected in EXPECTED_AUDIT_COUNTS.items():
            if key in coverage:
                require(coverage[key] == expected,
                        f"{result_key} count {key}: {coverage[key]!r}")

    require(out["face_feasibility"]["coverage"].get(
        "all_unique_partition_vertex_feasibility_checks_pass") is True,
        "all partition-vertex feasibility checks pass")
    require(out["attainment"]["coverage"].get(
        "all_pair_region_vertex_witnesses_pass") is True,
        "all outer-vertex witness checks pass")
    require(out["region_replay"]["coverage"].get(
        "environmental_pair_region_enumeration_pass") is True,
        "independent pair-region replay passes")
    require(out["region_replay"]["coverage"].get("triangle_exact_area_cover_pass") is True,
            "exact environmental area-cover check passes")
    require(out["region_replay"]["coverage"].get(
        "witness_lp_solves_rerun_by_verifier") is False,
        "geometry verifier is accurately described as witness-linkage-only")
    require(out["projected_fan"]["coverage"].get(
        "complete_2d_projected_outer_normal_fan_to_tolerance") is True,
        "projected fan completion status")
    require(out["projected_fan"]["scope"].get(
        "primary_face_exact_rationally_certified") is False,
        "exact-rational primary face not claimed")
    require(out["projected_fan"]["scope"].get(
        "full_2583_reaction_coordinate_fan_certified") is False,
        "full reaction-coordinate fan not claimed")

    for result in out.values():
        check_output_inputs(result, regen_fan_dir, model_root)

    # Compare rerun stage counts and scope to the frozen files in the source archive.
    pinned = {
        "base": load(pinned_input_dir / names["base"]),
        "round1": load(pinned_input_dir / names["round1"]),
        "round2": load(pinned_input_dir / names["round2"]),
    }
    require(pinned["base"].get("model_sha256") == MODEL_SHA256,
            "archived base input uses the pinned model")
    require(out["base"].get("environmental_domain") == pinned["base"].get("environmental_domain"),
            "regenerated and archived environmental domains agree")
    require(out["base"].get("projection") == pinned["base"].get("projection"),
            "regenerated and archived projections agree")
    for key, expected in EXPECTED_BASE_COUNTS.items():
        require(pinned["base"].get("coverage", {}).get(key) == expected,
                f"archived base coverage {key}")
        require(out["base"].get("coverage", {}).get(key) ==
                pinned["base"].get("coverage", {}).get(key),
                f"regenerated and archived base count {key} agrees")
    pinned_interior = load(pinned_input_dir /
                           "IJO1366_PGI_G6PDH2R_INTERIOR_NORMAL_RECHECK_2026-12-07.json")
    pinned_probes = load(root / "inputs/IJO1366_PGI_G6PDH2R_INTERIOR_CELL_PROBES_2026-12-07.json")
    check_coverage(pinned_probes, EXPECTED_INTERIOR_PROBE_COUNTS, "archived interior probes")
    check_coverage(pinned_interior, EXPECTED_NORMAL_RECHECK_COUNTS, "archived normal recheck")
    check_coverage(pinned["round1"], EXPECTED_ROUND1_COUNTS, "archived round one")
    check_coverage(pinned["round2"], EXPECTED_ROUND2_COUNTS, "archived round two")
    require(out["interior_probes"].get("coverage", {}).get("unique_cell_centroid_probes") ==
            pinned_probes.get("coverage", {}).get("unique_cell_centroid_probes"),
            "regenerated and archived centroid-probe counts agree")
    require(out["normal_recheck"].get("coverage", {}).get("candidate_cells_rechecked") ==
            pinned_interior.get("coverage", {}).get("candidate_cells_rechecked"),
            "regenerated and archived normal-recheck counts agree")
    require(len(pinned["round1"].get("refined_candidate_environmental_cells", [])) == 131,
            "archived round-one partition size")
    require(len(pinned["round2"].get("refined_candidate_environmental_cells", [])) == 187,
            "archived round-two partition size")

    # Confirm the pinned code has no stochastic sampling API calls.
    rng_patterns = re.compile(r"\b(?:random\.|np\.random\.|numpy\.random\.|default_rng\(|RandomState\()")
    for script_name in PINNED_SCRIPT_NAMES:
        require(not rng_patterns.search((root / "scripts" / script_name).read_text(encoding="utf-8")),
                f"no explicit random sampling in {script_name}")
    require(os.environ.get("PYTHONHASHSEED") == "0", "PYTHONHASHSEED=0")

    audit_trace = trace_summary(
        regen_fan_dir / "audit-linprog-trace.jsonl", EXPECTED_AUDIT_LP_CALLS, strict=True)
    model_trace = trace_summary(
        regen_fan_dir / "model-pipeline-linprog-trace.jsonl", None, strict=False)
    require(model_trace["calls"] > 0, "model/refinement pipeline trace is nonempty")

    import scipy.optimize._highspy._core as highspy_core
    highs = highspy_core._Highs()
    highs_version = str(highs.version())
    require(highs_version == "1.12.0", f"bundled HiGHS version {highs_version}")

    def highs_default(name: str):
        status, value = highs.getOptionValue(name)
        require(status == highspy_core.HighsStatus.kOk, f"read HiGHS default {name}")
        return value

    highs_defaults = {
        "random_seed": highs_default("random_seed"),
        "threads": highs_default("threads"),
        "ipm_optimality_tolerance": highs_default("ipm_optimality_tolerance"),
        "primal_feasibility_tolerance": highs_default("primal_feasibility_tolerance"),
        "dual_feasibility_tolerance": highs_default("dual_feasibility_tolerance"),
        "presolve": highs_default("presolve"),
    }
    require(highs_defaults == {
        "random_seed": 0,
        "threads": 0,
        "ipm_optimality_tolerance": 1e-8,
        "primal_feasibility_tolerance": 1e-7,
        "dual_feasibility_tolerance": 1e-7,
        "presolve": "choose",
    }, f"HiGHS default options {highs_defaults}")

    environment = {
        "python": sys.version.split()[0],
        "python_implementation": platform.python_implementation(),
        "platform": platform.platform(),
        "cobra": versions["cobra"],
        "numpy": versions["numpy"],
        "scipy": versions["scipy"],
        "highs": highs_version,
        "pythonhashseed": os.environ.get("PYTHONHASHSEED"),
        "solver": {
            "interface": "scipy.optimize.linprog",
            "method": "highs",
            "explicit_options_observed_in_every_traced_audit_LP": {
                "presolve": True,
                "primal_feasibility_tolerance": 1e-10,
                "dual_feasibility_tolerance": 1e-10,
            },
            "fallback_options": {
                "first": {"method": "highs", "presolve": False,
                          "primal_feasibility_tolerance": 1e-8,
                          "dual_feasibility_tolerance": 1e-9},
                "second": {"method": "highs-ds", "presolve": False,
                           "primal_feasibility_tolerance": 1e-8,
                           "dual_feasibility_tolerance": 1e-9},
                "observed_audit_fallback_calls": audit_trace["fallback_calls"],
                "observed_model_pipeline_fallback_calls": model_trace["fallback_calls"],
            },
            "unmodified_HiGHS_defaults_probed_at_runtime": highs_defaults,
        },
        "acceptance_gates": {
            "primary_gap": 1e-6,
            "support_gap": 1e-6,
            "projected_dimension": 1e-6,
            "outer_vertex_coordinate_match": 1e-6,
            "primal_equality_and_bound_residual": 2e-7,
            "adaptive_refinement_centroid_support_gap": 1e-7,
            "adaptive_refinement_normal_distance_threshold": 1e-3,
        },
        "enumeration_order": {
            "primary_triangles": "ascending index order",
            "adaptive_cells": "stored round-two list order within triangle",
            "support_halfplane_pairs": "lexicographic i<j order over 24 directions",
            "distinct_face_feasibility_points": "sorted (triangle index, exact q_glc, exact q_O2)",
        },
        "randomness": {
            "explicit_random_sampling": False,
            "PYTHONHASHSEED": 0,
            "HiGHS_random_seed_default": highs_defaults["random_seed"],
        },
        "lp_trace": {
            "model_based_fan_and_adaptive_refinements": model_trace,
            "face_feasibility_and_outer_vertex_attainment": audit_trace,
        },
    }
    (run_dir / "ENVIRONMENT.json").write_text(
        json.dumps(environment, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    output_hashes = {
        name: sha256(regen_fan_dir / name) for name in names.values()
    }
    output_hashes["model-pipeline-linprog-trace.jsonl"] = sha256(
        regen_fan_dir / "model-pipeline-linprog-trace.jsonl")
    output_hashes["audit-linprog-trace.jsonl"] = sha256(
        regen_fan_dir / "audit-linprog-trace.jsonl")
    counts = {
        "refined_environment_cells": out["round2"]["coverage"]["round2_environment_cell_count"],
        "positive_area_regions": out["attainment"]["coverage"]["outer_vertex_pair_regions"],
        "outer_vertex_witness_checks": out["attainment"]["coverage"]["outer_vertex_pair_region_vertices_checked"],
        "unique_support_lp_cache_entries": out["attainment"]["coverage"]["unique_support_lp_cache_entries_added"],
        "feasibility_checks": out["face_feasibility"]["coverage"]["successful_zero_direction_feasibility_witnesses"],
        "support_plane_pair_tests": out["region_replay"]["coverage"]["support_plane_pair_tests"],
        "declared_tolerance_failures": (
            out["interior_probes"]["coverage"]["failed_pointwise_hulls"]
            + out["normal_recheck"]["coverage"]["pointwise_hull_failures"]
            + out["face_feasibility"]["coverage"]["failed_or_out_of_tolerance_witnesses"]
            + out["attainment"]["coverage"]["failed_witness_checks"]
            + out["round1"]["coverage"]["new_support_envelope_failures"]
            + out["round1"]["coverage"]["refined_cell_centroid_hull_failures"]
            + out["round2"]["coverage"]["new_support_envelope_failures"]
            + out["round2"]["coverage"]["round2_centroid_hull_failures"]
        ),
    }
    require(counts == {
        "refined_environment_cells": 187,
        "positive_area_regions": 2101,
        "outer_vertex_witness_checks": 8323,
        "unique_support_lp_cache_entries": 4645,
        "feasibility_checks": 384,
        "support_plane_pair_tests": 51612,
        "declared_tolerance_failures": 0,
    }, f"final audit count tuple {counts}")

    summary = {
        "status": "PASS_FULL_RERUN_FROM_HASHED_MODEL_AND_PINNED_SCRIPTS",
        "source_commit": SOURCE_COMMIT,
        "source_archive_sha256": SOURCE_ARCHIVE_SHA256,
        "model": {
            "repository_path": "data/bigg_models/iJO1366.json",
            "sha256": MODEL_SHA256,
            "bytes": model_path.stat().st_size,
        },
        "scripts_sha256": {
            name: sha256(root / "scripts" / name) for name in PINNED_SCRIPT_NAMES
        },
        "pinned_archive_artifact_sha256": {
            key: sha256(pinned_input_dir / key)
            for key in (
                "IJO1366_PGI_G6PDH2R_ENVIRONMENTAL_FAN_2026-12-07.json",
                "IJO1366_PGI_G6PDH2R_INTERIOR_NORMAL_RECHECK_2026-12-07.json",
                "IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND1_2026-12-07.json",
                "IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND2_2026-12-07.json",
            )
        },
        "pinned_reference_interior_cell_probes_sha256": sha256(
            root / "inputs/IJO1366_PGI_G6PDH2R_INTERIOR_CELL_PROBES_2026-12-07.json"),
        "fresh_output_sha256": output_hashes,
        "counts": counts,
        "stage_coverage": {
            "base_environmental_fan": out["base"]["coverage"],
            "interior_cell_probes": out["interior_probes"]["coverage"],
            "interior_normal_recheck": out["normal_recheck"]["coverage"],
            "adaptive_refinement_round1": out["round1"]["coverage"],
            "adaptive_refinement_round2": out["round2"]["coverage"],
            "face_feasibility": out["face_feasibility"]["coverage"],
            "outer_vertex_attainment": out["attainment"]["coverage"],
            "independent_pair_region_geometry": out["region_replay"]["coverage"],
            "complete_projected_fan": out["projected_fan"]["coverage"],
        },
        "environment": environment,
        "limitations": [
            "LP feasibility and primary optimality are floating-point results subject to the declared tolerances, not exact-rational certificates.",
            "The complete fan claim is for the (PGI,G6PDH2r) projection of the solver-pinned affine face, not the full 2,583-reaction-coordinate fan.",
            "The independent geometry verifier replays exact Fraction pair-region construction and links witness flags; it does not rerun the 8,323 witness LP solves.",
        ],
    }
    (run_dir / "ENVIRONMENT.json").write_text(
        json.dumps(environment, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    (run_dir / "REPLAY_SUMMARY.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": summary["status"],
        "counts": counts,
        "model_sha256": MODEL_SHA256,
        "script_sha256": summary["scripts_sha256"],
        "lp_calls": {
            "base_and_adaptive_refinements": model_trace["calls"],
            "face_feasibility_and_attainment": audit_trace["calls"],
        },
        "summary": str(run_dir / "REPLAY_SUMMARY.json"),
        "environment": str(run_dir / "ENVIRONMENT.json"),
    }, indent=2))


if __name__ == "__main__":
    main()
