#!/usr/bin/env python3
"""Estimate the exact proposition split from V6 local selected-map probes.

The split is a numerical, one-sided local affine fit. It is not a formal
parametric-basis certificate because stages 1/2 have degenerate bases; see
v6_lex_basis_local_probe.json. Results must retain that qualification.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import cobra
ROOT=Path(__file__).resolve().parent; BASE=ROOT/'revision_reproducibility'
probe=np.load(ROOT/'v6_local_flux_map_probe_secants.npz')
locked=np.load(BASE/'download/deepseek_bridge_rebuilt/v6_locked_path_fluxes.npz')
V=locked['fluxes']; R=V.shape[1]
qg=np.array([5.0,4.2,3.4,2.7,2.0,1.5,1.2,1.0]);qo=np.array([22.,18.5,15.,12.,9.,7.,5.5,5.])
Q=np.column_stack([qg,qo]); anchors=[2,4,5,6]; eps=0.01
model=cobra.io.load_json_model(str(BASE/'data/bigg_models/iJO1366.json'))
rxn_ids=locked['reaction_ids'].astype(str).tolist(); genes=locked['panel_genes'].astype(str).tolist()
if [r.id for r in model.reactions]!=rxn_ids: raise RuntimeError('reaction order mismatch')
gene_indices={g.id:[r.id for r in g.reactions] for g in model.genes}; ridx={r:i for i,r in enumerate(rxn_ids)}
G={g:[ridx[r] for r in gene_indices.get(g,[]) if r in ridx] for g in genes}

def unit(v):return np.asarray(v,float)/np.linalg.norm(v)
def rot(v,a):
 c,s=np.cos(a),np.sin(a);return np.array([c*v[0]-s*v[1],s*v[0]+c*v[1]])

def fitK(k,side,eps0):
 q0=Q[k]; incoming=unit(Q[k-1]-q0);outgoing=unit(Q[k+1]-q0)
 ray=incoming if side=='incoming' else outgoing
 rays=[rot(ray,-np.deg2rad(10)),ray,rot(ray,np.deg2rad(10))]
 Y=np.column_stack([probe[f'k{k}_{side}_{lab}_eps{eps0:g}'] for lab in ['minus10','center','plus10']])
 D=np.column_stack(rays)
 K=Y@D.T@np.linalg.inv(D@D.T)
 residual=Y-K@D
 return K,float(np.linalg.norm(residual)/max(np.linalg.norm(Y),1.0)),float(np.max(np.abs(residual)))

rows=[];map_events=[];path_events=[];actual_events=[];pred_events=[];Kpairs=[]
for k in anchors:
 Km,rm,mm=fitK(k,'incoming',eps);Kp,rp,mp=fitK(k,'outgoing',eps)
 tau_m=7*(Q[k]-Q[k-1]);tau_p=7*(Q[k+1]-Q[k])
 mapjump=.5*(Kp-Km)@(tau_p+tau_m)
 pathjump=.5*(Kp+Km)@(tau_p-tau_m)
 pred=mapjump+pathjump
 vminus=V[8*k]-V[8*(k-1)];vplus=V[8*(k+1)]-V[8*k]
 # trajectory uses each waypoint interval duration 1/7
 actual=7*(vplus-vminus)
 # second difference divided by h=1/56 should equal global-t slope jump
 map_events.append(mapjump);path_events.append(pathjump);actual_events.append(actual);pred_events.append(pred)
 Kpairs.append((Km,Kp))
 rows.append({'waypoint_k':k,'q_glc':Q[k,0],'q_o2':Q[k,1],
  'incoming_fit_relative_l2':rm,'incoming_fit_max_abs':mm,'outgoing_fit_relative_l2':rp,'outgoing_fit_max_abs':mp,
  'Kminus_l1_glucose_column':float(np.sum(np.abs(Km[:,0]))),'Kplus_l1_glucose_column':float(np.sum(np.abs(Kp[:,0]))),
  'Kminus_l1_oxygen_column':float(np.sum(np.abs(Km[:,1]))),'Kplus_l1_oxygen_column':float(np.sum(np.abs(Kp[:,1]))),
  'Kplus_minus_Kminus_l1':float(np.sum(np.abs(Kp-Km))),
  'map_jump_l1':float(np.sum(np.abs(mapjump))),'path_jump_l1':float(np.sum(np.abs(pathjump))),
  'observed_jump_l1':float(np.sum(np.abs(actual))),'predicted_total_l1':float(np.sum(np.abs(pred))),
  'map_term_vs_observed_max_abs':float(np.max(np.abs(mapjump))),
  'split_reconstruction_l1_error':float(np.sum(np.abs(pred-actual))),
  'split_reconstruction_max_abs_error':float(np.max(np.abs(pred-actual)))})

M=np.array(map_events);P=np.array(path_events);A=np.array(actual_events);Pred=np.array(pred_events)
# The locked E24 implementation is a PEAK statistic: max over sampled
# second-difference centers for each reaction, then max over each gene's
# associated reactions. Keep the separate event-summed TV diagnostics too.
rxn_map_peak=np.max(np.abs(M),axis=0);rxn_path_peak=np.max(np.abs(P),axis=0);rxn_pred_peak=np.max(np.abs(Pred),axis=0);rxn_obs_peak=np.max(np.abs(A),axis=0)
rxn_map_tv=np.sum(np.abs(M),axis=0);rxn_path_tv=np.sum(np.abs(P),axis=0);rxn_pred_tv=np.sum(np.abs(Pred),axis=0);rxn_obs_tv=np.sum(np.abs(A),axis=0)
gene_rows=[]
for g in genes:
 ix=G.get(g,[])
 gene_rows.append({'gene_bnumber':g,'kappa_mu_observed':max([rxn_obs_peak[i] for i in ix],default=0.),'kappa_mu_predicted_total':max([rxn_pred_peak[i] for i in ix],default=0.),'kappa_map_component_peak':max([rxn_map_peak[i] for i in ix],default=0.),'kappa_path_component_peak':max([rxn_path_peak[i] for i in ix],default=0.),'tv_map_component':max([rxn_map_tv[i] for i in ix],default=0.),'tv_path_component':max([rxn_path_tv[i] for i in ix],default=0.),'tv_total_component':max([rxn_pred_tv[i] for i in ix],default=0.)})
gdf=pd.DataFrame(gene_rows)
reported=pd.read_csv(BASE/'download/deepseek_bridge_rebuilt/v6_layer_decision.csv')[['gene_bnumber','kappa_mu']]
gdf=gdf.merge(reported,on='gene_bnumber',validate='one_to_one')
gdf['observed_vs_locked_absdiff']=(gdf.kappa_mu_observed-gdf.kappa_mu).abs()
gdf['predicted_vs_locked_absdiff']=(gdf.kappa_mu_predicted_total-gdf.kappa_mu).abs()
gdf.to_csv(ROOT/'v6_local_map_path_gene_decomposition.csv',index=False)
pd.DataFrame(rows).to_csv(ROOT/'v6_local_map_path_event_decomposition.csv',index=False)
# Per-reaction vectors for a full audit trail.
np.savez_compressed(ROOT/'v6_local_map_path_event_vectors.npz',map_events=M,path_events=P,observed_events=A,predicted_events=Pred)
scale_sensitivity=[]
for e0 in (0.003,0.001):
 mm_all=[];pp_all=[];aa_all=[]
 for k in anchors:
  km,_,_=fitK(k,'incoming',e0);kp,_,_=fitK(k,'outgoing',e0)
  tm=7*(Q[k]-Q[k-1]);tp=7*(Q[k+1]-Q[k])
  mm_all.append(.5*(kp-km)@(tp+tm));pp_all.append(.5*(kp+km)@(tp-tm))
  aa_all.append(7*((V[8*(k+1)]-V[8*k])-(V[8*k]-V[8*(k-1)])))
 mm_all=np.asarray(mm_all);pp_all=np.asarray(pp_all);aa_all=np.asarray(aa_all)
 scale_sensitivity.append({'radius':e0,'map_component_l1':float(np.sum(np.abs(mm_all))),'path_component_l1':float(np.sum(np.abs(pp_all))),'observed_l1':float(np.sum(np.abs(aa_all))),'reconstruction_l1_error':float(np.sum(np.abs(mm_all+pp_all-aa_all))),'max_abs_reconstruction_error':float(np.max(np.abs(mm_all+pp_all-aa_all)))})
summary={'status':'Numerical one-sided local affine probe; NOT a formal exact basis certificate. Stage-1/2 basis degeneracy in the separate HiGHS audit prevents certifying a single stable full lexicographic basis on an open neighborhood. Stage 3 has no zero nonbasic reduced costs at sampled points; local map slopes are nevertheless corroborated by multi-ray/multi-radius flux probes.',
 'affine_probe_radii':[0.01,0.003,0.001],'fit_radius_used':eps,'scale_sensitivity':scale_sensitivity,'event_results':rows,
 'reaction_aggregate':{'observed_total_l1_second_difference_mass':float(np.sum(np.abs(A))),'predicted_total_l1':float(np.sum(np.abs(Pred))),'map_component_l1':float(np.sum(np.abs(M))),'path_component_l1':float(np.sum(np.abs(P))),'split_reconstruction_l1_error':float(np.sum(np.abs(Pred-A))),'max_abs_event_reconstruction_error':float(np.max(np.abs(Pred-A)))},
 'gene_aggregate':{'n_panel_genes':len(gdf),'max_abs_observed_vs_locked_kappa_mu':float(gdf.observed_vs_locked_absdiff.max()),'max_abs_predicted_vs_locked_kappa_mu':float(gdf.predicted_vs_locked_absdiff.max()),'max_gene_map_peak_component':float(gdf.kappa_map_component_peak.max()),'max_gene_path_peak_component':float(gdf.kappa_path_component_peak.max()),'genes_with_map_peak_component_gt_1e-6':int((gdf.kappa_map_component_peak>1e-6).sum()),'genes_with_path_peak_component_gt_1e-6':int((gdf.kappa_path_component_peak>1e-6).sum()),'max_gene_path_TV_component':float(gdf.tv_path_component.max())}}
(ROOT/'v6_local_map_path_decomposition.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
