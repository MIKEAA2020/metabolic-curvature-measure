#!/usr/bin/env python3
"""Rebuild the manuscript's M3D baseline-expression covariate.

The bundled, compact probe-by-five-reference matrix is an exact subset of
M3D E. coli v4 Build 6, not a response/outcome table. Its provenance to the
full archive is documented in m3d_baseline_expression_audit.json. No network
access, full 112 MB archive, or GSE4706 data are needed to run this script.
"""
from __future__ import annotations
import hashlib, json
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PROBE_EXPR = HERE / 'm3d_baseline_probe_expression.tsv.gz'
EXPECTED_SHA256 = '14d244ded5cf24ed853e8bcb4d46bce39da874a63dcbefcfc442c2989d2923b5'
PROBE_MAP = HERE / 'E_coli_v4_Build_6.probe_set_descriptions'
SCORE = ROOT / 'kappa_mu_locked_P0.csv'
OUT = ROOT / 'm3d_baseline_expression.csv'
AUDIT = ROOT / 'm3d_baseline_expression_audit.json'
REF_COLS = [f'WT_MOPS_glucose_r{i}' for i in range(1, 6)]

sha = hashlib.sha256(PROBE_EXPR.read_bytes()).hexdigest()
if sha != EXPECTED_SHA256:
    raise RuntimeError(f'Bundled M3D reference matrix checksum mismatch: {sha}')
expr = pd.read_csv(PROBE_EXPR, sep='\t', index_col=0)
if expr.columns.tolist() != REF_COLS:
    raise RuntimeError(f'Expected exactly the five locked columns; got {expr.columns.tolist()}')

probe_map = pd.read_csv(PROBE_MAP, sep='\t', dtype=str)
required = {'probe_set_name', 'locus'}
if not required.issubset(probe_map.columns):
    raise RuntimeError(f'Probe annotation missing columns {required - set(probe_map.columns)}')
locus_of = dict(zip(probe_map['probe_set_name'], probe_map['locus'].astype(str)))
expr.index = [locus_of.get(str(probe), str(probe)) for probe in expr.index]
probe_counts = expr.groupby(level=0).size()
by_locus = expr.groupby(level=0).mean()
ref_level = by_locus[REF_COLS].mean(axis=1)
panel = pd.read_csv(SCORE)['gene'].astype(str).tolist()
rows = []
for gene in panel:
    value = ref_level.get(gene, float('nan'))
    rows.append({
        'gene': gene,
        'baseline_m3d_mops_glucose_mean_log2': float(value) if pd.notna(value) else None,
        'n_probes_after_locus_mapping': int(probe_counts.get(gene, 0)),
    })
out = pd.DataFrame(rows)
out.to_csv(OUT, index=False, float_format='%.17g')
report = {
    'purpose': 'predictor feature only; no GSE4706 response/outcome columns read',
    'source_archive': 'http://m3d.mssm.edu/norm/E_coli_v4_Build_6.tar.gz',
    'source_archive_sha256': 'e73088f7b9318dd592a9790683fa1255c0dfc38f7813ff2a744ee2dd73fa976e',
    'bundled_reference_matrix': PROBE_EXPR.name,
    'bundled_reference_matrix_sha256': sha,
    'public_repository_commit_for_probe_map': '9085e1c57ce50915765e42c989642e3331471c5c',
    'probe_map_sha256': hashlib.sha256(PROBE_MAP.read_bytes()).hexdigest(),
    'reference_experiment_metadata_file': 'm3d_baseline_reference_metadata.csv',
    'metadata_summary': 'WT_MOPS_glucose: aerobic, MG1655, log phase, 37 C, approximately 5.55 mM glucose; five replicate chips.',
    'reference_columns': REF_COLS,
    'matrix_probe_rows': int(expr.shape[0]),
    'panel_genes': len(panel),
    'panel_genes_with_baseline': int(out.baseline_m3d_mops_glucose_mean_log2.notna().sum()),
    'panel_genes_missing_baseline': out.loc[out.baseline_m3d_mops_glucose_mean_log2.isna(), 'gene'].tolist(),
    'feature_file': OUT.name,
    'feature_file_sha256': hashlib.sha256(OUT.read_bytes()).hexdigest(),
}
AUDIT.write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report, indent=2))
