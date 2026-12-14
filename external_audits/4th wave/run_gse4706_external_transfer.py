#!/usr/bin/env python3
"""Execute the frozen GSE4706 gene-group external-transfer analysis.

This script joins public expression outcomes to a documented, post hoc
analysis specification. An earlier partial fold fit occurred before the final
eligibility rule was settled; this output is exploratory, not confirmatory. Inputs are local repository artifacts; no network
access is required.
"""
from __future__ import annotations

import csv
import gzip
import hashlib
import json
import math
import platform
from collections import defaultdict
from pathlib import Path

import numpy as np
import scipy
from scipy.stats import spearmanr

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
DATA = REPO / "arena agent main workspace" / "audit_package" / "prediction_test" / "gse4706"
SCORE_SOURCE = REPO / "download" / "deepseek_bridge" / "v7_P0_glucose_decline.csv"
PLAN = HERE / "GSE4706_EXTERNAL_TRANSFER_PLAN_2026-12-07.md"
OUT_JSON = HERE / "GSE4706_EXTERNAL_TRANSFER_2026-12-07.json"
OUT_CSV = HERE / "GSE4706_EXTERNAL_TRANSFER_PER_GENE_2026-12-07.csv"
SEED = 20261207
N_BOOT = 10_000


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def read_matrix(path: Path) -> tuple[list[str], dict[str, list[float]]]:
    """Return sample IDs and probe-level log10(Cy5/Cy3) values."""
    with gzip.open(path, "rt", encoding="utf-8", errors="replace", newline="") as f:
        for line in f:
            if line.rstrip("\r\n") == "!series_matrix_table_begin":
                break
        else:
            raise ValueError("GEO series-matrix table marker is absent")
        reader = csv.reader(f, delimiter="\t")
        header = next(reader)
        if not header or header[0] != "ID_REF":
            raise ValueError(f"Unexpected matrix header: {header[:4]}")
        samples = header[1:]
        probes: dict[str, list[float]] = {}
        for row in reader:
            if row and row[0] == "!series_matrix_table_end":
                break
            if not row:
                continue
            probe = row[0].strip('"')
            vals = []
            for raw in row[1:1 + len(samples)]:
                raw = raw.strip().strip('"')
                if not raw or raw.lower() in {"na", "nan", "null"}:
                    vals.append(float("nan"))
                else:
                    vals.append(float(raw))
            if len(vals) != len(samples):
                raise ValueError(f"Probe {probe}: expected {len(samples)} values, got {len(vals)}")
            if probe in probes:
                raise ValueError(f"Duplicate probe row: {probe}")
            probes[probe] = vals
    return samples, probes


