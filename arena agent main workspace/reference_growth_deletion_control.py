#!/usr/bin/env python3
"""Compute an in-silico reference-growth-loss control for V6 panel genes."""
from pathlib import Path
import sys
import pandas as pd,cobra
from cobra.flux_analysis import single_gene_deletion
ROOT=Path(__file__).resolve().parent;R=ROOT/'revision_reproducibility'
model=cobra.io.load_json_model(str(R/'data/bigg_models/iJO1366.json'))
model.reactions.get_by_id('EX_glc__D_e').lower_bound=-5.0
model.reactions.get_by_id('EX_o2_e').lower_bound=-22.0
base=model.optimize()
if base.status!='optimal':raise RuntimeError(f'baseline status {base.status}')
panel=pd.read_csv(R/'download/novelty_v15_reaction_sampling_e22.csv')['gene_bnumber'].astype(str).tolist()
model_gene_ids={g.id for g in model.genes}
known=[g for g in panel if g in model_gene_ids]
miss=sorted(set(panel)-set(known))
res=single_gene_deletion(model,gene_list=known,method='fba',processes=1)
rows=[]
for gene in known:
 # COBRApy returns a row `ids` set for each deletion.
 row=None
 for _,v in res.iterrows():
  if gene in v['ids']:row=v;break
 if row is None:raise KeyError(f'no knockout result for {gene}')
 growth=float(row['growth']) if pd.notna(row['growth']) else 0.0
 retained=max(0.0,growth/base.objective_value)
 rows.append({'gene_bnumber':gene,'reference_growth':float(base.objective_value),'ko_growth':growth,'growth_retained_fraction':retained,'growth_loss_fraction':max(0.0,1-retained),'essential_at_1e-6':bool(retained<1e-6)})
out=pd.DataFrame(rows).set_index('gene_bnumber').reindex(panel)
out.to_csv(ROOT/'reference_growth_deletion_control.csv')
print({'n_panel':len(panel),'n_simulated':len(rows),'n_unmapped':len(miss),'unmapped':miss[:20],'baseline_growth':base.objective_value,'n_essential':int(out['essential_at_1e-6'].sum()),'median_growth_loss':float(out.growth_loss_fraction.median()),'max_growth_loss':float(out.growth_loss_fraction.max())})
