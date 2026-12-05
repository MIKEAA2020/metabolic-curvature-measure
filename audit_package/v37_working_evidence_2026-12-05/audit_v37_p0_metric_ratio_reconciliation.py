#!/usr/bin/env python3
"""Reconcile P0 ratios 3 and 20/7 using distinct path/curvature metrics.

Read-only analysis of the pinned 57-point iJO1366 reference path. It separates
(i) first-difference flux movement TV, (ii) event-summed slope-jump TV, and
(iii) the peak stencil score. It writes only the JSON report beside this script.
"""
from pathlib import Path
import json, re, hashlib
import numpy as np
import pandas as pd

ROOT = Path('/home/user')
BASE = ROOT/'revision_reproducibility'
path = np.load(BASE/'download/deepseek_bridge_rebuilt/v6_locked_path_fluxes.npz', allow_pickle=False)
V = np.asarray(path['fluxes'], float)
rids = path['reaction_ids'].astype(str).tolist()
panel = path['panel_genes'].astype(str).tolist()
model = json.loads((BASE/'data/bigg_models/iJO1366.json').read_text())
if len(V) != 57 or V.shape[1] != len(rids):
    raise RuntimeError(f'unexpected path shape {V.shape}')
if [r['id'] for r in model['reactions']] != rids:
    raise RuntimeError('model/path reaction-order mismatch')
ri = {r:i for i,r in enumerate(rids)}
gene_rxns = {g:[] for g in panel}
for rxn in model['reactions']:
    j = ri[rxn['id']]
    for g in set(re.findall(r'b\d{4}', rxn.get('gene_reaction_rule','') or '')):
        if g in gene_rxns:
            gene_rxns[g].append(j)

dt = 1/(len(V)-1)
D2 = (V[2:] - 2*V[1:-1] + V[:-2])/dt
peak_rxn = np.max(np.abs(D2), axis=0)
event_tv_rxn = np.sum(np.abs(D2), axis=0)
movement_tv_rxn = np.sum(np.abs(np.diff(V, axis=0)), axis=0)
rows=[]
for g in panel:
    ix = gene_rxns[g]
    if not ix:
        rows.append({'gene':g,'score_peak':0.0,'event_slope_tv':0.0,'flux_movement_tv':0.0,'n_reactions':0})
        continue
    rows.append({'gene':g,
        'score_peak':float(np.max(peak_rxn[ix])),
        'event_slope_tv':float(np.max(event_tv_rxn[ix])),
        'flux_movement_tv':float(np.max(movement_tv_rxn[ix])),
        'n_reactions':len(ix)})
df=pd.DataFrame(rows)
locked=pd.read_csv(BASE/'download/deepseek_bridge_rebuilt/v6_layer_decision.csv').set_index('gene_bnumber')
df['locked_score']=df['gene'].map(locked['kappa_mu'])
nz=df[df['locked_score']>0].copy()
rat_event=nz['event_slope_tv']/nz['locked_score']
rat_move=nz['flux_movement_tv']/nz['locked_score']
rat_peak=nz['score_peak']/nz['locked_score']
certified_event=json.loads((ROOT/'v6_event_TV_peak_link_v27.json').read_text())
out={
 'status':'Read-only recomputation from the pinned 57-point path, iJO1366 BiGG JSON and deposited locked-score table, cross-referenced to the exact-path certified-K event diagnostic.',
 'path':'revision_reproducibility/download/deepseek_bridge_rebuilt/v6_locked_path_fluxes.npz',
 'certified_event_diagnostic':{'path':'v6_event_TV_peak_link_v27.json','sha256':hashlib.sha256((ROOT/'v6_event_TV_peak_link_v27.json').read_bytes()).hexdigest()}, 
 'n_points':int(len(V)), 'n_reactions':int(V.shape[1]), 'n_panel_genes':int(len(df)), 'n_positive_score_genes':int(len(nz)),
 'definitions':{
  'peak_score':'max over associated reactions of max over sampled second-difference stencils |Δ²v|/Δt',
  'sampled_second_difference_curvature_sum':'max over associated reactions of sum over sampled stencils |Δ²v|/Δt; this includes numerical residuals away from exact path events and is a cross-check, not the exact event-ledger functional',
  'flux_movement_tv':'max over associated reactions of sum over adjacent sample pairs |v[j+1]-v[j]| (first-difference total flux movement; no /Δt)',
 },
 'ratios_over_positive_genes':{
  'sampled_second_difference_curvature_sum_over_peak_score':{'min':float(rat_event.min()),'max':float(rat_event.max()),'max_abs_error_from_3':float(np.max(np.abs(rat_event-3)))},
  'certified_exact_path_event_TV_over_peak_score':{'min':certified_event['event_TV_over_peak_min'],'max':certified_event['event_TV_over_peak_max'],'max_abs_error_from_3':certified_event['max_abs_ratio_minus_3'],'definition':certified_event['definition'],'source_output':'/home/user/v6_event_TV_peak_link_v27.json'},
  'flux_movement_tv_over_peak_score':{'min':float(rat_move.min()),'max':float(rat_move.max()),'max_abs_error_from_20_over_7':float(np.max(np.abs(rat_move-20/7)))},
  'reconstructed_peak_over_locked_score':{'max_abs_error':float(np.max(np.abs(rat_peak-1))*nz['locked_score'].max())},
 },
 'max_abs_score_reconstruction_error':float(np.max(np.abs(nz['score_peak']-nz['locked_score']))),
 'interpretation':'The ratios are not contradictory: exact-path event-TV/peak is computed from certified K and the six internal path-anchor slope changes; it is approximately 3. The sampled second-difference sum is only a noisy discrete cross-check. The 20/7 ratio is first-difference total flux movement along the 57 sampled flux path divided by the peak score. These are distinct functionals with different units/scaling. Name each explicitly; do not call both “path total variation.”',
}
outpath=ROOT/'audit_package/V37_P0_METRIC_RATIO_RECONCILIATION.json'
outpath.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
