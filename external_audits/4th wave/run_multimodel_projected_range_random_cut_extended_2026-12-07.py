#!/usr/bin/env python3
"""Higher-resolution, paired cross-model random-chord prevalence study.

This extends the prior 24-cut/9-node pilot to 120 common cuts and 17 nodes,
using the same seed and sampling law so the original 24 cuts are nested (and
all old node locations are retained). It measures finite-grid biomass-value
and coordinate-FVA endpoint slope jumps, not biological events or certified
parametric-LP walls.
"""
from __future__ import annotations
import argparse, hashlib, json, math, random, time
from pathlib import Path
from typing import Any
import cobra, numpy as np, scipy
import scipy.sparse as sp
from cobra.util.array import create_stoichiometric_matrix
from scipy.optimize import linprog
from scipy.stats import binomtest

ROOT=Path(__file__).resolve().parents[2]
OUTDIR=Path(__file__).resolve().parent
SEED=20261207
CUTS=120
POINTS=17
DOMAIN=((1.0,5.0),(5.0,22.0))
READOUTS=('PGI','G6PDH2r')
THRESHOLDS=(1e-6,1e-5,1e-4)
LP_TOL=1e-8
QUALITY_TOL=1e-6
BOOTSTRAPS=20000
MODELS=(('iJO1366',Path('data/bigg_models/iJO1366.json'),'json'),
        ('iML1515',Path('data/bigg_models/iML1515.json'),'json'),
        ('iAF1260',Path('data/bigg_models/iAF1260.xml'),'sbml'))


def sha(p:Path)->str:
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 return h.hexdigest()

def wilson(k:int,n:int,z:float=1.959963984540054):
 if n<=0:return None
 p=k/n; den=1+z*z/n; center=(p+z*z/(2*n))/den
 half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
 return [max(0.,center-half),min(1.,center+half)]

def event_sites(values:list[float],fraction:float,dt:float):
 scale=max(1.,max(abs(v) for v in values)); cutoff=fraction*scale; sites=[]; maxjump=0.
 for j in range(1,len(values)-1):
  jump=abs((values[j+1]-values[j])/dt-(values[j]-values[j-1])/dt)
  maxjump=max(maxjump,jump)
  if jump>cutoff:sites.append(j)
 return sites,cutoff,maxjump

def model_pack(mid:str,path:Path,kind:str)->dict[str,Any]:
 model=(cobra.io.load_json_model(str(path)) if kind=='json' else cobra.io.read_sbml_model(str(path)))
 rxns=list(model.reactions); ids=[r.id for r in rxns]; ix={rid:i for i,rid in enumerate(ids)}
 required=(*READOUTS,'EX_glc__D_e','EX_o2_e')
 missing=[r for r in required if r not in ix]
 if missing:raise ValueError(f'{mid} missing reactions {missing}')
 c=np.asarray([float(r.objective_coefficient) for r in rxns],dtype=float)
 if not np.any(c):raise ValueError(f'{mid} has no biomass objective')
 S=create_stoichiometric_matrix(model,array_type='lil').tocsr()
 return {'model_id':mid,'path':path,'model':model,'rxns':rxns,'S':S,'c':c,
  'lb0':np.asarray([float(r.lower_bound) for r in rxns]),'ub':np.asarray([float(r.upper_bound) for r in rxns]),
  'glc':ix['EX_glc__D_e'],'o2':ix['EX_o2_e'],'readout_ix':{r:ix[r] for r in READOUTS},
  'n_rxns':len(rxns),'n_mets':len(model.metabolites),
  'biomass_rxns':[r.id for r in rxns if r.objective_coefficient!=0]}

