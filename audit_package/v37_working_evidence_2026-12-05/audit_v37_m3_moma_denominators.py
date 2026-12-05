#!/usr/bin/env python3
"""Recompute M3/MOMA row denominators and endpoint-statistic labels."""
from pathlib import Path
import csv,json,hashlib,sys
import numpy as np
import pandas as pd
from scipy.stats import spearmanr,binomtest
from cobra.io import load_json_model
ROOT=Path('/home/user');A=ROOT/'audit_package';D=A/'multiplicity_inputs/m1_m3'
PAIRS=D/'m3_pairs.csv';PATH=D/'m3_path.csv';V17=A/'multiplicity_inputs/v17_insight_substantiation.json'
MODEL=A/'m1_detector_inputs/data__bigg_models__iML1515.json'
GPR_ENGINE=A/'prediction_test/gse4706/model_source/lp_engine.py'
sys.path.insert(0,str(GPR_ENGINE.parent))
from lp_engine import gpr_dnf

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
p=pd.read_csv(PAIRS);m=pd.read_csv(PATH)
def key(a,b):return tuple(sorted((str(a),str(b))))
p['unordered_key']=[key(a,b) for a,b in zip(p.g1,p.g2)]
m['unordered_key']=[key(a,b) for a,b in zip(m.g1,m.g2)]
sl=p[p.SL.astype(str).str.lower().eq('true')]
sl_unique=sorted(set(sl.unordered_key))
model=load_json_model(str(MODEL));dnf=gpr_dnf(model)
def has_or_redundancy(pair):
 g1,g2=pair
 for clauses in dnf.values():
  for i,c1 in enumerate(clauses):
   for j,c2 in enumerate(clauses):
    if i!=j and g1 in c1 and g2 in c2:return True
 return False
