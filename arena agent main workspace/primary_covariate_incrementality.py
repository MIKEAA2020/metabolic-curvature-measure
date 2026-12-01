#!/usr/bin/env python3
"""Feasible covariate sensitivity for the primary locked kappa^mu association.

Reconstructs M3D exhaustion response from the verified processed matrix, joins
V6 scores and E22 gene-level topology/GPR counts, then fits nested OLS models.
Operon-cluster sandwich SEs are computed manually. These controls are limited
proxies; they do not cover flux burden, growth response, regulons, or pathways.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy import stats

R=Path(__file__).parent/'revision_reproducibility'; OUT=Path('/home/user')

def ols_cluster(y,X,groups):
    y=np.asarray(y,float); X=np.asarray(X,float); n,p=X.shape
    inv=np.linalg.pinv(X.T@X)
    beta=inv@(X.T@y)
    resid=y-X@beta
    uniq=pd.unique(groups); G=len(uniq)
    meat=np.zeros((p,p))
    for g in uniq:
        ix=np.asarray(groups)==g
        s=X[ix].T@resid[ix]
        meat+=np.outer(s,s)
    cov=inv@meat@inv*(G/(G-1))*((n-1)/(n-p))
    se=np.sqrt(np.maximum(np.diag(cov),0))
    df=G-1
    t=beta/se
    pv=2*stats.t.sf(np.abs(t),df)
    ci=np.column_stack([beta-stats.t.ppf(.975,df)*se,beta+stats.t.ppf(.975,df)*se])
    return beta,se,pv,ci,float(1-(resid@resid)/np.sum((y-y.mean())**2)),G

def main():
    base=R/'data/m3d/E_coli_v4_Build_6'
    expr=pd.read_csv(base/'E_coli_v4_Build_6_chips907probes4297.tab',sep='\t',index_col=0)
    psd=pd.read_csv(base/'E_coli_v4_Build_6.probe_set_descriptions',sep='\t')
    loc=dict(zip(psd.probe_set_name,psd.locus.astype(str)))
    expr.index=[loc.get(p,p) for p in expr.index]
    if expr.index.duplicated(keep=False).any():expr=expr.groupby(level=0).mean()
    refs=[f'WT_MOPS_glucose_r{i}' for i in range(1,6)]
    ref=expr[refs].mean(axis=1)
    times={'t135':[f'WT_MOPS_stationary_r{i}' for i in (1,2)],
           't330':[f'WT_MOPS_stationary2_r{i}' for i in (1,2)],
           't480':[f'WT_MOPS_stationary3_r{i}' for i in (1,2)],
           't720':[f'WT_MOPS_stationary4_r{i}' for i in (1,2)]}
    fc=pd.DataFrame({k:expr[v].mean(axis=1)-ref for k,v in times.items()})
    response=fc.abs().max(axis=1).rename('response')
    panel=pd.read_csv(R/'download/novelty_v15_reaction_sampling_e22.csv')
    v6=pd.read_csv(R/'download/deepseek_bridge/v6_layer_decision.csv')
    d=panel.merge(v6[['gene_bnumber','kappa_mu']],on='gene_bnumber',how='inner',validate='one_to_one').set_index('gene_bnumber')
    d['log10_kappa_mu']=np.log10(pd.to_numeric(d.kappa_mu,errors='coerce').replace(0,np.nan))
    d['log10_kappa_V_E22']=np.log10(pd.to_numeric(d.kappa_V_max,errors='coerce').replace(0,np.nan))
    d['baseline_expr']=ref
    d['response']=response
    d['log_active']=np.log1p(pd.to_numeric(d.n_reactions_active,errors='coerce'))
    d['log_total']=np.log1p(pd.to_numeric(d.n_reactions_total,errors='coerce'))
    gi=pd.read_csv(R/'data/precise/data/gene_info.csv',index_col=0)
    d['operon']=gi.operon.reindex(d.index).astype(str)
    d=d.replace([np.inf,-np.inf],np.nan).dropna(subset=['response','log10_kappa_mu','log10_kappa_V_E22','baseline_expr','log_active','log_total','dominant_gpr_class'])
    # Continuous covariates z-scored, category represented by dummy indicators.
    continuous=['baseline_expr','log_active','log_total','log10_kappa_mu','log10_kappa_V_E22']
    for c in continuous:d['z_'+c]=(d[c]-d[c].mean())/d[c].std(ddof=0)
    cat=pd.get_dummies(d.dominant_gpr_class.astype(str),prefix='gpr',drop_first=True,dtype=float)
    basecols=['const','z_baseline_expr','z_log_active','z_log_total',*cat.columns]
    d=pd.concat([d,cat],axis=1)
    specs={
      'baseline+active/total+GPR':basecols,
      'controls+locked_kappa_mu':basecols+['z_log10_kappa_mu'],
      'controls+old_kappa_V':basecols+['z_log10_kappa_V_E22'],
      'controls+both_metrics':basecols+['z_log10_kappa_mu','z_log10_kappa_V_E22'],
    }
    d['const']=1.0
    results={}
    for name,cols in specs.items():
      X=d[cols].astype(float).to_numpy(); y=d.response.to_numpy(float)
      beta,se,p,ci,r2,G=ols_cluster(y,X,d.operon.to_numpy())
      coef={c:{'beta_stdX':float(beta[j]),'cluster_se':float(se[j]),'p_nominal_cluster_t':float(p[j]),'ci95_cluster':[float(ci[j,0]),float(ci[j,1])]} for j,c in enumerate(cols)}
      results[name]={'n_genes':int(len(d)),'n_operons':G,'r_squared_in_sample':r2,'coefficients':coef}
    # Pairwise predictor rank/linear agreement and classical primary anchor.
    rp,pp=stats.pearsonr(d.log10_kappa_mu,d.log10_kappa_V_E22)
    rs,ps=stats.spearmanr(d.log10_kappa_mu,d.log10_kappa_V_E22)
    result={'title':'M3D primary association covariate/incrementality sensitivity',
      'method':'OLS on reconstructed M3D stationary max |log2FC|; z-scored continuous predictors; dominant GPR class indicators; operon-cluster sandwich covariance with finite-sample correction; not a held-out prediction test.',
      'n_genes':int(len(d)),'operons':int(d.operon.nunique()),
      'predictor_agreement':{'pearson_log_scores':[float(rp),float(pp)],'spearman_log_scores':[float(rs),float(ps)]},
      'models':results,
      'limitations':['E22 reaction counts and GPR class are coarse controls, not graph centrality, active flux, flux-change burden, growth response, or regulon membership.','Operon cluster-robust SEs do not account for dependence across operons/pathways/regulons.','In-sample R-squared changes are descriptive, not evidence of out-of-sample predictive incrementality.','M3D matrix is processed expression data; bootstrap and cluster assumptions remain model-dependent.']}
    (OUT/'primary_covariate_incrementality.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