def solve_cut(pack:dict[str,Any],cut_id:int,start:tuple[float,float],end:tuple[float,float],npoints:int)->dict[str,Any]:
 S=pack['S']; c=pack['c']; lb0=pack['lb0']; ub=pack['ub']; nr=len(c)
 face=sp.vstack([S,sp.csr_matrix(c.reshape(1,-1))],format='csr'); zero=np.zeros(S.shape[0])
 points=[]; maxeq=maxbnd=maxpin=0.; nlp=0; t0=time.time(); errors=[]
 for j in range(npoints):
  t=j/(npoints-1); qg=start[0]+t*(end[0]-start[0]); qo=start[1]+t*(end[1]-start[1])
  lb=lb0.copy();lb[pack['glc']]=-qg;lb[pack['o2']]=-qo;bounds=list(zip(lb,ub))
  primary=linprog(-c,A_eq=S,b_eq=zero,bounds=bounds,method='highs',options={'presolve':True,'primal_feasibility_tolerance':LP_TOL,'dual_feasibility_tolerance':LP_TOL}); nlp+=1
  if not primary.success:raise RuntimeError(f'primary failed node={j}: {primary.message}')
  mu=float(c@primary.x); beq=np.r_[zero,mu]
  eq=float(np.max(np.abs(S@primary.x-zero),initial=0.)); bnd=max(float(np.max(np.maximum(lb-primary.x,0),initial=0.)),float(np.max(np.maximum(primary.x-ub,0),initial=0.)));pin=abs(float(c@primary.x)-mu)
  endpoints={}
  for rid,ridx in pack['readout_ix'].items():
   objective=np.zeros(nr);objective[ridx]=1.;vals={}
   for bound,sign in (('min',1.),('max',-1.)):
    res=linprog(sign*objective,A_eq=face,b_eq=beq,bounds=bounds,method='highs',options={'presolve':True,'primal_feasibility_tolerance':LP_TOL,'dual_feasibility_tolerance':LP_TOL});nlp+=1
    if not res.success:raise RuntimeError(f'{rid} {bound} failed node={j}: {res.message}')
    x=np.asarray(res.x); vals[bound]=float(x[ridx]);eq=max(eq,float(np.max(np.abs(face@x-beq),initial=0.)))
    bnd=max(bnd,float(np.max(np.maximum(lb-x,0),initial=0.)),float(np.max(np.maximum(x-ub,0),initial=0.)))
    pin=max(pin,abs(float(c@x)-mu))
   if vals['max']+QUALITY_TOL<vals['min']:raise RuntimeError(f'{rid} FVA range inverted at node {j}')
   endpoints[rid]=vals
  maxeq=max(maxeq,eq);maxbnd=max(maxbnd,bnd);maxpin=max(maxpin,pin)
  points.append({'t':t,'q_glc':qg,'q_o2':qo,'biomass_optimum':mu,'fva_endpoints':endpoints,
                 'max_equality_residual':eq,'max_bound_violation':bnd,'biomass_pin_residual':pin})
 channels={'biomass_optimum':[p['biomass_optimum'] for p in points]}
 for rid in READOUTS:
  for bound in ('min','max'):channels[f'{rid}_{bound}']=[p['fva_endpoints'][rid][bound] for p in points]
 threshold_rows=[];dt=1/(npoints-1)
 for frac in THRESHOLDS:
  bychannel={}; cutoffs={}; jumps={}
  for channel,vals in channels.items():
   sites,cutoff,mj=event_sites(vals,frac,dt);bychannel[channel]=sites;cutoffs[channel]=cutoff;jumps[channel]=mj
  value=set(bychannel['biomass_optimum']); endpoints_set=set().union(*(set(bychannel[f'{r}_{b}']) for r in READOUTS for b in ('min','max')))
  threshold_rows.append({'relative_channel_slope_jump_threshold':frac,'absolute_threshold_by_channel':cutoffs,'max_slope_jump_by_channel':jumps,
   'value_kink_nodes':sorted(value),'projected_FVA_endpoint_kink_nodes':sorted(endpoints_set),
   'same_sample_node_overlap':sorted(value&endpoints_set),'cut_has_value_kink':bool(value),
   'cut_has_projected_endpoint_kink':bool(endpoints_set),'cut_has_both_anywhere':bool(value and endpoints_set),
   'cut_has_projected_endpoint_kink_without_any_value_kink':bool(endpoints_set and not value),
   'cut_has_value_kink_without_any_projected_endpoint_kink':bool(value and not endpoints_set)})
 return {'model_id':pack['model_id'],'cut_id':cut_id,'cut_start_q_glc_q_o2':list(start),'cut_end_q_glc_q_o2':list(end),
  'sampled_points':points,'quality':{'lp_count':nlp,'max_equality_residual':maxeq,'max_bound_violation':maxbnd,'max_biomass_pin_residual':maxpin,
   'all_numerical_residuals_within_1e-6':max(maxeq,maxbnd,maxpin)<=QUALITY_TOL},
  'threshold_sensitivity':threshold_rows,'runtime_seconds':time.time()-t0}

