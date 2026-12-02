#!/usr/bin/env python3
"""Rebuild the v37 top-quartile PRECISE regulon enrichment join.

Inputs are frozen beside this script. Reproduces the 424-gene nonzero-score
background, empirical 75th-percentile cutoff including ties, 31 testable
regulons, Fisher-greater tests, BH adjustment, and CRP activation/repression
Mann-Whitney contrasts. Also writes an explicit per-gene score/annotation join.
This is an audit/reproducibility check; it does not strengthen causal claims.
"""
from pathlib import Path
import hashlib, json
import numpy as np
import pandas as pd
from scipy.stats import fisher_exact, mannwhitneyu

ROOT=Path(__file__).resolve().parent
IN=ROOT/'regulon_score_join_inputs'
SCORE=IN/'kappa_mu_locked_P0.csv'
TRN=IN/'TRN.csv'
REF=IN/'v17_insight_substantiation_reference.json'
OUT_GENE=ROOT/'V37_REGULON_SCORE_JOINED_GENES.csv'
OUT_ROWS=ROOT/'V37_REGULON_SCORE_JOIN_MEMBERSHIPS.csv'
OUT_SUMMARY=ROOT/'V37_REGULON_SCORE_JOIN_AUDIT.json'
OUT_RUN=ROOT/'V37_REGULON_SCORE_JOIN_RUN.txt'

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def bh(pvals):
    p=np.asarray(pvals,float);n=len(p);order=np.argsort(p);r=p[order]*n/(np.arange(n)+1)
    r=np.minimum.accumulate(r[::-1])[::-1];out=np.empty(n);out[order]=np.minimum(r,1.0);return out

