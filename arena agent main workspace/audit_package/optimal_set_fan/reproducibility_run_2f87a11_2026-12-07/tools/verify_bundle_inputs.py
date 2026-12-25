#!/usr/bin/env python3
"""Verify the pinned model, source archive, scripts, and archived input chain."""
from __future__ import annotations

import hashlib
import json
import sys
import tarfile
from pathlib import Path, PurePosixPath

SOURCE_COMMIT = "2f87a11d09e32b7bef72526feafd4b28a55551c2"
SOURCE_ARCHIVE_SHA256 = "5cd1ff4d00526c22759f3730d80fb9e8bfaa7789e7350aceaad291f658a56c98"
MODEL_SHA256 = "2ae842782a7321a29389eb668eb397939a048c7d1e1aa27958375e8ecb61871f"
PLAN_SHA256 = "ee60d923ad7d7672f3eba5e16370a6827c3e6811ee7599a41da73c7000c6c9cf"
INTERIOR_CELL_PROBES_SHA256 = "41cfc5f11ab82bbe217d8d0ac40563741539d426f70f1485d11fc8b087d4dc9a"
SCRIPT_SHA256 = {
    "certify_ijo1366_projected_environmental_fan.py": "cdb91a0b3ae1d233169f97837c90a56b2e7679b3905bf0d3c5cb798f12bd6414",
    "certify_ijo1366_outer_vertex_attainment.py": "a73d5a105ad14f8b067e6cc4736187b90d162aab32a10556588faa68daa34808",
    "verify_ijo1366_solver_pinned_face_cell_feasibility.py": "4b0314daae05dc9c6e6f012e7cb04e1acf53d1f7b4c05c4b5ca4cd5ff13853d3",
    "enumerate_ijo1366_projected_normal_fan.py": "ce9cea8129e1efa4d31d04b0bff4fb80b88cd1abfc8d71815f883e95800fc157",
    "verify_ijo1366_outer_vertex_region_enumeration.py": "0ba775167ec9cc40f292329ebb9dc44bf394fe9e7059e77d4ba5b288a55cac43",
    "refine_ijo1366_candidate_directions_round1.py": "eddfb2e25bed8802b4e189d8d5db3781ce96b42f988587c368ccdff5d8896bcb",
    "audit_ijo1366_candidate_cell_interiors.py": "f736bce7b3a5bc583cc4e44fe612b756026c81b57e5fc563ce051deff75e2a45",
    "audit_ijo1366_candidate_normal_changes.py": "77f20d8826c68cf8d9bb9dda6e782dea69a01c2ae8c70133196b990ea423fdb7",
    "refine_ijo1366_candidate_directions_round2.py": "1789b57900c254de550b25c9137506c0f9612e48a7da9655e32b0a680e730d6a",
}
ARCHIVE_MEMBERS = {
    "IJO1366_PGI_G6PDH2R_ENVIRONMENTAL_FAN_2026-12-07.json": "327b6cd0531f0495ae8b26d9e0219b34f6cde4cd2a414386cd05e6a89af2b79b",
    "IJO1366_PGI_G6PDH2R_INTERIOR_NORMAL_RECHECK_2026-12-07.json": "ec3b3266e56ad1858a24e46d0cf6c57ae8733ad9b29c136093a5e79fa2174fcb",
    "IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND1_2026-12-07.json": "b2c958a27e64f167d35f5c6e3940ab5fa9b021b626d29a393fb41e7fae34282c",
    "IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND2_2026-12-07.json": "79acc095021a3f64c637e17395901d7fe67387f680bd3dc8315b7a71a05bba81",
    "IJO1366_PGI_G6PDH2R_OUTER_VERTEX_ATTAINMENT_2026-12-07.json": "26041a40e9c1c5e81c937d399429210835d7f74af28c58880d106b4e32431d82",
    "IJO1366_PGI_G6PDH2R_OUTER_VERTEX_REGION_ENUMERATION_CHECK_2026-12-07.json": "061fff8da8c89036be42385701d20159c6c0d1ddb4d3ef5360015721f177c606",
    "certify_ijo1366_projected_environmental_fan.py": SCRIPT_SHA256["certify_ijo1366_projected_environmental_fan.py"],
    "verify_ijo1366_outer_vertex_region_enumeration.py": SCRIPT_SHA256["verify_ijo1366_outer_vertex_region_enumeration.py"],
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"INPUT VERIFICATION FAILED: {message}")


