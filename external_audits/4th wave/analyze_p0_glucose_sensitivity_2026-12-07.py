#!/usr/bin/env python3
"""Replay the P0 schedule-times-glucose-sensitivity identity and compare
its per-gene feature with the same deposited flux-burden and response tables.

This is a post hoc descriptive analysis. It does not refit the biological
outcome model, create a held-out prediction, or certify an ambient fan.
Requires NumPy, pandas, SciPy, and COBRApy in the caller's environment.
"""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

import cobra
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "data/bigg_models/iJO1366.json"
K_PATH = ROOT / "arena agent main workspace/v6_path_geometry_common_affine_jacobian.npz"
FLUX_PATH = ROOT / "arena agent main workspace/revision_reproducibility/download/deepseek_bridge_rebuilt/v6_locked_path_fluxes.npz"
SCORE_PATH = ROOT / "download/deepseek_bridge/v7_P0_glucose_decline.csv"
FEATURE_PATH = ROOT / "arena agent main workspace/audit_package/prediction_test/gse4706/model_features.csv"
M3D_PATH = ROOT / "arena agent main workspace/audit_package/V37_M3D_RESPONSE_PER_GENE.csv"
GSE_PATH = ROOT / "external_audits/4th wave/GSE4706_EXTERNAL_TRANSFER_PER_GENE_2026-12-07.csv"
OUT_JSON = OUT_DIR / "P0_GLCO2_SENSITIVITY_REANALYSIS_2026-12-07.json"
OUT_CSV = OUT_DIR / "P0_GLCO2_SENSITIVITY_PER_GENE_2026-12-07.csv"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def correlation(x: pd.Series, y: pd.Series) -> dict[str, float | int]:
    keep = x.notna() & y.notna() & np.isfinite(x) & np.isfinite(y)
    xx, yy = x[keep].to_numpy(float), y[keep].to_numpy(float)
    if len(xx) < 3:
        raise ValueError("At least three complete pairs are required")
    return {
        "n": int(len(xx)),
        "pearson_r": float(stats.pearsonr(xx, yy).statistic),
        "spearman_rho": float(stats.spearmanr(xx, yy).statistic),
    }


