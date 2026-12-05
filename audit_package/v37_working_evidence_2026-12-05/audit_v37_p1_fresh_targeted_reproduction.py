#!/usr/bin/env python3
"""Fresh P1 (oxygen-limitation) path solve and limited incrementality check.

Reimplements the pinned v7 P1 trajectory using its pinned LPEngine, then
reconstructs the exact matched M3D anaerobic-vs-aerobic response. Inference is
descriptive/ exploratory; no confirmatory family is defined here.
"""
from pathlib import Path
import importlib.machinery,importlib.util,hashlib,json,csv
import numpy as np
import pandas as pd
from scipy import stats
from cobra.io import load_json_model
from cobra.util.solver import linear_reaction_coefficients
ROOT=Path('/home/user');A=ROOT/'audit_package';W=A/'p1p2_inputs/pinned_484a9fd'
BASE=ROOT/'revision_reproducibility'
ENGINE=W/'lp_engine.py';SCRIPT=W/'v7_path_robustness.py'
MODEL=BASE/'data/bigg_models/iJO1366.json'
E24=BASE/'download/novelty_v17_option_a_e24.csv'
M3D=BASE/'data/m3d/E_coli_v4_Build_6'
EXPR=M3D/'E_coli_v4_Build_6_chips907probes4297.tab'
PSD=M3D/'E_coli_v4_Build_6.probe_set_descriptions'
GENEINFO=BASE/'data/precise/data/gene_info.csv'
PINNED=W/'v7_P1_oxygen_limitation.csv'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
loader=importlib.machinery.SourceFileLoader('pinned_v7_lp_engine',str(ENGINE));spec=importlib.util.spec_from_loader(loader.name,loader)
engmod=importlib.util.module_from_spec(spec);loader.exec_module(engmod);LPEngine=engmod.LPEngine
model=load_json_model(str(MODEL));co=linear_reaction_coefficients(model)
cb=np.zeros(len(model.reactions))
for r,c in co.items():cb[model.reactions.index(r)]=c
Wgt=np.random.default_rng(20240901).uniform(.5,1.5,len(model.reactions))
eng=LPEngine(model,Wgt,cb);R=eng.R;bio_idx=eng.index[list(co.keys())[0].id]
i_glc,i_o2,i_ac=(eng.index['EX_glc__D_e'],eng.index['EX_o2_e'],eng.index['EX_ac_e'])
gene_rxns={}
for rxn in model.reactions:
 for gene in rxn.genes:gene_rxns.setdefault(gene.id,[]).append(eng.index[rxn.id])
e24=pd.read_csv(E24).set_index('gene_bnumber')
panel=list(e24.index)
# Exact anchors / 8 subdivisions as in the pinned v7 script.
ag=[5.0]*8;ao=[22.,19.,16.,13.,10.,7.,4.,1.];aa=[0.]*8;T=[]
for k in range(7):
 for j in range(8):
  f=j/8;T.append((ag[k]+f*(ag[k+1]-ag[k]),ao[k]+f*(ao[k+1]-ao[k]),aa[k]+f*(aa[k+1]-aa[k])))
T.append((ag[-1],ao[-1],aa[-1]));T=np.asarray(T,float)
Vs=[];mus=[];s2s=[]
for g,o,ac in T:
 lb=eng.lb0.copy();ub=eng.ub0.copy();lb[i_glc]=-g;lb[i_o2]=-o;lb[i_ac]=-ac
 result=eng.solve_lex(lb,ub,bio_idx)
 if result is None:raise RuntimeError(f'P1 LP infeasible at {(g,o,ac)}')
 v,mu,s2=result;Vs.append(v);mus.append(mu);s2s.append(s2)
