#!/usr/bin/env python3
"""Pre-specified geometry/parameterization stress tests for locked V6 score.

Alternatives: (1) same polyline sampled uniformly in dimensionless normalized
uptake-space arclength, (2) endpoint chord, (3) rounded same-endpoint polyline
with quadratic corner fillets, sampled in normalized arclength. Uses same 57
points, seeded lex selector, reaction-to-gene map, and M3D outcome.
"""
from pathlib import Path
import json,sys,time
import numpy as np,pandas as pd,cobra
from scipy import stats
from cobra.util.solver import linear_reaction_coefficients
ROOT=Path(__file__).resolve().parent;BASE=ROOT/'revision_reproducibility';DL=BASE/'download';OUT=ROOT
sys.path.insert(0,str(BASE/'scripts'))
from lp_engine import LPEngine
T0=time.time();N=57
# Dimensionless uptake coordinates: one unit spans the full reference range
# in that nutrient; this prevents oxygen's larger numeric range dominating arc length.
Q=np.array([[5.,22.],[4.2,18.5],[3.4,15.],[2.7,12.],[2.,9.],[1.5,7.],[1.2,5.5],[1.,5.]])
SCALE=np.array([1/4,1/17]);ORIGIN=np.array([1.,5.])
Z=(Q-ORIGIN)*SCALE

def resample_polyline(P,n=N):
 P=np.asarray(P,float);d=np.linalg.norm(np.diff(P,axis=0),axis=1);cum=np.r_[0,np.cumsum(d)];ss=np.linspace(0,cum[-1],n);out=[]
 for s in ss:
  j=min(np.searchsorted(cum,s,side='right')-1,len(d)-1);j=max(j,0);f=0 if d[j]==0 else (s-cum[j])/d[j];out.append((1-f)*P[j]+f*P[j+1])
 return np.asarray(out)

def rounded_curve(P,trim_fraction=.12,n=N):
 P=np.asarray(P,float);dense=[P[0].copy()];cur=P[0].copy();ncurve=160;nline=40
 for j in range(1,len(P)-1):
  prev,p,nxt=P[j-1],P[j],P[j+1];a=p-prev;b=nxt-p;la=np.linalg.norm(a);lb=np.linalg.norm(b);cross=a[0]*b[1]-a[1]*b[0]
  if la==0 or lb==0 or abs(cross)<1e-12:
   for f in np.linspace(1/nline,1,nline):dense.append((1-f)*cur+f*p)
   cur=p.copy();continue
  h=trim_fraction*min(la,lb);entry=p-h*a/la;exit=p+h*b/lb
  for f in np.linspace(1/nline,1,nline):dense.append((1-f)*cur+f*entry)
  ts=np.linspace(1/ncurve,1,ncurve)
  for t in ts:dense.append((1-t)**2*entry+2*(1-t)*t*p+t*t*exit)
  cur=exit
  # Internal collinear vertices between rounded corners are handled by the next chord.
 for f in np.linspace(1/nline,1,nline):dense.append((1-f)*cur+f*P[-1])
 return resample_polyline(np.asarray(dense),n)

paths={'polyline_normalized_arclength':resample_polyline(Z),
       'endpoint_chord':np.linspace(Z[0],Z[-1],N),
       'rounded_polyline_trim12pct':rounded_curve(Z,.12,N)}
# Map normalized coordinates back to uptake limits.
paths={k:(v/SCALE+ORIGIN) for k,v in paths.items()}
model=cobra.io.load_json_model(str(BASE/'data/bigg_models/iJO1366.json'));co=linear_reaction_coefficients(model);cb=np.zeros(len(model.reactions))
for r,c in co.items():cb[model.reactions.index(r)]=c
w=np.random.default_rng(20240901).uniform(.5,1.5,len(model.reactions));eng=LPEngine(model,w,cb);bio=eng.index[list(co.keys())[0].id];ig=eng.index['EX_glc__D_e'];io=eng.index['EX_o2_e'];R=eng.R
rxn_ids=eng.rxn_ids;gene_rxns={}
for r in model.reactions:
 for g in r.genes:gene_rxns.setdefault(g.id,[]).append(eng.index[r.id])
