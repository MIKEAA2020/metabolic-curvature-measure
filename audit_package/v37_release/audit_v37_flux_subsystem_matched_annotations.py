#!/usr/bin/env python3
"""Exploratory regulon/iModulon enrichment in flux-subsystem matched pairs."""
from pathlib import Path
import json,hashlib
import pandas as pd
HERE=Path(__file__).resolve().parent
PAIR=HERE/'V37_FLUX_SUBSYSTEM_MATCHED_PAIRS.csv';GENE=HERE/'V37_FLUX_SUBSYSTEM_GENE_FEATURES.csv'
TRN=HERE/'response_audit_inputs/TRN.csv';IMOD=HERE/'response_audit_inputs/imodulon_gene_bnumbers.txt'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
pairs=pd.read_csv(PAIR);pairs=pairs[pairs.design=='2_flux_bins'].copy();df=pd.read_csv(GENE)
panel=set(df.gene_bnumber.astype(str));TR=pd.read_csv(TRN);reg={str(k):set(g.gene_id.astype(str))&panel for k,g in TR.groupby('regulator')}
rows=[]
for name,targets in reg.items():
 if len(targets)<8:continue
 hi=pairs.high_gene.astype(str).isin(targets);lo=pairs.low_gene.astype(str).isin(targets)
 rows.append({'annotation':name,'panel_targets':len(targets),'topquartile_targets':int(df.loc[df.gene_bnumber.astype(str).isin(targets),'high_kappa'].sum()),'matched_pairs':len(pairs),'high_match_target_n':int(hi.sum()),'low_match_target_n':int(lo.sum()),'discordant_high_only':int((hi&~lo).sum()),'discordant_low_only':int((lo&~hi).sum()),'paired_prevalence_difference':float(hi.mean()-lo.mean()) if len(pairs) else None})
regtab=pd.DataFrame(rows).sort_values('paired_prevalence_difference',ascending=False)
im={}
for ln in IMOD.read_text().splitlines()[1:]:
 p=[x.strip() for x in ln.split(',') if x.strip()]
 if p:im[p[0]]=set(p[1:])&panel
mi=[]
for name,targets in im.items():
 if len(targets)<8:continue
 hi=pairs.high_gene.astype(str).isin(targets);lo=pairs.low_gene.astype(str).isin(targets)
 mi.append({'annotation':name,'panel_targets':len(targets),'matched_pairs':len(pairs),'high_match_member_n':int(hi.sum()),'low_match_member_n':int(lo.sum()),'discordant_high_only':int((hi&~lo).sum()),'discordant_low_only':int((lo&~hi).sum()),'paired_prevalence_difference':float(hi.mean()-lo.mean()) if len(pairs) else None})
imtab=pd.DataFrame(mi).sort_values('paired_prevalence_difference',ascending=False)
report={'source_commit':'c796b8907a00f36f4e951e5ce749a48ad583b92a','matched_design':'Two within-panel max-flux bins, exact modal subsystem; 19 top-quartile vs lower-score matched pairs, no replacement; only 19/110 high-score genes had common support.','n_regulons_tested':len(regtab),'n_imodulons_tested':len(imtab),'CRP_result':regtab.loc[regtab.annotation.str.lower()=='crp'].to_dict('records')[0] if (regtab.annotation.str.lower()=='crp').any() else None,'top_regulon_paired_differences':regtab.head(10).to_dict('records'),'all_regulon_paired_differences':regtab.to_dict('records'),'iModulon_paired_differences':imtab.to_dict('records'),'input_sha256':{p.name:sha(p) for p in [PAIR,GENE,TRN,IMOD]},'interpretation':'These matched target-prevalence contrasts are descriptive and have very low common-support coverage. No p-values or confidence intervals are reported because the matched sample is small and genes share overlapping regulator/iModulon membership. They do not constitute a multiplicity-controlled matched enrichment test; enrichment claims remain descriptive and the result is insufficient to assert flux/subsystem independence.'}
(HERE/'V37_FLUX_SUBSYSTEM_MATCHED_ANNOTATION_AUDIT.json').write_text(json.dumps(report,indent=2)+'\n')
regtab.to_csv(HERE/'V37_FLUX_SUBSYSTEM_MATCHED_REGULONS.csv',index=False);imtab.to_csv(HERE/'V37_FLUX_SUBSYSTEM_MATCHED_IMODULONS.csv',index=False)
print(json.dumps(report,indent=2))
