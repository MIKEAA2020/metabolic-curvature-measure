#!/usr/bin/env python3
"""Fresh P2 (acetate-switch) path solve and limited incrementality check."""
from pathlib import Path
import importlib.machinery,importlib.util,hashlib,json
import numpy as np
import pandas as pd
from scipy import stats
from cobra.io import load_json_model
from cobra.util.solver import linear_reaction_coefficients
ROOT=Path('/home/user');A=ROOT/'audit_package';W=A/'p1p2_inputs/pinned_484a9fd';BASE=ROOT/'revision_reproducibility'
ENGINE=W/'lp_engine.py';SCRIPT=W/'v7_path_robustness.py';MODEL=BASE/'data/bigg_models/iJO1366.json'
E24=BASE/'download/novelty_v17_option_a_e24.csv';GENEINFO=BASE/'data/precise/data/gene_info.csv'
PINNED=W/'v7_P2_acetate_switch.csv'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
loader=importlib.machinery.SourceFileLoader('pinned_v7_lp_engine_p2',str(ENGINE));spec=importlib.util.spec_from_loader(loader.name,loader)
mod=importlib.util.module_from_spec(spec);loader.exec_module(mod);LPEngine=mod.LPEngine
model=load_json_model(str(MODEL));co=linear_reaction_coefficients(model);cb=np.zeros(len(model.reactions))
for r,c in co.items():cb[model.reactions.index(r)]=c
wg=np.random.default_rng(20240901).uniform(.5,1.5,len(model.reactions));eng=LPEngine(model,wg,cb);R=eng.R;bio_idx=eng.index[list(co.keys())[0].id]
i_glc,i_o2,i_ac=(eng.index['EX_glc__D_e'],eng.index['EX_o2_e'],eng.index['EX_ac_e'])
gene_rxns={}
for rxn in model.reactions:
 for gene in rxn.genes:gene_rxns.setdefault(gene.id,[]).append(eng.index[rxn.id])
e24=pd.read_csv(E24).set_index('gene_bnumber');panel=list(e24.index)
ag=[5.,4.2,3.4,2.7,2.,1.4,.8,0.];ao=[22.]*8;aa=[0.,2.,4.,5.5,7.,8.5,9.5,10.]
T=[]
for k in range(7):
 for j in range(8):
  f=j/8;T.append((ag[k]+f*(ag[k+1]-ag[k]),ao[k],aa[k]+f*(aa[k+1]-aa[k])))
T.append((ag[-1],ao[-1],aa[-1]));T=np.asarray(T,float)
Vs=[];mus=[];s2s=[]
for g,o,ac in T:
 lb=eng.lb0.copy();ub=eng.ub0.copy();lb[i_glc]=-g;lb[i_o2]=-o;lb[i_ac]=-ac
 res=eng.solve_lex(lb,ub,bio_idx)
 if res is None:raise RuntimeError(f'P2 LP infeasible at {(g,o,ac)}')
 v,mu,s2=res;Vs.append(v);mus.append(mu);s2s.append(s2)
V=np.asarray(Vs);mu=np.asarray(mus);s2=np.asarray(s2s);dt=1/(len(T)-1);D2=(V[2:]-2*V[1:-1]+V[:-2])/dt
kappa={};maxflux={};nrxns={}
for gene in panel:
 ix=gene_rxns.get(gene,[])
 if not ix:kappa[gene]=0.;maxflux[gene]=0.;nrxns[gene]=0
 else:kappa[gene]=float(np.max(np.abs(D2[:,ix])));maxflux[gene]=float(np.max(np.abs(V[:,ix])));nrxns[gene]=len(ix)
