#!/usr/bin/env python3
"""Descriptive TRN/iModulon influence checks for M3D score-response association.

Overlapping membership means these are not cluster-robust confidence intervals.
They diagnose influence and explain why a simple non-overlapping block bootstrap
is inadequate; no new confirmatory p-values are produced.
"""
from pathlib import Path
import hashlib,json
import numpy as np
import pandas as pd
from scipy.stats import pearsonr
HERE=Path(__file__).resolve().parent
DATA=HERE/'response_audit_inputs'
PGENE=HERE/'V37_M3D_RESPONSE_PER_GENE.csv'
TRN=DATA/'TRN.csv';IMOD=DATA/'imodulon_gene_bnumbers.txt'

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
df=pd.read_csv(PGENE).set_index('gene_bnumber');genes=set(df.index)
TR=pd.read_csv(TRN);regulons={str(k):set(g.gene_id.astype(str))&genes for k,g in TR.groupby('regulator')}
imod={}
for line in IMOD.read_text().splitlines()[1:]:
    parts=[x.strip() for x in line.split(',') if x.strip()]
    if parts:imod[parts[0]]=set(parts[1:])&genes
x=df.log10_kappa_mu.to_numpy();y=df.max_abs_4time.to_numpy()
r_full=float(pearsonr(x,y).statistic)
def leave_one_out(groups,threshold=8):
    out=[]
    for name,members in groups.items():
        n=len(members)
        if n<threshold:continue
        keep=~df.index.isin(members)
        r=float(pearsonr(x[keep],y[keep]).statistic)
        out.append({'group':name,'n_targets_in_panel':n,'n_remaining':int(keep.sum()),'pearson_r':r,'delta_r_vs_full':r-r_full})
    return sorted(out,key=lambda z:z['pearson_r'])
reg_loo=leave_one_out(regulons);imo_loo=leave_one_out(imod)
# Connected components from shared membership in either annotation system.
parent={g:g for g in genes}
def find(a):
    while parent[a]!=a: parent[a]=parent[parent[a]];a=parent[a]
    return a
def union(a,b):
    ra,rb=find(a),find(b)
    if ra!=rb:parent[rb]=ra
for groups in (regulons,imod):
    for members in groups.values():
        members=sorted(members)
        for g in members[1:]:union(members[0],g)
from collections import Counter
comp=Counter(find(g) for g in genes)
member_reg=set().union(*regulons.values()) if regulons else set()
member_imo=set().union(*imod.values()) if imod else set()
report={
 'source_commit':'c796b8907a00f36f4e951e5ce749a48ad583b92a',
 'n_genes':len(df),'full_max_abs_response_pearson_r':r_full,
 'regulon_annotation':{'n_regulators':len(regulons),'n_genes_with_any_target_annotation':len(member_reg),'n_groups_tested_n_ge_8':len(reg_loo),'leave_one_regulator_out_r_min_max':[reg_loo[0]['pearson_r'],reg_loo[-1]['pearson_r']],'lowest_r_group':reg_loo[0],'highest_r_group':reg_loo[-1]},
 'imodulon_annotation':{'n_imodulons':len(imod),'n_genes_with_any_membership':len(member_imo),'n_groups_tested_n_ge_8':len(imo_loo),'leave_one_imodulon_out_r_min_max':[imo_loo[0]['pearson_r'],imo_loo[-1]['pearson_r']],'lowest_r_group':imo_loo[0],'highest_r_group':imo_loo[-1]},
 'overlapping_membership_component_diagnostic':{'n_connected_components':len(comp),'largest_component_n':max(comp.values()),'largest_component_fraction':max(comp.values())/len(df),'component_size_counts':dict(sorted(Counter(comp.values()).items()))},
 'threshold_for_leave_one_group_out':'groups with at least 8 genes in the 424-gene panel; descriptive sensitivity threshold, not prespecified',
 'input_sha256':{p.name:sha(p) for p in [PGENE,TRN,IMOD]},
 'interpretation':'Leave-one-regulator and leave-one-iModulon-out correlations are influence diagnostics, not independent-cluster inference: memberships overlap, the graph has a giant connected component, and selecting groups by size is descriptive. The range does not replace an appropriate multiway/overlap-aware uncertainty analysis. Operon-cluster CIs may remain optimistic.'}
(HERE/'V37_M3D_ANNOTATION_DEPENDENCE_AUDIT.json').write_text(json.dumps(report,indent=2)+'\n')
(HERE/'V37_M3D_ANNOTATION_LEAVEOUT.csv').write_text(pd.DataFrame([{'annotation_type':'regulon',**r} for r in reg_loo]+[{'annotation_type':'iModulon',**r} for r in imo_loo]).to_csv(index=False))
print(json.dumps(report,indent=2))
