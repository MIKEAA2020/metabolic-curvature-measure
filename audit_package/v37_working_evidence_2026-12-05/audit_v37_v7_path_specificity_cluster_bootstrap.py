#!/usr/bin/env python3
"""Cross-path x cross-response P0/P1/P2 specificity with operon bootstrap."""
from pathlib import Path
import hashlib,json
import numpy as np,pandas as pd
from scipy import stats
ROOT=Path('/home/user');A=ROOT/'audit_package';BASE=ROOT/'revision_reproducibility'
P0=A/'regulon_score_join_inputs/kappa_mu_locked_P0.csv';P1=A/'V37_P1_FRESH_PER_GENE.csv';P2=A/'V37_P2_FRESH_PER_GENE.csv';E24=BASE/'download/novelty_v17_option_a_e24.csv';GI=BASE/'data/precise/data/gene_info.csv'
B=20000;SEED=7
p0=pd.read_csv(P0).set_index('gene');p1=pd.read_csv(P1).set_index('gene');p2=pd.read_csv(P2).set_index('gene');e=pd.read_csv(E24).set_index('gene_bnumber');genes=list(e.index)
expr=pd.read_csv(P1).set_index('gene').response_abs_M9_anaerobic_vs_aerobic
resp=pd.DataFrame(index=genes);resp['carbon']=e[['fc_m3d_stationary_135min','fc_m3d_stationary_330min','fc_m3d_stationary_480min','fc_m3d_stationary_720min']].abs().max(axis=1);resp['anaerobic']=expr.reindex(genes);resp['acetate']=e.fc_m3d_acetate.abs()
scores=pd.DataFrame({'P0':p0.kappa_mu,'P1':p1.kappa_mu,'P2':p2.kappa_mu}).reindex(genes)
ops=pd.read_csv(GI,index_col=0).operon.reindex(genes).fillna('NA').astype(str)
df=scores.join(resp);df['operon']=ops
# Common positive-score complete-case panel across all three paths/responses.
df=df.replace([np.inf,-np.inf],np.nan).dropna(subset=['P0','P1','P2','carbon','anaerobic','acetate','operon'])
df=df[(df[['P0','P1','P2']]>0).all(axis=1)].copy();df['logP0']=np.log10(df.P0);df['logP1']=np.log10(df.P1);df['logP2']=np.log10(df.P2)
scorecols={'P0':'logP0','P1':'logP1','P2':'logP2'}
def cor(x,y):return float(stats.pearsonr(x,y).statistic)
# Cluster bootstrap by operon: sample clusters with replacement, carry all member genes.
clusters=[np.flatnonzero(df.operon.to_numpy()==op) for op in pd.unique(df.operon)];rng=np.random.default_rng(SEED)
def bootdiff(a,b,y):
 vals=[];G=len(clusters)
 for _ in range(B):
  sel=rng.integers(0,G,G);idx=np.concatenate([clusters[i] for i in sel]);xx=df.iloc[idx]
  try: vals.append(cor(xx[a].to_numpy(float),xx[y].to_numpy(float))-cor(xx[b].to_numpy(float),xx[y].to_numpy(float)))
  except Exception: continue
 vals=np.asarray(vals,float);return {'B_valid':int(len(vals)),'ci95':[float(np.quantile(vals,.025)),float(np.quantile(vals,.975))],'bootstrap_probability_diff_le_0':float(np.mean(vals<=0)),'bootstrap_median':float(np.median(vals))}
mat={}
for s in ['P0','P1','P2']:
 mat[s]={}
 for y in ['carbon','anaerobic','acetate']:
  mat[s][y]={'pearson_r_logscore':cor(df[scorecols[s]].to_numpy(float),df[y].to_numpy(float)),'spearman_rho_rawscore':float(stats.spearmanr(df[s],df[y]).statistic)}
comparisons=[]
for y,matched in [('carbon','P0'),('anaerobic','P1'),('acetate','P2')]:
 for other in ['P0','P1','P2']:
  if other==matched:continue
  a=scorecols[matched];b=scorecols[other]
  comparisons.append({'response':y,'matched_score':matched,'comparison_score':other,'r_matched':cor(df[a],df[y]),'r_other':cor(df[b],df[y]),'r_difference':cor(df[a],df[y])-cor(df[b],df[y]),'cluster_bootstrap':bootdiff(a,b,y)})
out={'status':'Exploratory cross-path/cross-response specificity check on the intersection with positive scores for all paths; 20k paired operon-cluster bootstrap replicates.','n_genes':int(len(df)),'n_operons':int(df.operon.nunique()),'score_response_correlation_matrix':mat,'matched_minus_mismatched_comparisons':comparisons,'bootstrap_seed':SEED,'bootstrap_replicates':B,'caveats':['All comparisons are exploratory and unadjusted across paths/responses.','Cluster bootstrap preserves within-operon gene bundles, not shared regulons or all transcriptome dependence.','Score and response scales/aggregations differ by path; matching does not imply causal specificity.','P1 and P2 are outside the V6 certified domain in part; same model/engine, no independent builder.'],'inputs_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [P0,P1,P2,E24,GI]}}
(A/'V37_V7_PATH_SPECIFICITY_CLUSTER_BOOTSTRAP.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