pin=pd.read_csv(PINNED).set_index('gene');response=e24.fc_m3d_acetate.abs().reindex(panel)
df=pd.DataFrame({'gene':panel,'kappa_mu':[kappa[g] for g in panel],'max_abs_flux':[maxflux[g] for g in panel],'n_rxns':[nrxns[g] for g in panel],'response_abs_M3D_acetate':response.values}).set_index('gene')
if set(pin.index)!=set(panel):raise RuntimeError('panel mismatch against pinned P2 score file')
df['pinned_kappa_mu']=pin.loc[df.index,'kappa_mu'];df['abs_diff_vs_pinned']=abs(df.kappa_mu-df.pinned_kappa_mu)
df['operon']=pd.read_csv(GENEINFO,index_col=0).operon.reindex(df.index).fillna('NA').astype(str)
df=df.replace([np.inf,-np.inf],np.nan).dropna(subset=['response_abs_M3D_acetate','kappa_mu','max_abs_flux'])
pos=df[(df.kappa_mu>0)&(df.max_abs_flux>0)].copy();y=pos.response_abs_M3D_acetate.to_numpy(float);x=np.log10(pos.kappa_mu.to_numpy(float));f=np.log10(pos.max_abs_flux.to_numpy(float))
X0=np.column_stack([np.ones(len(y)),f]);X1=np.column_stack([np.ones(len(y)),f,x]);b0=np.linalg.lstsq(X0,y,rcond=None)[0];b1=np.linalg.lstsq(X1,y,rcond=None)[0]
r0=y-X0@b0;r1=y-X1@b1;ss0=float(r0@r0);ss1=float(r1@r1);tss=float(((y-y.mean())**2).sum())
cov0=ss1/(len(y)-3)*np.linalg.inv(X1.T@X1);se=np.sqrt(np.diag(cov0));t=float(b1[-1]/se[-1]);p=float(2*stats.t.sf(abs(t),len(y)-3))
pr=stats.pearsonr(x-np.polyval(np.polyfit(f,x,1),f),y-np.polyval(np.polyfit(f,y,1),f))
ops=pd.unique(pos.operon);G=len(ops);inv=np.linalg.pinv(X1.T@X1);meat=np.zeros((3,3));resid=r1
for op in ops:
 mask=pos.operon.to_numpy()==op;s=X1[mask].T@resid[mask];meat+=np.outer(s,s)
ccov=inv@meat@inv*(G/(G-1))*((len(y)-1)/(len(y)-3));cse=np.sqrt(np.maximum(np.diag(ccov),0));ct=float(b1[-1]/cse[-1]);cp=float(2*stats.t.sf(abs(ct),G-1))
trans={}
for label,xx in [('log10_kappa',x),('raw_kappa',pos.kappa_mu.to_numpy(float)),('rank_kappa',stats.rankdata(pos.kappa_mu.to_numpy(float)))]:
 rr=stats.pearsonr(xx,y);trans[label]={'pearson_r':float(rr.statistic),'p_nominal':float(rr.pvalue)}
out={'status':'Fresh P2 solve from the pinned v7 path and exact pinned LP engine; response is the deposited M3D acetate-vs-glucose contrast. All inferential summaries are exploratory/nominal.',
 'source_commit':'484a9fdff051ecb4d8a3edb74c343a80d586b363','trajectory_anchors':{'glucose':ag,'oxygen':ao,'acetate':aa},'refine_per_segment':8,'n_grid_points':int(len(T)),'n_reactions':int(R),'n_panel_genes':int(len(panel)),'n_positive_kappa_genes':int(len(pos)),'max_abs_fresh_kappa_vs_pinned_v7':float(df.abs_diff_vs_pinned.max()),'median_abs_fresh_kappa_vs_pinned_v7':float(df.abs_diff_vs_pinned.median()),'response_column':'fc_m3d_acetate, absolute value','positive_subset_models':{'n':int(len(y)),'n_operons':int(G),'pearson_log_kappa_vs_response':float(stats.pearsonr(x,y).statistic),'spearman_kappa_vs_response':float(stats.spearmanr(pos.kappa_mu,y).statistic),'maxflux_only_R2':float(1-ss0/tss),'maxflux_plus_kappa_R2':float(1-ss1/tss),'delta_R2':float((ss0-ss1)/tss),'kappa_OLS_t':t,'kappa_OLS_p_nominal':p,'partial_r_logkappa_given_logmaxflux':float(pr.statistic),'partial_r_p_nominal':float(pr.pvalue),'operon_cluster_t':ct,'operon_cluster_p_t_Gminus1':cp},'transform_robustness':trans,'inputs_sha256':{str(p.relative_to(ROOT)):sha(p) for p in [MODEL,ENGINE,SCRIPT,E24,GENEINFO,PINNED]},'caveats':['P2 is outside the certified V6 domain for part of its range.','Fresh reproduction uses the same pinned model/engine, not an independent builder.','Nominal p-values are exploratory; no confirmatory multiplicity/dependence plan is set.','No causal or biological mechanism is implied.']}
(A/'V37_P2_FRESH_REPRODUCTION.json').write_text(json.dumps(out,indent=2)+'\n');df.to_csv(A/'V37_P2_FRESH_PER_GENE.csv',index_label='gene');np.savez_compressed(A/'V37_P2_FRESH_TRAJECTORY.npz',T=T,V=V,mu=mu,s2=s2,rid=np.asarray(eng.rxn_ids),w=wg)
print(json.dumps(out,indent=2))
