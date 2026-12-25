#!/usr/bin/env python3
"""Package a completed replay and write its SHA-256 provenance manifests."""
from __future__ import annotations

import datetime as dt
import gzip
import hashlib
import json
import shutil
import sys
import tarfile
import tempfile
from pathlib import Path

SOURCE_COMMIT = "2f87a11d09e32b7bef72526feafd4b28a55551c2"
MODEL_SHA256 = "2ae842782a7321a29389eb668eb397939a048c7d1e1aa27958375e8ecb61871f"
SOURCE_ARCHIVE_SHA256 = "5cd1ff4d00526c22759f3730d80fb9e8bfaa7789e7350aceaad291f658a56c98"
PLAN_SHA256 = "ee60d923ad7d7672f3eba5e16370a6827c3e6811ee7599a41da73c7000c6c9cf"
INTERIOR_REFERENCE_SHA256 = "41cfc5f11ab82bbe217d8d0ac40563741539d426f70f1485d11fc8b087d4dc9a"
PINNED_SCRIPTS = (
    "audit_ijo1366_candidate_cell_interiors.py",
    "audit_ijo1366_candidate_normal_changes.py",
    "certify_ijo1366_outer_vertex_attainment.py",
    "certify_ijo1366_projected_environmental_fan.py",
    "enumerate_ijo1366_projected_normal_fan.py",
    "refine_ijo1366_candidate_directions_round1.py",
    "refine_ijo1366_candidate_directions_round2.py",
    "verify_ijo1366_outer_vertex_region_enumeration.py",
    "verify_ijo1366_solver_pinned_face_cell_feasibility.py",
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def archive_member_hashes(path: Path) -> dict[str, str]:
    result: dict[str, str] = {}
    with tarfile.open(path, "r:gz") as archive:
        for member in archive.getmembers():
            if not member.isfile():
                raise ValueError(f"non-file input archive member: {member.name}")
            stream = archive.extractfile(member)
            if stream is None:
                raise ValueError(f"cannot read input archive member: {member.name}")
            result[member.name] = hashlib.sha256(stream.read()).hexdigest()
    return result


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("usage: build_manifest.py COMPLETED_FAN_RUN_DIR")
    bundle = Path(__file__).resolve().parents[1]
    run_dir = Path(sys.argv[1]).resolve()
    summary_path = run_dir / "REPLAY_SUMMARY.json"
    environment_path = run_dir / "ENVIRONMENT.json"
    require_paths = (summary_path, environment_path)
    for path in require_paths:
        if not path.is_file():
            raise SystemExit(f"missing completed-run metadata: {path}")
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    environment = json.loads(environment_path.read_text(encoding="utf-8"))
    if summary.get("status") != "PASS_FULL_RERUN_FROM_HASHED_MODEL_AND_PINNED_SCRIPTS":
        raise SystemExit(f"run did not pass: {summary.get('status')!r}")
    if summary.get("model", {}).get("sha256") != MODEL_SHA256:
        raise SystemExit("run summary has the wrong model hash")
    if summary.get("source_commit") != SOURCE_COMMIT:
        raise SystemExit("run summary has the wrong pinned source commit")

    inputs = bundle / "inputs"
    scripts_dir = bundle / "scripts"
    archive_path = inputs / "fan-source-inputs.tar.gz"
    model_path = inputs / "iJO1366.json"
    plan_path = inputs / "PROJECTED_FAN_CERTIFICATION_PLAN_2026-12-07.md"
    interior_reference = inputs / "IJO1366_PGI_G6PDH2R_INTERIOR_CELL_PROBES_2026-12-07.json"
    expected_input_hashes = {
        archive_path: SOURCE_ARCHIVE_SHA256,
        model_path: MODEL_SHA256,
        plan_path: PLAN_SHA256,
        interior_reference: INTERIOR_REFERENCE_SHA256,
    }
    for path, expected in expected_input_hashes.items():
        if sha256(path) != expected:
            raise SystemExit(f"pinned input hash mismatch: {path.relative_to(bundle)}")

    pinned_script_hashes = {}
    for name in PINNED_SCRIPTS:
        path = scripts_dir / name
        digest = sha256(path)
        if summary.get("scripts_sha256", {}).get(name) != digest:
            raise SystemExit(f"pinned script hash mismatch in run summary: {name}")
        pinned_script_hashes[name] = digest

    generated_names = sorted(summary.get("fresh_output_sha256", {}))
    if not generated_names:
        raise SystemExit("run summary has no fresh output hashes")
    regen_fan_dir = run_dir / "base_regeneration/arena agent main workspace/audit_package/optimal_set_fan"
    for name in generated_names:
        if Path(name).name != name:
            raise SystemExit(f"unexpected output path in run summary: {name}")
        output = regen_fan_dir / name
        if not output.is_file():
            raise SystemExit(f"missing fresh replay output: {output}")
        if sha256(output) != summary["fresh_output_sha256"][name]:
            raise SystemExit(f"fresh replay output hash mismatch: {name}")

    outputs_dir = bundle / "outputs"
    outputs_dir.mkdir(exist_ok=True)
    archive_output = outputs_dir / "fresh-replay-outputs.tar.gz"
    outputs_checksum = outputs_dir / "OUTPUTS.sha256"
    manifest_json = bundle / "MANIFEST.json"
    manifest_sha = bundle / "MANIFEST.sha256"
    for path in (archive_output, outputs_checksum, manifest_json, manifest_sha,
                 bundle / "REPLAY_SUMMARY.json", bundle / "ENVIRONMENT.json"):
        if path.exists():
            raise SystemExit(f"refusing to overwrite existing provenance file: {path}")

    output_hashes = {}
    output_sizes = {}
    with tempfile.TemporaryDirectory(prefix="fan-output-package-") as temp_name:
        stage = Path(temp_name)
        for name in generated_names:
            source = regen_fan_dir / name
            target = stage / name
            shutil.copyfile(source, target)
            output_hashes[name] = sha256(target)
            output_sizes[name] = target.stat().st_size
        checksum_text = "".join(f"{output_hashes[name]}  {name}\n" for name in generated_names)
        (stage / "OUTPUTS.sha256").write_text(checksum_text, encoding="utf-8")
        outputs_checksum.write_text(checksum_text, encoding="utf-8")
        with archive_output.open("wb") as raw_stream:
            with gzip.GzipFile(filename="", mode="wb", fileobj=raw_stream, mtime=0, compresslevel=9) as gzip_stream:
                with tarfile.open(fileobj=gzip_stream, mode="w") as tar:
                    for name in generated_names:
                        path = stage / name
                        info = tar.gettarinfo(str(path), arcname=name)
                        info.uid = 0
                        info.gid = 0
                        info.uname = ""
                        info.gname = ""
                        info.mtime = 0
                        with path.open("rb") as stream:
                            tar.addfile(info, stream)

    shutil.copyfile(summary_path, bundle / "REPLAY_SUMMARY.json")
    shutil.copyfile(environment_path, bundle / "ENVIRONMENT.json")
    archive_members = archive_member_hashes(archive_path)
    manifest = {
        "schema": "arena-reproducibility-manifest-v1",
        "recorded_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "source": {
            "repository": "https://github.com/MIKEAA2020/metabolic-curvature-measure",
            "pinned_commit": SOURCE_COMMIT,
            "commit_url": f"https://github.com/MIKEAA2020/metabolic-curvature-measure/commit/{SOURCE_COMMIT}",
            "public_repository_verified": True,
        },
        "model": {
            "repository_path": "data/bigg_models/iJO1366.json",
            "source_commit": SOURCE_COMMIT,
            "bytes": model_path.stat().st_size,
            "sha256": MODEL_SHA256,
        },
        "pinned_inputs": {
            "source_archive": {
                "path": str(archive_path.relative_to(bundle)),
                "sha256": SOURCE_ARCHIVE_SHA256,
                "members_sha256": archive_members,
            },
            "certification_plan": {
                "path": str(plan_path.relative_to(bundle)),
                "sha256": PLAN_SHA256,
            },
            "interior_cell_probe_reference": {
                "path": str(interior_reference.relative_to(bundle)),
                "sha256": INTERIOR_REFERENCE_SHA256,
            },
        },
        "pinned_analysis_scripts_sha256": pinned_script_hashes,
        "replay_support_files_sha256": {
            path.relative_to(bundle).as_posix(): sha256(path)
            for path in sorted((bundle / "tools").glob("*.py"))
        },
        "replay_command_executed": [
            "FAN_RUN_DIR=/tmp/fan-full-rerun-2026-12-24",
            "DEPS=/tmp/fan-repro-r2-2026-12-07/deps",
            "bash REPRODUCE.sh",
            "python tools/build_manifest.py /tmp/fan-full-rerun-2026-12-24",
        ],
        "environment": {
            "requirements_lock": {
                "path": "requirements-lock.txt",
                "sha256": sha256(bundle / "requirements-lock.txt"),
            },
            "run_environment": environment,
            "run_environment_file_sha256": sha256(bundle / "ENVIRONMENT.json"),
            "python_hash_seed": 0,
            "highs_random_seed_default": 0,
            "enumeration_order": environment.get("enumeration_order"),
        },
        "replay_summary": {
            "path": "REPLAY_SUMMARY.json",
            "sha256": sha256(bundle / "REPLAY_SUMMARY.json"),
            "status": summary["status"],
            "counts": summary.get("counts"),
            "stage_coverage": summary.get("stage_coverage"),
            "limitations": summary.get("limitations"),
        },
        "fresh_outputs": {
            "archive": {
                "path": str(archive_output.relative_to(bundle)),
                "sha256": sha256(archive_output),
                "bytes": archive_output.stat().st_size,
                "member_checksums": str(outputs_checksum.relative_to(bundle)),
            },
            "members": {
                name: {"sha256": output_hashes[name], "bytes": output_sizes[name]}
                for name in generated_names
            },
        },
        "external_publication_metadata": {
            "version_specific_zenodo_doi": None,
            "v53_tag": None,
            "repository_release": None,
            "manifest_backed_external_deposit": None,
        },
        "identity_claim": "Hashes identify these pinned inputs and this fresh rerun's outputs; no byte identity with a prior archive is asserted.",
    }
    manifest_json.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n",
                             encoding="utf-8")

    paths_to_hash = sorted(
        path for path in bundle.rglob("*")
        if path.is_file() and path != manifest_sha
    )
    lines = [f"{sha256(path)}  {path.relative_to(bundle).as_posix()}"
             for path in paths_to_hash]
    manifest_sha.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": "PASS_MANIFEST_AND_OUTPUT_PACKAGE_CREATED",
        "output_members": len(generated_names),
        "compressed_output_bytes": archive_output.stat().st_size,
        "manifest_entries": len(lines),
        "manifest": str(manifest_json),
        "checksum_file": str(manifest_sha),
    }, indent=2))


if __name__ == "__main__":
    main()