V=np.asarray(Vs);mu=np.asarray(mus);s2=np.asarray(s2s);dt=1/(len(T)-1)
D2=(V[2:]-2*V[1:-1]+V[:-2])/dt
kappa={};maxflux={};nrxns={}
for gene in panel:
 ix=gene_rxns.get(gene,[])
 if not ix:kappa[gene]=0.;maxflux[gene]=0.;nrxns[gene]=0
 else:kappa[gene]=float(np.max(np.abs(D2[:,ix])));maxflux[gene]=float(np.max(np.abs(V[:,ix])));nrxns[gene]=len(ix)
# Rebuild the source's matched M3D P1 response.
expr=pd.read_csv(EXPR,sep='\t',index_col=0);psd=pd.read_csv(PSD,sep='\t')
locus=dict(zip(psd.probe_set_name,psd.locus.astype(str)));expr.index=[locus.get(p,p) for p in expr.index]
if expr.index.duplicated(keep=False).any():expr=expr.groupby(level=0).mean()
ANA=[f'M9_WT_anaerobic_r{i}' for i in range(1,5)];AER=[f'M9_WT_r{i}' for i in range(1,4)]
missing=[c for c in ANA+AER if c not in expr.columns]
if missing:raise RuntimeError(f'missing required M3D samples: {missing}')
response=(expr[ANA].mean(axis=1)-expr[AER].mean(axis=1)).abs().reindex(panel)
ref=expr[[f'WT_MOPS_glucose_r{i}' for i in range(1,6)]].mean(axis=1).reindex(panel)
# Compare reconstructed per-gene kappa to the pinned V7 P1 output.
pin=pd.read_csv(PINNED).set_index('gene')
if set(pin.index)!=set(panel):raise RuntimeError('panel mismatch against pinned P1 score file')
df=pd.DataFrame({'gene':panel,'kappa_mu':[kappa[g] for g in panel],'max_abs_flux':[maxflux[g] for g in panel],'n_rxns':[nrxns[g] for g in panel],'response_abs_M9_anaerobic_vs_aerobic':response.values,'ref_level':ref.values}).set_index('gene')
df['pinned_kappa_mu']=pin.loc[df.index,'kappa_mu'];df['abs_diff_vs_pinned']=abs(df.kappa_mu-df.pinned_kappa_mu)
df['operon']=pd.read_csv(GENEINFO,index_col=0).operon.reindex(df.index).fillna('NA').astype(str)
# Primary quantities are calculated among positive-score rows; report both basic
# OLS increment and simple one-covariate partial correlation, not a claim of causality.
d=df.replace([np.inf,-np.inf],np.nan).dropna(subset=['response_abs_M9_anaerobic_vs_aerobic','kappa_mu','max_abs_flux','ref_level'])
positive=d[(d.kappa_mu>0)&(d.max_abs_flux>0)].copy()
y=positive.response_abs_M9_anaerobic_vs_aerobic.to_numpy(float)
x=np.log10(positive.kappa_mu.to_numpy(float));f=np.log10(positive.max_abs_flux.to_numpy(float));z=np.log1p(positive.ref_level.to_numpy(float))
# Nested OLS: response ~ log maxflux vs + log kappa_mu.
X0=np.column_stack([np.ones(len(y)),f]);X1=np.column_stack([np.ones(len(y)),f,x])
b0=np.linalg.lstsq(X0,y,rcond=None)[0];b1=np.linalg.lstsq(X1,y,rcond=None)[0]
r0=y-X0@b0;r1=y-X1@b1;ss0=float(r0@r0);ss1=float(r1@r1);tss=float(((y-y.mean())**2).sum())
full_cov=ss1/(len(y)-X1.shape[1])*np.linalg.inv(X1.T@X1);se=np.sqrt(np.diag(full_cov));t_k=float(b1[-1]/se[-1]);p_k=float(2*stats.t.sf(abs(t_k),len(y)-X1.shape[1]))
partial_r=stats.pearsonr(x-np.polyval(np.polyfit(f,x,1),f),y-np.polyval(np.polyfit(f,y,1),f))
# Operon-cluster sandwich for same nested model.
uniq=pd.unique(positive.operon);G=len(uniq);inv=np.linalg.pinv(X1.T@X1);resid=r1;meat=np.zeros((3,3))
for op in uniq:
 ix=(positive.operon.to_numpy()==op);s=X1[ix].T@resid[ix];meat+=np.outer(s,s)
