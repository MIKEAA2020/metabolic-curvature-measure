#!/usr/bin/env python3
"""Derive the V6 path-event split from the primal-dual-certified triangles."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import cobra
ROOT=Path(__file__).resolve().parent;BASE=ROOT/'revision_reproducibility'
cert=json.load(open(ROOT/'v6_convex_patch_certificate_wide.json'))
p=np.load(ROOT/'v6_convex_patch_vertex_primal_dual_data_wide.npz')
flux=np.load(BASE/'download/deepseek_bridge_rebuilt/v6_locked_path_fluxes.npz')['fluxes']
model=cobra.io.load_json_model(str(BASE/'data/bigg_models/iJO1366.json'))
rxn_ids=np.load(BASE/'download/deepseek_bridge_rebuilt/v6_locked_path_fluxes.npz')['reaction_ids'].astype(str).tolist()
genes=np.load(BASE/'download/deepseek_bridge_rebuilt/v6_locked_path_fluxes.npz')['panel_genes'].astype(str).tolist()
if [r.id for r in model.reactions]!=rxn_ids:raise RuntimeError('reaction order mismatch')
ri={r:i for i,r in enumerate(rxn_ids)};gene_rxns={g.id:[ri[r.id] for r in g.reactions] for g in model.genes}
G={g:[x for x in gene_rxns.get(g,[]) if x<len(rxn_ids)] for g in genes}
qkeys=[tuple(np.round(q,12)) for q in p['q']]
def findrow(q):return qkeys.index(tuple(np.round(q,12)))
Q=np.column_stack([np.array([5.,4.2,3.4,2.7,2.,1.5,1.2,1.]),np.array([22.,18.5,15.,12.,9.,7.,5.5,5.])])
R=len(rxn_ids);Ks={};evrows=[]
for k in [2,4,5,6]:
 for side in ['incoming','outgoing']:
  patch=next(x for x in cert['patches'] if x['anchor_k']==k and x['side']==side)
  qs=np.array(patch['vertices']);ix=[findrow(q) for q in qs]
  vv=np.stack([p['s3_x'][i,:R] for i in ix])
  dQ=np.column_stack([qs[1]-qs[0],qs[2]-qs[0]])
  dV=np.column_stack([vv[1]-vv[0],vv[2]-vv[0]])
  K=dV@np.linalg.inv(dQ)
  Ks[(k,side)]=K
  evrows.append({'waypoint_k':k,'side':side,'triangle_vertices':qs.tolist(),'K_glc_l1':float(np.abs(K[:,0]).sum()),'K_o2_l1':float(np.abs(K[:,1]).sum()),'max_abs_K_glc':float(np.abs(K[:,0]).max()),'max_abs_K_o2':float(np.abs(K[:,1]).max()),'stage3_affine_solution_from_vertices':True})
mapev=[];pathev=[];actual=[];predev=[];event_summary=[]
for k in [2,4,5,6]:
 Km=Ks[(k,'incoming')];Kp=Ks[(k,'outgoing')]
 tm=7*(Q[k]-Q[k-1]);tp=7*(Q[k+1]-Q[k])
 m=.5*(Kp-Km)@(tp+tm);pc=.5*(Kp+Km)@(tp-tm);pred=m+pc
 obs=7*((flux[8*(k+1)]-flux[8*k])-(flux[8*k]-flux[8*(k-1)]))
 mapev.append(m);pathev.append(pc);actual.append(obs);predev.append(pred)
 event_summary.append({'waypoint_k':k,'q_anchor':Q[k].tolist(),'Kplus_minus_Kminus_l1':float(np.abs(Kp-Km).sum()),'map_jump_l1':float(np.abs(m).sum()),'path_jump_l1':float(np.abs(pc).sum()),'observed_jump_l1':float(np.abs(obs).sum()),'split_reconstruction_l1_error':float(np.abs(pred-obs).sum()),'max_abs_event_error':float(np.abs(pred-obs).max())})
M=np.stack(mapev);P=np.stack(pathev);A=np.stack(actual);Z=np.stack(predev)
rxn_map=np.max(np.abs(M),axis=0);rxn_path=np.max(np.abs(P),axis=0);rxn_total=np.max(np.abs(Z),axis=0);rxn_obs=np.max(np.abs(A),axis=0)
reported=pd.read_csv(BASE/'download/deepseek_bridge_rebuilt/v6_layer_decision.csv').set_index('gene_bnumber')
rows=[]
for g in genes:
 ids=G.get(g,[])
 rows.append({'gene_bnumber':g,'locked_kappa_mu':float(reported.loc[g,'kappa_mu']),'observed_grid_peak':max([rxn_obs[i] for i in ids],default=0.),'certified_total_peak':max([rxn_total[i] for i in ids],default=0.),'map_only_peak':max([rxn_map[i] for i in ids],default=0.),'path_only_peak':max([rxn_path[i] for i in ids],default=0.)})
df=pd.DataFrame(rows);df['observed_locked_absdiff']=(df.observed_grid_peak-df.locked_kappa_mu).abs();df['predicted_locked_absdiff']=(df.certified_total_peak-df.locked_kappa_mu).abs()
df.to_csv(ROOT/'v6_convex_patch_wide_gene_peak_split.csv',index=False)
pd.DataFrame(evrows).to_csv(ROOT/'v6_convex_patch_wide_jacobians.csv',index=False)
pd.DataFrame(event_summary).to_csv(ROOT/'v6_convex_patch_wide_event_split.csv',index=False)
summary={'interpretation':'K matrices are reconstructed from the stage-3 primal vertices of the eight one-sided triangles whose sequential LP primal-dual certificates pass in v6_convex_patch_certificate_wide.json. With fixed affine right-hand sides on each patch and a full-column-rank active-constraint matrix for stage 3, each triangle has a unique affine selected-flux map up to recorded solver tolerances. The symmetric map/path split is therefore certified locally on these eight wider triangular wedges, not globally around all directions or on other paths.',
 'patch_certificate_residuals':{'max_stage_primal_row_violation':max(patch['stage_certificates'][s]['vertex_max_residuals']['primal_row_violation'] for patch in cert['patches'] for s in range(3)),'max_stationarity_inf':max(patch['stage_certificates'][s]['vertex_max_residuals']['stationarity_inf'] for patch in cert['patches'] for s in range(3)),'max_dual_gap':max(patch['stage_certificates'][s]['vertex_max_residuals']['dual_objective_gap'] for patch in cert['patches'] for s in range(3)),'max_cross_complementarity':max(max(stage['max_cross_complementarity_products'].values()) for patch in cert['patches'] for stage in patch['stage_certificates']),'all_8_triangles_all_3_stages_pass':all(stage['all_vertex_duality_ok'] and stage['convex_patch_complementarity_ok'] for patch in cert['patches'] for stage in patch['stage_certificates']),'stage3_full_rank_all_triangles':all(x['stage3_uniqueness_rank_check']['structurally_full_column_rank'] and x['stage3_uniqueness_rank_check']['gram_sparse_lu_succeeded'] for patch in cert['patches'] for x in patch['stage_certificates'][2:3])},
 'jacobian_patches':evrows,'event_split':event_summary,
 'reaction_level':{'observed_event_L1_mass':float(np.abs(A).sum()),'map_component_L1_mass':float(np.abs(M).sum()),'path_component_L1_mass':float(np.abs(P).sum()),'max_abs_event_reconstruction_error':float(np.abs(Z-A).max()),'total_event_L1_reconstruction_error':float(np.abs(Z-A).sum())},
 'gene_peak_score':{'n_genes':len(df),'max_abs_observed_grid_peak_vs_locked_score':float(df.observed_locked_absdiff.max()),'max_abs_certified_total_vs_locked_score':float(df.predicted_locked_absdiff.max()),'max_map_only_gene_peak':float(df.map_only_peak.max()),'n_genes_map_only_peak_gt_1e-6':int((df.map_only_peak>1e-6).sum()),'max_path_only_gene_peak':float(df.path_only_peak.max())}}
(ROOT/'v6_convex_patch_wide_map_path_split.json').write_text(json.dumps(summary,indent=2)+'\n')
np.savez_compressed(ROOT/'v6_convex_patch_wide_event_vectors.npz',map_events=M,path_events=P,observed_events=A,predicted_events=Z)
print(json.dumps(summary,indent=2))
