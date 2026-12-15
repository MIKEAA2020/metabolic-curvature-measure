#!/usr/bin/env python3
"""Check the v51 working integration, inherited repairs, evidence, and hashes."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "companion_v51_work"
MANUSCRIPT = WORK / "manuscript"
MAIN = MANUSCRIPT / "companion_categorical_v51.tex"
V50_MAIN = ROOT / "companion_v50" / "companion_categorical_v50.tex"
BIB = MANUSCRIPT / "companion_refs_v51.bib"
EVIDENCE_TEX = MANUSCRIPT / "condition_dependent_evidence_v51.tex"
BIO_DIR = WORK / "biological_evidence_v51"
MANIFEST = WORK / "SHA256SUMS_v51.txt"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def abstract_block(source: str) -> str:
    match = re.search(r"\\textbf\{Abstract\.\}(.*?)\\par", source, re.S)
    require(match is not None, "abstract present")
    return match.group(1)


def labeled_environment(source: str, environment: str, label: str) -> str:
    begin = re.escape(r"\begin{" + environment + "}")
    end_token = r"\end{" + environment + "}"
    label_token = r"\label{" + label + "}"
    for match in re.finditer(begin, source):
        end = source.find(end_token, match.start())
        if end < 0:
            continue
        block = source[match.start():end + len(end_token)]
        if label_token in block:
            return block
    raise AssertionError(f"missing {environment} labelled {label}")


def table_rows(source: str, label: str) -> list[list[str]]:
    label_token = r"\label{" + label + "}"
    label_pos = source.find(label_token)
    require(label_pos >= 0, f"missing table label {label}")
    start = source.rfind(r"\begin{table}", 0, label_pos)
    end = source.find(r"\end{table}", label_pos)
    require(start >= 0 and end >= 0, f"unterminated table {label}")
    block = source[start:end + len(r"\end{table}")]
    parsed: list[list[str]] = []
    for line in block.splitlines():
        line = line.strip()
        if "&" not in line or not line.endswith(r"\\"):
            continue
        parsed.append([cell.strip() for cell in line[:-2].split("&")])
    return parsed


def manifest_check() -> int:
    entries: list[str] = []
    for lineno, line in enumerate(MANIFEST.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = re.fullmatch(r"([0-9a-f]{64})\s+\*?(.+)", line.strip())
        require(match is not None, f"malformed SHA-256 row at line {lineno}")
        expected, relative = match.groups()
        path = ROOT / relative
        require(path.is_file(), f"manifest path missing: {relative}")
        require(sha256(path) == expected, f"SHA-256 mismatch: {relative}")
        entries.append(relative)
    require(entries and len(entries) == len(set(entries)),
            "manifest is nonempty and contains unique paths")
    required = {
        "companion_v51_work/REPRODUCE_V51.md",
        "V51_INTEGRATION_AUDIT.md",
        "V50_AUDIT_INTEGRATION_REPORT.md",
        "companion_v51_work/verify_release_v51.py",
        "companion_v51_work/reanalyze_precise_omics_v51.py",
        "companion_v51_work/manuscript/companion_categorical_v51.tex",
        "companion_v51_work/manuscript/companion_categorical_v51_standalone.tex",
        "companion_v51_work/manuscript/companion_categorical_v51.txt",
        "companion_v51_work/manuscript/companion_categorical_v51_standalone.txt",
        "companion_v51_work/manuscript/companion_refs_v51.bib",
        "companion_v51_work/manuscript/condition_dependent_evidence_v51.tex",
        "companion_v51_work/manuscript/all_times_viability_bridge.tex",
        "companion_v51_work/manuscript/fixed_normal_flatness_v51.tex",
        "companion_v51_work/manuscript/conical_star_frame_v51.tex",
        "companion_v51_work/manuscript/whitney_common_frame_v51.tex",
        "companion_v51_work/manuscript/order_observable_geometry_v51.tex",
        "ASTRA_V51_AUDIT_RESPONSE.md",
        "companion_v51_work/H_all_times_viability/H_REPORT.md",
        "companion_v51_work/H_all_times_viability/certify_biomass_projection_bound.py",
        "companion_v51_work/H_all_times_viability/reference_biomass_projection_bound.json",
        "companion_v51_work/H_all_times_viability/certify_envelope_bound.py",
        "companion_v51_work/H_all_times_viability/reference_biomass_envelope_certificate.json",
        "companion_v51_work/manuscript/structural_audit_v51.py",
        "companion_v51_work/manuscript/sync_exports_v51.py",
        "companion_v51_work/structural_audit_v51_output.json",
        "companion_v51_work/biological_evidence_v51/precise_matched_perturbations_v51.csv",
        "companion_v51_work/biological_evidence_v51/precise_matched_perturbations_v51.json",
        "companion_v51_work/H_all_times_viability/reference_biomass_exact_certificates_v51.json",
        "companion_v51_work/H_all_times_viability/certify_reference_biomass_lower_bounds.py",
        "companion_v51_work/C_kinetic_realization/verified_synthetic_closure.json",
        "companion_v51_work/selector_uniqueness/screen_genome_wide.py",
        "selector_gap_work/build_direct_selector_lp.py",
        "selector_gap_work/verified_direct_selector_lp_joint_1e-2_replay_v49.json",
        "data/precise/README.md",
        "data/precise/data/A.csv",
        "data/precise/data/metadata.csv",
        "data/precise/data/curated_enrichments.csv",
        "download/novelty_v20_e27_schmidt_replication.csv",
        "download/novelty_v20_e27_schmidt_replication_results.json",
    }
    required.add("companion_v50/companion_categorical_v50.tex")
    required.update(
        f"companion_v50/{name}.tex"
        for name in re.findall(r"\\input\{([^{}]+)\}",
                               V50_MAIN.read_text(encoding="utf-8")))
    require(required <= set(entries),
            "manifest covers the v51 sources, evidence, dependencies, and checks")
    return len(entries)


def verify_inherited_v50_repairs(main_source: str, v50_source: str) -> None:
    v51_abstract = abstract_block(main_source)
    v50_abstract = abstract_block(v50_source)
    require("allowing the empty set" in v51_abstract,
            "abstract retains the empty-set qualification for the maximal RAF")
    # v51 intentionally extends the abstract (empty-set qualification
    # and revised stability-certificate sentence); check semantic
    # preservation via shared key phrases rather than verbatim equality.
    for fragment in (
        "Adaptive systems can lose viability",
        "Fisher-minimal horizontal lifts and viability-weighted curvature",
        "constructing such frames from general stratified data remains open",
        "two-stage sum-of-absolute-deviations",
        "finite union of polyhedra",
        "Exact rational certificates prove a negative forward-minus-reverse",
        "General monoidal homotopy-coend optics",
        "noncartesian semantic bridge",
        "independent biological validation remain open",
    ):
        require(fragment in v51_abstract,
                f"v51 abstract missing v50 claim fragment: {fragment}")

    v51_causal = labeled_environment(
        main_source, "definition", "def:autopoiesis-causal-contrast")
    for fragment in (
        "admissible constant food input",
        "dynamically realized steady state",
        "no arm may supply a prohibited preassembled replacement",
        "continued-knockout",
        "terminal knockout deficit",
        r"\inf_{s\in W_R}\bigl(d_O(s)-d_R(s)\bigr)",
    ):
        require(fragment in v51_causal,
                f"paired model-relative contrast missing: {fragment}")

    old_inputs = re.findall(r"\\input\{([^{}]+)\}", v50_source)
    require(len(old_inputs) == 19 and len(set(old_inputs)) == 19,
            "v50 input inventory is the 19-source baseline")
    # audit_closure_v50.tex is intentionally revised in v51 (audit-closure
    # section); all other v50 inputs must be byte-identical in v51.
    for name in old_inputs:
        old_path = ROOT / "companion_v50" / f"{name}.tex"
        new_path = MANUSCRIPT / f"{name}.tex"
        require(old_path.is_file() and new_path.is_file(),
                f"inherited v50 input is present in both sources: {name}")
        if name == "audit_closure_v50":
            continue
        require(old_path.read_bytes() == new_path.read_bytes(),
                f"v51 retains the v50 input without edits: {name}")

    v51_inputs = re.findall(r"\\input\{([^{}]+)\}", main_source)
    require("condition_dependent_evidence_v51" in v51_inputs and
            "all_times_viability_bridge" in v51_inputs,
            "v51 integrates the evidence and all-times sections")


def verify_precise_table(evidence_source: str, bio: dict[str, object]) -> int:
    csv_path = BIO_DIR / "precise_matched_perturbations_v51.csv"
    with csv_path.open(encoding="utf-8", newline="") as stream:
        csv_rows = list(csv.DictReader(stream))
    require(len(csv_rows) == 1380, "PRECISE CSV contains 1,380 rows")
    csv_target_rows = [row for row in csv_rows
                       if row["target_linked_module"] == "true"]
    require(len(csv_target_rows) == 13,
            "PRECISE CSV has 13 curated target-linked module rows")
    csv_by_key = {(row["contrast_id"], row["module"]): row
                  for row in csv_target_rows}
    require(len(csv_by_key) == len(csv_target_rows),
            "PRECISE target-linked CSV keys are unique")

    effects = bio["curated_target_module_effects"]
    require(len(effects) == 13, "sidecar JSON has 13 curated target-linked rows")
    context_by_id = {
        "fur_dpd": "DPD",
        "fur_fe": r"FeCl$_2$",
        "oxyR_paraquat": "paraquat",
        "soxR_paraquat": "paraquat",
        "soxS_paraquat": "paraquat",
        "cra_acetate": "acetate",
        "cra_fructose": "fructose",
        "crp_glycerol": "glycerol",
        "yiaJ_glucose": "glucose",
        "yieP_glucose": "glucose",
    }
    expected: list[list[str]] = []
    for item in effects:
        contrast_id = item["contrast_id"]
        target = item["target_gene"]
        module = item["module"]
        relation = item["relation"]
        context = context_by_id[contrast_id]
        shown_module = module + (" (downstream)" if "downstream" in relation else "")
        expected.append([
            target, context, shown_module,
            f"{float(item['delta_in_all_compendium_sd']):+.3f}",
            f"{item['pairwise_same_direction']}/{item['pairwise_total']}",
        ])
        csv_row = csv_by_key[(contrast_id, module)]
        require(csv_row["target_gene"] == target,
                f"CSV target matches JSON for {contrast_id}/{module}")
        require(abs(float(csv_row["delta_in_all_compendium_sd"]) -
                    float(item["delta_in_all_compendium_sd"])) < 1e-8,
                f"CSV effect matches JSON for {contrast_id}/{module}")
        require((int(csv_row["pairwise_same_direction"]),
                 int(csv_row["pairwise_total"])) ==
                (item["pairwise_same_direction"], item["pairwise_total"]),
                f"CSV pair counts match JSON for {contrast_id}/{module}")

    observed: list[list[str]] = []
    for cells in table_rows(evidence_source,
                            "tab:precise-matched-module-shifts-v51"):
        if len(cells) != 5 or not cells[0].startswith(r"$\Delta$\texttt{"):
            continue
        target_match = re.fullmatch(r"\$\\Delta\$\\texttt\{([^}]+)\}", cells[0])
        delta_match = re.fullmatch(r"\$([+-]\d+\.\d{3})\$", cells[3])
        pairs_match = re.fullmatch(r"\$(\d+)/(\d+)\$", cells[4])
        require(target_match is not None and delta_match is not None and
                pairs_match is not None, "PRECISE table row has expected TeX format")
        observed.append([
            target_match.group(1), cells[1], cells[2], delta_match.group(1),
            f"{pairs_match.group(1)}/{pairs_match.group(2)}",
        ])
    require(observed == expected,
            "all 13 PRECISE manuscript rows match the JSON/CSV sidecar")

    for phrase in (
        "trace-element mismatch",
        "MG1655/BW25113 strain mismatch",
        "only one matched control",
    ):
        require(phrase in evidence_source,
                f"manuscript records the matched-set exclusion: {phrase}")
    return len(observed)


def pvalue_tex(value: float) -> str:
    if value < 0.001:
        mantissa, exponent = f"{value:.1e}".split("e")
        return f"{float(mantissa):.1f}\\times10^{{{int(exponent)}}}"
    return f"{value:.3f}"


def verify_crossomics_table(evidence_source: str, bio: dict[str, object]) -> int:
    summary = bio["archived_schmidt_proteome_summary_recheck"]
    display_to_key = {
        "M3D transcript response": "m3d_transcript_same_protein_subset",
        "GSE64021 transcript response": "gse64021_transcript_same_protein_subset",
        "Schmidt triplicate protein response": "schmidt_triplicate_protein_exhaustion",
        "GSE64021 single-shot protein response": "gse64021_single_shot_protein_same_subset",
    }
    expected: list[list[str]] = []
    for display, key in display_to_key.items():
        item = summary[key]
        lo, hi = item["saved_summary_bootstrap_ci95"]
        expected.append([
            display,
            str(item["n"]),
            f"{float(item['pearson_r_replayed_from_archived_gene_csv']):+.3f}",
            f"[{lo:+.3f},{hi:+.3f}]; {pvalue_tex(float(item['saved_summary_pvalue']))}",
        ])

    observed: list[list[str]] = []
    for cells in table_rows(evidence_source, "tab:cross-omics-context-v51"):
        if len(cells) != 4 or cells[0] not in display_to_key:
            continue
        r_match = re.fullmatch(r"\$([+-]\d+\.\d{3})\$", cells[2])
        ci_p_match = re.fullmatch(
            r"\$\[([+-]\d+\.\d{3}),([+-]\d+\.\d{3})\]\$;\s*\$(.+)\$",
            cells[3])
        require(r_match is not None and ci_p_match is not None,
                f"cross-omics table row has expected TeX format: {cells[0]}")
        observed.append([
            cells[0], cells[1], r_match.group(1),
            f"[{ci_p_match.group(1)},{ci_p_match.group(2)}]; {ci_p_match.group(3)}",
        ])
    require(observed == expected,
            "all four cross-omics manuscript rows match the archived summary")
    return len(observed)


def main() -> int:
    main_source = MAIN.read_text(encoding="utf-8")
    v50_source = V50_MAIN.read_text(encoding="utf-8")
    evidence_source = EVIDENCE_TEX.read_text(encoding="utf-8")
    bib_source = BIB.read_text(encoding="utf-8")

    verify_inherited_v50_repairs(main_source, v50_source)
    abstract = abstract_block(main_source)
    prose = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^]]*\])?(?:\{([^{}]*)\})?",
                   r"\1", abstract)
    prose = re.sub(r"[${}]", " ", prose)
    word_count = len(re.findall(r"\b[\w’'–-]+\b", prose))
    require(word_count < 250, f"abstract word count is {word_count}, expected <250")

    for marker, label in (
        (r"\label{def:autopoiesis-causal-contrast}", "model-relative causal contrast"),
        (r"\input{condition_dependent_evidence_v51}", "integrated evidence section"),
        (r"\input{all_times_viability_bridge}", "integrated all-times theorem"),
        (r"\bibliography{companion_refs_v51}", "v51 bibliography identity"),
    ):
        require(marker in main_source, f"missing {label}")
    all_times_bridge = (MANUSCRIPT / "all_times_viability_bridge.tex").read_text(encoding="utf-8")
    require(r"\label{rem:all-times-margin-status-v51}" in all_times_bridge,
            "exact-margin scope remark")
    require("Research checkpoint (v51 working integration" in main_source,
            "v51 checkpoint identity")
    require("v51" in bib_source and "companion_categorical_v51.tex" in bib_source and
            r"\bibliography{companion_refs_v51}" in bib_source,
            "v51 bibliography header identity")

    bib_keys = set(re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", bib_source))
    cited = {
        key.strip()
        for source in (main_source, evidence_source)
        for group in re.findall(r"\\cite[a-zA-Z]*\{([^}]*)\}", source)
        for key in group.split(",")
    }
    require(cited <= bib_keys, f"missing bibliography keys: {sorted(cited - bib_keys)}")

    bio_json = BIO_DIR / "precise_matched_perturbations_v51.json"
    bio = json.loads(bio_json.read_text(encoding="utf-8"))
    require(bio["design"]["fixed_exploratory_matched_contrasts"] == 15,
            "PRECISE panel has 15 exploratory contrasts")
    require(bio["output_csv_rows"] == 1380,
            "PRECISE sidecar records 1,380 contrast-module rows")
    precise_rows = verify_precise_table(evidence_source, bio)
    crossomics_rows = verify_crossomics_table(evidence_source, bio)

    growth = bio["growth_rate_case_study"]
    for key, values in (("cra_acetate", (0.25, 0.08)),
                        ("cra_fructose", (0.53, 0.69))):
        source_growth = growth[key]
        expected_values = (source_growth["control_growth_rate_1_per_hr"],
                           source_growth["perturbed_growth_rate_1_per_hr"])
        require(tuple(expected_values) == values,
                f"PRECISE growth metadata values remain as stated for {key}")
        require(all(f"{value:.2f}" in evidence_source for value in values),
                f"manuscript reports the source growth metadata for {key}")

    h_json = WORK / "H_all_times_viability" / "reference_biomass_exact_certificates_v51.json"
    h = json.loads(h_json.read_text(encoding="utf-8"))
    require(h["leaf_count"] == 16 and len(h["leaves"]) == 16,
            "exact H certificate covers 16 leaves")
    require(h["uniform_reference_margin_lower"] > 0.41,
            "exact H uniform reference margin exceeds 0.41")

    c_json = WORK / "C_kinetic_realization" / "verified_synthetic_closure.json"
    c = json.loads(c_json.read_text(encoding="utf-8"))
    require(c["status"] == "PASS" and c["biological"] is False,
            "C result remains explicitly synthetic")

    sync = subprocess.run(
        [sys.executable, str(MANUSCRIPT / "sync_exports_v51.py"), "--check"],
        cwd=ROOT, text=True, capture_output=True)
    require(sync.returncode == 0,
            "v51 main/standalone/text exports synchronized: " + sync.stderr)

    count = manifest_check()
    print(f"PASS v51 integration; abstract {word_count} words; "
          f"{len(cited)} cited keys; {count} manifest entries")
    print("PASS inherited v50 abstract, model-relative causal contrast, and all 19 inputs")
    print(f"PASS PRECISE {precise_rows}/13 and cross-omics {crossomics_rows}/4 manuscript rows match sources")
    print(f"H: 16 exact leaf bounds; uniform reference margin >= {h['uniform_reference_margin_lower']:.12f}")
    print("C: exact synthetic verifier recorded; biological=false")
    print("Genome-wide refresh output remains in progress and is excluded from the manifest; historical screen files are hashed separately.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
