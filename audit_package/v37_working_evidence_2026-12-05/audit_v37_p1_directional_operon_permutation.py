#!/usr/bin/env python3
"""Exploratory operon-level, flux-stratified permutation for signed P1 test."""
from pathlib import Path
import hashlib,json
import numpy as np,pandas as pd
from scipy import stats
ROOT=Path('/home/user');A=ROOT/'audit_package';IN=A/'V37_P1_SIGNED_DIRECTIONAL_PER_GENE.csv';N=50000;SEED=20261201
d=pd.read_csv(IN).replace([np.inf,-np.inf],np.nan).dropna(subset=['signed_response_anaerobic_minus_aerobic','directional_flux_delta_maxabs_signed','max_abs_path_flux'])
d=d[d.operon.notna() & (d.operon.astype(str)!='NA')].copy()
# Use one exchangeable unit per operon. Aggregate within operon before randomization.
g=d.groupby('operon',sort=True).agg(y=('signed_response_anaerobic_minus_aerobic','mean'),x=('directional_flux_delta_maxabs_signed','mean'),logmax=('max_abs_path_flux',lambda a:float(np.log10(a[a>0].mean())) if (a>0).any() else np.nan),n_genes=('gene','size')).dropna()
# Drop groups with nonpositive mean maxflux, if any.
g=g[np.isfinite(g.logmax)].copy();y=g.y.to_numpy(float);x=g.x.to_numpy(float);f=g.logmax.to_numpy(float);G=len(g)
X=np.column_stack([np.ones(G),f]);rx=x-X@np.linalg.lstsq(X,x,rcond=None)[0];ry=y-X@np.linalg.lstsq(X,y,rcond=None)[0]
r_obs=float(np.corrcoef(rx,ry)[0,1]);
# OLS slope for response ~ logmaxflux + directional predictor, with conventional summary only.
Z=np.column_stack([np.ones(G),f,x]);b=np.linalg.lstsq(Z,y,rcond=None)[0];res=y-Z@b;ss=float(res@res);inv=np.linalg.pinv(Z.T@Z);se=np.sqrt(np.diag(ss/(G-3)*inv));t_obs=float(b[-1]/se[-1]);p_ols=float(2*stats.t.sf(abs(t_obs),G-3))
rng=np.random.default_rng(SEED);sens={}
for q in [5,10,20]:
 # rank-based, approximately equal-sized strata of mean log max flux.
 bins=pd.qcut(pd.Series(f),q=q,labels=False,duplicates='drop').to_numpy();groups=[np.flatnonzero(bins==b) for b in np.unique(bins)];vals=np.empty(N,float)
 for i in range(N):
  perm=rx.copy()
  for ix in groups:
   if len(ix)>1:perm[ix]=rng.permutation(perm[ix])
  vals[i]=np.corrcoef(perm,ry)[0,1]
 p=(1+int(np.sum(np.abs(vals)>=abs(r_obs))))/(N+1)
 sens[str(q)]={'n_strata':len(groups),'stratum_sizes':[int(len(i)) for i in groups],'two_sided_permutation_p':float(p),'permutation_r_95pct':[float(np.quantile(vals,.025)),float(np.quantile(vals,.975))],'permutation_r_mean':float(vals.mean())}
out={'status':'Exploratory block-level permutation; one record per operon, predictor residuals permuted within log-max-flux strata. The directional rule is post-hoc and the test is not confirmatory.','input_file':str(IN.relative_to(ROOT)),'n_permutations':N,'seed':SEED,'n_genes_used':int(len(d)),'n_operon_units':int(G),'mean_genes_per_operon':float(g.n_genes.mean()),'operon_level_partial_correlation_signed_direction_given_logmaxflux':r_obs,'operon_level_OLS_beta':float(b[-1]),'operon_level_OLS_t':t_obs,'operon_level_OLS_p_nominal':p_ols,'flux_stratified_permutation_sensitivity':sens,'caveats':['The procedure aggregates within operons then permutes residualized direction scores across operons within flux strata; it assumes residual exchangeability between operons within strata.','It does not control regulon or other cross-operon dependence.','The score/response contrast and per-gene reaction selector were explored after looking at data; no family correction.','The same model/engine and M3D expression data are used; not independent validation.'],'input_sha256':hashlib.sha256(IN.read_bytes()).hexdigest()}
(A/'V37_P1_DIRECTIONAL_OPERON_PERMUTATION.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