def main() -> None:
    if len(sys.argv) != 4:
        raise SystemExit("usage: verify_bundle_inputs.py BUNDLE_ROOT FAN_DIR RUN_MODEL_JSON")
    root, fan_dir, run_model = (Path(value).resolve() for value in sys.argv[1:])
    archive = root / "inputs/fan-source-inputs.tar.gz"
    bundled_model = root / "inputs/iJO1366.json"
    plan = root / "inputs/PROJECTED_FAN_CERTIFICATION_PLAN_2026-12-07.md"

    require(sha256(archive) == SOURCE_ARCHIVE_SHA256, "source archive SHA-256")
    require(sha256(bundled_model) == MODEL_SHA256, "bundled iJO1366 model SHA-256")
    require(sha256(run_model) == MODEL_SHA256, "replay iJO1366 model SHA-256")
    require(sha256(plan) == PLAN_SHA256, "pinned certification-plan SHA-256")
    reference_probes_path = root / "inputs/IJO1366_PGI_G6PDH2R_INTERIOR_CELL_PROBES_2026-12-07.json"
    require(sha256(reference_probes_path) == INTERIOR_CELL_PROBES_SHA256,
            "pinned interior-cell-probe reference SHA-256")

    for name, expected in SCRIPT_SHA256.items():
        path = root / "scripts" / name
        require(sha256(path) == expected, f"pinned script hash: {name}")
        require(sha256(fan_dir / name) == expected, f"copied pinned script hash: {name}")

    with tarfile.open(archive, "r:gz") as bundle:
        names = set()
        for member in bundle.getmembers():
            member_path = PurePosixPath(member.name)
            require(not member_path.is_absolute() and ".." not in member_path.parts,
                    f"unsafe source-archive member: {member.name}")
            require(member.isfile(), f"non-file source-archive member: {member.name}")
            names.add(member.name)
            extracted = fan_dir / member.name
            require(extracted.is_file(), f"missing archived input: {member.name}")
            require(sha256(extracted) == ARCHIVE_MEMBERS.get(member.name),
                    f"archived input hash: {member.name}")
        require(names == set(ARCHIVE_MEMBERS), "source archive member list")

    base_name = "IJO1366_PGI_G6PDH2R_ENVIRONMENTAL_FAN_2026-12-07.json"
    interior_name = "IJO1366_PGI_G6PDH2R_INTERIOR_NORMAL_RECHECK_2026-12-07.json"
    round1_name = "IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND1_2026-12-07.json"
    round2_name = "IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND2_2026-12-07.json"
    base = json.loads((fan_dir / base_name).read_text(encoding="utf-8"))
    interior = json.loads((fan_dir / interior_name).read_text(encoding="utf-8"))
    round1 = json.loads((fan_dir / round1_name).read_text(encoding="utf-8"))
    round2 = json.loads((fan_dir / round2_name).read_text(encoding="utf-8"))

    require(base.get("model_sha256") == MODEL_SHA256, "base artifact/model linkage")
    require(len(base.get("primary_triangles", [])) == 10, "pinned primary-triangle count")
    require(len(base.get("candidate_environmental_support_cells", [])) == 101,
            "pinned initial candidate-cell count")
    require(len(round1.get("refined_candidate_environmental_cells", [])) == 131,
            "pinned round-one refined-cell count")
    require(len(round2.get("refined_candidate_environmental_cells", [])) == 187,
            "pinned round-two refined-cell count")
    require(round1.get("inputs") == {
        base_name: ARCHIVE_MEMBERS[base_name],
        interior_name: ARCHIVE_MEMBERS[interior_name],
        "certify_ijo1366_projected_environmental_fan.py": SCRIPT_SHA256[
            "certify_ijo1366_projected_environmental_fan.py"],
    }, "round-one pinned input chain")
    require(round2.get("inputs") == {
        base_name: ARCHIVE_MEMBERS[base_name],
        round1_name: ARCHIVE_MEMBERS[round1_name],
        "certify_ijo1366_projected_environmental_fan.py": SCRIPT_SHA256[
            "certify_ijo1366_projected_environmental_fan.py"],
    }, "round-two pinned input chain")
    require(interior.get("status") == "INCOMPLETE_TIGHTER_TOLERANCE_INTERIOR_NORMAL_RECHECK",
            "pinned interior-recheck artifact status")
    reference_probes = json.loads(reference_probes_path.read_text(encoding="utf-8"))
    require(reference_probes.get("input_artifact_sha256") == ARCHIVE_MEMBERS[base_name],
            "pinned centroid-probe/base input link")
    require(reference_probes.get("runner_sha256") == SCRIPT_SHA256[
        "certify_ijo1366_projected_environmental_fan.py"],
        "pinned centroid-probe runner link")
    require(interior.get("input_artifacts") == {
        base_name: ARCHIVE_MEMBERS[base_name],
        reference_probes_path.name: INTERIOR_CELL_PROBES_SHA256,
        "certify_ijo1366_projected_environmental_fan.py": SCRIPT_SHA256[
            "certify_ijo1366_projected_environmental_fan.py"],
    }, "pinned interior-normal recheck input chain")
    require(reference_probes.get("coverage", {}).get("unique_cell_centroid_probes") == 101,
            "pinned centroid-probe count")

    print(json.dumps({
        "status": "PASS_PINNED_INPUT_AND_HASH_CHAIN",
        "source_commit": SOURCE_COMMIT,
        "model_sha256": MODEL_SHA256,
        "source_archive_sha256": SOURCE_ARCHIVE_SHA256,
        "pinned_reference_interior_cell_probes_sha256": INTERIOR_CELL_PROBES_SHA256,
        "script_sha256": SCRIPT_SHA256,
        "archive_member_sha256": ARCHIVE_MEMBERS,
        "pinned_primary_triangles": len(base["primary_triangles"]),
        "pinned_round1_cells": len(round1["refined_candidate_environmental_cells"]),
        "pinned_round2_cells": len(round2["refined_candidate_environmental_cells"]),
        "pinned_adaptive_round_scripts_verified": True,
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