def main() -> None:
    required = [MODEL_PATH, K_PATH, FLUX_PATH, SCORE_PATH, FEATURE_PATH,
                M3D_PATH, GSE_PATH]
    missing = [str(path) for path in required if not path.is_file()]
    if missing:
        raise FileNotFoundError("Missing inputs: " + "; ".join(missing))

    model = cobra.io.load_json_model(str(MODEL_PATH))
    model_reaction_ids = [reaction.id for reaction in model.reactions]
    flux_archive = np.load(FLUX_PATH, allow_pickle=False)
    archived_reaction_ids = flux_archive["reaction_ids"].astype(str).tolist()
    if archived_reaction_ids != model_reaction_ids:
        raise ValueError("K/flux reaction order does not match the declared model")

    K = np.asarray(np.load(K_PATH, allow_pickle=False)["K"], dtype=float)
    if K.shape != (len(model_reaction_ids), 2):
        raise ValueError(f"Unexpected Jacobian shape {K.shape}")
    reaction_index = {reaction_id: i
                      for i, reaction_id in enumerate(model_reaction_ids)}
    gene_reactions = {
        gene.id: sorted({reaction_index[reaction.id]
                         for reaction in gene.reactions
                         if reaction.id in reaction_index})
        for gene in model.genes
    }

    # The frozen P0 schedule: positive uptake capacities on seven straight
    # segments, eight equal subdivisions per segment, with shared anchors.
    glucose = np.asarray([5.0, 4.2, 3.4, 2.7, 2.0, 1.5, 1.2, 1.0])
    oxygen = np.asarray([22.0, 18.5, 15.0, 12.0, 9.0, 7.0, 5.5, 5.0])
    q_rows: list[list[float]] = []
    for segment in range(len(glucose) - 1):
        for substep in range(8):
            fraction = substep / 8.0
            q_rows.append([
                float(glucose[segment] + fraction *
                      (glucose[segment + 1] - glucose[segment])),
                float(oxygen[segment] + fraction *
                      (oxygen[segment + 1] - oxygen[segment])),
            ])
    q_rows.append([float(glucose[-1]), float(oxygen[-1])])
    q = np.asarray(q_rows)
    h = 1.0 / (len(q) - 1)
    b = (q[2:] - 2.0 * q[1:-1] + q[:-2]) / h
    A = np.max(np.abs(b), axis=0)
    reaction_score = np.max(np.abs(K @ b.T), axis=1)

    scores = pd.read_csv(SCORE_PATH)
    features = pd.read_csv(FEATURE_PATH)
    if scores["gene"].astype(str).nunique() != 433 or len(scores) != 433:
        raise ValueError("The frozen P0 score roster must contain 433 unique genes")
    if features["gene"].astype(str).nunique() != 433 or len(features) != 433:
        raise ValueError("The frozen model-feature roster must contain 433 unique genes")
    feature_lookup = features.set_index(features["gene"].astype(str))
    if set(scores["gene"].astype(str)) != set(feature_lookup.index):
        raise ValueError("Score and model-feature gene rosters differ")

    rows: list[dict[str, object]] = []
    for record in scores.to_dict(orient="records"):
        gene_id = str(record["gene"])
        indices = gene_reactions.get(gene_id, [])
        k_glucose = float(np.max(np.abs(K[indices, 0]))) if indices else 0.0
        k_oxygen = float(np.max(np.abs(K[indices, 1]))) if indices else 0.0
        predicted = float(np.max(reaction_score[indices])) if indices else 0.0
        source_feature = feature_lookup.loc[gene_id]
        rows.append({
            "gene": gene_id,
            "kappa_mu_deposited": float(record["kappa_mu"]),
            "kappa_mu_from_affine_K_and_sampled_schedule": predicted,
            "max_abs_glucose_sensitivity_over_associated_reactions": k_glucose,
            "max_abs_oxygen_sensitivity_over_associated_reactions": k_oxygen,
            "oxygen_schedule_contribution_upper_bound": float(A[1] * k_oxygen),
            "max_associated_abs_flux_P0": float(source_feature["max_associated_abs_flux_P0"]),
            "max_associated_flux_TV_P0": float(source_feature["max_associated_flux_TV_P0"]),
            "n_associated_reactions": int(source_feature["n_associated_reactions"]),
        })
    per_gene = pd.DataFrame(rows).sort_values("gene")
    per_gene.to_csv(OUT_CSV, index=False, float_format="%.17g",
                    lineterminator="\n")

    active = per_gene.loc[per_gene["kappa_mu_deposited"] > 0].copy()
    active["log10_kappa_mu"] = np.log10(active["kappa_mu_deposited"])
    active["log10_glucose_sensitivity"] = np.log10(
        active["max_abs_glucose_sensitivity_over_associated_reactions"])
    active["log10_max_flux"] = np.log10(active["max_associated_abs_flux_P0"])
    active["glucose_sensitivity_percentile"] = active[
        "max_abs_glucose_sensitivity_over_associated_reactions"].rank(
            pct=True, method="average")
    active["max_flux_percentile"] = active["max_associated_abs_flux_P0"].rank(
        pct=True, method="average")
    active["absolute_percentile_rank_gap"] = np.abs(
        active["glucose_sensitivity_percentile"] - active["max_flux_percentile"])
    per_gene = per_gene.merge(
        active[["gene", "glucose_sensitivity_percentile", "max_flux_percentile",
                "absolute_percentile_rank_gap"]], on="gene", how="left",
        validate="one_to_one")
    per_gene.to_csv(OUT_CSV, index=False, float_format="%.17g",
                    lineterminator="\n")

    max_abs_identity_error = float(np.max(np.abs(
        per_gene["kappa_mu_deposited"] -
        per_gene["kappa_mu_from_affine_K_and_sampled_schedule"])))
    max_abs_oxygen_coefficient = float(np.max(
        per_gene["max_abs_oxygen_sensitivity_over_associated_reactions"]))
    max_oxygen_schedule_contribution = float(np.max(
        per_gene["oxygen_schedule_contribution_upper_bound"]))
    rank_gap = active["absolute_percentile_rank_gap"]

    # Same-gene M3D response table; this remains a within-compendium,
    # retrospective gene-level association, not independent validation.
    m3d = pd.read_csv(M3D_PATH)
    m3d = m3d.merge(per_gene, left_on="gene_bnumber", right_on="gene",
                    how="inner", validate="one_to_one")
    if len(m3d) != 424:
        raise ValueError(f"Expected 424 matched M3D genes, found {len(m3d)}")
    m3d_positive = m3d.loc[m3d["kappa_mu_deposited"] > 0].copy()
    if len(m3d_positive) != 424:
        raise ValueError("The M3D comparison should use the 424 positive-score genes")
    m3d_response = "max_abs_4time"
    m3d_correlations = {}
    for label, column in [
        ("glucose_sensitivity", "max_abs_glucose_sensitivity_over_associated_reactions"),
        ("deposited_score", "kappa_mu_deposited"),
        ("maximum_flux_burden", "max_associated_abs_flux_P0"),
    ]:
        m3d_correlations[label] = correlation(
            np.log10(m3d_positive[column]), m3d_positive[m3d_response])

    # Existing GSE4706 evaluator outcomes are reused without any new model
    # fit. This comparison was not in the frozen evaluator specification.
    gse = pd.read_csv(GSE_PATH)
    gse = gse.merge(per_gene, on="gene", how="left", validate="many_to_one")
    gse_results: dict[str, object] = {}
    for timepoint, group in gse.groupby("timepoint_hours", sort=True):
        if group["gene"].nunique() != len(group):
            raise ValueError(f"Duplicate GSE rows at {timepoint} hours")
        outcome = "outcome_log1p_abs_mean_signed_log2fc"
        gse_results[str(int(timepoint))] = {
            "n_genes": int(len(group)),
            "array_replicate_counts": {
                str(int(k)): int(v)
                for k, v in group["n_array_replicates_used"].value_counts().sort_index().items()
            },
            "spearman_rho_with_outcome": {
                label: float(stats.spearmanr(group[column], group[outcome]).statistic)
                for label, column in [
                    ("glucose_sensitivity", "max_abs_glucose_sensitivity_over_associated_reactions"),
                    ("deposited_score", "kappa_mu_deposited"),
                    ("maximum_flux_burden", "max_associated_abs_flux_P0"),
                ]
            },
            "posthoc_note": (
                "Descriptive rank correlations only; GSE4706 was already used in the "
                "retrospective evaluator and this feature comparison was not pre-specified."
            ),
        }

    source_hashes = {str(path.relative_to(ROOT)): sha256(path) for path in required}
    report = {
        "status": "completed_retrospective_descriptive_posthoc",
        "design": {
            "question": (
                "Does the deposited P0 score equal the sampled schedule's input-velocity "
                "curvature applied to a fixed selected-flux Jacobian, and how do the "
                "resulting glucose-sensitivity ranks compare with maximum associated-flux burden?"
            ),
            "model": "iJO1366 from data/bigg_models/iJO1366.json",
            "jacobian": (
                "Archived arithmetic mean of eight Jacobians reconstructed from certified "
                "stage-3 corner triangles; the source analysis reports pairwise corner-Jacobian "
                "max L1 difference 4.27e-10 and locked-path max flux residual 2.18e-11."
            ),
            "gene_score": "Maximum over reactions associated with each gene; frozen 433-gene roster.",
            "biological_responses": "Existing V37 M3D table and completed GSE4706 evaluator outcomes; no new outcome fitting.",
            "posthoc": True,
        },
        "input_sha256": source_hashes,
        "schedule": {
            "glucose_uptake_capacity_anchors": glucose.tolist(),
            "oxygen_uptake_capacity_anchors": oxygen.tolist(),
            "n_samples": int(len(q)),
            "uniform_time_step": h,
            "max_abs_second_difference_glucose_input_per_h": float(A[0]),
            "max_abs_second_difference_oxygen_input_per_h": float(A[1]),
            "note": "The deposited P0 schedule's observed second-difference directions are not environmental random probes.",
        },
        "algebraic_score_replay": {
            "n_roster_genes": int(len(per_gene)),
            "n_nonzero_deposited_scores": int((per_gene["kappa_mu_deposited"] > 0).sum()),
            "n_zero_deposited_scores": int((per_gene["kappa_mu_deposited"] == 0).sum()),
            "max_abs_error_deposited_vs_K_schedule_replay": max_abs_identity_error,
            "max_abs_associated_oxygen_sensitivity": max_abs_oxygen_coefficient,
            "max_oxygen_schedule_contribution_upper_bound": max_oxygen_schedule_contribution,
            "interpretation": (
                "For this sampled P0 path, the score is numerically the glucose-sensitivity "
                "feature times the prescribed input-velocity change; this is an algebraic "
                "model/path identity, not a biological mechanism or crease-specific signal."
            ),
        },
        "positive_score_feature_comparison": {
            "denominator": "424/433 genes with nonzero deposited P0 score",
            "feature_correlations_on_log10_scale": {
                "glucose_sensitivity_vs_score": correlation(
                    active["log10_glucose_sensitivity"], active["log10_kappa_mu"]),
                "score_vs_maximum_flux_burden": correlation(
                    active["log10_kappa_mu"], active["log10_max_flux"]),
                "glucose_sensitivity_vs_maximum_flux_burden": correlation(
                    active["log10_glucose_sensitivity"], active["log10_max_flux"]),
            },
            "absolute_percentile_rank_gap_glucose_sensitivity_vs_flux_burden": {
                "median": float(rank_gap.median()),
                "p90": float(rank_gap.quantile(0.90)),
                "maximum": float(rank_gap.max()),
                "n_genes": int(len(rank_gap)),
            },
            "M3D_response_correlations": {
                "outcome": "max_abs_4time",
                "n_genes": int(len(m3d_positive)),
                "predictor_scale": "log10 predictor; outcome as deposited",
                "correlations": m3d_correlations,
                "limitation": "Gene rows share operons and response compilation; these are descriptive associations, not independent validation.",
            },
        },
        "GSE4706_outcome_correlations": gse_results,
        "per_gene_csv": str(OUT_CSV.relative_to(ROOT)),
        "limitations": [
            "The glucose-sensitivity feature is algebraically tied to the P0 score on this affine path, so it is not an independent predictor.",
            "The positive-score P0 genes show almost no sensitivity-versus-burden rank discordance; this panel has little leverage to distinguish those hypotheses.",
            "The M3D response is retrospective and shares the original compendium context; gene-level dependence is not removed by these correlations.",
            "GSE4706 is retrospective/post hoc, has no measured uptake trajectory for matching P0, and the separate evaluator's positive-screen gate failed.",
            "No flux-crease-specific biological prediction is testable on P0 because the audited reference path has no resolved selected-flux Jacobian change.",
            "This script does not fit new prediction models, perform raw-read processing, or certify a full optimal-set/environmental fan.",
        ],
    }
    OUT_JSON.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n",
                        encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "roster": report["algebraic_score_replay"],
        "rank_gap": report["positive_score_feature_comparison"][
            "absolute_percentile_rank_gap_glucose_sensitivity_vs_flux_burden"],
        "m3d": report["positive_score_feature_comparison"]["M3D_response_correlations"],
        "gse4706": report["GSE4706_outcome_correlations"],
        "output_json": str(OUT_JSON.relative_to(ROOT)),
        "output_csv": str(OUT_CSV.relative_to(ROOT)),
    }, indent=2))


if __name__ == "__main__":
    main()