# E24 outcome exactly as the locked V6 analysis.
e24=pd.read_csv(DL/'novelty_v17_option_a_e24.csv').set_index('gene_bnumber');panel=list(e24.index)
cols=['fc_m3d_stationary_135min','fc_m3d_stationary_330min','fc_m3d_stationary_480min','fc_m3d_stationary_720min'];y=e24[cols].abs().max(axis=1).reindex(panel).to_numpy(float)
expr=pd.read_csv(BASE/'data/m3d/E_coli_v4_Build_6/E_coli_v4_Build_6_chips907probes4297.tab',sep='\t',index_col=0);psd=pd.read_csv(BASE/'data/m3d/E_coli_v4_Build_6/E_coli_v4_Build_6.probe_set_descriptions',sep='\t');loc=dict(zip(psd.probe_set_name,psd.locus.astype(str)));expr.index=[loc.get(x,x) for x in expr.index]
if expr.index.duplicated(keep=False).any():expr=expr.groupby(level=0).mean()
ref=expr[[f'WT_MOPS_glucose_r{i}' for i in range(1,6)]].mean(axis=1).reindex(panel).to_numpy(float)

def solve_path(qpath,name):
 Vs=[];mus=[]
 for k,(g,o) in enumerate(qpath):
  lb=eng.lb0.copy();ub=eng.ub0.copy();lb[ig]=-g;lb[io]=-o;z=eng.solve_lex(lb,ub,bio)
  if z is None:raise RuntimeError(f'{name}: infeasible point {k}: {(g,o)}')
  Vs.append(z[0]);mus.append(z[1])
  if (k+1)%10==0 or k==len(qpath)-1:print(f'[{name}] solved {k+1}/{len(qpath)}',flush=True)
 return np.asarray(Vs),np.asarray(mus)

def partial_corr(x,y,z):
 ok=np.isfinite(x)&np.isfinite(y)&np.isfinite(z);x=x[ok];y=y[ok];z=z[ok];X=np.column_stack([np.ones(len(z)),z]);rx=x-X@np.linalg.lstsq(X,x,rcond=None)[0];ry=y-X@np.linalg.lstsq(X,y,rcond=None)[0];return float(stats.pearsonr(rx,ry).statistic),float(stats.pearsonr(rx,ry).pvalue)

locked=np.load(DL/'deepseek_bridge_rebuilt/v6_locked_path_fluxes.npz');base_flux=locked['fluxes'];baseT=locked['T'];dt0=1/(len(baseT)-1)
def gene_metrics(V):
 dt=1/(len(V)-1);D=np.abs(V[2:]-2*V[1:-1]+V[:-2])/dt;maxflux=np.abs(V).max(axis=0);score=[];flevel=[]
 for g in panel:
  ix=gene_rxns.get(g,[])
  score.append(float(D[:,ix].max()) if ix else 0.)
  flevel.append(float(maxflux[ix].max()) if ix else 0.)
 return np.asarray(score),np.asarray(flevel),float(np.abs(V[2:]-2*V[1:-1]+V[:-2]).sum()/dt)
base_score,base_fluxlevel,base_mass=gene_metrics(base_flux)
basecsv=pd.read_csv(DL/'deepseek_bridge_rebuilt/v6_layer_decision.csv').set_index('gene_bnumber').reindex(panel)
base_err=float(np.max(np.abs(base_score-basecsv['kappa_mu'].to_numpy(float))))
results={};art={}
# Include locked baseline for transparent comparison; reparameterized path is distinct.
for name,qpath in paths.items():
 V,mu=solve_path(qpath,name);score,flevel,mass=gene_metrics(V);ok=np.isfinite(y)&np.isfinite(ref)&(score>0);logscore=np.log10(np.maximum(score,1e-300));logflux=np.log10(np.maximum(flevel,1e-300));
 pear=float(stats.pearsonr(logscore[ok],y[ok]).statistic);pval=float(stats.pearsonr(logscore[ok],y[ok]).pvalue);sp=float(stats.spearmanr(score,y,nan_policy='omit').statistic);part,pp=partial_corr(logscore[ok],y[ok],ref[ok]);common=(base_score>0)&(score>0)
 results[name]={'n_points':len(qpath),'normalized_arclength':True,'n_nonzero_genes':int((score>0).sum()),'total_reaction_second_difference_mass':mass,'growth_range':[float(mu.min()),float(mu.max())],
  'score_transcript_pearson_nonzero':pear,'score_transcript_p_nominal':pval,'score_transcript_spearman_full_panel':sp,'score_transcript_partial_pearson_given_reference_level':part,'partial_p_nominal':pp,
  'spearman_vs_locked_gene_score':float(stats.spearmanr(score,base_score).statistic),'pearson_logscore_vs_locked':float(stats.pearsonr(np.log10(np.maximum(score[common],1e-300)),np.log10(base_score[common])).statistic) if common.sum()>2 else None,
  'spearman_score_vs_gene_max_abs_flux':float(stats.spearmanr(score[score>0],flevel[score>0]).statistic),'pearson_logscore_vs_log_max_abs_flux':float(stats.pearsonr(logscore[score>0],logflux[score>0]).statistic),
  'max_absolute_score_difference_vs_locked':float(np.max(np.abs(score-base_score))),
  'uptake_start':qpath[0].tolist(),'uptake_end':qpath[-1].tolist()}
 art[name]={'T':qpath,'fluxes':V,'growth_rate':mu,'gene_scores':score,'gene_max_abs_flux':flevel}
 np.savez_compressed(ROOT/f'v6_path_geometry_{name}.npz',**art[name])
 (ROOT/'v6_path_geometry_robustness_raw_partial.json').write_text(json.dumps({'paths':results},indent=2)+'\n')
 print(f'[{name}] raw-positive r={pear:+.4f} partial={part:+.4f} rho_locked={results[name]["spearman_vs_locked_gene_score"]:+.4f} positive={int((score>0).sum())}; see thresholded summary',flush=True)
