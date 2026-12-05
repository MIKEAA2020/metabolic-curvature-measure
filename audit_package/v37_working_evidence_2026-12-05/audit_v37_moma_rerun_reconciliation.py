#!/usr/bin/env python3
"""Compare fresh all-row MOMA rerun with deposited endpoint tables."""
from pathlib import Path
import hashlib,json
import numpy as np
import pandas as pd
ROOT=Path('/home/user');A=ROOT/'audit_package'
P=A/'multiplicity_inputs/m1_m3/m3_path.csv'
R=A/'V37_M3_MOMA_WT_RESTORATION_RERUN.csv'
p=pd.read_csv(P);r=pd.read_csv(R)
if len(p)!=len(r) or not np.array_equal(p.g1.astype(str),r.g1.astype(str)) or not np.array_equal(p.g2.astype(str),r.g2.astype(str)):
 raise RuntimeError('deposited and fresh row orders do not match')
out=pd.DataFrame({'row':np.arange(len(p)),'g1':p.g1,'g2':p.g2,'SL':p.SL,
 'chi_deposited':p.chi,'chi_fresh':r.chi_fresh,'chi_absdiff':np.abs(p.chi-r.chi_fresh),
 'h_ifirst_deposited':p.h_loop_ifirst,'h_ifirst_fresh':r.h_ifirst_fresh,'h_ifirst_absdiff':np.abs(p.h_loop_ifirst-r.h_ifirst_fresh),
 'h_jfirst_deposited':p.h_loop_jfirst,'h_jfirst_fresh':r.h_jfirst_fresh,'h_jfirst_absdiff':np.abs(p.h_loop_jfirst-r.h_jfirst_fresh),
 'h_asym_deposited':p.h_loop_asym,'h_asym_fresh':r.h_asym_fresh,'h_asym_absdiff':np.abs(p.h_loop_asym-r.h_asym_fresh)})
out['chi_label_flip_at_1e-9']=(out.chi_deposited>1e-9)!=(out.chi_fresh>1e-9)
out['chi_label_flip_at_1e-6']=(out.chi_deposited>1e-6)!=(out.chi_fresh>1e-6)
out['h_ifirst_label_flip_at_1e-9']=(out.h_ifirst_deposited>1e-9)!=(out.h_ifirst_fresh>1e-9)
out['h_jfirst_label_flip_at_1e-9']=(out.h_jfirst_deposited>1e-9)!=(out.h_jfirst_fresh>1e-9)
thresholds=[1e-9,1e-6,1e-5,1e-4,1e-3,1.]
metrics={}
for field,dep,fresh in [('chi','chi_deposited','chi_fresh'),('h_ifirst','h_ifirst_deposited','h_ifirst_fresh'),('h_jfirst','h_jfirst_deposited','h_jfirst_fresh')]:
 metrics[field]={}
 for t in thresholds:
  a=out[dep].to_numpy()>t;b=out[fresh].to_numpy()>t
  metrics[field][str(t)]={'deposited_positive':int(a.sum()),'fresh_positive':int(b.sum()),'label_flips':int(np.sum(a!=b)),'deposited_positive_non_SL':int(np.sum(a&~out.SL.to_numpy(bool))),'fresh_positive_non_SL':int(np.sum(b&~out.SL.to_numpy(bool)))}
summary={'status':'Exact row-order comparison of deposited MOMA path output with fresh all-row MOMA rerun; no new LP solves in this comparison script.','n_rows':int(len(out)),'unique_unordered_pairs':int(pd.Series([tuple(sorted((str(a),str(b)))) for a,b in zip(out.g1,out.g2)]).nunique()),'threshold_sensitivity':metrics,'difference_summary':{},'notable_discordances':out.sort_values('chi_absdiff',ascending=False).head(10).to_dict(orient='records'),'inputs_sha256':{str(x.relative_to(ROOT)):hashlib.sha256(x.read_bytes()).hexdigest() for x in [P,R]}}
for c in ['chi_absdiff','h_ifirst_absdiff','h_jfirst_absdiff','h_asym_absdiff']:
 summary['difference_summary'][c]={'median':float(out[c].median()),'p95':float(out[c].quantile(.95)),'max':float(out[c].max()),'n_gt_1e-6':int((out[c]>1e-6).sum()),'n_gt_1':int((out[c]>1).sum())}
(A/'V37_M3_MOMA_RERUN_RECONCILIATION.csv').write_text(out.to_csv(index=False))
(A/'V37_M3_MOMA_RERUN_RECONCILIATION.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
