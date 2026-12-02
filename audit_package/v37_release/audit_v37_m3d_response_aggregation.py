#!/usr/bin/env python3
"""Audit the M3D max-over-time response outcome and simple alternatives.

Reconstructs four stationary time-point contrasts from the archived processed
M3D matrix; two replicates per time point and five glucose-reference chips.
This is a sensitivity analysis, not a replacement primary endpoint.
"""
from pathlib import Path
import hashlib,json
import numpy as np
import pandas as pd
from scipy import stats

HERE=Path(__file__).resolve().parent
REPO=HERE.parent if (HERE.parent/'revision_reproducibility').exists() else HERE.parent.parent
candidates=[REPO/'revision_reproducibility',REPO/'arena agent main workspace/revision_reproducibility',REPO]
ROOT=next((p for p in candidates if (p/'data/m3d/E_coli_v4_Build_6/E_coli_v4_Build_6_chips907probes4297.tab').exists()),None)
if ROOT is None:
    raise FileNotFoundError('Expected the hash-pinned M3D processed matrix under revision_reproducibility/ or the archived workspace path')
BASE=ROOT/'data/m3d/E_coli_v4_Build_6'
MATRIX=BASE/'E_coli_v4_Build_6_chips907probes4297.tab'
PROBES=BASE/'E_coli_v4_Build_6.probe_set_descriptions'
SCORES=ROOT/'download/deepseek_bridge/v6_layer_decision.csv'
OPERONS=ROOT/'data/precise/data/gene_info.csv'
OUT=HERE

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
expr=pd.read_csv(MATRIX,sep='\t',index_col=0)
psd=pd.read_csv(PROBES,sep='\t'); locus=dict(zip(psd.probe_set_name,psd.locus.astype(str)))
expr.index=[locus.get(p,p) for p in expr.index]
if expr.index.duplicated(keep=False).any():expr=expr.groupby(level=0).mean()
ref=[f'WT_MOPS_glucose_r{i}' for i in range(1,6)]
timepoints={'t135':[f'WT_MOPS_stationary_r{i}' for i in (1,2)],
            't330':[f'WT_MOPS_stationary2_r{i}' for i in (1,2)],
            't480':[f'WT_MOPS_stationary3_r{i}' for i in (1,2)],
            't720':[f'WT_MOPS_stationary4_r{i}' for i in (1,2)]}
required=ref+sum(timepoints.values(),[])
missing_columns=[c for c in required if c not in expr.columns]
if missing_columns:raise ValueError(f'missing required chips: {missing_columns}')
refmean=expr[ref].mean(axis=1)
contrasts=pd.DataFrame({k:expr[cols].mean(axis=1)-refmean for k,cols in timepoints.items()})
abs_con=contrasts.abs(); outcomes=pd.DataFrame({
 'max_abs_4time':abs_con.max(axis=1),
 'mean_abs_4time':abs_con.mean(axis=1),
 'median_abs_4time':abs_con.median(axis=1),
 'rms_abs_4time':np.sqrt((abs_con**2).mean(axis=1)),
 'signed_t720':contrasts['t720'],
},index=contrasts.index)
scores=pd.read_csv(SCORES).set_index('gene_bnumber'); score_all=pd.to_numeric(scores['kappa_mu'],errors='coerce')
score=score_all[score_all>0];x=np.log10(score)
operon=pd.read_csv(OPERONS,index_col=0)['operon']
# Preserve distinct singleton clusters for missing operon annotations.
grp={g:(str(operon.get(g)) if pd.notna(operon.get(g)) and str(operon.get(g)).strip() else f'__singleton_{g}') for g in x.index}
base=pd.concat([x.rename('log10_kappa_mu'),outcomes],axis=1).loc[x.index].dropna()
groups=np.array([grp[g] for g in base.index]);cluster_ids=np.unique(groups)
if len(base)!=424:raise ValueError(f'Expected 424 nonzero-score genes; found {len(base)}')

def assoc(a,b):
 r,p=stats.pearsonr(a,b);rho,ps=stats.spearmanr(a,b)
 return {'pearson_r':float(r),'pearson_p_nominal':float(p),'spearman_rho':float(rho),'spearman_p_nominal':float(ps)}
summary={k:assoc(base.log10_kappa_mu,base[k]) for k in outcomes.columns}
# Cluster bootstrap, sampling operon groups with replacement, retaining all rows
# in each drawn cluster (gene-weighted estimand).
rng=np.random.default_rng(20261202);B=5000;boot={k:[] for k in outcomes.columns}
idx_by_group={g:np.where(groups==g)[0] for g in cluster_ids}
for _ in range(B):
 draw=rng.choice(cluster_ids,size=len(cluster_ids),replace=True)
 ix=np.concatenate([idx_by_group[g] for g in draw])
 xx=base.log10_kappa_mu.to_numpy()[ix]
 if np.std(xx)==0:continue
 for k in outcomes.columns:
  yy=base[k].to_numpy()[ix]
  boot[k].append(float(stats.pearsonr(xx,yy).statistic))
