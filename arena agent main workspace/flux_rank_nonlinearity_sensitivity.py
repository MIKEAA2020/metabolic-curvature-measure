#!/usr/bin/env python3
"""Flexible in-sample controls for max-flux rank vs locked kappa_mu."""
from pathlib import Path
import json
import numpy as np,pandas as pd
from scipy import stats
ROOT=Path(__file__).resolve().parent
d=pd.read_csv(ROOT/'extended_empirical_controls_gene_table.csv',index_col=0)
cat=[c for c in d.columns if c.startswith('gpr_')]
base=['const','z_baseline_expr','z_log_active','z_log_total',*cat]
for c in ['log_max_abs_flux','log10_kappa_mu']:
 d['z_'+c]=(d[c]-d[c].mean())/d[c].std(ddof=0)
r=stats.rankdata(d.log_max_abs_flux,method='average')/(len(d)+1)
d['rank_max_flux']=(r-r.mean())/r.std(ddof=0)
# A low-dimensional polynomial sensitivity to functional-form choice.
leg=np.polynomial.legendre.legvander(2*r-1,4)[:,1:]
for i in range(4):d[f'leg{i+1}']=(leg[:,i]-leg[:,i].mean())/leg[:,i].std(ddof=0)

def fit(cols):
 y=d.response.to_numpy(float);X=d[cols].to_numpy(float);groups=d.operon.to_numpy();n,p=X.shape;inv=np.linalg.pinv(X.T@X);b=inv@X.T@y;res=y-X@b;u=pd.unique(groups);meat=np.zeros((p,p))
 for g in u:
  ix=groups==g;s=X[ix].T@res[ix];meat+=np.outer(s,s)
 cov=inv@meat@inv*(len(u)/(len(u)-1))*((n-1)/(n-p));se=np.sqrt(np.maximum(np.diag(cov),0));df=len(u)-1;pv=2*stats.t.sf(np.abs(b/se),df);crit=stats.t.ppf(.975,df);ci=np.c_[b-crit*se,b+crit*se]
 out={'r2_in_sample':float(1-res@res/np.sum((y-y.mean())**2)),'design_rank':int(np.linalg.matrix_rank(X)),'n_parameters':p}
 if 'z_log10_kappa_mu' in cols:
  j=cols.index('z_log10_kappa_mu');out['kappa_mu']={'beta_std':float(b[j]),'cluster_se':float(se[j]),'ci95':[float(ci[j,0]),float(ci[j,1])],'p_cluster_t_nominal':float(pv[j])}
 return out

models={'base_controls':fit(base),'base_plus_flux_rank':fit(base+['rank_max_flux']),'base_plus_flux_rank_plus_kappa':fit(base+['rank_max_flux','z_log10_kappa_mu']),
 'base_plus_rank_polynomial4':fit(base+[f'leg{i}' for i in range(1,5)]),'base_plus_rank_polynomial4_plus_kappa':fit(base+[f'leg{i}' for i in range(1,5)]+['z_log10_kappa_mu'])}
rank_result={'n_genes':len(d),'n_operon_blocks':int(d.operon.nunique()),'spearman_log_kappa_vs_log_maxflux':float(stats.spearmanr(d.log10_kappa_mu,d.log_max_abs_flux).statistic),'pearson_log_kappa_vs_log_maxflux':float(stats.pearsonr(d.log10_kappa_mu,d.log_max_abs_flux).statistic),'models':models,'warning':'All models are in-sample; the rank control is derived from the same LP trajectory and is not an independent biological measurement.'}
(ROOT/'flux_rank_nonlinearity_sensitivity.json').write_text(json.dumps(rank_result,indent=2)+'\n')
bins_res={}
rankraw=stats.rankdata(d.log_max_abs_flux,method='average')
for q in (4,5,8,10):
 bins=pd.qcut(rankraw,q=q,labels=False,duplicates='drop');B=pd.get_dummies(bins,prefix='flux_rankbin',drop_first=True,dtype=float);B.index=d.index;tmp=pd.concat([d,B],axis=1);c=base+list(B.columns)
 for add in (False,True):
  cc=c+(['z_log10_kappa_mu'] if add else []);y=tmp.response.to_numpy(float);X=tmp[cc].to_numpy(float);groups=tmp.operon.to_numpy();n,p=X.shape;iv=np.linalg.pinv(X.T@X);b=iv@X.T@y;res=y-X@b;u=pd.unique(groups);meat=np.zeros((p,p))
  for g in u:
   ix=groups==g;s=X[ix].T@res[ix];meat+=np.outer(s,s)
  cov=iv@meat@iv*(len(u)/(len(u)-1))*((n-1)/(n-p));se=np.sqrt(np.maximum(np.diag(cov),0));dfree=len(u)-1;pv=2*stats.t.sf(np.abs(b/se),dfree);crit=stats.t.ppf(.975,dfree);ci=np.c_[b-crit*se,b+crit*se];r2=float(1-res@res/np.sum((y-y.mean())**2))
  ent={'r2_in_sample':r2,'design_rank':int(np.linalg.matrix_rank(X)),'n_parameters':p}
  if add:
   j=cc.index('z_log10_kappa_mu');ent['kappa_mu']={'beta_std':float(b[j]),'cluster_se':float(se[j]),'ci95':[float(ci[j,0]),float(ci[j,1])],'p_cluster_t_nominal':float(pv[j])}
  bins_res[f'{q}_quantile_bins'+('_plus_kappa' if add else '')]=ent
(ROOT/'flux_burden_bins_sensitivity.json').write_text(json.dumps({'n_genes':len(d),'n_operon_blocks':int(d.operon.nunique()),'controls':'Baseline expression, reaction counts, GPR class, and piecewise-constant quantile bins of trajectory-derived max absolute flux. In-sample operon-cluster OLS sensitivity.','models':bins_res,'warning':'The bins are a flexible model-derived control, not independent biological validation.'},indent=2)+'\n')
print(json.dumps({'rank':rank_result,'bins':bins_res},indent=2))
