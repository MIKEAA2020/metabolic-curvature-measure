#!/usr/bin/env python3
"""Extend the primary M3D sensitivity with locked-trajectory flux/topology controls."""
from pathlib import Path
import json,sys
import numpy as np,pandas as pd,scipy.sparse as sp
from scipy import stats
from cobra.util.array import create_stoichiometric_matrix
import cobra
ROOT=Path(__file__).resolve().parent;R=ROOT/'revision_reproducibility';BASE=R/'download'

def ols_cluster(y,X,groups):
 y=np.asarray(y,float);X=np.asarray(X,float);n,p=X.shape;inv=np.linalg.pinv(X.T@X);b=inv@(X.T@y);res=y-X@b
 u=pd.unique(groups);meat=np.zeros((p,p))
 for g in u:
  ix=np.asarray(groups)==g;s=X[ix].T@res[ix];meat+=np.outer(s,s)
 cov=inv@meat@inv*(len(u)/(len(u)-1))*((n-1)/(n-p));se=np.sqrt(np.maximum(np.diag(cov),0));df=len(u)-1
 pv=2*stats.t.sf(np.abs(b/se),df);crit=stats.t.ppf(.975,df);ci=np.c_[b-crit*se,b+crit*se]
 r2=float(1-(res@res)/np.sum((y-y.mean())**2));return b,se,pv,ci,r2,len(u),int(np.linalg.matrix_rank(X))

# Processed M3D outcome reconstructed as in the verified primary analysis.
comp=R/'data/m3d/E_coli_v4_Build_6'
expr=pd.read_csv(comp/'E_coli_v4_Build_6_chips907probes4297.tab',sep='\t',index_col=0)
psd=pd.read_csv(comp/'E_coli_v4_Build_6.probe_set_descriptions',sep='\t');loc=dict(zip(psd.probe_set_name,psd.locus.astype(str)))
expr.index=[loc.get(x,x) for x in expr.index]
if expr.index.duplicated(keep=False).any():expr=expr.groupby(level=0).mean()
refnames=[f'WT_MOPS_glucose_r{i}' for i in range(1,6)];ref=expr[refnames].mean(axis=1)
times={'t135':[f'WT_MOPS_stationary_r{i}' for i in (1,2)],'t330':[f'WT_MOPS_stationary2_r{i}' for i in (1,2)],'t480':[f'WT_MOPS_stationary3_r{i}' for i in (1,2)],'t720':[f'WT_MOPS_stationary4_r{i}' for i in (1,2)]}
resp=pd.DataFrame({k:expr[v].mean(axis=1)-ref for k,v in times.items()}).abs().max(axis=1).rename('response')
# Locked/reconstructed solver trajectory and reaction-to-gene mappings.
traj=np.load(R/'download/deepseek_bridge_rebuilt/v6_locked_path_fluxes.npz');V=traj['fluxes'];rids=traj['reaction_ids'].astype(str).tolist()
model=cobra.io.load_json_model(str(R/'data/bigg_models/iJO1366.json'))
if [r.id for r in model.reactions]!=rids:raise RuntimeError('reaction order mismatch in solver trajectory')
ix={r:i for i,r in enumerate(rids)};grx={g.id:[ix[r.id] for r in g.reactions if r.id in ix] for g in model.genes}
absV=np.abs(V);dV=np.abs(np.diff(V,axis=0));tv=dV.sum(axis=0);stepmax=dV.max(axis=0);maxflux=absV.max(axis=0);meanflux=absV.mean(axis=0)
S=sp.csr_matrix(create_stoichiometric_matrix(model));Sb=S.copy();Sb.data=np.ones_like(Sb.data);shared=(Sb.T@Sb).tocsr();degree=np.diff(shared.indptr)-1
panel=pd.read_csv(BASE/'novelty_v15_reaction_sampling_e22.csv')
v6=pd.read_csv(BASE/'deepseek_bridge/v6_layer_decision.csv')
d=panel.merge(v6[['gene_bnumber','kappa_mu']],on='gene_bnumber',how='inner',validate='one_to_one').set_index('gene_bnumber')
d['response']=resp;d['baseline_expr']=ref
# Existing panel controls.
d['log_active']=np.log1p(pd.to_numeric(d.n_reactions_active,errors='coerce'));d['log_total']=np.log1p(pd.to_numeric(d.n_reactions_total,errors='coerce'))
d['log10_kappa_mu']=np.log10(pd.to_numeric(d.kappa_mu,errors='coerce').replace(0,np.nan))
d['log10_kappa_V_E22']=np.log10(pd.to_numeric(d.kappa_V_max,errors='coerce').replace(0,np.nan))
# New model-based gene-level controls from the 8x locked flux path and
# single-gene growth-deletion simulation at the reference uptake bounds.
ko=pd.read_csv(ROOT/'reference_growth_deletion_control.csv',index_col=0)
d['reference_growth_loss_fraction']=ko.growth_loss_fraction.reindex(d.index)
d['reference_essential']=ko['essential_at_1e-6'].reindex(d.index).astype(float)
features={k:[] for k in ['log_mean_abs_flux','log_max_abs_flux','log_mean_path_TV','log_max_path_TV','log_mean_step_flux','log_mean_rxn_degree','log_max_rxn_degree']}
for g in d.index:
 js=grx.get(g,[])
 if not js:
  vals=[0.0]*len(features)
 else:
  vals=[float(meanflux[js].mean()),float(maxflux[js].max()),float(tv[js].mean()),float(tv[js].max()),float(stepmax[js].mean()),float(degree[js].mean()),float(degree[js].max())]
 for k,v in zip(features,vals):features[k].append(np.log1p(max(0.,v)))
