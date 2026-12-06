"""Independent field-level checks of two pinned reports and tracking-bound arithmetic.
Confirms deposited bytes and arithmetic, not independent FBA or experimental validation.
"""
import json,math
from pathlib import Path
from scipy.integrate import quad
P=Path(__file__).resolve().parent.parent
x=json.loads((P/'evidence/novelty_keio_validation_e12_results.json').read_text());y=json.loads((P/'evidence/novelty_keio_direct_e15_results.json').read_text())
assert (x['n_genes_processed'],x['n_essential'])==(1367,289)
assert abs(x['calibration']['pearson_r_log_kV_delta_b']-.3695373760180408)<1e-14
assert abs(x['held_out_essentiality_prediction']['roc_auc']-.9532070384560807)<1e-14
cx=x['held_out_essentiality_prediction']['confusion_matrix'];cy=y['held_out_essentiality_prediction']['confusion_matrix'];order=lambda d:tuple(d[k] for k in ('tn','fp','fn','tp'))
assert order(cx)==(307,17,21,66) and order(cy)==(58,265,3,36)
assert y['binary_subset']['n_total']==1206 and abs(y['direct_validation']['roc_auc']-.7126000857878182)<1e-14
rows=json.loads((P/'metabolic_loop/endpoint_convolution_results.json').read_text())
for row in rows:
 K=row['K_root_endpoint_sufficient_strictly_above'];j=quad(lambda s:6*s*(1-s)*math.exp(-K*(1-s)),0,1,epsabs=1e-13)[0]
 def value(ds):
  z=0.
  for d in ds:z=math.exp(-K)*z+j*d
  return z
 got=value(row['stage_l2_displacements_forward'])+value(row['stage_l2_displacements_reverse'])
 assert abs(got-abs(row['selected_difference']))<2e-12
print('PASS pinned E12/E15 field and named-confusion order checks; six endpoint convolution roots independently recomputed')
print('This checks archived numbers and bound arithmetic, not FBA provenance, exact feasibility, or biological causal validation.')
