#!/usr/bin/env python3
"""Operon-cluster sensitivity for the locked kappa^mu transfer associations.

Two estimands are reported: (1) gene-weighted Pearson r with an operon
cluster bootstrap (resample operons, retain all genes in each sampled block);
(2) Pearson r across operon-level means (one observation per operon). Neither
handles dependence across operons caused by regulons/pathways; p-values are
nominal. This is a sensitivity analysis, not a complete dependence model.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy import stats

R=Path(__file__).parent/'revision_reproducibility'
OUT=Path('/home/user')
SEED=20261201
B=5000

def safe_r(x,y):
    if len(x)<4 or np.std(x)==0 or np.std(y)==0:return (np.nan,np.nan)
    return stats.pearsonr(x,y)

def run_arm(df, xcol, ycol, label, opcol='operon'):
    d=df[[xcol,ycol,opcol]].copy()
    for c in (xcol,ycol):d[c]=pd.to_numeric(d[c],errors='coerce')
    d=d.replace([np.inf,-np.inf],np.nan).dropna()
    d[opcol]=d[opcol].astype(str)
    # Missing annotation IDs remain independent single-gene blocks.
    bad=d[opcol].isin(['','nan','None','NA'])
    d.loc[bad,opcol]=['singleton_'+str(i) for i in d.index[bad]]
    x=d[xcol].to_numpy(float); y=d[ycol].to_numpy(float)
    r,p=safe_r(x,y)
    groups=[g.index.to_numpy() for _,g in d.groupby(opcol,sort=False)]
    idxmap={ix:i for i,ix in enumerate(d.index)}
    group_idx=[np.array([idxmap[ix] for ix in inds],int) for inds in groups]
    rng=np.random.default_rng(SEED)
    boot_gene=[]; boot_operon=[]
    # Each draw resamples operons, retaining every gene in each selected block.
    for _ in range(B):
        draws=rng.integers(0,len(group_idx),len(group_idx))
        ii=np.concatenate([group_idx[j] for j in draws])
        rb,_=safe_r(x[ii],y[ii])
        if np.isfinite(rb):boot_gene.append(rb)
        # one mean pair per resampled operon, equal weight per operon
        ix=np.asarray(draws,int)
        xb=np.array([x[group_idx[j]].mean() for j in ix])
        yb=np.array([y[group_idx[j]].mean() for j in ix])
        ro,_=safe_r(xb,yb)
        if np.isfinite(ro):boot_operon.append(ro)
    lo,hi=np.percentile(boot_gene,[2.5,97.5])
    opmean=d.groupby(opcol,sort=False)[[xcol,ycol]].mean()
    ro,po=safe_r(opmean[xcol].to_numpy(),opmean[ycol].to_numpy())
    olo,ohi=np.percentile(boot_operon,[2.5,97.5])
    return {'label':label,'n_genes':int(len(d)),'n_operons':int(len(groups)),
      'gene_weighted_r':float(r),'gene_weighted_p_nominal':float(p),
      'gene_weighted_operon_bootstrap_ci95':[float(lo),float(hi)],
      'operon_mean_r':float(ro),'operon_mean_p_nominal':float(po),
      'operon_mean_bootstrap_ci95':[float(olo),float(ohi)]}

def main():
    gi=pd.read_csv(R/'data/precise/data/gene_info.csv',index_col=0)
    operon=gi.operon.astype(str).to_dict()
    v6=pd.read_csv(R/'download/deepseek_bridge/v6_layer_decision.csv')
    v6['log10_kappa_mu']=np.log10(pd.to_numeric(v6.kappa_mu,errors='coerce').replace(0,np.nan))
    arms=[]
    e25=pd.read_csv(R/'download/novelty_v18_e25_platform_class.csv')
    e27=pd.read_csv(R/'download/novelty_v20_e27_schmidt_replication.csv')
    pre=pd.read_csv(R/'download/novelty_v17_option_a_e24.csv')
    e26=pd.read_csv(R/'download/novelty_v19_e26_protein_abundance.csv')
    e26['log10_paxdb_ppm']=np.log10(pd.to_numeric(e26.paxdb_ppm,errors='coerce').replace(0,np.nan))
    datasets=[
      ('M3D E24 stationary exhaustion, max |log2FC|',e27,'e24_m3d_exh_maxfc'),
      ('M3D carbon switch, max |log2FC|',e25,'array_switch_max'),
      ('M3D non-carbon stress, max |log2FC|',e25,'array_stress_max'),
      ('GSE64021 carbon starvation, max |log2FC|',e25,'seq_carbonstarve_max'),
      ('GSE64021 heat shock, max |log2FC|',e25,'seq_heatshock_max'),
      ('Schmidt S8 protein exhaustion, max |log2FC|',e27,'schmidt_prot_exh_maxfc'),
      ('PRECISE carbon switch, max |log2FC|',pre,'fc_prec_max_carbon_switch'),
      ('PaxDb baseline protein abundance, log10 ppm',e26,'log10_paxdb_ppm'),
      ('GSE64021 spectral-count protein response',e26,'gse_protein_maxfc'),
    ]
    for label,outcome,ycol in datasets:
        d=outcome.merge(v6[['gene_bnumber','log10_kappa_mu']],on='gene_bnumber',how='inner',validate='one_to_one')
        d['operon']=d.gene_bnumber.map(operon)
        arms.append(run_arm(d,'log10_kappa_mu',ycol,label))
    res={'title':'Operon-dependence sensitivity of locked kappa^mu associations',
      'source_commit':'9085e1c57ce50915765e42c989642e3331471c5c',
      'mapping':'operon groups from checked-in PRECISE gene_info.csv; genes without a mapped operon treated as singletons.',
      'method':f'{B} bootstrap draws; resample operons with replacement. Report gene-weighted r with block bootstrap CI and equal-weight operon-mean correlation with bootstrap CI.',
      'limitations':['Operons are an imperfect dependence block; genes across operons may share regulons/pathways.','Operon-level means change the estimand and discard within-operon variation.','All p-values nominal; this does not establish causal incrementality or equivalence.'],
      'arms':arms}
    (OUT/'operon_dependence_sensitivity.json').write_text(json.dumps(res,indent=2)+'\n')
    for a in arms:
      print(a['label'])
      print(' genes',a['n_genes'],'operons',a['n_operons'],'gene-r',round(a['gene_weighted_r'],4),'cluster-CI',a['gene_weighted_operon_bootstrap_ci95'],'operon-r',round(a['operon_mean_r'],4),'op-CI',a['operon_mean_bootstrap_ci95'])
if __name__=='__main__':main()
