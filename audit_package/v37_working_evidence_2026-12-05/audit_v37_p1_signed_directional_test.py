#!/usr/bin/env python3
"""Exploratory signed P1 flux-direction vs matched signed M3D contrast."""
from pathlib import Path
import hashlib,json
import numpy as np,pandas as pd
from scipy import stats
from cobra.io import load_json_model
ROOT=Path('/home/user');A=ROOT/'audit_package';BASE=ROOT/'revision_reproducibility'
MODEL=BASE/'data/bigg_models/iJO1366.json';E24=BASE/'download/novelty_v17_option_a_e24.csv'
EXPR=BASE/'data/m3d/E_coli_v4_Build_6/E_coli_v4_Build_6_chips907probes4297.tab'
PSD=BASE/'data/m3d/E_coli_v4_Build_6/E_coli_v4_Build_6.probe_set_descriptions'
GENEINFO=BASE/'data/precise/data/gene_info.csv';SCORE=A/'V37_P1_FRESH_PER_GENE.csv';TRAJ=A/'V37_P1_FRESH_TRAJECTORY.npz'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
# Rebuild signed matched contrast with exactly the sample groups used in P1 score rerun.
expr=pd.read_csv(EXPR,sep='\t',index_col=0);psd=pd.read_csv(PSD,sep='\t')
locus=dict(zip(psd.probe_set_name,psd.locus.astype(str)));expr.index=[locus.get(p,p) for p in expr.index]
if expr.index.duplicated(keep=False).any():expr=expr.groupby(level=0).mean()
ana=[f'M9_WT_anaerobic_r{i}' for i in range(1,5)];aer=[f'M9_WT_r{i}' for i in range(1,4)]
missing=[c for c in ana+aer if c not in expr.columns]
if missing:raise RuntimeError(f'missing M3D sample columns: {missing}')
signed=(expr[ana].mean(axis=1)-expr[aer].mean(axis=1))
# Read freshly reproduced selected P1 trajectory.
z=np.load(TRAJ,allow_pickle=True);V=z['V'];rid=[str(x) for x in z['rid']];dV=V[-1]-V[0]
model=load_json_model(str(MODEL));ridx={r:i for i,r in enumerate(rid)};gmap={}
for rxn in model.reactions:
 if rxn.id not in ridx:continue
 for gene in rxn.genes:gmap.setdefault(gene.id,[]).append(ridx[rxn.id])
df=pd.read_csv(SCORE).set_index('gene');panel=list(pd.read_csv(E24).gene_bnumber.astype(str));ginfo=pd.read_csv(GENEINFO,index_col=0)
rows=[]
for g in panel:
 ix=gmap.get(g,[]);vals=dV[ix] if ix else np.array([])
 if len(ix):
  k=int(np.argmax(np.abs(vals)));chosen=ix[k];pred=float(dV[chosen]);chosen_rid=rid[chosen];summed=float(np.sum(vals));mean=float(np.mean(vals));maxabs=float(np.max(np.abs(vals)))
 else:pred=summed=mean=maxabs=0.;chosen_rid='';maxabs=0.
 rows.append({'gene':g,'signed_response_anaerobic_minus_aerobic':float(signed.get(g,np.nan)),'n_associated_reactions':len(ix),'directional_flux_delta_maxabs_signed':pred,'selected_reaction':chosen_rid,'sum_signed_flux_delta':summed,'mean_signed_flux_delta':mean,'max_abs_endpoint_flux_delta':maxabs,'max_abs_path_flux':float(df.loc[g,'max_abs_flux']),'kappa_mu':float(df.loc[g,'kappa_mu']),'operon':str(ginfo.operon.get(g,'NA'))})
