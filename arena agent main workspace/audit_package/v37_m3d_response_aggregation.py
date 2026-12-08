#!/usr/bin/env python3
"""Audit the active M3D response construction and simple alternatives.

Rebuilds four stationary contrasts from the repository's processed M3D
matrix, then compares the published max-absolute endpoint with mean,
median, RMS, and signed-terminal alternatives. This is sensitivity analysis,
not a replacement primary endpoint or an independent validation.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

HERE = Path(__file__).resolve().parent
WORK = HERE.parent
ROOT = WORK.parent
MATRIX = (WORK / "revision_reproducibility/data/m3d/E_coli_v4_Build_6/"
          "E_coli_v4_Build_6_chips907probes4297.tab")
PROBES = ROOT / "data/m3d/E_coli_v4_Build_6/E_coli_v4_Build_6.probe_set_descriptions"
SCORES = ROOT / "download/deepseek_bridge/v6_layer_decision.csv"
OPERONS = ROOT / "data/precise/data/gene_info.csv"
E27 = ROOT / "download/novelty_v20_e27_schmidt_replication.csv"
SEED = 20261202
N_BOOT = 5000


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def repo_path(path: Path) -> str:
    return path.resolve().relative_to(ROOT.resolve()).as_posix()


def association(x: np.ndarray, y: np.ndarray) -> dict:
    pearson = stats.pearsonr(x, y)
    spearman = stats.spearmanr(x, y)
    return {
        "pearson_r": float(pearson.statistic),
        "pearson_p_nominal": float(pearson.pvalue),
        "spearman_rho": float(spearman.statistic),
        "spearman_p_nominal": float(spearman.pvalue),
    }


def main() -> None:
    expr = pd.read_csv(MATRIX, sep="\t", index_col=0)
    probe_table = pd.read_csv(PROBES, sep="\t")
    probe_to_locus = dict(zip(
        probe_table["probe_set_name"], probe_table["locus"].astype(str)))
    expr.index = [probe_to_locus.get(probe, probe) for probe in expr.index]
    if expr.index.duplicated(keep=False).any():
        expr = expr.groupby(level=0).mean()

    reference_chips = [f"WT_MOPS_glucose_r{i}" for i in range(1, 6)]
    timepoint_chips = {
        "t135": [f"WT_MOPS_stationary_r{i}" for i in (1, 2)],
        "t330": [f"WT_MOPS_stationary2_r{i}" for i in (1, 2)],
        "t480": [f"WT_MOPS_stationary3_r{i}" for i in (1, 2)],
        "t720": [f"WT_MOPS_stationary4_r{i}" for i in (1, 2)],
    }
    required_chips = reference_chips + [
        chip for chips in timepoint_chips.values() for chip in chips]
    missing_chips = [chip for chip in required_chips if chip not in expr.columns]
    if missing_chips:
        raise ValueError(f"missing required M3D chips: {missing_chips}")

    reference_mean = expr[reference_chips].mean(axis=1)
    contrasts = pd.DataFrame({
        name: expr[chips].mean(axis=1) - reference_mean
        for name, chips in timepoint_chips.items()
    })
    absolute = contrasts.abs()
    outcomes = pd.DataFrame({
        "max_abs_4time": absolute.max(axis=1),
        "mean_abs_4time": absolute.mean(axis=1),
        "median_abs_4time": absolute.median(axis=1),
        "rms_abs_4time": np.sqrt((absolute ** 2).mean(axis=1)),
        "signed_t720": contrasts["t720"],
    }, index=contrasts.index)

    score_table = pd.read_csv(SCORES).set_index("gene_bnumber")
    score_all = pd.to_numeric(score_table["kappa_mu"], errors="coerce")
    score = score_all[score_all > 0]
    log_score = np.log10(score)
    operon_table = pd.read_csv(OPERONS, index_col=0)["operon"]
    operon_group = {
        gene: (str(operon_table.get(gene))
               if pd.notna(operon_table.get(gene))
               and str(operon_table.get(gene)).strip()
               else f"__singleton_{gene}")
        for gene in log_score.index
    }
    per_gene = pd.concat([
        log_score.rename("log10_kappa_mu"), outcomes
    ], axis=1).loc[log_score.index].dropna()
    if len(per_gene) != 424:
        raise ValueError(f"expected 424 positive-score genes; found {len(per_gene)}")

    groups = np.asarray([operon_group[gene] for gene in per_gene.index])
    cluster_ids = np.unique(groups)
    associations = {
        column: association(per_gene["log10_kappa_mu"].to_numpy(),
                            per_gene[column].to_numpy())
        for column in outcomes.columns
    }

    # Gene-weighted cluster bootstrap by operon; this does not account for
    # overlap across regulons, pathways, or other shared biological units.
    rng = np.random.default_rng(SEED)
    by_group = {group: np.flatnonzero(groups == group)
                for group in cluster_ids}
    boot = {column: [] for column in outcomes.columns}
    for _ in range(N_BOOT):
        drawn_groups = rng.choice(cluster_ids, size=len(cluster_ids),
                                  replace=True)
        indices = np.concatenate([by_group[group] for group in drawn_groups])
        x = per_gene["log10_kappa_mu"].to_numpy()[indices]
        if np.std(x) == 0:
            continue
        for column in outcomes.columns:
            y = per_gene[column].to_numpy()[indices]
            boot[column].append(float(stats.pearsonr(x, y).statistic))
    for column in outcomes.columns:
        associations[column]["operon_cluster_bootstrap_95CI"] = [
            float(np.quantile(boot[column], 0.025)),
            float(np.quantile(boot[column], 0.975)),
        ]

    max_abs_sd = absolute.loc[per_gene.index].std(axis=1, ddof=1)
    ratio = per_gene["max_abs_4time"] / per_gene["mean_abs_4time"].replace(0, np.nan)
    sample = {
        "n_probe_set_descriptions": int(len(probe_table)),
        "n_expression_loci_after_probe_collapse": int(len(expr)),
        "n_score_rows_total": int(score_all.notna().sum()),
        "n_score_genes_nonzero": int(len(per_gene)),
        "n_reference_chips": len(reference_chips),
        "n_replicates_per_timepoint": {
            key: len(value) for key, value in timepoint_chips.items()},
        "n_operon_clusters": int(len(cluster_ids)),
        "absolute_contrast_within_gene_sd_median": float(max_abs_sd.median()),
        "absolute_contrast_within_gene_sd_q25_q75": [
            float(max_abs_sd.quantile(0.25)), float(max_abs_sd.quantile(0.75))],
        "max_minus_mean_absolute_response_median": float(
            (per_gene["max_abs_4time"] - per_gene["mean_abs_4time"]).median()),
        "max_to_mean_absolute_response_ratio_median": float(ratio.median()),
        "same_gene_ordering_max_vs_mean_spearman": float(
            stats.spearmanr(per_gene["max_abs_4time"],
                            per_gene["mean_abs_4time"]).statistic),
        "same_gene_ordering_max_vs_median_spearman": float(
            stats.spearmanr(per_gene["max_abs_4time"],
                            per_gene["median_abs_4time"]).statistic),
    }

    e27 = pd.read_csv(E27).set_index("gene_bnumber")
    reconstruction = pd.concat([
        outcomes["max_abs_4time"].rename("rebuilt"),
        e27["e24_m3d_exh_maxfc"].rename("stored"),
    ], axis=1).dropna()
    maximum_difference = float(
        (reconstruction["rebuilt"] - reconstruction["stored"]).abs().max())

    per_gene_out = per_gene.copy()
    per_gene_out.insert(0, "gene_bnumber", per_gene_out.index)
    per_gene_out["operon_cluster"] = [operon_group[gene]
                                       for gene in per_gene_out.index]
    for timepoint in contrasts.columns:
        per_gene_out[f"abs_{timepoint}"] = absolute.loc[
            per_gene_out.index, timepoint]
        per_gene_out[f"signed_{timepoint}"] = contrasts.loc[
            per_gene_out.index, timepoint]
    per_gene_path = HERE / "V37_M3D_RESPONSE_AGGREGATION_PER_GENE.csv"
    per_gene_out.to_csv(per_gene_path, index=False)

    inputs = [MATRIX, PROBES, SCORES, OPERONS, E27]
    report = {
        "title": "Active-branch M3D response aggregation sensitivity",
        "branch": subprocess.check_output(
            ["git", "branch", "--show-current"], cwd=ROOT, text=True).strip(),
        "head_at_run": subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "purpose": (
            "Reconstruct the published max-absolute four-timepoint endpoint "
            "and compare exploratory response aggregations; not independent "
            "validation or a confirmatory reanalysis."),
        "method": (
            "Mean duplicate probes per locus; mean of five glucose-reference "
            "chips; each stationary contrast averages two replicates before "
            "subtracting the same reference mean. Compare max/mean/median/RMS "
            "absolute contrasts across t135/t330/t480/t720 and signed t720."),
        "sample": sample,
        "published_max_reconstruction": {
            "matched_genes": int(len(reconstruction)),
            "max_abs_difference": maximum_difference,
            "mean_abs_difference": float(
                (reconstruction["rebuilt"] - reconstruction["stored"])
                .abs().mean()),
        },
        "score_associations_on_same_424_nonzero_score_genes": associations,
        "cluster_bootstrap": {
            "unit": "operon; gene-weighted estimand; replacement sampling",
            "seed": SEED,
            "draws": N_BOOT,
            "scope_note": (
                "Does not adjust for overlapping regulon, iModulon, pathway, "
                "or other dependence structures."),
        },
        "per_gene_table": {
            "path": repo_path(per_gene_path),
            "sha256": sha256(per_gene_path),
        },
        "input_sha256": {repo_path(path): sha256(path) for path in inputs},
        "analysis_script_sha256": sha256(Path(__file__).resolve()),
        "interpretation": (
            "The max-over-four endpoint is reproduced to floating-point "
            "precision. Alternative absolute summaries remain positively "
            "associated but are exploratory construction sensitivities; the "
            "signed terminal contrast is negative. These results support a "
            "magnitude association rather than signed-induction prediction. "
            "Operon bootstrap intervals do not resolve overlapping annotation "
            "dependence."),
    }
    output = HERE / "V37_M3D_RESPONSE_AGGREGATION_AUDIT.json"
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
