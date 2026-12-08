#!/usr/bin/env python3
"""Rebuild the active-branch PRECISE score-to-regulon join.

Uses the current regenerated P0 per-gene score file, the repository TRN
annotation, and the archived numerical summary only as a comparison target.
This is an audit of counts/provenance, not causal or dependence-adjusted
inference.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import fisher_exact, mannwhitneyu

HERE = Path(__file__).resolve().parent
WORK = HERE.parent
ROOT = WORK.parent
SCORE = ROOT / "download/deepseek_bridge/v7_P0_glucose_decline.csv"
TRN = ROOT / "data/precise/data/TRN.csv"
REFERENCE = ROOT / "download/v17_insight_substantiation.json"
OUT_GENES = HERE / "V37_REGULON_SCORE_JOINED_GENES.csv"
OUT_MEMBERSHIPS = HERE / "V37_REGULON_SCORE_JOIN_MEMBERSHIPS.csv"
OUT_REPORT = HERE / "V37_REGULON_SCORE_JOIN_AUDIT.json"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def repo_path(path: Path) -> str:
    return path.resolve().relative_to(ROOT.resolve()).as_posix()


def bh_adjust(p_values: list[float]) -> np.ndarray:
    p = np.asarray(p_values, dtype=float)
    order = np.argsort(p)
    ranked = p[order] * len(p) / np.arange(1, len(p) + 1)
    adjusted_sorted = np.minimum.accumulate(ranked[::-1])[::-1]
    adjusted = np.empty(len(p), dtype=float)
    adjusted[order] = np.minimum(adjusted_sorted, 1.0)
    return adjusted


def main() -> None:
    scores = pd.read_csv(SCORE)
    if not {"gene", "kappa_mu"}.issubset(scores.columns):
        raise ValueError("score file must contain gene and kappa_mu columns")
    if scores["gene"].duplicated().any():
        raise ValueError("duplicate gene identifiers in the P0 score file")

    positive = scores.loc[scores["kappa_mu"] > 0, ["gene", "kappa_mu"]].copy()
    positive["gene"] = positive["gene"].astype(str)
    background = set(positive["gene"])
    cutoff = float(positive["kappa_mu"].quantile(0.75))
    positive["top_quartile"] = positive["kappa_mu"] >= cutoff
    top_genes = set(positive.loc[positive["top_quartile"], "gene"])

    trn = pd.read_csv(TRN)
    required_columns = {"regulator", "gene_id", "effect"}
    if not required_columns.issubset(trn.columns):
        raise ValueError(f"TRN missing columns: {required_columns - set(trn.columns)}")
    trn["gene_id"] = trn["gene_id"].astype(str)
    regulator_groups = {
        str(regulator): rows.copy()
        for regulator, rows in trn.groupby("regulator", sort=True)
    }
    tested_targets = {
        regulator: set(rows["gene_id"]) & background
        for regulator, rows in regulator_groups.items()
        if len(set(rows["gene_id"]) & background) >= 8
    }

    enrichment_rows = []
    memberships: list[dict] = []
    regulators_by_gene = {gene: [] for gene in background}
    for regulator, targets in tested_targets.items():
        a = len(targets & top_genes)
        b = len(top_genes) - a
        c = len(targets) - a
        d = len(background) - len(top_genes) - c
        odds_ratio, p_value = fisher_exact(
            [[a, b], [c, d]], alternative="greater")
        enrichment_rows.append({
            "regulon": regulator,
            "n_panel_targets": len(targets),
            "n_top_targets": a,
            "expected_top_targets": len(top_genes) * len(targets) / len(background),
            "fold_enrichment": (a / len(top_genes)) / (len(targets) / len(background)),
            "odds_ratio": float(odds_ratio),
            "p_fisher_greater": float(p_value),
            "target_genes": ";".join(sorted(targets)),
            "top_target_genes": ";".join(sorted(targets & top_genes)),
        })
        for gene in targets:
            regulators_by_gene[gene].append(regulator)
            effects = sorted(set(trn.loc[
                (trn["regulator"] == regulator)
                & (trn["gene_id"] == gene), "effect"].dropna().astype(str)))
            memberships.append({
                "gene": gene,
                "regulon": regulator,
                "effect": ";".join(effects),
                "top_quartile": gene in top_genes,
            })

    adjusted = bh_adjust([row["p_fisher_greater"] for row in enrichment_rows])
    for row, q_value in zip(enrichment_rows, adjusted):
        row["q_BH_31"] = float(q_value)
    enrichment_rows.sort(key=lambda row: row["p_fisher_greater"])

    positive["regulon_memberships"] = positive["gene"].map(
        lambda gene: ";".join(sorted(regulators_by_gene[gene])))
    positive["n_tested_regulons"] = positive["gene"].map(
        lambda gene: len(regulators_by_gene[gene]))
    positive.sort_values(
        ["top_quartile", "kappa_mu", "gene"],
        ascending=[False, False, True]).to_csv(OUT_GENES, index=False)
    pd.DataFrame(memberships).sort_values(
        ["regulon", "gene"]).to_csv(OUT_MEMBERSHIPS, index=False)

    reference = json.loads(REFERENCE.read_text(encoding="utf-8"))
    reference_rows = reference["I_menu_order"]["regulon"]["top_regulons"]
    by_regulon = {row["regulon"]: row for row in enrichment_rows}
    reference_checks = []
    for old in reference_rows:
        current = by_regulon[old["set"]]
        max_difference = max(
            abs(current["expected_top_targets"] - old["expected"]),
            abs(current["fold_enrichment"] - old["fold"]),
            abs(current["odds_ratio"] - old["OR"]),
            abs(current["p_fisher_greater"] - old["p"]),
            abs(current["q_BH_31"] - old["p_bh"]),
        )
        reference_checks.append({
            "regulon": old["set"],
            "counts_exact": (
                current["n_panel_targets"] == old["n_targets_in_bg"]
                and current["n_top_targets"] == old["n_in_top"]),
            "max_abs_numeric_difference": max_difference,
        })

    crp = regulator_groups["crp"]
    crp_contrasts = {}
    for label, symbol in (("activation", "+"), ("repression", "-")):
        targets = set(crp.loc[crp["effect"].astype(str) == symbol,
                              "gene_id"]) & background
        target_scores = positive.loc[
            positive["gene"].isin(targets), "kappa_mu"].to_numpy()
        other_scores = positive.loc[
            ~positive["gene"].isin(targets), "kappa_mu"].to_numpy()
        crp_contrasts[label] = {
            "target_n": int(len(targets)),
            "median_target_kappa_mu": float(np.median(target_scores)),
            "median_rest_kappa_mu": float(np.median(other_scores)),
            "mann_whitney_greater_p": float(mannwhitneyu(
                target_scores, other_scores, alternative="greater").pvalue),
            "target_genes": ";".join(sorted(targets)),
        }
    crp_q = bh_adjust([
        crp_contrasts[label]["mann_whitney_greater_p"]
        for label in ("activation", "repression")])
    for label, q_value in zip(("activation", "repression"), crp_q):
        crp_contrasts[label]["q_BH_two_contrasts"] = float(q_value)

    counts_match = (
        len(scores) == 433 and len(background) == 424
        and len(top_genes) == 110 and len(tested_targets) == 31
        and sum(row["q_BH_31"] < 0.10 for row in enrichment_rows) == 11)
    references_match = (
        len(reference_checks) == 12
        and all(row["counts_exact"] for row in reference_checks)
        and max(row["max_abs_numeric_difference"]
                for row in reference_checks) < 1e-12)
    if not counts_match or not references_match:
        raise AssertionError({
            "counts_match": counts_match,
            "references_match": references_match,
            "n_scores": len(scores),
            "n_background": len(background),
            "n_top": len(top_genes),
            "n_tested": len(tested_targets),
        })

    report = {
        "title": "Active-branch PRECISE score-to-regulon join audit",
        "score_source": repo_path(SCORE),
        "annotation_source": repo_path(TRN),
        "reference_comparison_source": repo_path(REFERENCE),
        "method": {
            "score": "kappa_mu from regenerated P0 trajectory scores",
            "background": "all genes with kappa_mu > 0",
            "top_group": "empirical 75th percentile with ties included",
            "enrichment": (
                "one-sided Fisher exact greater; BH adjustment across all "
                "31 regulons with at least eight positive-score targets"),
            "CRP_effect_split": (
                "Mann-Whitney greater tests on activation/repression targets; "
                "BH across these two contrasts"),
        },
        "n_score_rows": int(len(scores)),
        "n_positive_background": int(len(background)),
        "top_quartile_cutoff": cutoff,
        "n_top_quartile_including_ties": int(len(top_genes)),
        "n_regulons_in_TRN": int(len(regulator_groups)),
        "n_tested_regulons": int(len(tested_targets)),
        "n_BH_q_lt_0_10": int(sum(
            row["q_BH_31"] < 0.10 for row in enrichment_rows)),
        "top_regulons": enrichment_rows,
        "CRP_activation_repression": crp_contrasts,
        "archived_reference_comparison": {
            "reference": repo_path(REFERENCE),
            "rows_compared": len(reference_checks),
            "all_counts_exact": all(row["counts_exact"]
                                      for row in reference_checks),
            "max_abs_numeric_difference": max(
                row["max_abs_numeric_difference"]
                for row in reference_checks),
            "checks": reference_checks,
        },
        "input_sha256": {repo_path(path): sha256(path)
                         for path in (SCORE, TRN, REFERENCE)},
        "output_sha256": {
            OUT_GENES.name: sha256(OUT_GENES),
            OUT_MEMBERSHIPS.name: sha256(OUT_MEMBERSHIPS),
        },
        "analysis_script_sha256": sha256(Path(__file__).resolve()),
        "interpretation": (
            "The current regenerated P0 score-to-TRN join reproduces the "
            "stored 12-row reference table and CRP contrasts. Fisher/BH "
            "results remain descriptive: the procedure does not account for "
            "overlapping regulon membership, gene dependence, flux burden, "
            "or causal regulation."),
    }
    OUT_REPORT.write_text(json.dumps(report, indent=2) + "\n",
                          encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
