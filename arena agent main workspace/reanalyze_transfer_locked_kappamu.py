#!/usr/bin/env python3
"""Reanalyse existing E25/E27 outcome tables with the V6-locked kappa^mu score.

This is a join/recalculation, not a raw-data regeneration. It leaves the
repository untouched. Outcomes are inherited from the checked-in E25/E27
per-gene CSVs; predictors are joined from the checked-in V6 locked-score CSV.
Pearson p-values and bootstrap CIs treat genes as exchangeable rows and are
explicitly NOT dependence-aware.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).parent/'revision_reproducibility'
OUT = Path('/home/user')
SEED = 20261201
N_BOOT = 20000


def summary(df, xcol, ycol, metric_name, outcome_name):
    d = df[[xcol, ycol]].apply(pd.to_numeric, errors='coerce').dropna()
    d = d[np.isfinite(d[xcol]) & np.isfinite(d[ycol])]
    n = len(d)
    x, y = d[xcol].to_numpy(float), d[ycol].to_numpy(float)
    if n < 4 or np.std(x) == 0 or np.std(y) == 0:
        return {'metric': metric_name, 'outcome': outcome_name, 'n': n,
                'pearson_r': None, 'pearson_p_nominal': None,
                'spearman_rho': None, 'spearman_p_nominal': None,
                'row_bootstrap_ci95': None}
    r, p = stats.pearsonr(x, y)
    rho, p_rho = stats.spearmanr(x, y)
    rng = np.random.default_rng(SEED)
    vals = []
    for _ in range(N_BOOT):
        idx = rng.integers(0, n, n)
        xb, yb = x[idx], y[idx]
        if xb.std() > 0 and yb.std() > 0:
            vals.append(np.corrcoef(xb, yb)[0, 1])
    lo, hi = np.percentile(vals, [2.5, 97.5])
    return {'metric': metric_name, 'outcome': outcome_name, 'n': n,
            'pearson_r': float(r), 'pearson_p_nominal': float(p),
            'spearman_rho': float(rho), 'spearman_p_nominal': float(p_rho),
            'row_bootstrap_ci95': [float(lo), float(hi)]}


def main():
    v6 = pd.read_csv(ROOT/'download/deepseek_bridge/v6_layer_decision.csv')
    v6 = v6[['gene_bnumber', 'kappa_mu']].drop_duplicates('gene_bnumber')
    if v6['gene_bnumber'].duplicated().any():
        raise ValueError('duplicate gene IDs in V6 predictor')
    if (pd.to_numeric(v6.kappa_mu, errors='coerce') < 0).any():
        raise ValueError('negative kappa_mu encountered')
    v6['log10_kappa_mu'] = np.log10(pd.to_numeric(v6.kappa_mu, errors='coerce').replace(0, np.nan))

    arms = []
    files = {}
    e25 = pd.read_csv(ROOT/'download/novelty_v18_e25_platform_class.csv')
    e25 = e25.merge(v6, on='gene_bnumber', how='inner', validate='one_to_one')
    e25['log10_kappa_V_E22'] = np.log10(pd.to_numeric(e25['kappa_V_max'], errors='coerce').replace(0, np.nan))
    e25_outcomes = {
      'M3D array switch glycerol (absolute response)': 'array_switch_glycerol',
      'M3D array switch acetate (absolute response)': 'array_switch_acetate',
      'M3D array switch proline (absolute response)': 'array_switch_proline',
      'M3D array switch MAX (absolute response)': 'array_switch_max',
      'M3D array stress heat shock (absolute response)': 'array_stress_heatShock',
      'M3D array stress acid shock (absolute response)': 'array_stress_acidShock',
      'M3D array stress ciprofloxacin (absolute response)': 'array_stress_cipro',
      'M3D array stress MAX (absolute response)': 'array_stress_max',
      'GSE64021 carbon starvation 1h (signed log2FC)': 'seq_carbonstarve_1h',
      'GSE64021 carbon starvation 2h (signed log2FC)': 'seq_carbonstarve_2h',
      'GSE64021 carbon starvation 4h (signed log2FC)': 'seq_carbonstarve_4h',
      'GSE64021 carbon starvation 6h (signed log2FC)': 'seq_carbonstarve_6h',
      'GSE64021 carbon starvation MAX (absolute response)': 'seq_carbonstarve_max',
      'GSE64021 carbon starvation MAX, PE libraries merged': 'seq_carbonstarve_max_PEmerged',
      'GSE64021 carbon starvation mean absolute response': 'seq_carbonstarve_mean',
      'GSE64021 phosphorus starvation MAX (absolute response)': 'seq_phosphorus_max',
      'GSE64021 heat shock MAX (absolute response)': 'seq_heatshock_max',
    }
    for label, col in e25_outcomes.items():
        for metric, xcol in [('V6 locked kappa_mu', 'log10_kappa_mu'),
                             ('historical E22 log10 kappa_V', 'log10_kappa_V_E22')]:
            if col in e25.columns:
                outcome_col = col
                if label.startswith('M3D array') and 'MAX' not in label:
                    outcome_col = f'__abs_{col}'
                    e25[outcome_col] = pd.to_numeric(e25[col], errors='coerce').abs()
                arms.append(summary(e25, xcol, outcome_col, metric, label))
    files['E25_rows'] = int(len(e25))
    files['E25_nonzero_mu'] = int(e25.log10_kappa_mu.notna().sum())
    e25[['gene_bnumber','kappa_V_max','log10_kappa_V_E22','kappa_mu','log10_kappa_mu',*e25_outcomes.values()]].to_csv(OUT/'e25_transfer_reanalysis_gene_table.csv', index=False)

    e27 = pd.read_csv(ROOT/'download/novelty_v20_e27_schmidt_replication.csv')
    e27 = e27.merge(v6, on='gene_bnumber', how='inner', validate='one_to_one')
    e27['log10_kappa_V_E22'] = np.log10(pd.to_numeric(e27['kappa_V_max'], errors='coerce').replace(0, np.nan))
    e27_outcomes = {
      'Schmidt S8 exhaustion protein MAX |log2FC|': 'schmidt_prot_exh_maxfc',
      'M3D transcript exhaustion MAX |log2FC| (matched proteins)': 'e24_m3d_exh_maxfc',
      'GSE64021 transcript starvation MAX |log2FC| (matched proteins)': 'e25_gse_trans_maxfc',
      'GSE64021 protein spectral-count MAX (matched proteins)': 'gse_protein_maxfc',
    }
    for label, col in e27_outcomes.items():
        if col not in e27.columns: continue
        for metric, xcol in [('V6 locked kappa_mu', 'log10_kappa_mu'),
                             ('historical E22 log10 kappa_V', 'log10_kappa_V_E22')]:
            arms.append(summary(e27, xcol, col, metric, label))
    files['E27_rows'] = int(len(e27))
    files['E27_nonzero_mu'] = int(e27.log10_kappa_mu.notna().sum())
    cols = ['gene_bnumber','kappa_V_max','log10_kappa_V_E22','kappa_mu','log10_kappa_mu',*e27_outcomes.values()]
    e27[cols].to_csv(OUT/'e27_transfer_reanalysis_gene_table.csv', index=False)

    result = {
      'title': 'E25/E27 outcome-table reanalysis with V6 locked kappa_mu',
      'source_commit': '9085e1c57ce50915765e42c989642e3331471c5c',
      'performed': '2026-12-01',
      'method': 'Join V6 locked predictor to deposited E25/E27 gene-level outcome tables; log10(kappa_mu); Pearson/Spearman and nominal analytic p-values; percentile bootstrap resampling genes as rows (20,000 draws, seed 20261201).',
      'limitations': ['Outcomes inherited from deposited artifacts; E25/E27 raw-processing scripts not rerun.', 'Bootstrap and nominal p-values treat genes as independent/exchangeable; no operon/regulon/pathway clustering.', 'E25 max-over-condition outcomes are descriptive transfer summaries and inherit selection over conditions.', 'No causal or equivalence interpretation.'],
      'join_counts': files,
      'arms': arms,
    }
    (OUT/'e25_e27_locked_kappamu_reanalysis.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))

if __name__ == '__main__':
    main()
