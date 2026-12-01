#!/usr/bin/env python3
"""Compare independently regenerated V6 reference trajectories at 4x and 8x."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy import stats
B=Path(__file__).resolve().parent/'revision_reproducibility'/'download'

def metrics(name):
 p=np.load(B/name/'v6_locked_path_fluxes.npz');V=p['fluxes'];N=len(V);dt=1/(N-1)
 D=np.abs(V[2:]-2*V[1:-1]+V[:-2])/dt
 centers=np.arange(1,N-1); anchors={k*(N-1)//7 for k in range(1,7)}
 am=float(D[np.isin(centers,list(anchors))].sum()); im=float(D[~np.isin(centers,list(anchors))].sum())
 residuals=[]
 for k in range(7):
  a,b=k*(N-1)//7,(k+1)*(N-1)//7
  residuals.extend(float(np.max(np.abs(V[a+j]-(V[a]+j/(b-a)*(V[b]-V[a]))))) for j in range(1,b-a))
 scores=pd.read_csv(B/name/'v6_layer_decision.csv').set_index('gene_bnumber')
 return {'n_points':N,'total_l1_second_difference_mass':float(D.sum()),'anchor_mass':am,'interior_mass':im,'interior_mass_fraction':im/float(D.sum()),'max_anchor_interval_affinity_residual':max(residuals),'scores':scores}

a=metrics('deepseek_bridge_rebuilt_4x');b=metrics('deepseek_bridge_rebuilt')
out={k:v for k,v in a.items() if k!='scores'}
out['refinement_8x']={k:v for k,v in b.items() if k!='scores'}
for col in ['kappa_mu','kappa_v_lex']:
 x=a['scores'][col].to_numpy(float);y=b['scores'][col].to_numpy(float);ok=(x>0)&(y>0)
 out.setdefault('score_comparison',{})[col]={'n_positive':int(ok.sum()),'max_abs_difference':float(np.max(np.abs(x-y))),'pearson_log_scores':float(stats.pearsonr(np.log10(x[ok]),np.log10(y[ok])).statistic),'spearman':float(stats.spearmanr(x[ok],y[ok]).statistic)}
# Compare regenerated 8x values with the checked-in V6 artifact.
orig=pd.read_csv(B/'deepseek_bridge/v6_layer_decision.csv').set_index('gene_bnumber')
new=b['scores']
out['8x_vs_deposited_locked_score']={}
for col in ['kappa_mu','kappa_v_lex']:
 out['8x_vs_deposited_locked_score'][col]={'max_abs_difference':float(np.max(np.abs(orig[col].to_numpy(float)-new[col].to_numpy(float)))),'same_gene_order':bool(orig.index.equals(new.index))}
( Path(__file__).resolve().parent/'v6_refinement_comparison.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2,default=lambda x:None))