def summarize_models(packs,records):
 summaries=[]
 for pack in packs:
  rs=[r for r in records if r['model_id']==pack['model_id'] and 'threshold_sensitivity' in r]
  ts=[]
  for k,threshold in enumerate(THRESHOLDS):
   flags=[r['threshold_sensitivity'][k] for r in rs]; n=len(flags)
   names={'biomass_value_kink_cuts':'cut_has_value_kink','projected_FVA_endpoint_kink_cuts':'cut_has_projected_endpoint_kink',
          'both_somewhere_on_cut':'cut_has_both_anywhere','endpoint_only_cuts':'cut_has_projected_endpoint_kink_without_any_value_kink',
          'value_only_cuts':'cut_has_value_kink_without_any_projected_endpoint_kink'}
   counts={name:sum(bool(f[key]) for f in flags) for name,key in names.items()}
   ts.append({'relative_channel_slope_jump_threshold':threshold,'valid_random_cuts':n,'counts':counts,
    'cut_level_proportions_and_wilson_95_intervals':{name:{'proportion':count/n if n else None,'wilson_95_interval':wilson(count,n)} for name,count in counts.items()},
    'interpretation':'Finite-grid cut-level frequency under the frozen random-chord design; conditional on this model and solver.'})
  summaries.append({'model_id':pack['model_id'],'valid_model_cut_rows':len(rs),'failed_model_cut_rows':sum(not r['quality']['all_numerical_residuals_within_1e-6'] for r in rs),
   'lp_solves':sum(r['quality']['lp_count'] for r in rs),'max_equality_residual':max((r['quality']['max_equality_residual'] for r in rs),default=0.),
   'max_bound_violation':max((r['quality']['max_bound_violation'] for r in rs),default=0.),'max_biomass_pin_residual':max((r['quality']['max_biomass_pin_residual'] for r in rs),default=0.),'threshold_sensitivity':ts})
 return summaries