d=pd.DataFrame(rows).replace([np.inf,-np.inf],np.nan).dropna(subset=['signed_response_anaerobic_minus_aerobic'])
# Main matched panel summary, with clear direction aggregation definition.
dp=d[(d.kappa_mu>0)&(d.max_abs_path_flux>0)].copy()
y=dp.signed_response_anaerobic_minus_aerobic.to_numpy(float);f=np.log10(dp.max_abs_path_flux.to_numpy(float));x=dp.directional_flux_delta_maxabs_signed.to_numpy(float)
# Directional correlations and sign agreement.
pear=stats.pearsonr(x,y);spear=stats.spearmanr(x,y);mask=(x!=0)&(y!=0);same=int((np.sign(x[mask])==np.sign(y[mask])).sum());n_sign=int(mask.sum())
# OLS with log max-flux control, plus operon-cluster sandwich.
X=np.column_stack([np.ones(len(y)),f,x]);b=np.linalg.lstsq(X,y,rcond=None)[0];res=y-X@b;ss=float(res@res);inv=np.linalg.pinv(X.T@X);cov=ss/(len(y)-X.shape[1])*inv;se=np.sqrt(np.diag(cov));t=float(b[-1]/se[-1]);p=float(2*stats.t.sf(abs(t),len(y)-X.shape[1]))
ops=dp.operon.to_numpy();uniq=pd.unique(ops);G=len(uniq);meat=np.zeros((3,3))
for op in uniq:
 m=ops==op;s=X[m].T@res[m];meat+=np.outer(s,s)
ccov=inv@meat@inv*(G/(G-1))*((len(y)-1)/(len(y)-X.shape[1]));cse=np.sqrt(np.maximum(np.diag(ccov),0));ct=float(b[-1]/cse[-1]);cp=float(2*stats.t.sf(abs(ct),G-1))
# Sensitivity to gene-to-reaction aggregation; same matched subset.
alt={}
for name,col in [('sum_signed_flux_delta','sum_signed_flux_delta'),('mean_signed_flux_delta','mean_signed_flux_delta')]:
 rr=stats.pearsonr(dp[col],y);ssr=stats.spearmanr(dp[col],y);alt[name]={'pearson_r':float(rr.statistic),'p_nominal':float(rr.pvalue),'spearman_rho':float(ssr.statistic),'spearman_p_nominal':float(ssr.pvalue)}
# Positive-score population only is not prespecified for signed predictors; output all-panel diagnostics too.
allx=d.directional_flux_delta_maxabs_signed.to_numpy(float);ally=d.signed_response_anaerobic_minus_aerobic.to_numpy(float);allpear=stats.pearsonr(allx,ally)
out={'status':'Exploratory signed P1 test from freshly solved oxygen-limitation trajectory and reconstructed matched M3D response; no confirmatory inference or permutation family prespecified.','directional_flux_definition':'For each gene, identify its associated reaction with the largest absolute endpoint difference v(P1 low-O2 endpoint)-v(P1 high-O2 endpoint); use that reaction difference with its sign. Ties follow model reaction order. This mirrors max-over-reactions selection but is a post-hoc descriptive aggregation.','response_definition':'Mean of four M9_WT_anaerobic replicates minus mean of three M9_WT aerobic replicates after probe-to-locus mapping and duplicate-locus averaging.','n_panel_genes':int(len(d)),'n_positive_kappa_and_flux_genes':int(len(dp)),'n_operons':int(G),'positive_subset':{'pearson_signed_flux_delta_vs_signed_expression':float(pear.statistic),'pearson_p_nominal':float(pear.pvalue),'spearman_rho':float(spear.statistic),'spearman_p_nominal':float(spear.pvalue),'sign_concordance_n':n_sign,'sign_concordance_same':same,'sign_concordance_fraction':float(same/n_sign),'sign_concordance_binomial_p_nominal':float(stats.binomtest(same,n_sign,.5).pvalue),'OLS_beta_direction_control_log_maxflux':float(b[-1]),'OLS_t':t,'OLS_p_nominal':p,'operon_cluster_t':ct,'operon_cluster_p_t_Gminus1':cp,'aggregation_sensitivity':alt},'all_panel_pearson_signed_direction':{'r':float(allpear.statistic),'p_nominal':float(allpear.pvalue)},'caveats':['The signed gene-level predictor is a selected reaction maximum and may not represent a gene’s net pathway effect.','Gene/operon dependence, post-selection and multiple testing make these nominal p-values exploratory.','The same model/engine and matched M3D data are used; this is not independent validation.','No growth covariate is available in these M3D samples; association does not imply causality.'],'inputs_sha256':{str(p.relative_to(ROOT)):sha(p) for p in [MODEL,E24,EXPR,PSD,GENEINFO,SCORE,TRAJ]}}
d.to_csv(A/'V37_P1_SIGNED_DIRECTIONAL_PER_GENE.csv',index=False);(A/'V37_P1_SIGNED_DIRECTIONAL_TEST.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
