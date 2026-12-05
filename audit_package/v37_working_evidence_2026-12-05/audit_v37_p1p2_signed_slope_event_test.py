#!/usr/bin/env python3
"""P1/P2 signed slope-jump association at per-gene max-curvature event."""
from pathlib import Path
import hashlib,json
import numpy as np,pandas as pd
from scipy import stats
from cobra.io import load_json_model
ROOT=Path('/home/user');A=ROOT/'audit_package';BASE=ROOT/'revision_reproducibility'
MODEL=BASE/'data/bigg_models/iJO1366.json';E24=BASE/'download/novelty_v17_option_a_e24.csv';EXPR=BASE/'data/m3d/E_coli_v4_Build_6/E_coli_v4_Build_6_chips907probes4297.tab';PSD=BASE/'data/m3d/E_coli_v4_Build_6/E_coli_v4_Build_6.probe_set_descriptions';GI=BASE/'data/precise/data/gene_info.csv'

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
e=pd.read_csv(E24).set_index('gene_bnumber');expr=pd.read_csv(EXPR,sep='\t',index_col=0);psd=pd.read_csv(PSD,sep='\t');loc=dict(zip(psd.probe_set_name,psd.locus.astype(str)));expr.index=[loc.get(p,p) for p in expr.index]
if expr.index.duplicated(keep=False).any():expr=expr.groupby(level=0).mean()
ana=[f'M9_WT_anaerobic_r{i}' for i in range(1,5)];aer=[f'M9_WT_r{i}' for i in range(1,4)];resp1=expr[ana].mean(axis=1)-expr[aer].mean(axis=1);resp2=e.fc_m3d_acetate
model=load_json_model(str(MODEL));rxnids=[r.id for r in model.reactions];ridx={r:i for i,r in enumerate(rxnids)};g2r={}
for r in model.reactions:
 for g in r.genes:g2r.setdefault(g.id,[]).append(ridx[r.id])
