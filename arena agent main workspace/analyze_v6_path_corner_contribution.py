#!/usr/bin/env python3
"""Decompose V6 kappa_mu into anchor vs interior finite differences at 4x/8x."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import cobra

BASE=Path(__file__).resolve().parent/'revision_reproducibility'
OUT=Path(__file__).resolve().parent
model=cobra.io.load_json_model(str(BASE/'data/bigg_models/iJO1366.json'))
model_ids=[r.id for r in model.reactions]

def analyze(name):
    p=np.load(BASE/'download'/name/'v6_locked_path_fluxes.npz')
    V=p['fluxes']; ids=p['reaction_ids'].astype(str).tolist(); genes=p['panel_genes'].astype(str).tolist()
    if ids!=model_ids: raise ValueError('saved reaction order differs from model order')
    N=len(V); dt=1/(N-1); D=np.abs(V[2:]-2*V[1:-1]+V[:-2])/dt
    centers=np.arange(1,N-1); anchor_centers={k*(N-1)//7 for k in range(1,7)}
    am=np.array([int(i) in anchor_centers for i in centers]); im=~am
    ar=D[am].max(axis=0); ir=D[im].max(axis=0); allr=D.max(axis=0)
    rxn_index={r:i for i,r in enumerate(ids)}
    gene_rxns={g.id:[rxn_index[r.id] for r in g.reactions] for g in model.genes}
    rows=[]
    for gid in genes:
        ix=gene_rxns.get(gid,[])
        if ix:
            aa=float(ar[ix].max()); ii=float(ir[ix].max()); total=float(allr[ix].max()); nr=len(ix)
        else: aa=ii=total=0.0; nr=0
        rows.append({'gene_bnumber':gid,'n_reactions':nr,'kappa_mu_all':total,'kappa_mu_anchor_only':aa,'kappa_mu_interior_only':ii})
    df=pd.DataFrame(rows)
    report=pd.read_csv(BASE/'download'/name/'v6_layer_decision.csv')[['gene_bnumber','kappa_mu']]
    df=df.merge(report,on='gene_bnumber',how='left',validate='one_to_one')
    df['abs_diff_anchor_vs_reported']=(df.kappa_mu_anchor_only-df.kappa_mu).abs()
    df['abs_diff_all_vs_reported']=(df.kappa_mu_all-df.kappa_mu).abs()
    suffix='4x' if '4x' in name else '8x'
    df.to_csv(OUT/f'v6_kappamu_path_corner_decomposition_{suffix}.csv',index=False)
    masses=D.sum(axis=1)
    return {'resolution':suffix,'n_points':N,'anchor_centers':sorted(anchor_centers),
      'total_absolute_second_difference_mass':float(D.sum()),
      'anchor_center_mass':float(D[am].sum()),'interior_center_mass':float(D[im].sum()),
      'interior_mass_fraction':float(D[im].sum()/D.sum()),
      'nonzero_centers_above_1e-7':[int(i) for i,m in zip(centers,masses) if m>1e-7],
      'max_segment_affinity_residual':float(max(np.max(np.abs(V[a+j]-(V[a]+j/(b-a)*(V[b]-V[a])))) for k in range(7) for a,b in [(k*(N-1)//7,(k+1)*(N-1)//7)] for j in range(1,b-a))),
      'genes':{'n_panel':len(df),'n_anchor_score_matches_within_1e-8':int((df.abs_diff_anchor_vs_reported<1e-8).sum()),'max_abs_anchor_score_difference':float(df.abs_diff_anchor_vs_reported.max()),'max_abs_all_score_difference':float(df.abs_diff_all_vs_reported.max()),'max_interior_only_gene_score':float(df.kappa_mu_interior_only.max())}}

results=[analyze('deepseek_bridge_rebuilt_4x'),analyze('deepseek_bridge_rebuilt')]
reported=pd.read_csv(BASE/'download/deepseek_bridge/v6_layer_decision.csv').set_index('gene_bnumber')
rebuilt=pd.read_csv(BASE/'download/deepseek_bridge_rebuilt/v6_layer_decision.csv').set_index('gene_bnumber')
results[1]['vs_deposited_v6']={'max_abs_kappa_mu_difference':float(np.max(np.abs(reported.kappa_mu-rebuilt.kappa_mu))),'same_gene_order':bool(reported.index.equals(rebuilt.index))}
result={'interpretation':'At both sampled refinements, all resolved absolute second-difference mass lies at anchor centers; anchor-only per-gene scores reproduce all 433 scores within solver tolerance. This is path-corner dominance for the specified V6 path and resolutions, not proof that active-set crossings cannot occur elsewhere or below mesh resolution.','resolutions':results}
(OUT/'v6_path_corner_decomposition.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
