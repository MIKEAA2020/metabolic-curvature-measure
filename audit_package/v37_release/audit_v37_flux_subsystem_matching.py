#!/usr/bin/env python3
"""Exploratory M3D score-response matching on P0 flux and gene subsystem.

Uses the retained, independently rebuilt P0 gene features (no LPs rerun).
A gene's modal subsystem is the most frequent annotated subsystem among its
GPR-associated reactions; the locked gene max-flux feature is used for deciles.
Matching is descriptive, not causal or confirmatory.
"""
from pathlib import Path
import hashlib,json
import numpy as np,pandas as pd,cobra
from scipy.optimize import linear_sum_assignment
HERE=Path(__file__).resolve().parent
PRED=HERE/'prediction_test/gse4706';MODEL=PRED/'model_source/iJO1366.json'
FEATURES=PRED/'model_features.csv';SCORES=PRED/'kappa_mu_locked_P0.csv'
PGENE=HERE/'V37_M3D_RESPONSE_PER_GENE.csv'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
model=cobra.io.load_json_model(str(MODEL))
subsys={r.id:(r.subsystem if r.subsystem else 'Unspecified') for r in model.reactions}
g2subs={}
for g in model.genes:
    vals=[subsys[r.id] for r in g.reactions]
    if vals:
        counts=pd.Series(vals).value_counts()
        # Stable tie break: alphabetic among equally frequent subsystems.
        top=sorted(counts[counts==counts.max()].index.astype(str))[0]
        g2subs[g.id]={'modal_subsystem':top,'n_associated_reactions':len(vals),'n_subsystems':len(set(vals))}
features=pd.read_csv(FEATURES).set_index('gene')
scores=pd.read_csv(SCORES).set_index('gene')
resp=pd.read_csv(HERE/'V37_M3D_RESPONSE_PER_GENE.csv').set_index('gene_bnumber')
# Ensure the score inputs agree before merging outcomes.
score_gap=(features.kappa_mu_deposited-scores.kappa_mu).abs()
if score_gap.max()>1e-8:raise ValueError(f'P0 score files differ: max gap {score_gap.max()}')
df=resp.join(features[['kappa_mu_deposited','max_associated_abs_flux_P0','n_associated_reactions']],how='inner')
score_identity=(df.kappa_mu_deposited-np.power(10,df.log10_kappa_mu)).abs()
if score_identity.max()>1e-8:raise ValueError(f'M3D and P0 scores differ: max gap {score_identity.max()}')
df=df[df.kappa_mu_deposited>0].copy()
for g in df.index:
    if g not in g2subs:raise ValueError(f'No model reaction mapping for {g}')
df['modal_subsystem']=[g2subs[g]['modal_subsystem'] for g in df.index]
df['model_subsystem_count']=[g2subs[g]['n_subsystems'] for g in df.index]
df['n_associated_reactions_model']=[g2subs[g]['n_associated_reactions'] for g in df.index]
df['log_flux']=np.log10(df.max_associated_abs_flux_P0.clip(lower=1e-12))
df['log_kappa']=np.log10(df.kappa_mu_deposited.clip(lower=1e-12))
if len(df)!=424:raise ValueError(f'Expected 424 score-positive genes; got {len(df)}')
q75=float(df.kappa_mu_deposited.quantile(.75));df['high_kappa']=df.kappa_mu_deposited>=q75
rank=df.max_associated_abs_flux_P0.rank(method='average')
# Persist gene mapping/features before the common-support matching.
df.reset_index(names='gene_bnumber').to_csv(HERE/'V37_FLUX_SUBSYSTEM_GENE_FEATURES.csv',index=False)

def run_binned_match(q):
    bins=pd.qcut(rank,q,labels=False,duplicates='drop').astype(int)
    local=df.copy();local['flux_bin']=bins
    pairs=[];eligible=0;matched_hi=set();matched_lo=set()
    for st,g in local.groupby(['modal_subsystem','flux_bin']):
        hi=g[g.high_kappa];lo=g[~g.high_kappa]
        if hi.empty or lo.empty:continue
        eligible+=1
        cost=np.abs(hi.log_flux.to_numpy()[:,None]-lo.log_flux.to_numpy()[None,:])
        rr,cc=linear_sum_assignment(cost)
        for a,b in zip(rr,cc):
            h=hi.iloc[a];l=lo.iloc[b];matched_hi.add(h.name);matched_lo.add(l.name)
            pairs.append({'design':f'{q}_flux_bins','stratum':f'{st[0]} | b{st[1]}','modal_subsystem':h.modal_subsystem,'flux_bin':int(st[1]),'high_gene':h.name,'low_gene':l.name,'high_kappa':h.kappa_mu_deposited,'low_kappa':l.kappa_mu_deposited,'high_flux':h.max_associated_abs_flux_P0,'low_flux':l.max_associated_abs_flux_P0,'abs_log_flux_gap':abs(h.log_flux-l.log_flux),'same_operon':h.operon_cluster==l.operon_cluster,**{f'high_{c}':h[c] for c in ['max_abs_4time','mean_abs_4time','median_abs_4time','signed_t720']},**{f'low_{c}':l[c] for c in ['max_abs_4time','mean_abs_4time','median_abs_4time','signed_t720']}})
    pairs_df=pd.DataFrame(pairs)
    effects={}
    for c in ['max_abs_4time','mean_abs_4time','median_abs_4time','signed_t720']:
        dif=pairs_df[f'high_{c}']-pairs_df[f'low_{c}'] if len(pairs_df) else pd.Series(dtype=float)
        effects[c]={'matched_mean_difference':float(dif.mean()) if len(dif) else None,'matched_median_difference':float(dif.median()) if len(dif) else None}
    return {'flux_bins':q,'eligible_strata':eligible,'matched_pairs':len(pairs_df),'matched_high_genes':len(matched_hi),'matched_low_genes':len(matched_lo),'unmatched_top_score_genes':int(df.high_kappa.sum()-len(matched_hi)),'median_abs_log10_flux_gap':float(pairs_df.abs_log_flux_gap.median()) if len(pairs_df) else None,'same_operon_pairs':int(pairs_df.same_operon.sum()) if len(pairs_df) else 0,'outcome_differences':effects},pairs_df