gi=pd.read_csv(GI,index_col=0);rows={}
for path,resp in [('P1',resp1),('P2',resp2)]:
 z=np.load(A/f'V37_{path}_FRESH_TRAJECTORY.npz',allow_pickle=True);V=z['V'];dt=1/(len(V)-1);D2=(V[2:]-2*V[1:-1]+V[:-2])/dt
 rec=[]
 for g in e.index.astype(str):
  ix=g2r.get(g,[])
  if not ix:continue
  sub=D2[:,ix];flat=int(np.argmax(np.abs(sub)));st,kk=np.unravel_index(flat,sub.shape);rid=rxnids[ix[kk]]
  rec.append({'gene':g,'signed_response':float(resp.get(g,np.nan)),'signed_slope_jump':float(sub[st,kk]),'kappa_at_argmax':float(abs(sub[st,kk])),'reaction':rid,'stencil_center':int(st+1),'n_reactions':len(ix),'max_abs_path_flux':float(np.max(np.abs(V[:,ix]))),'operon':str(gi.operon.get(g,'NA'))})
 d=pd.DataFrame(rec).dropna(subset=['signed_response']);rows[path]=d
 y=d.signed_response.to_numpy(float);x=d.signed_slope_jump.to_numpy(float);r=stats.pearsonr(x,y);sr=stats.spearmanr(x,y);nz=(x!=0)&(y!=0);same=int((np.sign(x[nz])==np.sign(y[nz])).sum());n=int(nz.sum());tab=[[int(((x>0)&(y>0)).sum()),int(((x>0)&(y<0)).sum())],[int(((x<0)&(y>0)).sum()),int(((x<0)&(y<0)).sum())]];odds,fp=stats.fisher_exact(tab)
 def cluster_model(dd,control_maxflux):
  if control_maxflux:dd=dd[dd.max_abs_path_flux>0].copy()
  yy=dd.signed_response.to_numpy(float);xx=dd.signed_slope_jump.to_numpy(float)
  cols=[np.ones(len(dd))]
  if control_maxflux:cols.append(np.log10(dd.max_abs_path_flux.to_numpy(float)))
  cols.append(xx);XX=np.column_stack(cols);bb=np.linalg.lstsq(XX,yy,rcond=None)[0];rr=yy-XX@bb;iv=np.linalg.pinv(XX.T@XX);oo=dd.operon.to_numpy();uu=pd.unique(oo);mm=np.zeros_like(iv)
  for op in uu:
   mask=oo==op;ss=XX[mask].T@rr[mask];mm+=np.outer(ss,ss)
  cc=iv@mm@iv*(len(uu)/(len(uu)-1))*((len(yy)-1)/(len(yy)-XX.shape[1]));se0=np.sqrt(np.maximum(np.diag(cc),0));tt=float(bb[-1]/se0[-1]);pp=float(2*stats.t.sf(abs(tt),len(uu)-1))
  return {'beta':float(bb[-1]),'cluster_t':tt,'cluster_p_t_Gminus1':pp,'n_genes':int(len(yy)),'n_operons':int(len(uu))}
 cl_unadj=cluster_model(d,False);cl_adj=cluster_model(d,True);dstrong=d[d.kappa_at_argmax>1e-6].copy();cl_adj_strong=cluster_model(dstrong,True)
 event_counts={}
 for cutoff in [1e-12,1e-9,1e-6,1e-3]:
  event_counts[str(cutoff)]={'genes':int((d.kappa_at_argmax>cutoff).sum()),'stencils':int(d.loc[d.kappa_at_argmax>cutoff,'stencil_center'].nunique())}
 rows[path]={'n_genes':int(len(d)),'n_operons':int(d.operon.nunique()),'pearson_r':float(r.statistic),'pearson_p_nominal':float(r.pvalue),'spearman_rho':float(sr.statistic),'spearman_p_nominal':float(sr.pvalue),'sign_concordance':{'same':same,'n_nonzero':n,'fraction':float(same/n),'fisher_exact_p_nominal':float(fp),'odds_ratio':float(odds),'2x2':tab},'operon_cluster_model_unadjusted':cl_unadj,'operon_cluster_model_control_log_maxflux':cl_adj,'operon_cluster_model_control_log_maxflux_kappa_gt_1e-6':cl_adj_strong,'event_magnitude_threshold_sensitivity':event_counts,'per_gene':d}
# Save combined per-gene rows and compact JSON (strip embedded per-gene data first).
flat=[];summary={}
for p,val in rows.items():
 d=val.pop('per_gene');d.insert(0,'path',p);flat.append(d);summary[p]=val
inputs=[MODEL,E24,EXPR,PSD,GI,A/'V37_P1_FRESH_TRAJECTORY.npz',A/'V37_P2_FRESH_TRAJECTORY.npz']
out={'status':'Exploratory signed slope-jump test at the per-gene maximum |D2 flux| stencil; responses are matched signed P1 and P2 contrasts. This re-implements the Agent B directional event predictor, but is post hoc and not confirmatory.','definition':'For each gene, select its associated reaction and stencil with largest absolute signed second difference (equivalent to local slope jump) along that path; retain its sign. Compare against signed response. Ties follow model reaction/stencil order.','results':summary,'inputs_sha256':{str(p.relative_to(ROOT)):sha(p) for p in inputs},'caveats':['Argmax reaction/stencil is selected from the same data and is post hoc; weak-score and near-zero stencils can be noise.','The unadjusted Fisher/binomial and correlation p-values ignore dependence; operon-cluster regression is a basic dependence sensitivity only.','No predeclared primary directionality family or growth covariate; no mechanism/causality implied.','Same model/engine and M3D data; no independent validation.']}
(A/'V37_P1P2_SIGNED_SLOPE_EVENT_TEST.json').write_text(json.dumps(out,indent=2)+'\n');pd.concat(flat,ignore_index=True).to_csv(A/'V37_P1P2_SIGNED_SLOPE_EVENT_PER_GENE.csv',index=False);print(json.dumps(out,indent=2))
