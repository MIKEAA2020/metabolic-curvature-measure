#!/usr/bin/env python3
"""Numerical map/path decomposition of the alternative same-endpoint paths.

Use the mean 2x Jacobian reconstructed from the eight certified V6 corner
triangles. Project each sampled flux onto the resulting reference affine map;
its residual is the sampled map-deviation component. Then second differences
split additively into curvature of K q(t) and curvature of the residual.
Only the original path plus certified corner patches has formal local support;
for alternative paths this is an explicit finite-sample extrapolation audit.
"""
from pathlib import Path
import json
import numpy as np,pandas as pd,cobra
ROOT=Path(__file__).resolve().parent;BASE=ROOT/'revision_reproducibility';p=np.load(ROOT/'v6_convex_patch_vertex_primal_dual_data_wide.npz');cert=json.load(open(ROOT/'v6_convex_patch_certificate_wide.json'))
Qrows=[tuple(np.round(q,12)) for q in p['q']];R=len(np.load(BASE/'download/deepseek_bridge_rebuilt/v6_locked_path_fluxes.npz')['reaction_ids'])
Ks=[]
for patch in cert['patches']:
 ids=[Qrows.index(tuple(np.round(q,12))) for q in patch['vertices']];qv=np.asarray(patch['vertices']);vv=np.stack([p['s3_x'][i,:R] for i in ids]);dQ=np.column_stack([qv[1]-qv[0],qv[2]-qv[0]]);dV=np.column_stack([vv[1]-vv[0],vv[2]-vv[0]]);Ks.append(dV@np.linalg.inv(dQ))
K=np.mean(Ks,axis=0);Q0=np.array([5.,22.]);
base=BASE/'download';pathnames=['locked_original_equal_segment_sampling','polyline_normalized_arclength','rounded_polyline_trim12pct','endpoint_chord']
main=np.load(base/'deepseek_bridge_rebuilt/v6_locked_path_fluxes.npz');rxn_ids=main['reaction_ids'].astype(str).tolist();model=cobra.io.load_json_model(str(BASE/'data/bigg_models/iJO1366.json'))
if [r.id for r in model.reactions]!=rxn_ids:raise RuntimeError('reaction order mismatch')
ri={x:i for i,x in enumerate(rxn_ids)};gr={g.id:[ri[r.id] for r in g.reactions if r.id in ri] for g in model.genes}
panel=main['panel_genes'].astype(str).tolist();
def gene_peak(D):
 return np.array([max((float(np.max(np.abs(D[:,ix]))) for ix in [gr.get(g,[])] if ix),default=0.) for g in panel])
out={'jacobian_source':'Arithmetic mean of the 8 Jacobians reconstructed from stage-3 triangle vertices; each individual corner triangle is primal-dual certified. The common-plane residual on other paths is diagnostic only, not a certificate.','K_shape':list(K.shape),'K_glucose_l1':float(np.abs(K[:,0]).sum()),'K_oxygen_l1':float(np.abs(K[:,1]).sum()),'pairwise_corner_K_max_l1_difference':float(max(np.abs(a-b).sum() for a in Ks for b in Ks)),'paths':{}}
for name in pathnames:
 f=ROOT/f'v6_path_geometry_{name}.npz' if name!='locked_original_equal_segment_sampling' else ROOT/'v6_path_geometry_locked_original_equal_segment_sampling.npz'
 a=np.load(f);V=a['fluxes'];q=a['T'];dt=1/(len(q)-1);plane=V[0]+(q-Q0)@K.T;resid=V-plane
 d2=lambda x:(x[2:]-2*x[1:-1]+x[:-2])/dt
 Dtotal=d2(V);Dpath=d2(plane);Dmap=d2(resid)
 # Difference between the independently scored observations and additive components.
 score_obs=gene_peak(Dtotal);score_path=gene_peak(Dpath);score_map=gene_peak(Dmap)
 split_err=np.max(np.abs(Dtotal-(Dpath+Dmap)))
 panel_peak=np.abs(Dtotal)
 out['paths'][name]={'n_points':len(q),'max_abs_flux_residual_from_common_affine_map':float(np.abs(resid).max()),'max_reaction_l1_residual_from_common_map':float(np.abs(resid).sum(axis=1).max()),
  'observed_total_reaction_second_difference_L1_mass':float(np.abs(Dtotal).sum()),'path_component_reaction_second_difference_L1_mass':float(np.abs(Dpath).sum()),'map_residual_component_reaction_second_difference_L1_mass':float(np.abs(Dmap).sum()),'max_abs_additive_split_roundoff':float(split_err),
  'max_gene_total_score':float(score_obs.max()),'max_gene_path_only_peak':float(score_path.max()),'max_gene_map_residual_peak':float(score_map.max()),'n_genes_map_residual_peak_gt_1e-6':int((score_map>1e-6).sum()),'max_abs_gene_total_vs_saved_score':float(np.max(np.abs(score_obs-a['gene_scores']))),
  'max_path_only_gene_score_difference_vs_observed':float(np.max(np.abs(score_path-score_obs))),
  'scope':'For the locked original path the affine restriction is supported by the full 1D segment and local corner certificates. For arclength, rounded, and chord paths, this is a finite-sample common-Jacobian projection; the alternate paths are not covered by primal-dual certificates.'}
 print(name,'map residual',out['paths'][name]['max_abs_flux_residual_from_common_affine_map'],'map mass',out['paths'][name]['map_residual_component_reaction_second_difference_L1_mass'],'max map peak',out['paths'][name]['max_gene_map_residual_peak'],'path score diff',out['paths'][name]['max_path_only_gene_score_difference_vs_observed'])
(ROOT/'v6_path_geometry_map_path_decomposition.json').write_text(json.dumps(out,indent=2)+'\n');np.savez_compressed(ROOT/'v6_path_geometry_common_affine_jacobian.npz',K=K,individual_K=np.stack(Ks));print(json.dumps(out,indent=2))
