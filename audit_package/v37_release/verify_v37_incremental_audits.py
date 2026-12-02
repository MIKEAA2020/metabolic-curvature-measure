#!/usr/bin/env python3
"""Small regression suite for the newly adjudicated Eno and M3D issues."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent
checks=[]
def check(name,ok,detail=''):
 checks.append((name,bool(ok),detail))
E=json.loads((ROOT/'V37_ENO_THRESHOLD_SENSITIVITY.json').read_text())
rows={r['material_threshold']:r for r in E['threshold_rows']}
check('Eno archived 1e-6 masks and CSV labels reproduce',all(E['checks'].values()),str(E['checks']))
check('Eno main threshold event fraction',abs(rows[1e-6]['event_mass_fraction']-.9344876536204704)<1e-12)
check('Eno 1e-5 robustness threshold captures large off-event centers',rows[1e-5]['event_mass_fraction']>.99999 and rows[1e-5]['off_event_centers_D2_gt_1e-3']==[])
check('Eno 1e-7 threshold remains non-nested',rows[1e-7]['n_event_centers']==21 and rows[1e-7]['event_mass_fraction']<.935)
check('Eno main-threshold dominant centers are reclassified at 1e-5',set(E['threshold_rows'][2]['off_event_centers_D2_gt_1e-3'])=={102,103} and set(E['threshold_rows'][1]['all_event_centers'])>=set([102,103]))
M=json.loads((ROOT/'V37_M3D_RESPONSE_AGGREGATION_AUDIT.json').read_text())
s=M['sample'];a=M['score_associations_on_same_424_nonzero_score_genes']
check('M3D primary max endpoint reproduced on 433 genes',M['published_max_reconstruction']['matched_genes']==433 and M['published_max_reconstruction']['max_abs_difference']<1e-12)
check('M3D score-positive panel has 424 genes and 4 complete contrasts',s['n_score_rows_total']==433 and s['n_score_genes_nonzero']==424 and s['available_timepoint_contrasts_per_gene_min']==4 and s['available_timepoint_contrasts_per_gene_max']==4)
check('M3D replicate counts explicit',s['n_reference_chips']==5 and set(s['n_replicates_per_timepoint'].values())=={2})
check('Mean/median absolute alternatives positive, cluster CIs exclude zero',a['mean_abs_4time']['pearson_r']>0 and a['mean_abs_4time']['operon_cluster_bootstrap_95CI'][0]>0 and a['median_abs_4time']['pearson_r']>0 and a['median_abs_4time']['operon_cluster_bootstrap_95CI'][0]>0)
check('Signed T720 alternative negative in exploratory audit',a['signed_t720']['pearson_r']<0 and a['signed_t720']['operon_cluster_bootstrap_95CI'][1]<0)
D=json.loads((ROOT/'V37_M3D_ANNOTATION_DEPENDENCE_AUDIT.json').read_text())
check('TRN leave-one-out range and broad RpoD exclusion recorded',D['regulon_annotation']['n_groups_tested_n_ge_8']==31 and D['regulon_annotation']['lowest_r_group']['group']=='rpoD' and D['regulon_annotation']['leave_one_regulator_out_r_min_max'][0]>0)
check('iModulon leave-one-out range recorded',D['imodulon_annotation']['n_groups_tested_n_ge_8']==8 and D['imodulon_annotation']['leave_one_imodulon_out_r_min_max'][0]>0)
check('Overlapping annotation graph precludes simple block bootstrap',D['overlapping_membership_component_diagnostic']['largest_component_n']==361)
F=json.loads((ROOT/'V37_FLUX_SUBSYSTEM_MATCH_AUDIT.json').read_text())
checks2=F['binned_matching_sensitivity']
check('Flux/subsystem matching has poor common support',F['n_top_score']==110 and checks2[0]['matched_pairs']==19 and checks2[-1]['matched_pairs']==2)
A=json.loads((ROOT/'V37_FLUX_SUBSYSTEM_MATCHED_ANNOTATION_AUDIT.json').read_text())
check('Matched CRP comparison retained without inference',A['CRP_result']['matched_pairs']==19 and A['CRP_result']['high_match_target_n']==4 and A['CRP_result']['low_match_target_n']==2)
check('P0 and M3D gene-score inputs agree at machine precision',F['max_M3D_vs_P0_score_difference']<1e-8 and F['max_flux_feature_score_file_difference']<1e-8)
R=json.loads((ROOT/'V37_REGULON_SCORE_JOIN_AUDIT.json').read_text())
check('Regulon score-to-TRN join reproduces archived counts and values',R['n_positive_background']==424 and R['n_top_quartile_including_ties']==110 and R['n_tested_regulons']==31 and R['n_BH_q_lt_0_10']==11 and R['archived_reference_comparison']['all_counts_exact'] and R['archived_reference_comparison']['max_abs_numeric_difference']<1e-12)
tex=(ROOT/'journal_manuscript_v37_audit_implemented.tex').read_text()
check('Manuscript states Eno threshold sensitivity caveat','event labels are non-nested across' in tex and 'not evidence of a biological event' in tex)
check('Manuscript states M3D response construction and post-hoc status','Response-construction sensitivity' in tex and 'post-hoc construction' in tex and 'five-chip glucose-reference mean' in tex)
check('Manuscript discloses annotation-overlap influence limits','leave-one-group-out' in tex and '361 of 424 genes' in tex and 'intervals may therefore remain optimistic' in tex)
check('Manuscript characterizes matched enrichment as descriptive','only 19 of the 110' in tex and 'does not establish flux- or subsystem-independent' in tex and 'no inferential test or' in tex)
check('Manuscript has concise data availability statement','Data and Code Availability' in tex and 'a16968bd3b7818e7f864707bbab2de8e09237434' in tex and '372-check numerical suite' not in tex)
for n,ok,d in checks: print(('PASS' if ok else 'FAIL')+': '+n+((' — '+d) if d else ''))
print(f'{sum(ok for _,ok,_ in checks)}/{len(checks)} incremental audit assertions passed')
if not all(ok for _,ok,_ in checks):raise SystemExit(1)