def read_csv(path: Path, delimiter: str = ",") -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def make_outcomes() -> tuple[dict[int, dict[str, float]], dict[str, object], dict[int, dict[str, int]]]:
    matrix_path = DATA / "GSE4706_series_matrix.txt.gz"
    map_path = DATA / "platform_GPL534_probe_gene_map.tsv"
    meta_path = DATA / "gse4706_sample_metadata.csv"
    samples, probe_values = read_matrix(matrix_path)
    metadata = read_csv(meta_path)
    meta_ids = [r["geo_accession"] for r in metadata]
    if samples != meta_ids:
        raise ValueError(f"Matrix/metadata sample-order mismatch: {samples} != {meta_ids}")
    sample_time = {r["geo_accession"]: int(r["timepoint_hours"]) for r in metadata}

    probe_to_gene = {}
    for row in read_csv(map_path, delimiter="\t"):
        gene = row["gene"].strip()
        if gene:
            probe_to_gene[row["probe_id"].strip()] = gene

    # First average all mapped probes for one gene within one array.
    gene_array: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    unmapped_probe_rows = 0
    for probe, vals in probe_values.items():
        gene = probe_to_gene.get(probe)
        if gene is None:
            unmapped_probe_rows += 1
            continue
        for sample, value in zip(samples, vals):
            if math.isfinite(value):
                gene_array[gene][sample].append(value * math.log2(10.0))

    array_means: dict[str, dict[str, float]] = defaultdict(dict)
    for gene, by_sample in gene_array.items():
        for sample, vals in by_sample.items():
            array_means[gene][sample] = float(np.mean(vals))

    outcomes: dict[int, dict[str, float]] = {40: {}, 500: {}}
    replicate_counts: dict[int, dict[str, int]] = {40: {}, 500: {}}
    coverage = {40: defaultdict(int), 500: defaultdict(int)}
    for gene, by_sample in gene_array.items():
        for timepoint in (40, 500):
            reps = [array_means[gene][s] for s in samples if sample_time[s] == timepoint and s in array_means[gene]]
            replicate_counts[timepoint][gene] = len(reps)
            coverage[timepoint][len(reps)] += 1
            # The frozen pre-fit rule requires at least two nonmissing arrays; no imputation.
            if len(reps) >= 2:
                mean_signed_log2fc = float(np.mean(reps))
                outcomes[timepoint][gene] = math.log1p(abs(mean_signed_log2fc))

    candidate_ids = {r["gene"] for r in read_csv(DATA / "model_features.csv")}
    platform_mapped_candidates = candidate_ids & set(probe_to_gene.values())
    diag = {
        "matrix_samples": samples,
        "matrix_probe_rows": len(probe_values),
        "mapped_probe_rows": sum(p in probe_to_gene for p in probe_values),
        "unmapped_or_control_probe_rows": unmapped_probe_rows,
        "mapped_genes_with_at_least_two_40h_arrays": len(outcomes[40]),
        "mapped_genes_with_at_least_two_500h_arrays": len(outcomes[500]),
        "mapped_genes_n": len(gene_array),
        "platform_mapped_candidate_gene_ids": sorted(platform_mapped_candidates),
        "mapped_gene_replicate_count_histograms": {
            str(tp): {str(k): int(v) for k, v in sorted(coverage[tp].items())}
            for tp in (40, 500)
        },
        "probe_aggregation": "arithmetic mean of signed log2 ratios within gene and array",
        "replicate_aggregation": "arithmetic mean of 2 or 3 available signed gene-array means, then log1p(abs(mean)); fewer than 2 excluded, no imputation",
    }
    return outcomes, diag, replicate_counts