match_sens=[];pair_dfs=[]
for q in [2,3,4,5,10]:
    rec,pairs_df=run_binned_match(q);match_sens.append(rec)
    if len(pairs_df):pair_dfs.append(pairs_df)
# No-bin nearest matching within subsystem, keeping only pairs with a <=0.5 log10 flux caliper.
caliper=.5;caliper_pairs=[];eligible_cal=0
for sub,g in df.groupby('modal_subsystem'):
    hi=g[g.high_kappa];lo=g[~g.high_kappa]
    if hi.empty or lo.empty:continue
    cost=np.abs(hi.log_flux.to_numpy()[:,None]-lo.log_flux.to_numpy()[None,:])
    rr,cc=linear_sum_assignment(cost);selected=[(a,b) for a,b in zip(rr,cc) if cost[a,b]<=caliper]
    if selected:eligible_cal+=1
    for a,b in selected:
        h=hi.iloc[a];l=lo.iloc[b]
        caliper_pairs.append({'design':'subsystem_logflux_caliper_0.5','stratum':sub,'modal_subsystem':sub,'flux_bin':None,'high_gene':h.name,'low_gene':l.name,'high_kappa':h.kappa_mu_deposited,'low_kappa':l.kappa_mu_deposited,'high_flux':h.max_associated_abs_flux_P0,'low_flux':l.max_associated_abs_flux_P0,'abs_log_flux_gap':abs(h.log_flux-l.log_flux),'same_operon':h.operon_cluster==l.operon_cluster,**{f'high_{c}':h[c] for c in ['max_abs_4time','mean_abs_4time','median_abs_4time','signed_t720']},**{f'low_{c}':l[c] for c in ['max_abs_4time','mean_abs_4time','median_abs_4time','signed_t720']}})
cal_df=pd.DataFrame(caliper_pairs)
cal_effect={}
for c in ['max_abs_4time','mean_abs_4time','median_abs_4time','signed_t720']:
    dif=cal_df[f'high_{c}']-cal_df[f'low_{c}'] if len(cal_df) else pd.Series(dtype=float)
    cal_effect[c]={'matched_mean_difference':float(dif.mean()) if len(dif) else None,'matched_median_difference':float(dif.median()) if len(dif) else None}
if len(cal_df):pair_dfs.append(cal_df)
pair=pd.concat(pair_dfs,ignore_index=True) if pair_dfs else pd.DataFrame()
raw={}
for c in ['max_abs_4time','mean_abs_4time','median_abs_4time','signed_t720']:
    raw[c]={'unmatched_mean_difference':float(df.loc[df.high_kappa,c].mean()-df.loc[~df.high_kappa,c].mean()),'high_mean':float(df.loc[df.high_kappa,c].mean()),'low_mean':float(df.loc[~df.high_kappa,c].mean())}
report={'source_commit':'c796b8907a00f36f4e951e5ce749a48ad583b92a','method':'Use retained P0 gene flux features; assign one modal subsystem by number of GPR-associated reactions (alphabetical tie-break), then Hungarian-match top-quartile score genes to lower-score genes without replacement within exact (modal subsystem, flux-bin) strata, minimizing log-flux gap. Also report subsystem-only nearest matches with a 0.5 log10-flux caliper. Outcomes are reconstructed M3D response endpoints.',
 'n_genes':int(len(df)),'top_score_threshold':q75,'n_top_score':int(df.high_kappa.sum()),'n_modal_subsystems':int(df.modal_subsystem.nunique()),'max_flux_feature_score_file_difference':float(score_gap.max()),'max_M3D_vs_P0_score_difference':float(score_identity.max()),'raw_group_differences':raw,'binned_matching_sensitivity':match_sens,'subsystem_only_flux_caliper':{'log10_flux_caliper':caliper,'eligible_subsystems':eligible_cal,'matched_pairs':len(cal_df),'matched_high_genes':int(cal_df.high_gene.nunique()) if len(cal_df) else 0,'outcome_differences':cal_effect},
 'input_sha256':{str(p.relative_to(HERE)):sha(p) for p in [MODEL,FEATURES,SCORES,HERE/'V37_M3D_RESPONSE_PER_GENE.csv']},
 'interpretation':'The intersection of score, modal subsystem and P0 flux strata has poor common support: only a small subset of the 110 top-quartile genes can be matched, even under coarse bins. Matched differences vary with the coarsening choice and involve few pairs, so they do not identify a stable conditional association. The modal-subsystem assignment collapses multi-reaction GPRs; P0 flux is model-derived, not a biological measurement. Matching does not adjust for operon/TRN/iModulon dependence; no inferential p-values or CIs are claimed. This is a diagnostic of limited overlap, not evidence for or against causality or active-set-specific biology.'}
(HERE/'V37_FLUX_SUBSYSTEM_MATCH_AUDIT.json').write_text(json.dumps(report,indent=2)+'\n')
pair.to_csv(HERE/'V37_FLUX_SUBSYSTEM_MATCHED_PAIRS.csv',index=False)
print(json.dumps(report,indent=2))
