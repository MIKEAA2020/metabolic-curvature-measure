#!/usr/bin/env python3
"""Audit which gene-associated reaction maximizes V6 peak curvature vs flux level."""
from pathlib import Path
import json
import numpy as np,pandas as pd,cobra
from scipy import stats
ROOT=Path(__file__).resolve().parent;BASE=ROOT/'revision_reproducibility'
p=np.load(BASE/'download/deepseek_bridge_rebuilt/v6_locked_path_fluxes.npz');V=p['fluxes'];rids=p['reaction_ids'].astype(str).tolist();genes=p['panel_genes'].astype(str).tolist()
model=cobra.io.load_json_model(str(BASE/'data/bigg_models/iJO1366.json'))
if [r.id for r in model.reactions]!=rids:raise RuntimeError('reaction order mismatch')
D=np.abs(V[2:]-2*V[1:-1]+V[:-2])/(1/(len(V)-1));peakK=D.max(axis=0);maxV=np.abs(V).max(axis=0)
ridx={r:i for i,r in enumerate(rids)};rxns={g.id:[ridx[r.id] for r in g.reactions] for g in model.genes}
rows=[]
for g in genes:
 ix=rxns.get(g,[])
 if not ix:continue
 kv=peakK[ix];mv=maxV[ix];kmax=float(kv.max());vmax=float(mv.max())
 ktol=max(1e-12,1e-10*abs(kmax));vtol=max(1e-12,1e-10*abs(vmax))
 kset={ix[j] for j,x in enumerate(kv) if kmax-x<=ktol};vset={ix[j] for j,x in enumerate(mv) if vmax-x<=vtol}
 kr=ix[int(np.argmax(kv))];vr=ix[int(np.argmax(mv))]
 rows.append({'gene_bnumber':g,'kappa_peak':kmax,'kappa_argmax_reaction':rids[kr],'kappa_argmax_center':int(np.argmax(D[:,kr])+1),'max_abs_flux':vmax,'flux_argmax_reaction':rids[vr],'same_first_argmax_reaction':kr==vr,'tied_kappa_reactions':len(kset),'tied_flux_reactions':len(vset),'argmax_sets_intersect':bool(kset&vset),'n_reactions':len(ix),'selected_reaction_maxflux':float(maxV[kr]),'selected_reaction_kappa':float(peakK[kr])})
d=pd.DataFrame(rows);d=d[(d.kappa_peak>0)&(d.max_abs_flux>0)]
# Relation between per-gene values and argmax identity.
summary={'n_nonzero_genes':len(d),'fraction_same_first_argmax_identity':float(d.same_first_argmax_reaction.mean()),'n_same_first_identity':int(d.same_first_argmax_reaction.sum()),'fraction_argmax_sets_intersect':float(d.argmax_sets_intersect.mean()),'n_intersecting_argmax_sets':int(d.argmax_sets_intersect.sum()),'genes_with_any_kappa_ties':int((d.tied_kappa_reactions>1).sum()),'genes_with_any_flux_ties':int((d.tied_flux_reactions>1).sum()),'spearman_log_kappa_vs_log_max_flux':float(stats.spearmanr(np.log10(d.kappa_peak),np.log10(d.max_abs_flux)).statistic),'pearson_log_kappa_vs_log_max_flux':float(stats.pearsonr(np.log10(d.kappa_peak),np.log10(d.max_abs_flux)).statistic),'reaction_count_strata':{},'top_argmax_reaction_pairs':d.groupby(['kappa_argmax_reaction','flux_argmax_reaction']).size().sort_values(ascending=False).head(20).rename('n_genes').reset_index().to_dict(orient='records')}
for n,g in d.groupby('n_reactions'):
 if len(g)>=5:summary['reaction_count_strata'][str(int(n))]={'n':len(g),'same_first_identity_fraction':float(g.same_first_argmax_reaction.mean()),'argmax_sets_intersect_fraction':float(g.argmax_sets_intersect.mean()),'spearman':float(stats.spearmanr(np.log10(g.kappa_peak),np.log10(g.max_abs_flux)).statistic) if g.max_abs_flux.nunique()>1 else None}
d.to_csv(ROOT/'v6_peak_reaction_flux_alignment.csv',index=False);(ROOT/'v6_peak_reaction_flux_alignment.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