def standardize(train: np.ndarray, test: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    means = train.mean(axis=0)
    scales = train.std(axis=0, ddof=0)
    if np.any(~np.isfinite(scales)) or np.any(scales == 0):
        raise ValueError(f"Zero/nonfinite training-fold predictor scale: {scales}")
    return (train - means) / scales, (test - means) / scales, means, scales


def standardize_nonzero_score(
    train_logk: np.ndarray,
    test_logk: np.ndarray,
    train_nonzero: np.ndarray,
    test_nonzero: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, float, float, int]:
    """Scale log10(score) using training nonzero scores; preserve zero codes."""
    train_mask = train_nonzero.astype(bool)
    test_mask = test_nonzero.astype(bool)
    values = train_logk[train_mask]
    if not len(values):
        raise ValueError("No nonzero training-fold scores for log-score standardization")
    mean = float(values.mean())
    scale = float(values.std(ddof=0))
    if not math.isfinite(scale) or scale == 0:
        raise ValueError(f"Zero/nonfinite nonzero-score training-fold scale: {scale}")
    train_z = np.zeros_like(train_logk, dtype=float)
    test_z = np.zeros_like(test_logk, dtype=float)
    train_z[train_mask] = (train_logk[train_mask] - mean) / scale
    test_z[test_mask] = (test_logk[test_mask] - mean) / scale
    return train_z, test_z, mean, scale, int(train_mask.sum())


def fit_oof(panel: list[dict[str, object]], y_by_gene: dict[str, float], replicate_counts: dict[str, int], timepoint: int) -> tuple[dict[str, object], list[dict[str, object]]]:
    rows = [r for r in panel if r["gene"] in y_by_gene]
    genes = [str(r["gene"]) for r in rows]
    y = np.asarray([y_by_gene[g] for g in genes], dtype=float)
    if len(set(genes)) != len(genes) or not np.isfinite(y).all():
        raise ValueError("Duplicate gene or nonfinite outcome in frozen analysis panel")

    flux = np.asarray([float(r["max_associated_abs_flux_P0"]) for r in rows])
    baseline = np.asarray([float(r["baseline_m3d_mops_glucose_mean_log2"]) for r in rows])
    kappa = np.asarray([float(r["kappa_mu_public_v7"]) for r in rows])
    nonzero = (kappa > 0).astype(float)
    logk = np.zeros_like(kappa)
    logk[nonzero > 0] = np.log10(kappa[nonzero > 0])
    fold = np.asarray([int(r["outer_fold"]) for r in rows], dtype=int)
    operon = np.asarray([str(r["operon_group"]) for r in rows], dtype=object)
    if not (np.isfinite(flux).all() and np.isfinite(baseline).all() and np.isfinite(kappa).all()):
        raise ValueError("Nonfinite frozen predictor")
    if np.any(kappa < 0):
        raise ValueError("The frozen kappa_mu score must be nonnegative")
    if len(set(fold.tolist())) != 5:
        raise ValueError(f"Expected the frozen five folds; found {sorted(set(fold.tolist()))}")
    if any(len(set(fold[operon == grp].tolist())) != 1 for grp in set(operon.tolist())):
        raise ValueError("An operon is split across outer folds")

    pred0 = np.full(len(rows), np.nan)
    pred1 = np.full(len(rows), np.nan)
    fold_reports = []
    for f in sorted(set(fold.tolist())):
        tr = fold != f
        te = fold == f
        X0_cont = np.column_stack([flux, baseline])
        Z0_tr, Z0_te, m0, s0 = standardize(X0_cont[tr], X0_cont[te])
        logk_tr, logk_te, logk_mean, logk_scale, n_nonzero_train = standardize_nonzero_score(
            logk[tr], logk[te], nonzero[tr], nonzero[te]
        )
        X0_tr = np.column_stack([np.ones(tr.sum()), Z0_tr])
        X0_te = np.column_stack([np.ones(te.sum()), Z0_te])
        X1_tr = np.column_stack([np.ones(tr.sum()), Z0_tr, logk_tr, nonzero[tr]])
        X1_te = np.column_stack([np.ones(te.sum()), Z0_te, logk_te, nonzero[te]])
        b0, _, rank0, _ = np.linalg.lstsq(X0_tr, y[tr], rcond=None)
        b1, _, rank1, _ = np.linalg.lstsq(X1_tr, y[tr], rcond=None)
        if rank0 != X0_tr.shape[1] or rank1 != X1_tr.shape[1]:
            raise ValueError(f"Rank-deficient fold {f}: controls-only {rank0}/{X0_tr.shape[1]}, score-augmented {rank1}/{X1_tr.shape[1]}")
        pred0[te] = X0_te @ b0
        pred1[te] = X1_te @ b1
        fold_reports.append({
            "fold": int(f), "n_train": int(tr.sum()), "n_test": int(te.sum()),
            "rank_controls_only": int(rank0), "rank_score_augmented": int(rank1),
            "condition_number_controls_only": float(np.linalg.cond(X0_tr)),
            "condition_number_score_augmented": float(np.linalg.cond(X1_tr)),
            "controls_only_training_means": m0.tolist(), "controls_only_training_scales": s0.tolist(),
            "score_augmented_training_means": [*m0.tolist(), logk_mean],
            "score_augmented_training_scales": [*s0.tolist(), logk_scale],
            "score_augmented_nonzero_logk_training_mean": logk_mean,
            "score_augmented_nonzero_logk_training_scale": logk_scale,
            "score_augmented_nonzero_score_training_n": n_nonzero_train,
            "score_augmented_zero_logk_codes_preserved": bool(
                np.all(logk_tr[nonzero[tr] == 0] == 0) and np.all(logk_te[nonzero[te] == 0] == 0)
            ),
        })
    if not (np.isfinite(pred0).all() and np.isfinite(pred1).all()):
        raise ValueError("OOF predictions were incomplete")

    loss_diff = (y - pred0) ** 2 - (y - pred1) ** 2
    groups = sorted(set(operon.tolist()))
    group_sum = np.asarray([loss_diff[operon == g].sum() for g in groups], dtype=float)
    group_n = np.asarray([(operon == g).sum() for g in groups], dtype=float)
    improvement = float(loss_diff.mean())
    loo = []
    for g, s, n in zip(groups, group_sum, group_n):
        loo.append({"operon_group": g, "n_genes": int(n), "MSE_improvement_without_group": float((loss_diff.sum() - s) / (len(rows) - n))})
    bootstrap_seed = SEED if timepoint == 40 else SEED + 500
    rng = np.random.default_rng(bootstrap_seed)
    draw = rng.integers(0, len(groups), size=(N_BOOT, len(groups)))
    bsum = group_sum[draw].sum(axis=1)
    bn = group_n[draw].sum(axis=1)
    boot = bsum / bn
    lo, hi = np.quantile(boot, [0.025, 0.975])

    def calibration(yhat: np.ndarray) -> dict[str, float]:
        X = np.column_stack([np.ones(len(yhat)), yhat])
        beta, _, rank, _ = np.linalg.lstsq(X, y, rcond=None)
        if rank != 2:
            raise ValueError("Calibration regression is rank deficient")
        return {"intercept": float(beta[0]), "slope": float(beta[1])}

    rho0 = float(spearmanr(y, pred0).statistic)
    rho1 = float(spearmanr(y, pred1).statistic)
    metrics = {
        "timepoint_hours": timepoint,
        "n_panel_genes": len(rows),
        "n_candidate_genes_without_eligible_outcome": len(panel) - len(rows),
        "n_operon_clusters": len(groups),
        "primary_metric_MSE_controls_only_minus_score_augmented": improvement,
        "MSE_controls_only": float(np.mean((y - pred0) ** 2)),
        "MSE_score_augmented": float(np.mean((y - pred1) ** 2)),
        "MAE_controls_only": float(np.mean(np.abs(y - pred0))),
        "MAE_score_augmented": float(np.mean(np.abs(y - pred1))),
        "paired_operon_bootstrap_95pct_percentile_CI_conditional_on_fixed_OOF_predictions": [float(lo), float(hi)],
        "bootstrap_replicates": N_BOOT,
        "bootstrap_seed": bootstrap_seed,
        "all_leave_one_operon_improvements_positive": bool(all(r["MSE_improvement_without_group"] > 0 for r in loo)),
        "minimum_leave_one_operon_improvement": float(min(r["MSE_improvement_without_group"] for r in loo)),
        "maximum_leave_one_operon_improvement": float(max(r["MSE_improvement_without_group"] for r in loo)),
        "Spearman_OOF_y_vs_controls_only": rho0,
        "Spearman_OOF_y_vs_score_augmented": rho1,
        "calibration_controls_only": calibration(pred0),
        "calibration_score_augmented": calibration(pred1),
        "folds": fold_reports,
        "leave_one_operon_out": loo,
    }
    gene_rows = []
    for i, row in enumerate(rows):
        gene_rows.append({
            "gene": genes[i], "operon_group": operon[i], "outer_fold": int(fold[i]),
            "timepoint_hours": timepoint, "outcome_log1p_abs_mean_signed_log2fc": float(y[i]),
            "n_array_replicates_used": int(replicate_counts[genes[i]]),
            "score_kappa_mu": float(kappa[i]), "score_nonzero": int(nonzero[i]),
            "log10_score_nonzero": float(logk[i]), "max_abs_flux_P0": float(flux[i]),
            "baseline_M3D_MOPS_glucose_log2": float(baseline[i]),
            "OOF_prediction_controls_only": float(pred0[i]), "OOF_prediction_score_augmented": float(pred1[i]),
            "squared_error_controls_only": float((y[i] - pred0[i]) ** 2),
            "squared_error_score_augmented": float((y[i] - pred1[i]) ** 2),
        })
    return metrics, gene_rows


def main() -> None:
    if not PLAN.exists():
        raise SystemExit("Frozen analysis plan is missing")
    outcomes, matrix_diag, replicate_counts = make_outcomes()
    f = read_csv(DATA / "model_features.csv")
    public_score_rows = read_csv(SCORE_SOURCE)
    public_score = {r["gene"]: float(r["kappa_mu"]) for r in public_score_rows}
    b = {r["gene"]: r for r in read_csv(DATA / "m3d_baseline_expression.csv")}
    groups = {r["gene"]: r for r in read_csv(DATA / "frozen_gene_groups_folds.csv")}
    panel = []
    if len(f) != 433 or len({r["gene"] for r in f}) != 433:
        raise ValueError("Frozen 433-gene score/features roster changed")
    feature_genes = {r["gene"] for r in f}
    feature_gene_order = [r["gene"] for r in f]
    score_gene_order = [r["gene"] for r in public_score_rows]
    if len(score_gene_order) != 433 or len(set(score_gene_order)) != 433:
        raise ValueError("Current P0 score source must contain 433 unique gene rows")
    if score_gene_order != feature_gene_order:
        raise ValueError("Current P0 score row order differs from the frozen feature roster")
    if set(b) != feature_genes or set(groups) != set(b) or set(public_score) != feature_genes:
        raise ValueError("Frozen score/feature/baseline/fold roster mismatch")
    identity_audit = json.loads((DATA / "candidate_score_identity_audit.json").read_text())
    if identity_audit.get("reference_repository_path") != str(SCORE_SOURCE.relative_to(REPO)):
        raise ValueError("Score identity audit names a different reference path")
    identity_audit_reference_sha256 = identity_audit["reference_sha256"]
    current_score_sha256 = sha256(SCORE_SOURCE)
    score_hash_matches_historical_audit = current_score_sha256 == identity_audit_reference_sha256
    score_feature_maxdiff = max(
        abs(public_score[r["gene"]] - float(r["kappa_mu_recomputed"])) for r in f
    )
    if score_feature_maxdiff > 1e-8:
        raise ValueError(f"Current P0 score differs from outcome-free model feature rebuild by {score_feature_maxdiff}")
    for row in f:
        gene = row["gene"]
        if gene not in b or gene not in groups:
            raise ValueError(f"Missing frozen predictor/operon row for {gene}")
        panel.append({**row, **b[gene], **groups[gene], "kappa_mu_public_v7": public_score[gene]})

    summaries = {}
    all_gene_rows = []
    for t in (40, 500):
        m, gr = fit_oof(panel, outcomes[t], replicate_counts[t], t)
        summaries[str(t)] = m
        all_gene_rows.extend(gr)

    candidate_genes = {str(r["gene"]) for r in panel}
    mapped_genes = set(matrix_diag["platform_mapped_candidate_gene_ids"])
    unprobed_candidate_genes = sorted(candidate_genes - mapped_genes)
    ineligible_40h = sorted(candidate_genes - set(outcomes[40]))
    replicate_coverage = {}
    for t in (40, 500):
        counts = [replicate_counts[t].get(str(r["gene"]), 0) for r in panel]
        replicate_coverage[str(t)] = {
            "candidate_panel_total": len(panel),
            "n_ge_2_and_included": len(outcomes[t]),
            "counts_by_nonmissing_arrays": {str(k): counts.count(k) for k in range(4)},
        }
    input_files = [
        Path(__file__).resolve(), PLAN, DATA / "GSE4706_series_matrix.txt.gz", DATA / "platform_GPL534_probe_gene_map.tsv",
        DATA / "gse4706_sample_metadata.csv", DATA / "model_features.csv",
        DATA / "m3d_baseline_expression.csv", DATA / "frozen_gene_groups_folds.csv",
        DATA / "candidate_score_identity_audit.json", DATA / "model_feature_rebuild_audit.json",
        DATA / "p0_feature_rebuild_environment_audit.json", SCORE_SOURCE,
    ]
    result = {
        "analysis": "post hoc exploratory GSE4706 external-transfer screening analysis",
        "plan": PLAN.name,
        "review_date": "2026-12-07",
        "execution_status": "completed_posthoc_exploratory",
        "software": {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__},
        "blinding": "not blinded; earlier raw target values were visible, and before the final eligibility rule was settled the runner fitted three of five folds before a rank-deficient later fold stopped execution; no confirmatory interpretation is warranted",
        "matrix_construction_diagnostics": matrix_diag,
        "candidate_panel_replicate_coverage": replicate_coverage,
        "score_roster_n": len(panel),
        "score_source": str(SCORE_SOURCE.relative_to(REPO)),
        "score_source_sha256": current_score_sha256,
        "historical_candidate_score_identity_audit_reference_sha256": identity_audit_reference_sha256,
        "historical_candidate_score_identity_audit_matches_current_source": score_hash_matches_historical_audit,
        "score_source_verification": {
            "current_source_sha256": current_score_sha256,
            "historical_candidate_identity_audit_reference_sha256": identity_audit_reference_sha256,
            "historical_identity_audit_hash_matches_current_source": score_hash_matches_historical_audit,
            "current_source_row_count": len(public_score_rows),
            "current_source_gene_order_matches_frozen_feature_roster": True,
            "max_abs_difference_current_p0_vs_outcome_free_rebuilt_score": score_feature_maxdiff,
            "max_allowed_abs_difference": 1e-8,
            "method": "Rowwise gene-key comparison of current P0 kappa_mu values against the outcome-free model_features.csv rebuild; historical audit hash retained as provenance for an earlier source snapshot.",
        },
        "max_abs_difference_current_p0_vs_outcome_free_rebuilt_score": score_feature_maxdiff,
        "predictor_standardization": {
            "controls": "Training-fold mean and population standard deviation over all training genes; held-out genes transformed using those values.",
            "log10_kappa_mu": "Training-fold mean and population standard deviation over nonzero training scores only; held-out nonzero scores use those values; zero-score rows remain exactly zero.",
            "nonzero_indicator": "Unscaled binary indicator; score is positive iff indicator is one.",
        },
        "score_roster_genes_without_probe": unprobed_candidate_genes,
        "primary_40h_candidate_genes_without_eligible_outcome": ineligible_40h,
        "primary_40h": summaries["40"],
        "secondary_500h": summaries["500"],
        "files": {p.name: sha256(p) for p in input_files},
        "limits": [
            "A preliminary three-of-five-fold fit preceded the final eligibility rule; this is post hoc exploratory analysis, not preregistered confirmatory evidence.",
            "One retrospective external study; no prospective or blinded validation.",
            "GSE4706 does not report the uptake trajectory required for a matched P0 path replication.",
            "The endpoint is transcript-response magnitude, not causal mechanism or metabolic-control coefficient change.",
            "The paired cluster bootstrap is conditional on fixed OOF predictions and does not quantify study-to-study variation.",
            "M3D/GSE4706 aliquot overlap is strongly disfavored by different platform/study metadata but cannot be categorically excluded.",
            "No validation of cross-species localization or metabolite-mediated restoration-memory conjectures is possible from this expression dataset.",
        ],
    }
    with OUT_JSON.open("w", encoding="utf-8") as fp:
        json.dump(result, fp, indent=2, allow_nan=False)
        fp.write("\n")
    with OUT_CSV.open("w", newline="", encoding="utf-8") as fp:
        fields = list(all_gene_rows[0])
        writer = csv.DictWriter(fp, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(all_gene_rows)
    print(json.dumps({
        "matrix_construction_diagnostics": matrix_diag,
        "primary_40h": {k: v for k, v in summaries["40"].items() if k not in {"folds", "leave_one_operon_out"}},
        "secondary_500h": {k: v for k, v in summaries["500"].items() if k not in {"folds", "leave_one_operon_out"}},
        "output_json": str(OUT_JSON), "output_per_gene_csv": str(OUT_CSV),
    }, indent=2))


if __name__ == "__main__":
    main()