# Add original locked baseline metric and convergence identity.
ok=np.isfinite(y)&np.isfinite(ref)&(base_score>0);part,pp=partial_corr(np.log10(np.maximum(base_score,1e-300))[ok],y[ok],ref[ok])
results['locked_original_equal_segment_sampling']={'n_points':len(base_flux),'normalized_arclength':False,'n_nonzero_genes':int((base_score>0).sum()),'total_reaction_second_difference_mass':base_mass,
 'score_transcript_pearson_nonzero':float(stats.pearsonr(np.log10(np.maximum(base_score,1e-300))[ok],y[ok]).statistic),'score_transcript_p_nominal':float(stats.pearsonr(np.log10(np.maximum(base_score,1e-300))[ok],y[ok]).pvalue),
 'score_transcript_spearman_full_panel':float(stats.spearmanr(base_score,y,nan_policy='omit').statistic),'score_transcript_partial_pearson_given_reference_level':part,'partial_p_nominal':pp,
 'spearman_vs_locked_gene_score':1.0,'max_abs_diff_vs_locked_csv':base_err,'uptake_start':baseT[0].tolist(),'uptake_end':baseT[-1].tolist()}
art['locked_original_equal_segment_sampling']={'T':baseT,'fluxes':base_flux,'growth_rate':locked['growth_rate'],'gene_scores':base_score,'gene_max_abs_flux':base_fluxlevel}
summary={'title':'V6 path geometry and parameterization robustness','parameterization':'All three alternatives are uniformly sampled in Euclidean arclength after scaling each uptake coordinate by its full reference-path range (glucose span 4, oxygen span 17). N=57 points per trajectory; dt=1/56. Locked selector, model, seed, gene mapping, outcome and scoring rule are unchanged. Rounded path trims 12% of the shorter adjacent segment at each genuine corner with a quadratic Bezier fillet.','base_score_reconstruction_max_abs_error_vs_locked_csv':base_err,'n_panel_genes':len(panel),'n_finite_expression_response':int(np.isfinite(y).sum()),'n_with_reference_level':int(np.isfinite(ref).sum()),'paths':results,'limitations':['These are prespecified in-silico path-geometry sensitivities, not independent biological validation.','Arclength uses range-scaled coordinates; other scientifically justified uptake metrics may produce different parameterizations.','The 57-point finite-difference peak can depend on grid alignment, especially for sharp corners; the full-path certificates apply only to the original path.','Flux and score controls share the same metabolic model and LP selector.']}
(ROOT/'v6_path_geometry_robustness_raw_unthresholded.json').write_text(json.dumps(summary,indent=2)+'\n')
for name,d in art.items():np.savez_compressed(ROOT/f'v6_path_geometry_{name}.npz',**d)
print(json.dumps({'paths':{k:{'pearson':v['score_transcript_pearson_nonzero'],'partial':v['score_transcript_partial_pearson_given_reference_level'],'rho_locked':v.get('spearman_vs_locked_gene_score'),'rho_score_flux':v.get('spearman_score_vs_gene_max_abs_flux')} for k,v in results.items()},'base_score_reconstruction_error':base_err,'wall_seconds':time.time()-T0},indent=2))
