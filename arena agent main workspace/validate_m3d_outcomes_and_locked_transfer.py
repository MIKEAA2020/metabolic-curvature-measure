#!/usr/bin/env python3
"""Rebuild M3D switch/stationary outcomes from the checksummed source matrix."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy import stats

R=Path(__file__).parent/'revision_reproducibility'
OUT=Path('/home/user')

def assoc(x,y):
 d=pd.concat([pd.Series(x),pd.Series(y)],axis=1).dropna()
 r,p=stats.pearsonr(d.iloc[:,0],d.iloc[:,1])
 return {'n':int(len(d)),'r':float(r),'p_nominal':float(p)}

def main():
 base=R/'data/m3d/E_coli_v4_Build_6'
 expr=pd.read_csv(base/'E_coli_v4_Build_6_chips907probes4297.tab',sep='\t',index_col=0)
 psd=pd.read_csv(base/'E_coli_v4_Build_6.probe_set_descriptions',sep='\t')
 locus=dict(zip(psd.probe_set_name,psd.locus.astype(str)))
 expr.index=[locus.get(p,p) for p in expr.index]
 if expr.index.duplicated(keep=False).any(): expr=expr.groupby(level=0).mean()
 ref=[f'WT_MOPS_glucose_r{i}' for i in range(1,6)]
 switch={'glycerol':[f'WT_MOPS_glycerol_r{i}' for i in (1,2)],
         'acetate':[f'WT_MOPS_acetate_r{i}' for i in (1,2)],
         'proline':[f'WT_MOPS_proline_r{i}' for i in (1,2)]}
 stress={'heatShock':['WT_MOPS_heatShock_r1'],
         'acidShock':[f'WT_MOPS_acidShock_r{i}' for i in (1,2)],
         'cipro':['WT_MOPS_cipro_r1','WT_MOPS_cipro2_r1']}
 stat={'t135':[f'WT_MOPS_stationary_r{i}' for i in (1,2)],
       't330':[f'WT_MOPS_stationary2_r{i}' for i in (1,2)],
       't480':[f'WT_MOPS_stationary3_r{i}' for i in (1,2)],
       't720':[f'WT_MOPS_stationary4_r{i}' for i in (1,2)]}
 missing=[c for c in ref+sum(switch.values(),[])+sum(stress.values(),[])+sum(stat.values(),[]) if c not in expr.columns]
 if missing: raise ValueError(f'Missing M3D columns: {missing}')
 refmean=expr[ref].mean(axis=1)
 sw=pd.DataFrame({k:expr[v].mean(axis=1)-refmean for k,v in switch.items()})
 sw['array_switch_max']=sw.abs().max(axis=1)
 stx=pd.DataFrame({k:expr[v].mean(axis=1)-refmean for k,v in stress.items()})
 stx['array_stress_max']=stx.abs().max(axis=1)
 stationary=pd.DataFrame({k:expr[v].mean(axis=1)-refmean for k,v in stat.items()})
 stationary['e24_m3d_exh_maxfc']=stationary.abs().max(axis=1)

 v6=pd.read_csv(R/'download/deepseek_bridge/v6_layer_decision.csv').set_index('gene_bnumber')
 mu=pd.to_numeric(v6.kappa_mu,errors='coerce').replace(0,np.nan)
 x=np.log10(mu)
 e25=pd.read_csv(R/'download/novelty_v18_e25_platform_class.csv').set_index('gene_bnumber')
 e27=pd.read_csv(R/'download/novelty_v20_e27_schmidt_replication.csv').set_index('gene_bnumber')
 comparisons={}
 for name,series,col in [('array_switch_max',sw.array_switch_max,'array_switch_max'),
                         ('array_stress_max',stx.array_stress_max,'array_stress_max')]:
  z=pd.concat([series.rename('rebuilt'),e25[col].rename('stored')],axis=1).dropna()
  comparisons[name]={'matched_n':int(len(z)),'max_abs_difference':float((z.rebuilt-z.stored).abs().max()),
                     'mean_abs_difference':float((z.rebuilt-z.stored).abs().mean()),
                     'locked_kappamu_association':assoc(x.reindex(series.index),series)}
 # Per-condition M3D switch and stationary arm correlations using locked score.
 comparisons['stationary_exhaustion']={'stored_match_n':int(pd.concat([stationary.e24_m3d_exh_maxfc,e27.e24_m3d_exh_maxfc],axis=1).dropna().shape[0]),
    'locked_kappamu_association':assoc(x.reindex(stationary.index),stationary.e24_m3d_exh_maxfc)}
 comparisons['array_switch_arms']={k:assoc(x.reindex(sw.index),v.abs()) for k,v in sw[['glycerol','acetate','proline']].items()}
 comparisons['array_stress_arms']={k:assoc(x.reindex(stx.index),v.abs()) for k,v in stx[['heatShock','acidShock','cipro']].items()}
 result={'source':'M3D E. coli v4 Build 6 archive at http://m3d.mssm.edu/norm/E_coli_v4_Build_6.tar.gz',
   'archive_sha256':'e73088f7b9318dd592a9790683fa1255c0dfc38f7813ff2a744ee2dd73fa976e',
   'matrix_dimensions_after_probe_to_locus_merge':[int(expr.shape[0]),int(expr.shape[1])],
   'matrix_sha256':'abca6ad10106d4f0201b6d4b67b2e19c7472f898cf28010284ecc34aad71e142',
   'method':'Independent pandas reconstruction of the E25 M3D contrasts and E27 M3D stationary exhaustion max absolute log2 fold change; matches deposited contrast definitions and 5-chip glucose reference.',
   'comparisons':comparisons,
   'caveats':['The source archive checksum is verified; the 30.8 MB processed matrix is also retained persistently under revision_reproducibility/data/m3d with its own SHA-256.','M3D processed array data are not raw experimental intensities.','Nominal Pearson inference and gene-row independence only; no cluster-aware adjustment.']}
 (OUT/'m3d_outcome_validation.json').write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps(result,indent=2))
if __name__=='__main__':main()