sl_or_rows=int(sum(has_or_redundancy((str(r.g1),str(r.g2))) for r in sl.itertuples()))
sl_or_unique=int(sum(has_or_redundancy(pair) for pair in sl_unique))
counts=m.groupby('unordered_key').size().sort_values(ascending=False)
chi_cut=1e-9
non_sl=~m.SL.astype(str).str.lower().eq('true')
chi_pos=m.chi>chi_cut
eligible=(m.kappa_i+m.kappa_j)>0
eligible &= (m.h_loop_ifirst+m.h_loop_jfirst)>1e-6
sub=m[eligible].copy()
sub['P']=(sub.kappa_i-sub.kappa_j)/(sub.kappa_i+sub.kappa_j)
sub['A']=(sub.h_loop_ifirst-sub.h_loop_jfirst)/(sub.h_loop_ifirst+sub.h_loop_jfirst+1e-12)
rho,pval=spearmanr(sub.P,sub.A)
same=int((np.sign(sub.P)==np.sign(sub.A)).sum())
summary=json.loads(V17.read_text())['II_construction_order']
slcenter=float(sl.kappa_ij.median())
out={
 'status':'Read-only recomputation from pinned pair/path tables; source semantics checked against m3_epistasis_path_dependence.py at pinned commit c796b8907a00f36f4e951e5ce749a48ad583b92a.',
 'inputs':{str(x.relative_to(ROOT)):sha(x) for x in [PAIRS,PATH,V17,MODEL,GPR_ENGINE]},
 'pair_table':{'rows':int(len(p)),'unique_unordered_pairs':int(p.unordered_key.nunique()),'synthetic_lethal_rows':int(len(sl)),'synthetic_lethal_unique_unordered_pairs':int(len(sl_unique)),'duplicate_unordered_pair_rows':int(len(p)-p.unordered_key.nunique()),'sl_duplicate_pair_rows':int(len(sl)-len(sl_unique))},
 'synthetic_lethal_checks':{'all_single_growth_above_1e-6':bool(((sl.growth_i>1e-6)&(sl.growth_j>1e-6)).all()),'all_double_growth_at_or_below_1e-6':bool((sl.growth_ij<=1e-6).all()),'both_single_kappa_below_1e-12_rows':int(((sl.kappa_i<1e-12)&(sl.kappa_j<1e-12)).sum()),'kappa_ij_main_tie_cluster_center_median':slcenter,'rows_within_1e-6_of_main_cluster':int((np.abs(sl.kappa_ij-slcenter)<=1e-6).sum()),'outlier_kappa_ij_values':[float(x) for x in sl.loc[np.abs(sl.kappa_ij-slcenter)>1e-6,'kappa_ij']],'OR_redundancy_rows_checked':int(len(sl)),'OR_redundancy_rows_supported_by_iML1515_GPR':sl_or_rows,'OR_redundancy_unique_pairs_supported':sl_or_unique,'model_sha256':sha(MODEL),'GPR_parser_sha256':sha(GPR_ENGINE)},
 'path_table':{'rows':int(len(m)),'unique_ordered_rows':int(len(set(zip(m.g1,m.g2)))),'unique_unordered_pairs':int(m.unordered_key.nunique()),'repeated_unordered_pairs':int((counts>1).sum()),'repeated_pair_records':[{'pair':list(k),'rows':int(v)} for k,v in counts[counts>1].items()], 'synthetic_lethal_rows':int((~non_sl).sum())},
 'open_path_commutator_chi':{'threshold':chi_cut,'positive_all_path_rows':int(chi_pos.sum()),'fraction_all_160':float(chi_pos.mean()),'positive_non_synthetic_lethal_rows':int((chi_pos&non_sl).sum()),'non_synthetic_lethal_denominator':int(non_sl.sum()),'fraction_non_synthetic_lethal':float((chi_pos&non_sl).sum()/non_sl.sum()),'positive_synthetic_lethal_rows':int((chi_pos&~non_sl).sum())},
 'reported_loop_residual_column_h_ifirst':{'threshold':1e-9,'rows_over_threshold':int((m.h_loop_ifirst>1e-9).sum()),'fraction_of_160':float((m.h_loop_ifirst>1e-9).mean()),'median':float(m.h_loop_ifirst.median()),'interpretation':'source code ends this branch at the j-only genotype and compares it to the WT pFBA vector; it is not a WT-restored return residual'},
 'construction_order_association':{'eligible_rows':int(len(sub)),'spearman_P_vs_A_rho':float(rho),'spearman_P_vs_A_p':float(pval),'same_sign':same,'binomial_two_sided_p':float(binomtest(same,len(sub),0.5).pvalue)},
 'source_semantics':{'source_url':'https://raw.githubusercontent.com/MIKEAA2020/metabolic-curvature-measure/c796b8907a00f36f4e951e5ce749a48ad583b92a/scripts/m3_epistasis_path_dependence.py','sequence':'WT-to-single MOMA s_i; double-genotype MOMA s_ij_i/s_ij_j; then solve under the other single-knockout bounds s3_i/s3_j. There is no fourth MOMA solve under WT bounds. h_i is L1(s3_i-v_WT), and h_loop_asym is L1(s3_i-s3_j). chi is L1(s_ij_i-s_ij_j), a same-double-genotype-bounds order comparison.'},
 'crosscheck_against_pinned_v17_summary':{'chi_fraction_all_rows':summary['frac_open_path_commutator_positive'],'h_nonzero_fraction':summary['frac_loop_holonomy_nonzero'],'h_median':summary['h_loop_median'],'association_n':summary['order_rule']['n_pairs_analyzed'],'association_rho':summary['order_rule']['spearman_P_vs_A_rho'],'association_p':summary['order_rule']['spearman_P_vs_A_p']},
 'interpretation':'The manuscript’s 25% commutator statement is numerically reproduced as 30/120 non-synthetic-lethal path rows; across all 160 path rows the source summary is 31/160=19.375% at chi>1e-9. Explicitly name the denominator. The 66.25% h_ifirst>1e-9 value is numerically reproducible but is not a closed-loop return statistic because the pinned generator omits WT restoration. The 40 synthetic-lethal rows are viable singles and zero-growth doubles under the recorded model protocol; the near-tied kappa_ij block and GPR OR-redundancy should be reported as model-specific endpoint behavior, not graded biological interaction strength.'
}
outp=A/'V37_M3_MOMA_DENOMINATOR_AUDIT.json';outp.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