def main():
    s=pd.read_csv(SCORE)
    if not {'gene','kappa_mu'}.issubset(s.columns):raise ValueError('score input missing gene/kappa_mu')
    if s.gene.duplicated().any():raise ValueError('duplicate gene IDs in score input')
    pos=s.loc[s.kappa_mu>0,['gene','kappa_mu']].copy()
    bg=set(pos.gene.astype(str));cut=float(pos.kappa_mu.quantile(.75))
    pos['top_quartile']=pos.kappa_mu>=cut
    top=set(pos.loc[pos.top_quartile,'gene'].astype(str))
    tr=pd.read_csv(TRN)
    if not {'regulator','gene_id','effect'}.issubset(tr.columns):raise ValueError('TRN fields not as expected')
    tr['gene_id']=tr.gene_id.astype(str)
    groups={str(k):g.copy() for k,g in tr.groupby('regulator',sort=True)}
    tested={k:(set(g.gene_id)&bg) for k,g in groups.items() if len(set(g.gene_id)&bg)>=8}
    rows=[];memberships=[];gene_sets={g:[] for g in bg}
    for reg,targs in tested.items():
        a=len(targs&top);b=len(top)-a;c=len(targs)-a;d=len(bg)-len(top)-c
        odds,p=fisher_exact([[a,b],[c,d]],alternative='greater')
        gene_sets_for=sorted(targs)
        rows.append({'regulon':reg,'n_panel_targets':len(targs),'n_top_targets':a,
            'expected_top_targets':len(top)*len(targs)/len(bg),'fold_enrichment':(a/len(top))/(len(targs)/len(bg)),
            'odds_ratio':float(odds),'p_fisher_greater':float(p),'target_genes':';'.join(gene_sets_for),
            'top_target_genes':';'.join(sorted(targs&top))})
        for gene in targs:
            gene_sets[gene].append(reg)
            effect_values=sorted(set(tr.loc[(tr.regulator==reg)&(tr.gene_id==gene),'effect'].dropna().astype(str)))
            memberships.append({'gene':gene,'regulon':reg,'effect':';'.join(effect_values),'top_quartile':gene in top})
    q=bh([r['p_fisher_greater'] for r in rows])
    for r,v in zip(rows,q):r['q_BH_31']=float(v)
    rows.sort(key=lambda z:z['p_fisher_greater'])
    pos['gene']=pos.gene.astype(str)
    pos['regulon_memberships']=pos.gene.map(lambda g:';'.join(sorted(gene_sets[g])))
    pos['n_tested_regulons']=pos.gene.map(lambda g:len(gene_sets[g]))
    pos.sort_values(['top_quartile','kappa_mu','gene'],ascending=[False,False,True]).to_csv(OUT_GENE,index=False)
    pd.DataFrame(memberships).sort_values(['regulon','gene']).to_csv(OUT_ROWS,index=False)
    ref=json.loads(REF.read_text())['I_menu_order']['regulon']['top_regulons']
    by={r['regulon']:r for r in rows}
    checks=[]
    for old in ref:
        new=by[old['set']]
        checks.append({'regulon':old['set'],'count_exact':new['n_panel_targets']==old['n_targets_in_bg'] and new['n_top_targets']==old['n_in_top'],
            'max_numeric_abs_difference':max(abs(new['expected_top_targets']-old['expected']),abs(new['fold_enrichment']-old['fold']),abs(new['odds_ratio']-old['OR']),abs(new['p_fisher_greater']-old['p']),abs(new['q_BH_31']-old['p_bh']))})
    if len(bg)!=424 or len(top)!=110 or len(tested)!=31 or sum(r['q_BH_31']<.10 for r in rows)!=11:
        raise AssertionError('core score/regulon panel counts do not match manuscript specification')
    if not all(c['count_exact'] and c['max_numeric_abs_difference']<1e-12 for c in checks):
        raise AssertionError('archived V17 reference comparison failed')
    crp=groups['crp'];effect_stats={}
    for label,sym in [('activation','+'),('repression','-')]:
        targ=set(crp.loc[crp.effect.astype(str)==sym,'gene_id'])&bg
        x=pos.loc[pos.gene.isin(targ),'kappa_mu'].to_numpy();y=pos.loc[~pos.gene.isin(targ),'kappa_mu'].to_numpy()
        effect_stats[label]={'target_n':len(targ),'median_target_kappa_mu':float(np.median(x)),
            'median_rest_kappa_mu':float(np.median(y)),'mann_whitney_greater_p':float(mannwhitneyu(x,y,alternative='greater').pvalue),
            'target_genes':';'.join(sorted(targ))}
    p2=[effect_stats[k]['mann_whitney_greater_p'] for k in ('activation','repression')]
    q2=bh(p2)
    for k,v in zip(('activation','repression'),q2):effect_stats[k]['q_BH_two_contrasts']=float(v)
    report={'source_data_commit':'9085e1c57ce50915765e42c989642e3331471c5c','annotation_data_commit':'c796b8907a00f36f4e951e5ce749a48ad583b92a',
      'method':{'score':'kappa_mu from locked P0 score CSV','background':'all genes with kappa_mu > 0',
        'top_group':'score >= empirical 75th percentile; ties included','enrichment':'one-sided Fisher exact (greater), BH over all 31 regulons with >=8 panel targets',
        'CRP_effect_split':'Mann-Whitney greater tests; BH over activation/repression pair'},
      'n_score_rows':int(len(s)),'n_positive_background':len(bg),'top_quartile_cutoff':cut,'n_top_quartile_including_ties':len(top),
      'n_regulons_in_TRN':len(groups),'n_tested_regulons':len(tested),'n_BH_q_lt_0_10':int(sum(r['q_BH_31']<.1 for r in rows)),
      'top_regulons':rows,'CRP_activation_repression':effect_stats,
      'archived_reference_comparison':{'reference':'v17_insight_substantiation.json','rows_compared':len(checks),'all_counts_exact':all(c['count_exact'] for c in checks),'max_abs_numeric_difference':max(c['max_numeric_abs_difference'] for c in checks),'checks':checks},
      'input_sha256':{p.name:sha(p) for p in (SCORE,TRN,REF)},
      'output_sha256':{'V37_REGULON_SCORE_JOINED_GENES.csv':sha(OUT_GENE),'V37_REGULON_SCORE_JOIN_MEMBERSHIPS.csv':sha(OUT_ROWS)},
      'interpretation':'The score-to-TRN join and reported enrichment values reproduce from frozen score and annotation files. This closes that specific numerical join/provenance gap. It does not establish causal regulation, flux-independent enrichment, or annotation-overlap-robust uncertainty.'}
    OUT_SUMMARY.write_text(json.dumps(report,indent=2)+'\n')
    lines=['V37 REGULON SCORE JOIN REPRODUCTION','',f'Positive-score background: {len(bg)} genes',f'Top quartile including ties: {len(top)} genes; cutoff={cut:.16g}',f'Tested regulons: {len(tested)}; BH q<0.10: {report["n_BH_q_lt_0_10"]}',
      f'Archived V17 comparison: {len(checks)} rows; all counts exact={report["archived_reference_comparison"]["all_counts_exact"]}; max abs difference={report["archived_reference_comparison"]["max_abs_numeric_difference"]:.3g}',
      'CRP activation: n={target_n}, median target/rest={median_target_kappa_mu:.4f}/{median_rest_kappa_mu:.4f}, p={mann_whitney_greater_p:.7g}, BH q={q_BH_two_contrasts:.7g}'.format(**effect_stats['activation']),
      'CRP repression: n={target_n}, median target/rest={median_target_kappa_mu:.4f}/{median_rest_kappa_mu:.4f}, p={mann_whitney_greater_p:.7g}, BH q={q_BH_two_contrasts:.7g}'.format(**effect_stats['repression']),
      'PASS: original top-12 regulon enrichment values reproduced to <1e-12 and target counts exactly.','See V37_REGULON_SCORE_JOIN_AUDIT.json and the two row-level CSVs.']
    OUT_RUN.write_text('\n'.join(lines)+'\n')
    print('\n'.join(lines))
if __name__=='__main__':main()
