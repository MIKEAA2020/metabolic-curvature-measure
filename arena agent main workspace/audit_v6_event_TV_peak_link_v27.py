#!/usr/bin/env python3
"""Check whether resolved event-TV adds a distinct score on the V6 path."""
from pathlib import Path
import numpy as np,json,cobra
ROOT=Path('/home/user');p=np.load(ROOT/'v6_path_geometry_locked_original_equal_segment_sampling.npz');cert=np.load(ROOT/'v6_glc_o2_lshaped_global_witnesses.npz')
K=cert['K_regions'][0];Ks=cert['K_regions'];Q=p['T'][::8];taus=np.diff(Q,axis=0)*7
E=np.array([K@(taus[i]-taus[i-1]) for i in range(1,len(taus))])
model=cobra.io.load_json_model(str(ROOT/'revision_reproducibility/data/bigg_models/iJO1366.json'));R=[r.id for r in model.reactions];panel=np.load(ROOT/'revision_reproducibility/download/deepseek_bridge_rebuilt/v6_locked_path_fluxes.npz')['panel_genes'].astype(str)
gidx={g.id:[R.index(r.id) for r in g.reactions] for g in model.genes}
rx_peak=np.max(np.abs(E),axis=0);rx_tv=np.sum(np.abs(E),axis=0)
peak=np.array([max([rx_peak[i] for i in gidx.get(g,[])],default=0.) for g in panel]);tv=np.array([max([rx_tv[i] for i in gidx.get(g,[])],default=0.) for g in panel])
locked=p['gene_scores']
nonzero=peak>1e-8;rat=tv[nonzero]/peak[nonzero]
out={'claim_tier':'diagnostic numerical consequence of certified K and exact path geometry','definition':'Per-gene peak=max over associated reactions of max_e |Delta dot v_e|; event-TV=max over associated reactions of sum_e |Delta dot v_e|. Events are the six internal anchors of the seven-segment reference path.','n_panel_genes':len(panel),'n_nonzero_event_score_genes':int(nonzero.sum()),'max_abs_peak_vs_locked_gene_score':float(np.max(np.abs(peak-locked))),'event_TV_over_peak_min':float(rat.min()),'event_TV_over_peak_max':float(rat.max()),'max_abs_ratio_minus_3':float(np.max(np.abs(rat-3.0))),'nonzero_reaction_event_count_min':int(np.sum(np.abs(E)>1e-8,axis=0)[rx_peak>1e-8].min()),'nonzero_reaction_event_count_max':int(np.sum(np.abs(E)>1e-8,axis=0)[rx_peak>1e-8].max()),'max_K_oxygen_column_L1':float(np.max(np.abs(Ks[:,:,1]).sum(axis=1))),'path_glucose_slope_change_nonzero':np.diff(taus[:,0]).tolist(),'interpretation':'On this locked path, the event-summed curvature statistic is approximately three times the peak statistic for nonzero genes, so it supplies no independent ranking/association robustness check here. This is path-specific; do not generalize to other trajectories.'}
(ROOT/'v6_event_TV_peak_link_v27.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
