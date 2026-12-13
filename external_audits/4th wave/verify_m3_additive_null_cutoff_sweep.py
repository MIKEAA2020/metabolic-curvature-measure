#!/usr/bin/env python3
"""Recompute the sampled M3 additive-vector null over threshold cutoffs.

This analysis uses only deposited single-KO flux vectors and the selected
pair panel; it does not re-solve double knockouts and cannot recover the
vector nonadditivity z = v_ij - v_i - v_j + v_0. Results are exploratory,
threshold-sensitive, and not an exhaustive genetic interaction study.
"""
import csv
import json
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "download" / "m1_m3"
OUT = Path(__file__).with_name("M3_ADDITIVE_NULL_CUTOFF_SWEEP_2026-12-07.json")
CUTOFFS = (0.0, 1e-7, 5e-7, 1e-6, 2e-6, 1e-5)
NEAR_TOL = 1e-7


def q_threshold(d, cutoff):
    d = np.asarray(d, dtype=np.float64)
    mask = np.abs(d) > cutoff
    return float(np.dot(d[mask], d[mask]))


def rho(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    if ok.sum() < 3 or np.ptp(x[ok]) == 0 or np.ptp(y[ok]) == 0:
        return None
    val = float(spearmanr(x[ok], y[ok]).statistic)
    return val if np.isfinite(val) else None


def main():
    z = np.load(DATA / "m3_singles.npz", allow_pickle=True)
    gene_ids = [str(x) for x in z["gene_ids"]]
    gene_index = {g: i for i, g in enumerate(gene_ids)}
    v0 = np.asarray(np.load(DATA / "m1_wt_reference.npy"), dtype=np.float64)
    vko = z["v_ko"]  # deposited as float32
    with (DATA / "m3_pairs.csv").open(newline="") as fh:
        pairs = list(csv.DictReader(fh))

    rows = []
    coordinate_counts = {cut: 0 for cut in CUTOFFS}
    n_coords = 0
    eps_observed, jdr, jsupport, sl = [], [], [], []
    single_kappa_recon_errors = []

    for row in pairs:
        i, j = gene_index[row["g1"]], gene_index[row["g2"]]
        x = np.asarray(vko[i], dtype=np.float64) - v0
        y = np.asarray(vko[j], dtype=np.float64) - v0
        additive = x + y
        try:
            eps_observed.append(float(row["eps_add"]))
            jdr.append(float(row["J_dR"]))
            jsupport.append(float(row["J_support"]))
            sl.append(row["SL"].strip().lower() == "true")
            stored_ki, stored_kj = float(row["kappa_i"]), float(row["kappa_j"])
        except (KeyError, ValueError):
            raise ValueError("unexpected/non-numeric M3 pair row")
        qxi, qyj = q_threshold(x, 1e-6), q_threshold(y, 1e-6)
        single_kappa_recon_errors.extend((
            abs(qxi - stored_ki) / max(1.0, abs(stored_ki)),
            abs(qyj - stored_kj) / max(1.0, abs(stored_kj)),
        ))
        rows.append((row, x, y, additive))
        n_coords += additive.size
        for cut in CUTOFFS:
            coordinate_counts[cut] += int(
                np.count_nonzero(np.abs(np.abs(additive) - cut) < NEAR_TOL)
            )

    eps_observed = np.asarray(eps_observed, dtype=np.float64)
    jdr = np.asarray(jdr, dtype=np.float64)
    jsupport = np.asarray(jsupport, dtype=np.float64)
    sl = np.asarray(sl, dtype=bool)

    result = {
        "title": "M3 thresholded additive-vector null cutoff sweep",
        "date": "2026-12-07",
        "source_files": [
            "download/m1_m3/m3_singles.npz",
            "download/m1_m3/m3_pairs.csv",
            "download/m1_m3/m1_wt_reference.npy",
        ],
        "n_pair_rows": len(rows),
        "n_synthetic_lethal": int(sl.sum()),
        "pair_design": "stratified/targeted sampled panel; not exhaustive",
        "scoring_definition": "Q_t(d)=sum_{r: |d_r|>t} d_r^2",
        "observed_epsilon": "deposited eps_add at the engine cutoff 1e-6",
        "additive_null": "Q_t(x+y)-Q_t(x)-Q_t(y), x=v_i-v_0, y=v_j-v_0; all three Q_t terms are recomputed from the deposited single-KO vectors at each cutoff",
        "singleton_terms_by_cutoff": "Q_t(x) and Q_t(y) are recomputed for every cutoff; stored kappa_i/kappa_j are used only for the separate reconstruction check at the engine cutoff 1e-6",
        "observed_null_comparison": "eps_add remains the deposited primary-cutoff (1e-6) double-KO scalar; its comparison with nulls at other cutoffs is a cutoff-sensitivity diagnostic, not a same-cutoff residual",
        "vector_storage_note": "single-KO v_ko rows are stored as float32; deposited pair eps_add and kappa_i/kappa_j are retained from the original solve",
        "single_kappa_reconstruction_relative_error": {
            "n_pair_row_terms": len(single_kappa_recon_errors),
            "normalization": "absolute difference divided by max(1, |stored kappa|)",
            "median": float(np.median(single_kappa_recon_errors)),
            "maximum": float(np.max(single_kappa_recon_errors)),
            "note": "two singleton terms per selected pair row; repeated genes follow pair-panel multiplicity",
        },
        "nonadditivity_limit": "double-KO flux vectors were not deposited, so z=v_ij-v_i-v_j+v_0 and ||z|| cannot be reconstructed from these files",
        "cutoff_coordinate_neighborhood": {
            "absolute_tolerance": NEAR_TOL,
            "coordinate_count": n_coords,
            "counts_by_cutoff": {str(k): v for k, v in coordinate_counts.items()},
        },
        "results": [],
        "scope_warning": "Exploratory description only; cutoff-sensitive, selected panel, and not a test of causal or selector-independent metabolic rerouting.",
    }

    for cut in CUTOFFS:
        null = np.empty(len(rows), dtype=np.float64)
        for k, (row, x, y, additive) in enumerate(rows):
            null[k] = (q_threshold(additive, cut)
                       - q_threshold(x, cut)
                       - q_threshold(y, cut))
        residual = eps_observed - null
        result["results"].append({
            "cutoff": cut,
            "spearman_abs_null_vs_J_dR": rho(np.abs(null), jdr),
            "spearman_abs_null_vs_abs_observed_epsilon": rho(np.abs(null), np.abs(eps_observed)),
            "spearman_abs_residual_vs_J_dR": rho(np.abs(residual), jdr),
            "spearman_abs_null_vs_J_support": rho(np.abs(null), jsupport),
            "spearman_abs_residual_vs_J_support": rho(np.abs(residual), jsupport),
            "nonzero_abs_null_count": int(np.count_nonzero(np.abs(null) > 0)),
            "null_median_abs": float(np.median(np.abs(null))),
            "null_q95_abs": float(np.quantile(np.abs(null), 0.95)),
        })

    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    print(f"WROTE {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
