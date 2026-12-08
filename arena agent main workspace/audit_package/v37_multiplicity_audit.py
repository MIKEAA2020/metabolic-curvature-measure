#!/usr/bin/env python3
"""Recompute named post-hoc BH families from active-branch artifacts.

The audit keeps outcome/unit-specific families separate and preserves
rounded-p and Monte-Carlo-bound cases as approximate/bounded. It is not a
paper-wide multiplicity correction.
"""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK = HERE.parent
ROOT = WORK.parent
MANUSCRIPT = HERE / "journal_manuscript_v37_audit_implemented.tex"
M1_SUMMARY = ROOT / "download/m1_m3/m1_summary.json"
M1_SCRIPT = ROOT / "scripts/m1_active_set_curvature.py"
V17_SUMMARY = ROOT / "download/v17_insight_substantiation.json"
V17_SCRIPT = ROOT / "scripts/v17_insight_substantiation.py"
V5_SUMMARY = ROOT / "download/deepseek_bridge/v5_e24_recalibration.json"
PAIR_AUDIT = HERE / "V37_PAIR_COUNT_ADJUDICATION.json"
PAIR_SCRIPT = HERE / "v37_pair_count_adjudication.py"
REGULON_AUDIT = HERE / "V37_REGULON_SCORE_JOIN_AUDIT.json"
REGULON_SCRIPT = HERE / "v37_regulon_score_join.py"
OUT_CSV = HERE / "V37_MULTIPLICITY_AUDIT.csv"
OUT_JSON = HERE / "V37_MULTIPLICITY_AUDIT.json"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def repo_path(path: Path) -> str:
    return path.resolve().relative_to(ROOT.resolve()).as_posix()


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def bh_adjust(p_values: list[float]) -> list[float]:
    if not p_values or any(not 0.0 <= p <= 1.0 for p in p_values):
        raise ValueError("BH adjustment requires nonempty p-values in [0, 1]")
    n = len(p_values)
    order = sorted(range(n), key=p_values.__getitem__)
    adjusted = [0.0] * n
    running = 1.0
    for rank0 in range(n - 1, -1, -1):
        index = order[rank0]
        running = min(running, p_values[index] * n / (rank0 + 1))
        adjusted[index] = min(1.0, running)
    return adjusted


