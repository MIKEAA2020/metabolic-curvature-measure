#!/usr/bin/env python3
"""Freeze outcome-independent gene grouping and five-fold assignment for GSE4706."""
import hashlib, json
from pathlib import Path
import pandas as pd

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
PANEL=pd.read_csv(ROOT/'kappa_mu_locked_P0.csv')['gene'].astype(str).tolist()
INFO=pd.read_csv(HERE/'precise_gene_info.csv', index_col=0)
TRN=pd.read_csv(HERE/'precise_TRN.csv', index_col=0)
# Fold rule is fixed: SHA256 of UTF-8 operon label; first 8 hex digits mod 5.
# No response, score, or predictor values enter this assignment.
def fold_for(label):
    return int(hashlib.sha256(str(label).encode('utf-8')).hexdigest()[:8],16)%5
rows=[]
for gene in PANEL:
    if gene not in INFO.index:
        raise RuntimeError(f'Panel gene missing from frozen gene_info: {gene}')
    raw=INFO.loc[gene,'operon']
    operon=str(raw) if pd.notna(raw) and str(raw).strip() else f'SINGLETON:{gene}'
    rows.append({'gene':gene,'operon_group':operon,'outer_fold':fold_for(operon)})
groups=pd.DataFrame(rows)
if groups.gene.duplicated().any() or len(groups)!=433:
    raise RuntimeError('Unexpected panel duplicates or count')
# Keep regulator links in a separate edge table; regulators overlap and are not split groups.
links=TRN.loc[TRN.gene_id.isin(PANEL),['regulator','gene_id','effect']].copy()
links=links.rename(columns={'gene_id':'gene'}).drop_duplicates().sort_values(['gene','regulator','effect'])
groups.to_csv(ROOT/'frozen_gene_groups_folds.csv',index=False)
links.to_csv(ROOT/'frozen_regulon_edges.csv',index=False)
fold_sizes=groups.groupby('outer_fold').agg(genes=('gene','size'),operon_groups=('operon_group','nunique')).reset_index().to_dict('records')
operon_sizes=groups.groupby('operon_group').size()
report={
 'status':'frozen before score-outcome join; no GSE4706 outcome read',
 'panel_n':len(groups),
 'annotation_source':'public repository data/precise/data/{gene_info.csv,TRN.csv}',
 'repository_commit':'9085e1c57ce50915765e42c989642e3331471c5c',
 'gene_info_sha256':hashlib.sha256((HERE/'precise_gene_info.csv').read_bytes()).hexdigest(),
 'trn_sha256':hashlib.sha256((HERE/'precise_TRN.csv').read_bytes()).hexdigest(),
 'operon_annotation': 'gene_info.csv operon field; all 433 panel genes mapped; missing/blank values would become gene-specific singleton groups',
 'fold_assignment':'int(first 8 hex digits of SHA256(UTF-8 operon_group), 16) modulo 5; groups remain intact',
 'fold_sizes':fold_sizes,
 'unique_operon_groups':int(groups.operon_group.nunique()),
 'singleton_groups':int((operon_sizes==1).sum()),
 'max_operon_group_size':int(operon_sizes.max()),
 'regulon_sensitivity':'TRN.csv regulator-to-gene edges retained as overlapping memberships; not forced into a partition',
 'panel_genes_with_regulator_edge':int(links.gene.nunique()),
 'regulator_edge_count_panel':len(links),
 'regulator_count_panel':int(links.regulator.nunique()),
 'files':['frozen_gene_groups_folds.csv','frozen_regulon_edges.csv'],
}
(ROOT/'frozen_grouping_audit.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
