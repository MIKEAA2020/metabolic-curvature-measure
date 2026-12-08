#!/usr/bin/env python3
"""Reproduce descriptive overlap/influence diagnostics for the M3D result.

This does not manufacture independent clusters or an overlap-robust CI.
The combined regulon/iModulon membership graph is used to show whether a
component bootstrap is feasible; leave-one-group-out ranges are descriptive
influence checks only.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import pearsonr

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
INPUTS = {
    "locked_scores": ROOT / "download/deepseek_bridge/v6_layer_decision.csv",
    "m3d_outcomes": ROOT / "download/novelty_v20_e27_schmidt_replication.csv",
    "e24_response_check": ROOT / "download/novelty_v17_option_a_e24.csv",
    "trn": ROOT / "data/precise/data/TRN.csv",
    "imodulon_membership": ROOT / "data/precise/data/imodulon_gene_bnumbers.txt",
    "gene_info": ROOT / "data/precise/data/gene_info.csv",
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def pearson(x: np.ndarray, y: np.ndarray) -> float:
    if len(x) < 3 or np.std(x) == 0 or np.std(y) == 0:
        return float("nan")
    return float(pearsonr(x, y).statistic)


def leave_one_group_out(df: pd.DataFrame, groups: dict[str, set[str]],
                        threshold: int = 8) -> list[dict]:
    rows = []
    genes = df["gene_bnumber"].astype(str)
    x = df["log10_kappa_mu"].to_numpy(float)
    y = df["max_abs_4time"].to_numpy(float)
    for name, members in groups.items():
        targets = set(members) & set(genes)
        if len(targets) < threshold:
            continue
        keep = ~genes.isin(targets).to_numpy()
        rows.append({
            "group": str(name),
            "n_targets_in_panel": int(len(targets)),
            "n_remaining": int(keep.sum()),
            "pearson_r": pearson(x[keep], y[keep]),
        })
    rows.sort(key=lambda row: row["pearson_r"])
    for row in rows:
        row["delta_r_vs_full"] = row["pearson_r"] - pearson(x, y)
    return rows


def connected_components(genes: set[str], groups: list[set[str]]) -> Counter:
    parent = {gene: gene for gene in genes}

    def find(gene: str) -> str:
        while parent[gene] != gene:
            parent[gene] = parent[parent[gene]]
            gene = parent[gene]
        return gene

    def union(a: str, b: str) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    for members in groups:
        observed = sorted(set(members) & genes)
        for gene in observed[1:]:
            union(observed[0], gene)
    return Counter(find(gene) for gene in genes)


def main() -> None:
    missing = [str(path) for path in INPUTS.values() if not path.exists()]
    if missing:
        raise FileNotFoundError("Missing required inputs:\n" + "\n".join(missing))

    scores = pd.read_csv(INPUTS["locked_scores"], dtype={"gene_bnumber": str})
    outcomes = pd.read_csv(INPUTS["m3d_outcomes"], dtype={"gene_bnumber": str})
    e24 = pd.read_csv(INPUTS["e24_response_check"], dtype={"gene_bnumber": str})
    required = {"gene_bnumber", "kappa_mu"}
    if not required.issubset(scores.columns):
        raise ValueError(f"Score file missing columns: {required - set(scores.columns)}")
    if not {"gene_bnumber", "e24_m3d_exh_maxfc"}.issubset(outcomes.columns):
        raise ValueError("M3D outcome file lacks the locked exhaustion endpoint")
    if scores["gene_bnumber"].duplicated().any() or outcomes["gene_bnumber"].duplicated().any():
        raise ValueError("Duplicate gene identifiers in the locked score or outcome file")

    frame = scores[["gene_bnumber", "kappa_mu"]].merge(
        outcomes[["gene_bnumber", "e24_m3d_exh_maxfc"]],
        on="gene_bnumber", how="inner", validate="one_to_one")
    frame["kappa_mu"] = pd.to_numeric(frame["kappa_mu"], errors="coerce")
    frame["max_abs_4time"] = pd.to_numeric(
        frame["e24_m3d_exh_maxfc"], errors="coerce")
    frame = frame[(frame["kappa_mu"] > 0) & (frame["max_abs_4time"].notna())].copy()
    frame["log10_kappa_mu"] = np.log10(frame["kappa_mu"].to_numpy(float))
    frame = frame.sort_values("gene_bnumber").reset_index(drop=True)
    genes = set(frame["gene_bnumber"].astype(str))
    x = frame["log10_kappa_mu"].to_numpy(float)
    y = frame["max_abs_4time"].to_numpy(float)
    r_full = pearson(x, y)

    # Verify the reconstructed response against the independently stored E24
    # four-timepoint summary, without using rounded display values for r.
    time_cols = [
        "fc_m3d_stationary_135min", "fc_m3d_stationary_330min",
        "fc_m3d_stationary_480min", "fc_m3d_stationary_720min",
    ]
    absent = [column for column in time_cols if column not in e24.columns]
    if absent:
        raise ValueError(f"E24 response-check file missing columns: {absent}")
    rebuilt = e24[["gene_bnumber", *time_cols]].copy()
    rebuilt["rebuilt_max_abs_4time"] = rebuilt[time_cols].abs().max(axis=1)
    response_check = outcomes[["gene_bnumber", "e24_m3d_exh_maxfc"]].merge(
        rebuilt[["gene_bnumber", "rebuilt_max_abs_4time"]],
        on="gene_bnumber", how="inner", validate="one_to_one")
    response_check["abs_difference"] = (
        response_check["e24_m3d_exh_maxfc"]
        - response_check["rebuilt_max_abs_4time"]).abs()

    trn = pd.read_csv(INPUTS["trn"], dtype={"regulator": str, "gene_id": str})
    if not {"regulator", "gene_id"}.issubset(trn.columns):
        raise ValueError("TRN input must contain regulator and gene_id columns")
    regulons = {
        str(name): set(group["gene_id"].astype(str)) & genes
        for name, group in trn.groupby("regulator", sort=False)
    }

    imodulons: dict[str, set[str]] = {}
    lines = INPUTS["imodulon_membership"].read_text().splitlines()
    for line in lines[1:]:
        parts = [part.strip() for part in line.split(",") if part.strip()]
        if len(parts) > 1:
            imodulons[parts[0]] = set(parts[1:]) & genes

    regulator_leaveout = leave_one_group_out(frame, regulons, threshold=8)
    imodulon_leaveout = leave_one_group_out(frame, imodulons, threshold=8)
    graph = connected_components(
        genes, list(regulons.values()) + list(imodulons.values()))
    component_size_counts = Counter(graph.values())
    largest = max(graph.values())

    regulator_membership_count = Counter(
        gene for members in regulons.values() for gene in members)
    imodulon_membership_count = Counter(
        gene for members in imodulons.values() for gene in members)
    gene_info = pd.read_csv(INPUTS["gene_info"], index_col=0, dtype=str)
    operon_lookup = gene_info["operon"].astype(str).to_dict()
    operon_count = len({operon_lookup.get(gene, "") for gene in genes})

    commit = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, check=True,
        capture_output=True, text=True).stdout.strip()
    status = subprocess.run(
        ["git", "status", "--porcelain"], cwd=ROOT, check=True,
        capture_output=True, text=True).stdout
    report = {
        "title": "M3D regulon/iModulon overlap and influence diagnostics",
        "analysis_commit": commit,
        "analysis_script_sha256": sha256(Path(__file__).resolve()),
        "working_tree_dirty_at_run": bool(status.strip()),
        "n_genes": int(len(frame)),
        "primary_association": {
            "estimand": "gene-weighted Pearson correlation of log10(kappa_mu) with the M3D four-timepoint maximum absolute response",
            "n": int(len(frame)),
            "pearson_r": r_full,
            "gene_row_p_value": None,
            "gene_row_p_value_note": "Not computed/reported: gene rows are dependent and this audit does not supply a valid overlap-aware null.",
        },
        "operon_annotation": {
            "n_operons_in_panel": int(operon_count),
            "method_note": "Operon-only resampling is a sensitivity analysis and does not account for overlapping regulator/iModulon/pathway dependence.",
        },
        "regulon_annotation": {
            "n_regulators": int(len(regulons)),
            "n_genes_with_any_target_annotation": int(len(set().union(*regulons.values())) if regulons else 0),
            "n_genes_with_multiple_regulator_memberships": int(sum(n > 1 for n in regulator_membership_count.values())),
            "n_groups_in_leaveout_n_ge_8": int(len(regulator_leaveout)),
            "leave_one_group_out_r_min_max": [regulator_leaveout[0]["pearson_r"], regulator_leaveout[-1]["pearson_r"]] if regulator_leaveout else None,
            "lowest_r_group": regulator_leaveout[0] if regulator_leaveout else None,
            "highest_r_group": regulator_leaveout[-1] if regulator_leaveout else None,
        },
        "imodulon_annotation": {
            "n_imodulons": int(len(imodulons)),
            "n_genes_with_any_membership": int(len(set().union(*imodulons.values()) if imodulons else set())),
            "n_genes_with_multiple_imodulon_memberships": int(sum(n > 1 for n in imodulon_membership_count.values())),
            "n_groups_in_leaveout_n_ge_8": int(len(imodulon_leaveout)),
            "leave_one_group_out_r_min_max": [imodulon_leaveout[0]["pearson_r"], imodulon_leaveout[-1]["pearson_r"]] if imodulon_leaveout else None,
            "lowest_r_group": imodulon_leaveout[0] if imodulon_leaveout else None,
            "highest_r_group": imodulon_leaveout[-1] if imodulon_leaveout else None,
        },
        "overlap_component_diagnostic": {
            "annotation_sources": ["PRECISE TRN regulator-target edges", "PRECISE iModulon memberships"],
            "n_connected_components": int(len(graph)),
            "largest_component_n": int(largest),
            "largest_component_fraction": float(largest / len(frame)),
            "component_size_counts": {str(size): int(count) for size, count in sorted(component_size_counts.items())},
            "interpretation": "Overlapping memberships connect most genes into one component; a component bootstrap would have one dominant block and is not a credible basis for an overlap-robust population interval.",
        },
        "pathway_dependence": {
            "status": "not modeled",
            "reason": "The current annotation inputs do not provide a frozen multi-membership pathway map aligned to this gene panel.",
        },
        "response_reconstruction_check": {
            "n_matched": int(len(response_check)),
            "max_abs_difference": float(response_check["abs_difference"].max()),
            "mean_abs_difference": float(response_check["abs_difference"].mean()),
            "note": "The E27 outcome is used for the full-precision association; E24 CSV contrasts provide an independent response-construction check and may be rounded for display.",
        },
        "leave_one_group_out_threshold": {
            "n_panel_genes": 8,
            "status": "descriptive convenience threshold; not preregistered and not inferential",
        },
        "input_sha256": {name: sha256(path) for name, path in INPUTS.items()},
        "limitations": [
            "Leave-one-regulator/iModulon-out correlations are overlapping influence diagnostics, not independent-cluster inference.",
            "Operon-block intervals do not account for dependencies across regulons, iModulons, pathways, or shared network context.",
            "The annotation-overlap graph is a diagnostic, not a generative dependence model; it does not prove that every connected gene pair is statistically dependent.",
            "No overlap-robust confidence interval, cluster-level p-value, or causal effect is estimated.",
            "The result remains a descriptive, protocol-specific association in this M3D panel; no matched independent-cohort validation is available here.",
        ],
    }
    (HERE / "V37_M3D_ANNOTATION_DEPENDENCE_AUDIT.json").write_text(
        json.dumps(report, indent=2) + "\n")
    (HERE / "V37_M3D_RESPONSE_PER_GENE.csv").write_text(
        frame[["gene_bnumber", "kappa_mu", "log10_kappa_mu", "max_abs_4time"]]
        .to_csv(index=False))
    leaveout_rows = (
        [{"annotation_type": "regulon", **row} for row in regulator_leaveout]
        + [{"annotation_type": "iModulon", **row} for row in imodulon_leaveout]
    )
    (HERE / "V37_M3D_ANNOTATION_LEAVEOUT.csv").write_text(
        pd.DataFrame(leaveout_rows).to_csv(index=False))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
