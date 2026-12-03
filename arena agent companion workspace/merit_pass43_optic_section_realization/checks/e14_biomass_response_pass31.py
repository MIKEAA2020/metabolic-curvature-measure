"""Two-medium FBA sensitivity on E14's 50 metabolites, status preserved.
The biomass endpoint is not fixed by deleting forward-producer reactions.
"""
import argparse,csv,json
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
base=Path(__file__).resolve().parents[1]/'evidence'
m=json.loads((base/'structural_pass28'/'iJO1366.json').read_text());mr=m['metabolites'];rx=m['reactions'];mi={x['id']:i for i,x in enumerate(mr)};ri={r['id']:i for i,r in enumerate(rx)}
rows=list(csv.DictReader((base/'structural_pass27'/'novelty_structural_benchmark_e14.csv').open()))
coo=[(mi[mid],j,c) for j,r in enumerate(rx) for mid,c in r['metabolites'].items()]; S=coo_matrix(([z for _,_,z in coo],([i for i,_,_ in coo],[j for _,j,_ in coo])),shape=(len(mr),len(rx))).tocsr(); c=np.zeros(len(rx));c[ri['BIOMASS_Ec_iJO1366_core_53p95M']]=-1
uptake={'EX_glc__D_e':-10,'EX_o2_e':-20,'EX_nh4_e':-1000,'EX_pi_e':-1000,'EX_so4_e':-1000,'EX_mg2_e':-1000,'EX_ca2_e':-1000,'EX_cl_e':-1000,'EX_k_e':-1000,'EX_na1_e':-1000,'EX_fe2_e':-1000,'EX_mn2_e':-1000,'EX_zn2_e':-1000,'EX_cobalt2_e':-1000,'EX_cu2_e':-1000,'EX_mobd_e':-1000,'EX_ni2_e':-1000,'EX_sel_e':-1000}
output=[]
for medium in ('model_default','e14_declared'):
 bounds=[(r['lower_bound'],r['upper_bound']) for r in rx]
 if medium=='e14_declared':
  for r in rx:
   if r['id'].startswith('EX_'):j=ri[r['id']];bounds[j]=(0,bounds[j][1])
  for k,l in uptake.items():j=ri[k];bounds[j]=(l,bounds[j][1])
 baseline=linprog(c,A_eq=S,b_eq=np.zeros(len(mr)),bounds=bounds,method='highs'); assert baseline.success and -baseline.fun>1e-7
 print('\nmedium',medium,'baseline biomass',-baseline.fun)
 for row in rows:
  mid=row['metabolite_id']; prod=[j for j,r in enumerate(rx) if r['metabolites'].get(mid,0)>0];ko=bounds.copy()
  for j in prod:ko[j]=(0,0)
  res=linprog(c,A_eq=S,b_eq=np.zeros(len(mr)),bounds=ko,method='highs')
  if res.success:
   value=-res.fun;ratio=value/(-baseline.fun);essential=ratio<.05
   residual=float(np.linalg.norm(S@res.x,np.inf))
  else:value=ratio=essential=residual=None
  output.append({'medium':medium,'metabolite':mid,'n_forward_producers':len(prod),'historical_flag':int(row['dyn_internal']),'ne_feature':int(row['ne_internal']),'cot_feature':int(row['cot_internal']),'status':res.status,'baseline_biomass':-baseline.fun,'knockout_biomass':value,'ratio':ratio,'below_5pct':essential,'residual_inf':residual})
 records=[r for r in output if r['medium']==medium];print('status counts',dict(Counter(r['status'] for r in records)))
 ok=[r for r in records if r['status']==0];print('viability below 5 percent',sum(r['below_5pct'] for r in ok),'of',len(ok));print('historical flag x below5',dict(Counter((r['historical_flag'],r['below_5pct']) for r in ok)))
 print('within positive historical flags surviving >5pct',[(r['metabolite'],round(r['ratio'],5)) for r in ok if r['historical_flag'] and not r['below_5pct']])
 print('max balance residual',max(r['residual_inf'] for r in ok))
 groups={}
 for r in ok:groups.setdefault((r['ne_feature'],r['cot_feature']),Counter())[bool(r['below_5pct'])]+=1
 print('structural proxy feature groups (surviving,below5)',{k:(v[False],v[True]) for k,v in groups.items()})
 print('best in-sample proxy-only accuracy',sum(max(v.values()) for v in groups.values()),'of',len(ok),'historical flag accuracy',sum(bool(r['historical_flag'])==bool(r['below_5pct']) for r in ok),'of',len(ok))
a={r['metabolite']:r for r in output if r['medium']=='model_default'};b={r['metabolite']:r for r in output if r['medium']=='e14_declared'}
print('\ncross-medium outcome label differences',[(k,a[k]['below_5pct'],b[k]['below_5pct']) for k in a if a[k]['below_5pct']!=b[k]['below_5pct']])
parser=argparse.ArgumentParser();parser.add_argument('--output');args=parser.parse_args()
if args.output:
 with open(args.output,'w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(output[0]));w.writeheader();w.writerows(output)
print('Observational model result on 50 historical test rows; no external labels, longitudinal recovery, or biological causality inferred.')
