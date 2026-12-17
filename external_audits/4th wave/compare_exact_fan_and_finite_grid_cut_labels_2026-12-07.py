#!/usr/bin/env python3
"""Matched-cut crosswalk: exact iJO1366 fan walls vs finite-grid LP labels."""
from __future__ import annotations
import argparse,hashlib,json,math
from pathlib import Path
from scipy.stats import binomtest
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
FAN_SWEEP=ROOT/'arena agent main workspace/audit_package/optimal_set_fan/IJO1366_PGI_G6PDH2R_EXACT_FAN_RANDOM_CHORD_PREVALENCE_2026-12-07.json'
LP_JSONL=HERE/'MULTIMODEL_PROJECTED_RANGE_RANDOM_CUT_EXTENDED_2026-12-07.jsonl'
OUT=HERE/'IJO1366_EXACT_FAN_VS_FINITE_GRID_CROSSWALK_2026-12-07.json'

def sha(path):
 h=hashlib.sha256()
 with path.open('rb') as stream:
  for block in iter(lambda:stream.read(1<<20),b''):h.update(block)
 return h.hexdigest()

def wilson(k,n,z=1.959963984540054):
 if n<=0:return None
 p=k/n;d=1+z*z/n;c=(p+z*z/(2*n))/d;h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
 return [max(0.,c-h),min(1.,c+h)]

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--fan-sweep',type=Path,default=FAN_SWEEP);ap.add_argument('--lp-jsonl',type=Path,default=LP_JSONL);ap.add_argument('--output',type=Path,default=OUT);args=ap.parse_args()
 exact=json.loads(args.fan_sweep.read_text()); lp={}
 if exact.get('status')!='COMPLETED_EXACT_FRACTION_RANDOM_CHORD_FAN_SWEEP':raise ValueError('exact fan sweep is incomplete')
 for line in args.lp_jsonl.read_text().splitlines():
  r=json.loads(line)
  if r.get('model_id')=='iJO1366':
   cid=int(r['cut_id'])
   if cid in lp:raise ValueError(f'duplicate LP JSONL row for iJO1366 cut {cid}')
   lp[cid]=r
 exact_rows={int(r['cut_id']):r for r in exact['cut_results']}
 ids=sorted(set(exact_rows)&set(lp))
 if ids!=list(range(120)):raise ValueError(f'expected nested 120 matched cuts 0..119, found {len(ids)}')
 for i in ids:
  er=exact_rows[i];lr=lp[i]
  if er['start_q_glc_o2']!=lr['cut_start_q_glc_q_o2'] or er['end_q_glc_o2']!=lr['cut_end_q_glc_q_o2']:
   raise ValueError(f'cut endpoints differ for cut {i}')
  if not lr.get('quality',{}).get('all_numerical_residuals_within_1e-6'):
   raise ValueError(f'LP row fails declared residual gate for cut {i}')
  if len(lr.get('threshold_sensitivity',[]))!=3:raise ValueError(f'LP threshold rows missing for cut {i}')
 comparisons=[]
 for thidx in range(3):
  threshold=lp[ids[0]]['threshold_sensitivity'][thidx]['relative_channel_slope_jump_threshold']
  metrics=(('primary_envelope_cell_change_vs_sampled_biomass_value_kink','primary_envelope_cell_change','cut_has_value_kink'),
           ('exact_projected_vertex_pair_change_vs_sampled_FVA_endpoint_kink','projected_vertex_incidence_change','cut_has_projected_endpoint_kink'))
  for name,exact_key,sample_key in metrics:
   a=[];b=[]
   for cid in ids:
    a.append(bool(exact_rows[cid]['cut_level_flags'][exact_key]))
    b.append(bool(lp[cid]['threshold_sensitivity'][thidx][sample_key]))
   both=sum(x and y for x,y in zip(a,b));exact_only=sum(x and not y for x,y in zip(a,b));sample_only=sum(not x and y for x,y in zip(a,b));neither=len(ids)-both-exact_only-sample_only
   disagreements=exact_only+sample_only
   comparisons.append({'threshold':threshold,'comparison':name,'matched_cuts':len(ids),
    'both':both,'exact_only':exact_only,'sampled_only':sample_only,'neither':neither,
    'exact_frequency':sum(a)/len(ids),'exact_wilson_95_interval':wilson(sum(a),len(ids)),
    'sampled_frequency':sum(b)/len(ids),'sampled_wilson_95_interval':wilson(sum(b),len(ids)),
    'agreement_fraction':(both+neither)/len(ids),'agreement_wilson_95_interval':wilson(both+neither,len(ids)),
    'discordance_fraction':disagreements/len(ids),'discordance_wilson_95_interval':wilson(disagreements,len(ids)),
    'mcnemar_exact_two_sided_p_unadjusted':float(binomtest(exact_only,disagreements,.5).pvalue) if disagreements else 1.0})
 out={'review_date':'2026-12-07','status':'COMPLETED_MATCHED_CUT_METHOD_CROSSWALK',
  'inputs':{'exact_fan_sweep_sha256':sha(args.fan_sweep),'multimodel_lp_jsonl_sha256':sha(args.lp_jsonl)},
  'design':{'model':'iJO1366','matched_cut_id_range':[ids[0],ids[-1]],'n_matched_cuts':len(ids),
   'fan_method':'Exact Fraction line-segment sweep over the certified finite projected fan; primary envelope-cell and projected support-pair incidence changes.',
   'LP_method':'17-node secant-slope event labels from biomass value and four coordinate FVA endpoints, at thresholds 1e-6, 1e-5, and 1e-4.',
   'paired_cut_identity':'Exact endpoint equality checked for each of the 120 nested cut IDs; each LP row passed the declared 1e-6 residual gate.',
   'purpose':'Resolution/estimand agreement diagnostic, not a test of biological prevalence or an exact-rational LP proof.'},
  'comparisons':comparisons,
  'limits':['The two methods target related but nonidentical events: the finite LP rule is thresholded and sampled; the fan rule detects changes in the solver-derived finite projected map.',
   'Wilson intervals summarize cut proportions under the sampled chord law; McNemar p-values are unadjusted exploratory diagnostics.',
   'All results remain conditional on iJO1366, the solver-pinned face, and declared tolerance scope.']}
 args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':out['status'],'matched_cuts':len(ids),'comparisons':len(comparisons),'output':str(args.output)},indent=2))
if __name__=='__main__':main()
