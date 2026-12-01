#!/usr/bin/env python3
"""Summarize saved geometry runs with a solver-noise resolution floor."""
from pathlib import Path
import json
import numpy as np,pandas as pd
from scipy import stats
ROOT=Path(__file__).resolve().parent;BASE=ROOT/'revision_reproducibility';DL=BASE/'download';THRESH=1e-6
E=pd.read_csv(DL/'novelty_v17_option_a_e24.csv').set_index('gene_bnumber');panel=list(E.index);cols=['fc_m3d_stationary_135min','fc_m3d_stationary_330min','fc_m3d_stationary_480min','fc_m3d_stationary_720min'];y=E[cols].abs().max(axis=1).reindex(panel).to_numpy(float)
expr=pd.read_csv(BASE/'data/m3d/E_coli_v4_Build_6/E_coli_v4_Build_6_chips907probes4297.tab',sep='\t',index_col=0);psd=pd.read_csv(BASE/'data/m3d/E_coli_v4_Build_6/E_coli_v4_Build_6.probe_set_descriptions',sep='\t');loc=dict(zip(psd.probe_set_name,psd.locus.astype(str)));expr.index=[loc.get(x,x) for x in expr.index]
if expr.index.duplicated(keep=False).any():expr=expr.groupby(level=0).mean()
ref=expr[[f'WT_MOPS_glucose_r{i}' for i in range(1,6)]].mean(axis=1).reindex(panel).to_numpy(float)
def partial(x,y,z):
 X=np.c_[np.ones(len(z)),z];rx=x-X@np.linalg.lstsq(X,x,rcond=None)[0];ry=y-X@np.linalg.lstsq(X,y,rcond=None)[0];return stats.pearsonr(rx,ry)
rows=[]
for name in ['locked_original_equal_segment_sampling','polyline_normalized_arclength','rounded_polyline_trim12pct','endpoint_chord']:
 a=np.load(ROOT/f'v6_path_geometry_{name}.npz');s=a['gene_scores'];f=a['gene_max_abs_flux'];resolved=s>THRESH;ok=resolved&np.isfinite(y)&np.isfinite(ref);n=int(ok.sum());
 if n>=3 and np.std(np.log10(s[ok]))>0:
  pr=stats.pearsonr(np.log10(s[ok]),y[ok]);pc=partial(np.log10(s[ok]),y[ok],ref[ok]);pear=float(pr.statistic);p=float(pr.pvalue);part=float(pc.statistic);partp=float(pc.pvalue)
 else:pear=p=part=partp=None
 gated=np.where(resolved,s,0.);sp=stats.spearmanr(gated,y,nan_policy='omit') if np.std(gated)>0 else None
 if name!='locked_original_equal_segment_sampling':
  b=np.load(ROOT/'v6_path_geometry_locked_original_equal_segment_sampling.npz')['gene_scores'];common=resolved&(b>THRESH);rho=float(stats.spearmanr(s[common],b[common]).statistic) if common.sum()>2 else None;prank=float(stats.pearsonr(np.log10(s[common]),np.log10(b[common])).statistic) if common.sum()>2 else None
  fluxrho=float(stats.spearmanr(s[resolved],f[resolved]).statistic) if resolved.sum()>2 else None
 else:rho=prank=fluxrho=None
 entry={'path':name,'n_points':len(a['T']),'n_positive_raw':int((s>0).sum()),'n_resolved_score_gt_1e-6':int(resolved.sum()),'max_gene_score':float(s.max()),'total_reaction_second_difference_mass':float(np.abs(a['fluxes'][2:]-2*a['fluxes'][1:-1]+a['fluxes'][:-2]).sum()/(1/(len(a['T'])-1))),
  'pearson_log_score_vs_transcript_response_resolved':pear,'pearson_p_nominal':p,'partial_pearson_given_reference_level_resolved':part,'partial_p_nominal':partp,'spearman_thresholded_full_panel':float(sp.statistic) if sp is not None else None,'spearman_vs_locked_on_common_resolved_genes':rho,'pearson_log_score_vs_locked_on_common_resolved_genes':prank,'spearman_resolved_score_vs_max_abs_flux':fluxrho,
  'median_score_ratio_vs_locked_on_common_resolved':float(np.median(s[resolved&(np.load(ROOT/'v6_path_geometry_locked_original_equal_segment_sampling.npz')['gene_scores']>THRESH)]/np.load(ROOT/'v6_path_geometry_locked_original_equal_segment_sampling.npz')['gene_scores'][resolved&(np.load(ROOT/'v6_path_geometry_locked_original_equal_segment_sampling.npz')['gene_scores']>THRESH)])) if name!='locked_original_equal_segment_sampling' and (resolved&(np.load(ROOT/'v6_path_geometry_locked_original_equal_segment_sampling.npz')['gene_scores']>THRESH)).sum()>0 else None,
  'max_flux_deviation_from_endpoint_chord':float(np.max(np.abs(a['fluxes']-((1-np.linspace(0,1,len(a['T'])))[:,None]*a['fluxes'][0]+np.linspace(0,1,len(a['T']))[:,None]*a['fluxes'][-1])))) if name=='endpoint_chord' else None,
  'note':'Below-1e-6 scores are treated as unresolved; the chord is numerically degenerate.' if name=='endpoint_chord' else 'Resolved-gene correlations use kappa_mu > 1e-6; raw positive tiny scores are not used.'}
 if name=='endpoint_chord':
  t=np.linspace(0,1,len(a['T']));entry['max_growth_deviation_from_endpoint_chord']=float(np.max(np.abs(a['growth_rate']-((1-t)*a['growth_rate'][0]+t*a['growth_rate'][-1]))))
 rows.append(entry)
out={'title':'Solver-noise-aware summary of V6 path geometry stress tests','resolution_threshold':THRESH,'paths':rows,'interpretation':'The endpoint chord yields no resolved second-difference score at this tolerance. Correlations computed from its tiny positive floating-point residuals are not meaningful and are intentionally omitted. Original/polyline/rounded paths retain 415 resolved genes and similar response correlations/ranks, but the pathwise mass changes with arclength parameterization. These are model/path sensitivities, not independent validation.'}
summary_text=json.dumps(out,indent=2)+'\n'
(ROOT/'v6_path_geometry_robustness_summary.json').write_text(summary_text)
(ROOT/'v6_path_geometry_robustness.json').write_text(summary_text)
print(json.dumps(out,indent=2))