def paired_summary(records,seed:int):
 pair_data=[]; rng=np.random.default_rng(seed+991)
 model_ids=[m[0] for m in MODELS]
 for threshold_i,threshold in enumerate(THRESHOLDS):
  row_by={(r['model_id'],r['cut_id']):r for r in records if 'threshold_sensitivity' in r}
  outcomes={'biomass_value':'cut_has_value_kink','projected_FVA_endpoint':'cut_has_projected_endpoint_kink','both_anywhere':'cut_has_both_anywhere'}
  for ia in range(len(model_ids)):
   for ib in range(ia+1,len(model_ids)):
    ma,mb=model_ids[ia],model_ids[ib]
    ids=sorted(set(c for m,c in row_by if m==ma)&set(c for m,c in row_by if m==mb))
    arows=[row_by[(ma,c)]['threshold_sensitivity'][threshold_i] for c in ids]
    brows=[row_by[(mb,c)]['threshold_sensitivity'][threshold_i] for c in ids]
    for metric,key in outcomes.items():
     xa=np.asarray([int(r[key]) for r in arows],dtype=np.int8);xb=np.asarray([int(r[key]) for r in brows],dtype=np.int8);n=len(ids)
     a_only=int(np.sum((xa==1)&(xb==0)));b_only=int(np.sum((xa==0)&(xb==1)))
     if a_only+b_only: p=float(binomtest(a_only,a_only+b_only,.5,alternative='two-sided').pvalue)
     else:p=1.
     if n:
      draws=rng.integers(0,n,size=(BOOTSTRAPS,n)); diffs=xa[draws].mean(axis=1)-xb[draws].mean(axis=1);ci=np.quantile(diffs,[.025,.975]).tolist()
      rd=float(xa.mean()-xb.mean())
     else:rd=None;ci=None
     pair_data.append({'threshold':threshold,'model_A':ma,'model_B':mb,'outcome':metric,'matched_valid_cuts':n,
      'both_event_cuts':int(np.sum((xa==1)&(xb==1))),'A_only':a_only,'B_only':b_only,'neither':int(np.sum((xa==0)&(xb==0))),
      'paired_prevalence_difference_A_minus_B':rd,'paired_bootstrap_95_percentile_interval':ci,'mcnemar_exact_two_sided_p_unadjusted':p,
      'note':'Exploratory matched-cut comparison; percentile bootstrap conditions on these random cuts and tests are unadjusted.'})
 return pair_data

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--cuts',type=int,default=CUTS);ap.add_argument('--points',type=int,default=POINTS);ap.add_argument('--seed',type=int,default=SEED)
 ap.add_argument('--output',type=Path,default=OUTDIR/'MULTIMODEL_PROJECTED_RANGE_RANDOM_CUT_EXTENDED_2026-12-07.json')
 ap.add_argument('--jsonl',type=Path,default=OUTDIR/'MULTIMODEL_PROJECTED_RANGE_RANDOM_CUT_EXTENDED_2026-12-07.jsonl')
 args=ap.parse_args()
 if args.cuts<1 or args.points<3:raise ValueError('need >=1 cut and >=3 points')
 t0=time.time();rng=random.Random(args.seed);cuts=[]
 for _ in range(args.cuts):cuts.append(((rng.uniform(*DOMAIN[0]),rng.uniform(*DOMAIN[1])),(rng.uniform(*DOMAIN[0]),rng.uniform(*DOMAIN[1]))))
 packs=[];metas=[]
 for mid,rel,kind in MODELS:
  path=ROOT/rel;pack=model_pack(mid,path,kind);packs.append(pack)
  metas.append({'model_id':mid,'model_file':rel.as_posix(),'model_sha256':sha(path),'n_reactions':pack['n_rxns'],'n_metabolites':pack['n_mets'],
   'biomass_objective_reactions':pack['biomass_rxns'],'readout_equations':{rid:str(pack['model'].reactions.get_by_id(rid).reaction) for rid in READOUTS},
   'readout_bounds':{rid:[float(pack['model'].reactions.get_by_id(rid).lower_bound),float(pack['model'].reactions.get_by_id(rid).upper_bound)] for rid in READOUTS}})
 args.output.parent.mkdir(parents=True,exist_ok=True);args.jsonl.parent.mkdir(parents=True,exist_ok=True);records=[];total=len(packs)*len(cuts);done=0
 with args.jsonl.open('w') as stream:
  for pack in packs:
   for cid,(start,end) in enumerate(cuts):
    try:row=solve_cut(pack,cid,start,end,args.points)
    except Exception as e:row={'model_id':pack['model_id'],'cut_id':cid,'status':'FAILED','error':repr(e),'cut_start_q_glc_q_o2':list(start),'cut_end_q_glc_q_o2':list(end)}
    records.append(row);stream.write(json.dumps(row,allow_nan=False)+'\n');stream.flush();done+=1
    if done%12==0 or done==total:print(json.dumps({'completed_model_cut_rows':done,'total_model_cut_rows':total,'model_id':pack['model_id'],'cut_id':cid,'elapsed_seconds':time.time()-t0}),flush=True)
 summaries=summarize_models(packs,records);paired=paired_summary(records,args.seed)
 out={'review_date':'2026-12-07','status':'COMPLETED_EXTENDED_PAIRED_RANDOM_CUT_STUDY' if len(records)==total and all('threshold_sensitivity' in r for r in records) and all(s['failed_model_cut_rows']==0 for s in summaries) else 'COMPLETED_WITH_FAILED_OR_QUALIFIED_ROWS',
  'software':{'python':__import__('sys').version.split()[0],'cobra':cobra.__version__,'numpy':np.__version__,'scipy':scipy.__version__},
  'design':{'models':'iJO1366, iML1515, iAF1260','cuts_per_model':args.cuts,'points_per_cut':args.points,'seed':args.seed,
   'sampling_unit':'Straight chord with independent uniform endpoints over the q_glc/q_O2 rectangle; same cuts paired across all models.',
   'domain':{'q_glc':[1.,5.],'q_O2':[5.,22.],'uptake_bounds':'EX_glc__D_e=-q_glc; EX_o2_e=-q_O2; other model bounds unchanged.'},
   'primary_value':'Maximum biomass objective.','projected_range_readouts':'FVA minima/maxima of PGI and G6PDH2r on the biomass-optimal face; four scalar endpoints.',
   'event_rule':'At an interior node, compare adjacent secant slopes in normalized chord parameter; event if the absolute slope jump exceeds threshold fraction times max(1,max absolute channel value).',
   'relative_thresholds':list(THRESHOLDS),'denominator':'One cut counted once if a channel has >=1 detected interior sampled-node event.',
   'nesting':'With the prior seed, cuts 0-23 reproduce the earlier 24-cut draw; every old 9-node location is retained among the 17 nodes.'},
  'inputs':metas,'total_model_cut_rows':len(records),'total_sampled_model_points':len(packs)*args.cuts*args.points,
  'total_lp_solves':sum(r.get('quality',{}).get('lp_count',0) for r in records),
  'per_model_summary':summaries,'paired_cross_model_comparisons':paired,'artifacts':{'json':str(args.output),'jsonl':str(args.jsonl)},
  'interpretation_limits':['Computational model-level cut frequencies, not biological prevalence or experimental validation.',
   'Only three related E. coli reconstructions; not a random sample of model organisms.',
   'Even 17-node secant labels can miss/alias nearby walls; not a certified wall census.',
   'Coordinate FVA ranges are not the full joint projected polygon or a selector-only readout.',
   'Face pins and LP endpoints are floating-point; the exact-rational primary face is not certified.',
   'Paired intervals condition on sampled cuts; McNemar tests are exploratory and unadjusted.'],
  'runtime_seconds':time.time()-t0}
 args.output.write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps({'status':out['status'],'cuts_per_model':args.cuts,'points_per_cut':args.points,'model_cut_rows':len(records),
  'sampled_model_points':out['total_sampled_model_points'],'lp_solves':out['total_lp_solves'],'per_model_summary':summaries,
  'paired_comparisons':len(paired),'output':str(args.output),'runtime_seconds':out['runtime_seconds']},indent=2))
if __name__=='__main__':main()