for k,v in features.items():d[k]=v
# Dependence blocks; complete cases align to primary sensitivity.
gi=pd.read_csv(R/'data/precise/data/gene_info.csv',index_col=0);d['operon']=gi.operon.reindex(d.index).astype(str)
d=d.replace([np.inf,-np.inf],np.nan).dropna(subset=['response','log10_kappa_mu','log10_kappa_V_E22','baseline_expr','log_active','log_total','dominant_gpr_class','operon','reference_growth_loss_fraction','reference_essential',*features.keys()])
# Scale numeric columns and encode the same GPR class adjustment as baseline script.
cont=['baseline_expr','log_active','log_total','log10_kappa_mu','log10_kappa_V_E22',*features.keys()]
for c in cont:d['z_'+c]=(d[c]-d[c].mean())/d[c].std(ddof=0)
d['z_reference_growth_loss']=(d.reference_growth_loss_fraction-d.reference_growth_loss_fraction.mean())/d.reference_growth_loss_fraction.std(ddof=0)
cat=pd.get_dummies(d.dominant_gpr_class.astype(str),prefix='gpr',drop_first=True,dtype=float);d=pd.concat([d,cat],axis=1);d['const']=1.0
basecols=['const','z_baseline_expr','z_log_active','z_log_total',*cat.columns]
structcols=['z_'+k for k in features]
specs={'base_controls':basecols,'base_plus_flux_burden':basecols+['z_log_mean_abs_flux','z_log_max_abs_flux'],
 'base_plus_flux_movement':basecols+['z_log_mean_path_TV','z_log_max_path_TV','z_log_mean_step_flux'],
 'base_plus_network_degree':basecols+['z_log_mean_rxn_degree','z_log_max_rxn_degree'],
 'base_plus_reference_KO_growth':basecols+['z_reference_growth_loss','reference_essential'],
 'base_plus_reference_KO_growth_loss_only':basecols+['z_reference_growth_loss'],
 'base_plus_all_new_controls':basecols+structcols, 'base_plus_all_new_and_growth_loss_only':basecols+structcols+['z_reference_growth_loss'],
 'base_plus_all_new_growth_loss_only_and_score':basecols+structcols+['z_reference_growth_loss','z_log10_kappa_mu'],
 'all_new_controls_plus_locked_score':basecols+structcols+['z_log10_kappa_mu'],
 'all_new_controls_plus_KO_growth':basecols+structcols+['z_reference_growth_loss','reference_essential'],
 'all_new_controls_plus_KO_growth_and_score':basecols+structcols+['z_reference_growth_loss','reference_essential','z_log10_kappa_mu'],
 'all_new_controls_plus_both_scores':basecols+structcols+['z_reference_growth_loss','reference_essential','z_log10_kappa_mu','z_log10_kappa_V_E22']}
