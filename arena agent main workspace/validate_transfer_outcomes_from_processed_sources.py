#!/usr/bin/env python3
"""Reconstruct GSE64021 transcript and Schmidt S8 protein outcomes from local tables.

Uses only locally checked-in processed sample tables/supplementary tables plus
existing gene mappings. This is an independent implementation of outcome
construction, not a re-download or validation of upstream raw reads/mass spectra.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy import stats

R = Path(__file__).parent/'revision_reproducibility'
OUT = Path('/home/user')

def pearson(x,y):
    d=pd.concat([pd.Series(x),pd.Series(y)],axis=1).dropna()
    if len(d)<4: return {'n':int(len(d)),'r':None,'p':None}
    r,p=stats.pearsonr(d.iloc[:,0],d.iloc[:,1])
    return {'n':int(len(d)),'r':float(r),'p_nominal':float(p)}

def main():
    gi=pd.read_csv(R/'data/precise/data/gene_info.csv',index_col=0)
    name_to_b={str(row['gene_name']).strip():str(b) for b,row in gi.iterrows()}

    # Rebuild MC-vs-MOPS max absolute log2(TPM+1) response as used in E25.
    tags=[('MOPS_1h','MOPS_1h.csv'),('MOPS_2h','MOPS_2h.csv'),('MOPS_4h','MOPS_4h.csv'),('MOPS_6h','MOPS_6h.csv'),
          ('MC_1h','MC_1h.csv'),('MC_2h','MC_2h.csv'),('MC_4h','MC_4h.csv'),('MC_6h','MC_6h.csv')]
    tpm={}
    for tag,fn in tags:
        d=pd.read_csv(R/'data/gse64021'/fn,sep='\t')
        values={}
        for gene,val in zip(d.Gene.astype(str).str.strip(),pd.to_numeric(d.mRNATPM,errors='coerce')):
            b=name_to_b.get(gene)
            if b is not None: values[b]=float(val)  # matches E25 last-duplicate-wins rule
        tpm[tag]=pd.Series(values,dtype=float)
    tpm=pd.DataFrame(tpm)
    lt=np.log2(tpm+1)
    contrasts=pd.DataFrame({t:lt[f'MC_{t}']-lt[f'MOPS_{t}'] for t in ('1h','2h','4h','6h')})
    gse_out=contrasts.abs().max(axis=1).rename('gse_rebuilt_max')
    e25=pd.read_csv(R/'download/novelty_v18_e25_platform_class.csv').set_index('gene_bnumber')
    gse_comp=pd.concat([gse_out,e25.seq_carbonstarve_max.rename('deposited')],axis=1).dropna()
    gse_diff=(gse_comp.gse_rebuilt_max-gse_comp.deposited).abs()

    # Rebuild Schmidt S8 stationary-exhaustion MAX |log2 medianRatio|.
    s8=pd.read_csv(R/'data/schmidt2016/schmidt2016_s8_fc.csv')
    s6=pd.read_csv(R/'data/schmidt2016/schmidt2016_s6_map.csv')
    uniprot_to_b=dict(zip(s6.uniprot.astype(str),s6.bnum.astype(str)))
    s8['bnum']=s8.uniprot.astype(str).map(uniprot_to_b).fillna('')
    s8['bnum']=[b if isinstance(b,str) and b else name_to_b.get(str(g).strip(),'') for b,g in zip(s8.bnum,s8.gene_name)]
    s8=s8.set_index('bnum')
    s8=s8.groupby(level=0).mean(numeric_only=True)
    ex_cols=['medianRatio_Statday_vs_Glucose','medianRatio_Stat.3days_vs_Glucose']
    fc=np.log2(s8[ex_cols].apply(pd.to_numeric,errors='coerce'))
    sch_out=fc.abs().max(axis=1).rename('schmidt_rebuilt_exh_max')
    e27=pd.read_csv(R/'download/novelty_v20_e27_schmidt_replication.csv').set_index('gene_bnumber')
    sch_comp=pd.concat([sch_out,e27.schmidt_prot_exh_maxfc.rename('deposited')],axis=1).dropna()
    sch_diff=(sch_comp.schmidt_rebuilt_exh_max-sch_comp.deposited).abs()

    v6=pd.read_csv(R/'download/deepseek_bridge/v6_layer_decision.csv').set_index('gene_bnumber')
    # Apply the identical locked score to independently rebuilt outcomes.
    x=np.log10(pd.to_numeric(v6.kappa_mu,errors='coerce').replace(0,np.nan))
    gse_locked=pearson(x.reindex(gse_out.index),gse_out)
    sch_locked=pearson(x.reindex(sch_out.index),sch_out)
    result={
      'scope':'Independent reconstruction of response outcomes from checked-in processed tables; predictor joined from V6 locked-score artifact.',
      'gene_mapping':'PRECISE gene_info gene names to b-numbers; GSE duplicate names mapped to a b-number use last row, matching E25 source script; Schmidt UniProt to b-number via S6 with gene-name fallback, duplicate b-number rows averaged.',
      'GSE64021':{'reconstructed_gene_count':int(gse_out.notna().sum()),'matched_to_E25_table':int(len(gse_comp)),'max_abs_difference':float(gse_diff.max()),'mean_abs_difference':float(gse_diff.mean()),'locked_kappamu_vs_rebuilt_response':gse_locked},
      'Schmidt_S8':{'reconstructed_gene_count':int(sch_out.notna().sum()),'matched_to_E27_table':int(len(sch_comp)),'max_abs_difference':float(sch_diff.max()),'mean_abs_difference':float(sch_diff.mean()),'locked_kappamu_vs_rebuilt_response':sch_locked},
      'caveats':['This rebuild starts from processed TPM/supplementary protein tables, not raw sequencing or mass-spectrometry files.','Pearson p-values are nominal, gene rows are not independent, and no cluster-aware inference is applied.']}
    (OUT/'processed_outcome_validation.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__': main()