def main() -> None:
    m1 = load_json(M1_SUMMARY)["sweeps"]
    v17 = load_json(V17_SUMMARY)
    v5 = load_json(V5_SUMMARY)
    pair = load_json(PAIR_AUDIT)
    regulon_join = load_json(REGULON_AUDIT)
    manuscript_text = MANUSCRIPT.read_text(encoding="utf-8")
    manuscript_flat = " ".join(manuscript_text.split())

    # Verify the intermediary audit outputs still point to their exact inputs.
    pair_inputs_match = all(
        sha256(ROOT / rel) == digest
        for rel, digest in pair["input_sha256"].items())
    regulon_inputs_match = all(
        sha256(ROOT / rel) == digest
        for rel, digest in regulon_join["input_sha256"].items())
    if not pair_inputs_match or not regulon_inputs_match:
        raise AssertionError("an upstream pair or regulon audit input hash changed")

    rows: list[dict] = []
    family_summaries: list[dict] = []

    def add_family(name: str, tests: list[tuple[str, float, str]], source: str,
                   precision_note: str = "active summary p fields as stored; source precision not reassessed") -> list[float]:
        raw_p = [float(item[1]) for item in tests]
        q_values = bh_adjust(raw_p)
        for (test, p_value, field), q_value in zip(tests, q_values):
            rows.append({
                "family": name,
                "n_tests": len(tests),
                "test": test,
                "raw_p": f"{p_value:.12g}",
                "BH_q": f"{q_value:.12g}",
                "source": source,
                "source_field": field,
                "precision_note": precision_note,
                "family_status": "post-hoc; not preregistered",
            })
        family_summaries.append({
            "family": name,
            "n_tests": len(tests),
            "members": [item[0] for item in tests],
            "raw_p_values": raw_p,
            "BH_q_values": q_values,
            "precision_note": precision_note,
            "preregistered": False,
        })
        return q_values

    event_names = [
        name for name, result in m1.items()
        if (name.startswith("iml_") or name.startswith("kd_"))
        and name != "kd_aceA" and result.get("n_events", 0) > 0
    ]
    if len(event_names) != 11:
        raise AssertionError(f"expected 11 event-bearing M1 sweeps, got {len(event_names)}")
    m1_event_q = add_family(
        "M1 iML1515 event-vs-nonevent MWU: 11 boundary-crossing sweeps",
        [(name, m1[name]["MWU_p"], f"sweeps.{name}.MWU_p")
         for name in event_names], repo_path(M1_SUMMARY))

    wall = v17["IV_wall_coordinates"]
    branch_tests = [
        ("d*=6", wall["sensitivity"][0]["perm_p"],
         "IV_wall_coordinates.sensitivity[0].perm_p"),
        ("d*=9 (primary)", wall["permutation_p"],
         "IV_wall_coordinates.permutation_p"),
        ("d*=10", wall["sensitivity"][1]["perm_p"],
         "IV_wall_coordinates.sensitivity[1].perm_p"),
        ("d*=16", wall["sensitivity"][2]["perm_p"],
         "IV_wall_coordinates.sensitivity[2].perm_p"),
    ]
    branch_q = add_family(
        "M1 branch-adjacency permutation: four tested degree thresholds",
        branch_tests, repo_path(V17_SUMMARY))

    class_stats = v17["V_drift_free_interior"]["class_stats"]
    class_q = add_family(
        "M1 sampled-D2 share by reaction class: three classes",
        [(item["class"], item["perm_p"],
          f"V_drift_free_interior.class_stats[{index}].perm_p")
         for index, item in enumerate(class_stats)], repo_path(V17_SUMMARY))

    order = pair["order_rule_subset"]
    overlap = pair["full_pair_overlap_tests"]
    m3_q = add_family(
        "M3 construction-order diagnostics: three reported tests",
        [
            ("66-pair P vs A Spearman", order["spearman_P_vs_A_p"],
             "V37_PAIR_COUNT_ADJUDICATION.json:order_rule_subset.spearman_P_vs_A_p"),
            ("66-pair sign concordance", order["two_sided_binomial_p"],
             "V37_PAIR_COUNT_ADJUDICATION.json:order_rule_subset.two_sided_binomial_p"),
            ("160-pair chi vs J_dR Spearman", overlap["chi_vs_J_dR_spearman_p"],
             "V37_PAIR_COUNT_ADJUDICATION.json:full_pair_overlap_tests.chi_vs_J_dR_spearman_p"),
        ], repo_path(PAIR_AUDIT))

    arms = v5["arms"]
    m3d_q = add_family(
        "M3D primary-response diagnostics: Pearson, adjusted partial, decile",
        [
            ("Pearson primary", arms["kappa_mu max (4x)"]["nonzero"]["pearson_p"],
             "arms.kappa_mu max (4x).nonzero.pearson_p"),
            ("partial Pearson given reference level",
             arms["confound_control"]["partial_p"],
             "arms.confound_control.partial_p"),
            ("top-vs-bottom decile MWU (one-sided)",
             arms["deciles"]["mannwhitney_p_one_sided"],
             "arms.deciles.mannwhitney_p_one_sided"),
        ], repo_path(V5_SUMMARY))

    # The underlying P1/P2 partial-test records are not retained. These
    # two printed p-values are therefore deliberately treated as rounded.
    v7_tests = [("P1 oxygen matched-response partial correlation", 6e-8,
                 "active manuscript sec:v7; reported p=6e-8"),
                ("P2 acetate matched-response partial correlation", 9e-4,
                 "active manuscript sec:v7; reported p=9e-4")]
    for expected, needle in (
        (6e-8, r"nominal gene-row $p=6\times10^{-8}$"),
        (9e-4, r"nominal gene-row $p=9\times10^{-4}$"),
    ):
        if needle not in manuscript_flat:
            raise AssertionError(f"rounded V7 partial p-value {expected:g} is absent")
    v7_q = add_family(
        "V7 matched-path partial associations: P1 and P2",
        v7_tests, repo_path(MANUSCRIPT),
        precision_note="rounded manuscript p-values; BH q-values approximate")

    crp = regulon_join["CRP_activation_repression"]
    crp_q = add_family(
        "CRP activation/repression score contrasts",
        [("activation vs rest", crp["activation"]["mann_whitney_greater_p"],
          "CRP_activation_repression.activation.mann_whitney_greater_p"),
         ("repression vs rest", crp["repression"]["mann_whitney_greater_p"],
          "CRP_activation_repression.repression.mann_whitney_greater_p")],
        repo_path(REGULON_AUDIT))

    # The artifact reports zero at the permutation floor. Retain the
    # manuscript's conservative upper bound rather than printing p=0.
    operon = v17["I_menu_order"]["operon"]
    gpr = operon["gpr_control"]
    if operon["permutation_p_gap_smaller"] != 0.0 or gpr["disjoint_pairs_perm_p"] != 0.0:
        raise AssertionError("operon permutation floor changed; review bound handling")
    for name in ("within-operon score-gap permutation",
                 "disjoint-reaction within-operon score-gap permutation"):
        rows.append({
            "family": "Operon clustering: two permutation contrasts",
            "n_tests": 2,
            "test": name,
            "raw_p": "<2e-4",
            "BH_q": "<2e-4",
            "source": repo_path(V17_SUMMARY),
            "source_field": (
                "I_menu_order.operon.permutation_p_gap_smaller / "
                "I_menu_order.operon.gpr_control.disjoint_pairs_perm_p"),
            "precision_note": "permutation Monte Carlo floor; bound only",
            "family_status": "post-hoc; not preregistered",
        })
    family_summaries.append({
        "family": "Operon clustering: two permutation contrasts",
        "n_tests": 2,
        "members": [row["test"] for row in rows[-2:]],
        "raw_p_values": [None, None],
        "BH_q_values": [None, None],
        "reported_bound": "p and BH q < 2e-4 for both contrasts",
        "precision_note": "permutation Monte Carlo floor; bound only",
        "preregistered": False,
    })

    # These are already-corrected families in the source artifact. They are
    # recorded separately and are not pooled with the post-hoc families.
    i_menu_order = v17["I_menu_order"]
    v17_regulon = i_menu_order["regulon"]
    top_regulon_p = [float(item["p"])
                     for item in v17_regulon["top_regulons"]]
    top_regulon_q = [float(item["p_bh"])
                     for item in v17_regulon["top_regulons"]]
    if (v17_regulon["n_regulons_tested"] != 31
            or len(top_regulon_p) != 12
            or top_regulon_p != sorted(top_regulon_p)
            or top_regulon_q != sorted(top_regulon_q)
            or top_regulon_q[-1] <= 0.10):
        raise AssertionError("cannot infer PRECISE regulon q<0.10 count from top 12")
    regulon_q_lt_010 = sum(q < 0.10 for q in top_regulon_q)
    existing = [
        ("PRECISE regulons (existing BH family)",
         int(v17_regulon["n_regulons_tested"]),
         f"{regulon_q_lt_010} have q<0.10; top-12 boundary q={top_regulon_q[-1]:.6g}",
         "I_menu_order.regulon: n_regulons_tested and sorted top_regulons[0:12].p_bh"),
        ("PRECISE operons (existing BH family)",
         int(operon["n_operons_tested"]),
         f"{operon['n_operons_BH_lt_0.10']} operons q<0.10",
         "I_menu_order.operon.n_operons_BH_lt_0.10"),
        ("PRECISE iModulons (existing BH family)",
         int(i_menu_order["imodulon"]["n_tested"]),
         "existing source BH family", "I_menu_order.imodulon"),
    ]
    for name, n_tests, outcome, field in existing:
        rows.append({
            "family": name,
            "n_tests": n_tests,
            "test": outcome,
            "raw_p": "see source artifact",
            "BH_q": "already adjusted in source",
            "source": repo_path(V17_SUMMARY),
            "source_field": field,
            "precision_note": "existing separate enrichment family; not pooled paper-wide",
            "family_status": "existing BH family",
        })
        family_summaries.append({
            "family": name,
            "n_tests": n_tests,
            "reported_summary": outcome,
            "adjustment": "already present in source artifact",
            "precision_note": "kept separate from post-hoc families",
        })

    n_posthoc_families = sum(
        summary.get("preregistered") is False for summary in family_summaries)
    n_existing_families = len(family_summaries) - n_posthoc_families
    if len(rows) != 33 or n_posthoc_families != 8 or n_existing_families != 3:
        raise AssertionError(
            f"expected 33 rows, 8 post-hoc, and 3 existing families; got "
            f"{len(rows)} rows, {n_posthoc_families} post-hoc, "
            f"{n_existing_families} existing")
    fieldnames = ["family", "n_tests", "test", "raw_p", "BH_q", "source",
                  "source_field", "precision_note", "family_status"]
    with OUT_CSV.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames,
                                lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    input_paths = [
        M1_SUMMARY, M1_SCRIPT, V17_SUMMARY, V17_SCRIPT, V5_SUMMARY,
        PAIR_AUDIT, PAIR_SCRIPT, REGULON_AUDIT, REGULON_SCRIPT, MANUSCRIPT,
    ]
    report = {
        "title": "Active-branch post-hoc multiplicity audit",
        "analysis_script": repo_path(Path(__file__).resolve()),
        "analysis_script_sha256": sha256(Path(__file__).resolve()),
        "input_sha256": {repo_path(path): sha256(path) for path in input_paths},
        "n_rows": len(rows),
        "n_families": len(family_summaries),
        "n_posthoc_families": n_posthoc_families,
        "n_existing_source_adjusted_families": n_existing_families,
        "family_summaries": family_summaries,
        "highlights": {
            "M1_event_sweeps_n": len(event_names),
            "M1_event_sweeps_max_BH_q": max(m1_event_q),
            "M1_event_sweeps_q_le_1e-4": sum(q <= 1e-4 for q in m1_event_q),
            "M1_branch_cutoff_q": dict(zip(
                [item[0] for item in branch_tests], branch_q)),
            "M1_internal_reaction_class_BH_q": class_q[
                [item["class"] for item in class_stats].index("internal")],
            "M3_order_BH_q": {
                "P_vs_A": m3_q[0], "sign_concordance": m3_q[1],
                "chi_vs_J_dR": m3_q[2],
            },
            "M3D_primary_BH_q": {
                "Pearson": m3d_q[0], "partial": m3d_q[1],
                "decile": m3d_q[2],
            },
            "V7_partial_BH_q_approximate": {
                "P1": v7_q[0], "P2": v7_q[1],
            },
            "CRP_contrast_BH_q": {"activation": crp_q[0], "repression": crp_q[1]},
        },
        "output_csv": {"path": repo_path(OUT_CSV), "sha256": sha256(OUT_CSV)},
        "scope_note": (
            "Families are analysis/outcome-specific, post hoc, and not "
            "preregistered; they are not pooled into a single paper-wide "
            "family. BH q-values are recomputed from the active summaries' "
            "raw p-value fields, except V7 where the manuscript reports only "
            "rounded p-values; the underlying tests are not rerun here. These "
            "adjustments address across-test multiplicity only: they do not "
            "model dependence among p-values (e.g. shared genes/pairs or "
            "overlapping annotations) or dependence/cluster structure within "
            "observations (e.g. ordered M1 grid points or gene rows). The "
            "individual p-value validity and formal FDR assumptions are not "
            "independently audited. V7 q-values are approximate; operon "
            "permutation results remain upper bounds; existing PRECISE BH "
            "families are retained as source-level summaries, not expanded "
            "to every member here. This is a scoped multiplicity summary, "
            "not a complete audit of every manuscript p-value."),
    }
    OUT_JSON.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"n_rows": len(rows), "n_families": report["n_families"],
                      "n_posthoc_families": report["n_posthoc_families"],
                      "n_existing_source_adjusted_families": report["n_existing_source_adjusted_families"],
                      "highlights": report["highlights"],
                      "input_sha256": report["input_sha256"],
                      "output_csv": report["output_csv"],
                      "scope_note": report["scope_note"]}, indent=2))


if __name__ == "__main__":
    main()