for k in outcomes.columns:
 summary[k]['operon_cluster_bootstrap_95CI']=[float(np.quantile(boot[k],.025)),float(np.quantile(boot[k],.975))]
# Replicate/timepoint counts and per-gene variation across the four absolute contrasts.
abs_sd=abs_con.loc[base.index].std(axis=1,ddof=1)
summary_meta={
 'n_probe_set_descriptions':int(len(psd)),'n_expression_probe_sets_loaded':int(len(expr)),'n_loci_after_probe_collapse':int(len(expr)),
 'n_score_rows_total':int(score_all.notna().sum()),'n_score_genes_nonzero':int(len(base)),
 'n_reference_chips':len(ref),'n_replicates_per_timepoint':{k:len(v) for k,v in timepoints.items()},
 'available_timepoint_contrasts_per_gene_min':int(contrasts.loc[base.index].notna().sum(axis=1).min()),
 'available_timepoint_contrasts_per_gene_max':int(contrasts.loc[base.index].notna().sum(axis=1).max()),
 'n_operon_clusters':int(len(cluster_ids)),
 'abs_contrast_within_gene_sd_median':float(abs_sd.median()),
 'abs_contrast_within_gene_sd_q25_q75':[float(abs_sd.quantile(.25)),float(abs_sd.quantile(.75))],
 'max_minus_mean_abs_response_median':float((base.max_abs_4time-base.mean_abs_4time).median()),
 'max_to_mean_abs_response_ratio_median':float((base.max_abs_4time/base.mean_abs_4time.replace(0,np.nan)).median()),
 'same_gene_ordering_max_vs_mean_spearman':float(stats.spearmanr(base.max_abs_4time,base.mean_abs_4time).statistic),
 'same_gene_ordering_max_vs_median_spearman':float(stats.spearmanr(base.max_abs_4time,base.median_abs_4time).statistic),
}
# Verify the reconstructed max against the archived E27 response column.
e27=pd.read_csv(ROOT/'download/novelty_v20_e27_schmidt_replication.csv').set_index('gene_bnumber')
z=pd.concat([outcomes.max_abs_4time.rename('rebuilt'),e27.e24_m3d_exh_maxfc.rename('stored')],axis=1).dropna()
per_gene=base.copy()
per_gene.insert(0,'gene_bnumber',per_gene.index)
per_gene['operon_cluster']=[grp[g] for g in per_gene.index]
for col in contrasts.columns:
    per_gene[f'abs_{col}']=abs_con.loc[per_gene.index,col]
    per_gene[f'signed_{col}']=contrasts.loc[per_gene.index,col]
per_gene_path=OUT/'V37_M3D_RESPONSE_PER_GENE.csv'
per_gene.to_csv(per_gene_path,index=False)
report={
 'source_commit':'c796b8907a00f36f4e951e5ce749a48ad583b92a',
 'per_gene_table':{'path':per_gene_path.name,'sha256':sha(per_gene_path)},
 'method':'Probe-set-to-locus merge; mean duplicate probes per locus; five glucose-reference chips; four stationary timepoint contrasts, each averaged over two replicate chips before subtracting the same five-chip reference mean. Compare max absolute (published construction) with mean absolute, median absolute, RMS absolute across the four timepoints, and signed terminal t720 contrast.',
 'sample':summary_meta,
 'published_max_reconstruction':{'matched_genes':int(len(z)),'max_abs_difference':float((z.rebuilt-z.stored).abs().max()),'mean_abs_difference':float((z.rebuilt-z.stored).abs().mean())},
 'score_associations_on_same_424_nonzero_score_genes':summary,
 'input_sha256':{str(p.relative_to(ROOT)):sha(p) for p in [MATRIX,PROBES,SCORES,OPERONS,ROOT/'download/novelty_v20_e27_schmidt_replication.csv']},
 'interpretation':'All 424 score-positive genes have all four timepoint contrasts; each time point uses two chips and the reference uses five. The max-over-four endpoint is exactly reproducible. Mean/median/RMS absolute and signed terminal contrasts are exploratory alternative aggregations, not pre-registered confirmatory tests. Their associations should be read as construction sensitivity; the 5000-draw operon bootstrap quantifies cluster resampling for the gene-weighted correlation but does not remove dependence across larger regulatory/pathway structures.'
}
(OUT/'V37_M3D_RESPONSE_AGGREGATION_AUDIT.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
