#!/usr/bin/env python3
"""P1 kappa increment: reproduce max-flux-stratified permutation at gene/operon units."""
from pathlib import Path
import hashlib,json
import numpy as np,pandas as pd
from scipy import stats
ROOT=Path('/home/user');A=ROOT/'audit_package';IN=A/'V37_P1_FRESH_PER_GENE.csv';B=50000;SEED=3
def run(d,unit):
 d=d.replace([np.inf,-np.inf],np.nan).dropna(subset=['response_abs_M9_anaerobic_vs_aerobic','kappa_mu','max_abs_flux','operon'])
 d=d[(d.kappa_mu>0)&(d.max_abs_flux>0)].copy()
 if unit=='operon':
  d['lk']=np.log10(d.kappa_mu);d['lm']=np.log10(d.max_abs_flux)
  d=d.groupby('operon',as_index=False).agg(y=('response_abs_M9_anaerobic_vs_aerobic','mean'),x=('lk','mean'),z=('lm','mean'))
 else:d=d.assign(y=d.response_abs_M9_anaerobic_vs_aerobic,x=np.log10(d.kappa_mu),z=np.log10(d.max_abs_flux))
 x=d.x.to_numpy(float);y=d.y.to_numpy(float);z=d.z.to_numpy(float);n=len(d)
 rx=x-np.polyval(np.polyfit(z,x,1),z);ry=y-np.polyval(np.polyfit(z,y,1),z);obs=float(np.corrcoef(rx,ry)[0,1])
 dec=pd.qcut(pd.Series(z).rank(method='first'),10,labels=False).to_numpy();groups=[np.flatnonzero(dec==q) for q in np.unique(dec)]
 rng=np.random.default_rng(SEED);values=np.empty(B)
 for b in range(B):
  xp=x.copy()
  for ix in groups:xp[ix]=rng.permutation(xp[ix])
  rpx=xp-np.polyval(np.polyfit(z,xp,1),z)
  values[b]=np.corrcoef(rpx,ry)[0,1]
 ppos=(1+int((values>=obs).sum()))/(B+1);ptwo=(1+int((np.abs(values)>=abs(obs)).sum()))/(B+1)
 X0=np.column_stack([np.ones(n),z]);X1=np.column_stack([np.ones(n),z,x]);b0=np.linalg.lstsq(X0,y,rcond=None)[0];b1=np.linalg.lstsq(X1,y,rcond=None)[0]
 r0=y-X0@b0;r1=y-X1@b1;tss=float(((y-y.mean())**2).sum());delta=(float(r0@r0)-float(r1@r1))/tss
 return {'unit':unit,'n_units':n,'n_strata':len(groups),'stratum_sizes':[int(len(ix)) for ix in groups],'partial_r_logkappa_y_given_logmaxflux':obs,'permutation_p_one_sided_positive':float(ppos),'permutation_p_two_sided':float(ptwo),'permutation_r_quantiles':[float(v) for v in np.quantile(values,[.025,.5,.975])],'OLS_delta_R2':delta,'observed_permutation_replicates_ge':int((values>=obs).sum()),'observed_permutation_replicates_abs_ge':int((np.abs(values)>=abs(obs)).sum())}

df=pd.read_csv(IN)
out={'status':'Exploratory P1 max-flux-stratified permutation; runs both gene-level reproduction and operon-mean sensitivity. Not confirmatory.','n_permutations':B,'seed':SEED,'gene_level':run(df,'gene'),'operon_mean_sensitivity':run(df,'operon'),'method_note':'Within each unit, residualize log kappa against log(max absolute path flux), then permute log-kappa values within deciles of log max flux and recompute the partial correlation. The exact strata and response are recorded. At operon level the gene predictors and response are averaged before the same procedure.','caveats':['Gene-level permutation does not preserve within-operon dependence; operon aggregation is a sensitivity rather than a definitive dependence model.','The randomization assumes exchangeability within flux strata and does not preserve regulon-level dependence.','The primary estimand and one-/two-sided family were not prespecified; results remain exploratory.','No growth covariate; the M3D response is not causal evidence.'],'input_sha256':hashlib.sha256(IN.read_bytes()).hexdigest()}
(A/'V37_P1_INCREMENT_STRATIFIED_PERMUTATION.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