cov=inv@meat@inv*(G/(G-1))*((len(y)-1)/(len(y)-3));secl=np.sqrt(np.maximum(np.diag(cov),0));tcl=float(b1[-1]/secl[-1]);pcl=float(2*stats.t.sf(abs(tcl),G-1))
# A small transparent transform robustness table.
transforms={}
for label,xx in [('log10_kappa',x),('raw_kappa',positive.kappa_mu.to_numpy(float)),('rank_kappa',stats.rankdata(positive.kappa_mu.to_numpy(float)) )]:
 rr=stats.pearsonr(xx,y)
 transforms[label]={'pearson_r':float(rr.statistic),'p_nominal':float(rr.pvalue)}
out={'status':'Fresh P1 solve from the pinned v7 path and exact pinned LP engine; matched response reconstructed from local processed M3D data. All inferential summaries are exploratory and unadjusted beyond stated controls.',
 'source_commit':'484a9fdff051ecb4d8a3edb74c343a80d586b363','trajectory_anchors':{'glucose':[5.0]*8,'oxygen':[22.,19.,16.,13.,10.,7.,4.,1.],'acetate':[0.]*8},'refine_per_segment':8,'n_grid_points':int(len(T)),'n_reactions':int(R),'n_panel_genes':int(len(panel)),'n_positive_kappa_genes':int(len(positive)),'max_abs_fresh_kappa_vs_pinned_v7':float(df.abs_diff_vs_pinned.max()),'median_abs_fresh_kappa_vs_pinned_v7':float(df.abs_diff_vs_pinned.median()),'response_samples':{'anaerobic':[f'M9_WT_anaerobic_r{i}' for i in range(1,5)],'aerobic':[f'M9_WT_r{i}' for i in range(1,4)]},'response_gene_rows':int(response.notna().sum()),'positive_subset_models':{'n':int(len(y)),'n_operons':int(G),'pearson_log_kappa_vs_abs_response':float(stats.pearsonr(x,y).statistic),'spearman_kappa_vs_abs_response':float(stats.spearmanr(positive.kappa_mu,y).statistic),'maxflux_only_R2':float(1-ss0/tss),'maxflux_plus_kappa_R2':float(1-ss1/tss),'delta_R2':float((ss0-ss1)/tss),'kappa_OLS_beta':float(b1[-1]),'kappa_OLS_t':t_k,'kappa_OLS_p_nominal':p_k,'partial_r_logkappa_given_logmaxflux':float(partial_r.statistic),'partial_r_p_nominal':float(partial_r.pvalue),'operon_cluster_t':tcl,'operon_cluster_p_t_Gminus1':pcl},'transform_robustness':transforms,
 'inputs_sha256':{str(p.relative_to(ROOT)):sha(p) for p in [MODEL,ENGINE,SCRIPT,E24,EXPR,PSD,GENEINFO,PINNED]},
 'caveats':['The P1 path is outside the certified V6 domain for most of its range.','The same model/LP engine is used; this is fresh reproduction, not independent model-builder validation.','Per-gene maximum-over-reactions is reused; p-values are nominal and no confirmatory multiplicity family or dependence-aware primary procedure was prespecified.','M3D response is a matched contrast but no growth covariate is available in these M3D samples.','No causal or biological mechanism is implied by this association.']}
outp=A/'V37_P1_FRESH_REPRODUCTION.json';outp.write_text(json.dumps(out,indent=2)+'\n')
df.to_csv(A/'V37_P1_FRESH_PER_GENE.csv',index_label='gene')
np.savez_compressed(A/'V37_P1_FRESH_TRAJECTORY.npz',T=T,V=V,mu=mu,s2=s2,rid=np.asarray(eng.rxn_ids),w=Wgt)
print(json.dumps(out,indent=2))
