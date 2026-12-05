"""Reference correction and tangent-active-set sensitivity for pinned iML.
Floating-point LP explorations; no exact-feasibility or global selection certificate.
"""
from pathlib import Path
import json,hashlib
import numpy as np
HERE=Path(__file__).resolve().parent
__file__=str(HERE/'tangent_order_check.py')
exec(compile((HERE/'tangent_order_check.py').read_text().split('\nrows=[];solutions={};order_coefficients=[];')[0],__file__,'exec'))
original=wt.copy(); references={'archived':original};log=[]
# LP chooses an L1-nearest feasible reference; optionally impose selected exact-zero targets.
for variant,zero_ids in [('l1_balance_only',[]),('l1_balance_zero_small',['GCALDD','MALS','PPPGO3'])]:
 lb=lb0.copy();ub=ub0.copy()
 for name in zero_ids:lb[idx[name]]=0.;ub[idx[name]]=0.
 try:
  w,details=project(original,lb,ub,'L1');references[variant]=w
  row={'variant':variant,'targets_zero':zero_ids,'l1_change':float(np.linalg.norm(w-original,1)),'max_change':float(np.max(np.abs(w-original))),'mass_residual':float(np.max(np.abs(S@w))),'bound_violation':float(max(0,np.max(lb0-w),np.max(w-ub0))),'biomass_difference':float(w[bio]-original[bio]),'changed_over_1e-9':int(np.sum(abs(w-original)>1e-9)),'objective':details['objective'],'selected_fluxes':{name:float(w[idx[name]]) for name in ['GCALDD','MALS','PPPGO3','ADNK1']}}
 except Exception as ex:row={'variant':variant,'targets_zero':zero_ids,'error':str(ex)}
 log.append(row);print('REFERENCE',json.dumps(row),flush=True)
np.savez_compressed(HERE/'reference_sensitivity_states.npz',**references)
rows=[]
for label,reference in references.items():
 wt=reference;v0=reference.copy()
 for activity_tolerance in [0.,1e-10,1e-8,1e-6,1e-4,1e-3]:
  tol=activity_tolerance
  for pair in [('b0722','b2283'),('b1852','b2029')]:
   try:
    finals=[];stage_metrics=[]
    for reverse in [False,True]:
     a,b=(pair[::-1] if reverse else pair);anchor=np.zeros(R);stats=[]
     for genes in [(a,),pair,(b,),()]:
      lo,hi,*_=tangent_box(genes);anchor,info=solve(anchor,lo,hi);stats.append(info)
     finals.append(anchor.copy());stage_metrics.append(stats)
    result={'reference':label,'activity_tolerance':tol,'pair':pair,'signed_biomass_coefficient':float(finals[0][bio]-finals[1][bio]),'l1_coefficient':float(np.linalg.norm(finals[0]-finals[1],1)),'stage_metrics':stage_metrics}
   except Exception as ex:result={'reference':label,'activity_tolerance':tol,'pair':pair,'error':str(ex)}
   rows.append(result);print('SENSITIVITY',json.dumps({k:v for k,v in result.items() if k!='stage_metrics'}),flush=True)
(HERE/'reference_and_activity_sensitivity_results.json').write_text(json.dumps({'references':log,'rows':rows,'notes':'Candidate references and active sets are floating-point assumptions; solver-selected tangent histories are not selector-independent.'},indent=2)+'\n')
print('DONE',flush=True)
