#!/usr/bin/env python3
"""Cross-check selected v37 headline claims against active-branch artifacts.

This is a scoped, reproducible check of the M1 event accounting, V7
matched-response results, M3D annotation-dependence audit, and operon
sensitivity. It is not the historical 372-check suite, a full numerical
audit of every manuscript statement, or a LaTeX build.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK = HERE.parent
ROOT = WORK.parent
MANUSCRIPT = HERE / "journal_manuscript_v37_audit_implemented.tex"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def close(actual: float, expected: float, *, abs_tol: float = 1e-9) -> bool:
    return math.isclose(float(actual), expected, rel_tol=0.0, abs_tol=abs_tol)


def load_json(path: Path) -> dict:
    if not path.is_file():
        raise FileNotFoundError(path)
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    branch = subprocess.run(
        ["git", "branch", "--show-current"], cwd=ROOT, check=True,
        capture_output=True, text=True).stdout.strip()
    head = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, check=True,
        capture_output=True, text=True).stdout.strip()
    git_status = subprocess.run(
        ["git", "status", "--porcelain"], cwd=ROOT, check=True,
        capture_output=True, text=True).stdout
    manuscript = MANUSCRIPT.read_text(encoding="utf-8")
    normalized_manuscript = re.sub(r"\s+", " ", manuscript)
    checks: list[dict] = []

    def check(name: str, ok: bool, evidence: str) -> None:
        checks.append({"name": name, "status": "PASS" if ok else "FAIL",
                       "evidence": evidence})

    expected_branch = "arena/c19b87ca-metabolic-curvature-measure"
    release_dirs = [ROOT / "audit_package" / "v37_release",
                    WORK / "audit_package" / "v37_release"]
    check("active branch", branch == expected_branch,
          f"branch={branch}; expected={expected_branch}")
    check("v37_release branch boundary",
          not any(path.exists() for path in release_dirs),
          "No audit_package/v37_release directory exists at the active repo "
          "root or under the workspace. The similarly named path on the "
          "separate audit branch is a supporting bundle for the same two "
          "papers, not a third paper, and is not used by this check.")

    # M1 finite-difference/event accounting.
    m1_path = ROOT / "download/m1_m3/m1_summary.json"
    m1 = load_json(m1_path)
    sweeps = m1["sweeps"]
    iml_event = [
        row for name, row in sweeps.items()
        if name.startswith("iml_") or (name.startswith("kd_") and name != "kd_aceA")
    ]
    event_shares = [row["D2_mass_on_events"] for row in iml_event]
    eno_points = list(csv.DictReader(
        (ROOT / "download/m1_m3/m1_points_kd_eno.csv").open(
            newline="", encoding="utf-8")))
    eno_block = [float(eno_points[i]["D2"]) for i in range(92, 111)]
    eno_block_sum = sum(eno_block)
    eno = sweeps["kd_eno"]
    acea = sweeps["kd_aceA"]
    check("M1 crossing-sweep range", len(iml_event) == 11
          and close(min(event_shares), 0.9344876536204704, abs_tol=1e-12)
          and close(max(event_shares), 1.0, abs_tol=1e-8),
          f"11 event-bearing iML1515 sweeps; event-share range "
          f"[{min(event_shares):.12g}, {max(event_shares):.12g}]")
    check("M1 iJO1366 and aceA controls",
          sweeps["ijo_glucose"]["n_events"] == 2
          and close(sweeps["ijo_glucose"]["D2_mass_on_events"],
                    0.009954170040594986, abs_tol=1e-12)
          and acea["n_events"] == 0
          and close(acea["D2_total"], 5.191305176806777e-11,
                    abs_tol=1e-20),
          f"iJO1366: 2 events, event share "
          f"{sweeps['ijo_glucose']['D2_mass_on_events']:.8f}; "
          f"aceA: 0 events, sampled D2 total {acea['D2_total']:.6g}")
    check("M1 eno event/off-event accounting",
          close(eno["D2_mass_on_events"], 0.9344876536204704,
                abs_tol=1e-12)
          and close(eno_block_sum, 1.336375, abs_tol=2e-6)
          and close(eno["D2_total"], 20.398888514208437, abs_tol=1e-9)
          and "off-event total $1.336375$" in manuscript
          and "1.336379" not in manuscript
          and "not uniformly at numerical" in manuscript,
          f"eno event share={eno['D2_mass_on_events']:.9f}; "
          f"rows 92–110 sum={eno_block_sum:.9f}; total={eno['D2_total']:.9f}")
    check("M1 finite-difference figure/caption",
          (ROOT / "download/m1_m3/fig_m1_summary.png").is_file()
          and "M1 finite-difference diagnostics across the 12 runs" in manuscript
          and "not masses of the distributional Hessian" in manuscript,
          "regenerated summary figure exists and its caption covers the 12 "
          "plotted runs (11 event-bearing iML1515 sweeps plus the iJO1366 "
          "control), panels, and sampled-D2 scope")

    # V7 was rerun from the fixed matrix/annotation locations.
    v7_path = ROOT / "download/deepseek_bridge/v7_path_robustness.json"
    v7 = load_json(v7_path)
    paths = v7["paths"]
    expected_r = {
        "P0_glucose_decline": 0.3954,
        "P1_oxygen_limitation": 0.3183,
        "P2_acetate_switch": 0.2234,
    }
    observed_r = {}
    for name, expected in expected_r.items():
        result = paths[name]["arms"]["A kappa_mu (flux, all events)"]["nonzero"]
        observed_r[name] = result["pearson_r"]
    v7_census_ok = (
        paths["P0_glucose_decline"]["value_kink_census"]["n_design_corners"] == 4
        and paths["P0_glucose_decline"]["value_kink_census"]["n_chamber_crossings"] == 0
        and paths["P1_oxygen_limitation"]["value_kink_census"]["n_chamber_crossings"] == 3
        and paths["P2_acetate_switch"]["value_kink_census"]["n_chamber_crossings"] == 4
        and paths["P2_acetate_switch"]["value_kink_census"]["n_design_corners"] == 3
    )
    v7_b2_empty = all(
        paths[name]["arms"]["B2 kappa_c (c-attribution)"]["n_nonzero"] == 0
        for name in expected_r
    )
    check("V7 matched-response coefficients",
          all(close(observed_r[name], expected, abs_tol=5e-5)
              for name, expected in expected_r.items())
          and v7_census_ok and v7_b2_empty,
          "matched within-M3D A-arm r values="
          + json.dumps(observed_r, sort_keys=True)
          + "; P0/P1/P2 crossing census and empty B2 arms agree")
    v7_png = ROOT / "download/deepseek_bridge/v7_path_robustness.png"
    v7_copy = ROOT / "download/association_robustness/v7_path_robustness.png"
    plot_source = ROOT / "scripts/v7_path_robustness.py"
    plot_code = plot_source.read_text(encoding="utf-8")
    one_slash_label = "not estimable" + chr(92) + "n(n=0)"
    two_slash_label = "not estimable" + chr(92) * 2 + "n(n=0)"
    check("V7 non-estimable figure labels",
          v7_png.is_file() and v7_copy.is_file()
          and sha256(v7_png) == sha256(v7_copy)
          and one_slash_label in plot_code
          and two_slash_label not in plot_code
          and "nan (n=0)" not in plot_code,
          "figure/copy exist and match; source uses a real line break and "
          "labels empty arms as not estimable (n=0)")
    check("V7 validation boundary stated",
          "same M3D compendium" in manuscript
          and "not independent-cohort" in manuscript
          and "cross-response" in manuscript,
          "matched P1/P2 and separate E24 cross-response analyses are not "
          "described as independent-cohort validation")

    # M3D annotation audit and operon-only sensitivity.
    audit_json = HERE / "V37_M3D_ANNOTATION_DEPENDENCE_AUDIT.json"
    annotation = load_json(audit_json)
    assoc = annotation["primary_association"]
    overlap = annotation["overlap_component_diagnostic"]
    regulon = annotation["regulon_annotation"]
    imodulon = annotation["imodulon_annotation"]
    response_check = annotation["response_reconstruction_check"]
    audit_script = HERE / "v37_m3d_annotation_dependence.py"
    audit_code_hash_matches = (
        annotation["analysis_script_sha256"] == sha256(audit_script))
    response_rows = list(csv.DictReader(
        (HERE / "V37_M3D_RESPONSE_PER_GENE.csv").open(
            newline="", encoding="utf-8")))
    leaveout_rows = list(csv.DictReader(
        (HERE / "V37_M3D_ANNOTATION_LEAVEOUT.csv").open(
            newline="", encoding="utf-8")))
    check("M3D association and response reconstruction",
          assoc["n"] == 424
          and close(assoc["pearson_r"], 0.3953508721724237, abs_tol=1e-12)
          and assoc["gene_row_p_value"] is None
          and response_check["n_matched"] == 433
          and response_check["max_abs_difference"] < 1e-12
          and len(response_rows) == 424,
          f"n=424, r={assoc['pearson_r']:.12f}, no gene-row p; "
          f"E24 reconstruction n={response_check['n_matched']}, "
          f"max |difference|={response_check['max_abs_difference']:.3g}")
    check("M3D overlapping annotation components",
          regulon["n_regulators"] == 237
          and regulon["n_genes_with_any_target_annotation"] == 359
          and imodulon["n_imodulons"] == 92
          and imodulon["n_genes_with_any_membership"] == 166
          and overlap["n_connected_components"] == 64
          and overlap["largest_component_n"] == 361
          and close(overlap["largest_component_fraction"],
                    361 / 424, abs_tol=1e-12)
          and len(leaveout_rows) == 39
          and audit_code_hash_matches,
          f"237 TRN groups; 92 iModulons; 64 components, largest 361/424; "
          f"39 leave-outs; audit code hash matches output")
    check("M3D leave-out influence ranges",
          close(regulon["leave_one_group_out_r_min_max"][0],
                0.16886285164961962, abs_tol=1e-12)
          and close(regulon["leave_one_group_out_r_min_max"][1],
                    0.41375121614226285, abs_tol=1e-12)
          and close(imodulon["leave_one_group_out_r_min_max"][0],
                    0.36987416273000623, abs_tol=1e-12)
          and close(imodulon["leave_one_group_out_r_min_max"][1],
                    0.40300478595853373, abs_tol=1e-12)
          and "not independent-cluster inference" in manuscript,
          "regulon r range=[0.168863, 0.413751]; iModulon range="
          "[0.369874, 0.403005]; manuscript calls these influence checks")

    operon_path = WORK / "operon_dependence_sensitivity.json"
    operon = load_json(operon_path)
    e24_operon = next(
        row for row in operon["arms"]
        if row["label"] == "M3D E24 stationary exhaustion, max |log2FC|")
    check("M3D operon sensitivity",
          e24_operon["n_genes"] == 424
          and e24_operon["n_operons"] == 276
          and close(e24_operon["gene_weighted_r"], 0.3953508721724237,
                    abs_tol=1e-12)
          and close(e24_operon["operon_mean_r"], 0.3439625687732912,
                    abs_tol=1e-12)
          and "not joint dependence-adjusted confidence intervals" in normalized_manuscript,
          f"gene-weighted r={e24_operon['gene_weighted_r']:.6f}; "
          f"equal-operon r={e24_operon['operon_mean_r']:.6f}; "
          "operon block is explicitly not the joint-dependence solution")

    required_artifacts = [
        MANUSCRIPT,
        HERE / "verify_v37_structure.py",
        HERE / "verify_v37_build_inputs.py",
        HERE / "v37_m3d_annotation_dependence.py",
        HERE / "verify_v37_key_results.py",
        HERE / "V37_ACTIVE_CLAIM_ARTIFACT_CROSSWALK.md",
        audit_json,
        HERE / "V37_M3D_RESPONSE_PER_GENE.csv",
        HERE / "V37_M3D_ANNOTATION_LEAVEOUT.csv",
        m1_path,
        ROOT / "download/m1_m3/fig_m1_summary.png",
        v7_path,
        v7_png,
        v7_copy,
        plot_source,
        ROOT / "download/alexandrov_bridge/coupling_figures.png",
        operon_path,
    ]
    missing = [str(path.relative_to(ROOT)) for path in required_artifacts
               if not path.is_file()]
    check("mapped headline artifacts exist", not missing,
          "all scoped code/result/figure inputs exist" if not missing
          else "missing: " + ", ".join(missing))

    report = {
        "title": "Active-branch v37 key-result and artifact checks",
        "branch": branch,
        "head_at_run": head,
        "working_tree_dirty_at_run": bool(git_status.strip()),
        "active_manuscript": str(MANUSCRIPT.relative_to(ROOT)),
        "active_manuscript_sha256": sha256(MANUSCRIPT),
        "artifact_sha256": {
            str(path.relative_to(ROOT)): sha256(path)
            for path in required_artifacts if path.is_file()
        },
        "scope_note": (
            "Scoped checks only; not the historical 372-check suite, not a "
            "complete number-level audit of every manuscript claim, not an "
            "independent proof audit, and not a LaTeX build."),
        "checks": checks,
        "summary": {
            "passed": sum(row["status"] == "PASS" for row in checks),
            "failed": sum(row["status"] == "FAIL" for row in checks),
        },
    }
    output = HERE / "V37_ACTIVE_CLAIM_CHECKS.json"
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    if report["summary"]["failed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