models={}
for name,cols in specs.items():
 b,se,pv,ci,r2,G,nrank=ols_cluster(d.response,d[cols].astype(float),d.operon.to_numpy())
 models[name]={'n':len(d),'n_operon_blocks':G,'rank':nrank,'n_predictors':len(cols),'r2_in_sample':r2,'coefficients':{c:{'beta_std_or_raw':float(b[i]),'cluster_se':float(se[i]),'p_cluster_t_nominal':float(pv[i]),'ci95':[float(ci[i,0]),float(ci[i,1])]} for i,c in enumerate(cols)}}
# Pairwise associations and collinearity with kappa.
corr={}
for c in [*features.keys(),'reference_growth_loss_fraction','reference_essential']:
 a=d[c].to_numpy();b=d.log10_kappa_mu.to_numpy();corr[c]={'pearson_with_log10_kappa_mu':float(stats.pearsonr(a,b).statistic),'spearman_with_log10_kappa_mu':float(stats.spearmanr(a,b).statistic),'pearson_with_response':float(stats.pearsonr(a,d.response).statistic)}
result={'title':'Extended flux/topology controls for locked V6 score','method':'Processed M3D stationary max-|log2FC| response; same E22 active/total counts, GPR classes, baseline expression, and operon-cluster sandwich OLS as primary analysis. Added trajectory absolute-flux, flux-movement and reaction-network degree covariates. All are descriptive in-sample sensitivities, not held-out tests.','n_genes':len(d),'n_operons':int(d.operon.nunique()),'feature_definitions':{'mean_abs_flux':'mean |v_r(t)| over associated reactions and 57 sampled path points, then log1p','max_abs_flux':'maximum |v_r(t)| over associated reactions and path points, then log1p','mean_path_TV':'mean over associated reactions of sum_j |v_r(t[j+1])-v_r(t[j])|, then log1p','max_path_TV':'maximum per-reaction path total variation, then log1p','mean_step_flux':'mean over associated reactions of maximum adjacent-sample |flux difference|, then log1p','reaction_degree':'number of other reactions sharing at least one stoichiometric metabolite; gene mean/max, then log1p','reference_growth_loss':'fractional biomass-growth loss after an in-silico single-gene deletion at glucose uptake 5 and oxygen uptake 22; an essentiality indicator uses retained growth <1e-6'},'new_feature_correlations':corr,'models':models,'limitations':['Flux burden, reaction degree, and single-gene growth loss are model-derived controls, not independent biological measurements.','M3D matrix is processed data; no raw-read rebuild.','Operon-cluster covariance handles only the selected operon blocks and does not establish independence across pathways or regulons.','All R2 values are in-sample; no held-out validation.','Active flux and predicted growth loss depend on the selected model, solver, and gene-reaction rules.']}
(ROOT/'extended_empirical_controls.json').write_text(json.dumps(result,indent=2)+'\n');d.to_csv(ROOT/'extended_empirical_controls_gene_table.csv')
print(json.dumps({'n':len(d),'operons':int(d.operon.nunique()),'models':{k:{'r2':v['r2_in_sample'],'score_beta':v['coefficients'].get('z_log10_kappa_mu',{}).get('beta_std_or_raw'),'score_ci':v['coefficients'].get('z_log10_kappa_mu',{}).get('ci95')} for k,v in models.items()},'feature_correlations':corr},indent=2))
