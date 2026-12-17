#!/usr/bin/env python3
"""Estimate cut-level exact 2D projected-fan crossings from the certified fan.

No LP solves are performed: each random chord is intersected, using Fraction
arithmetic, with the 2,101 exact environmental validity polygons. Adjacent
open intervals are compared by their vertex-incidence and affine-map
signatures. Frequencies are conditional on the specified random-chord law and
on the tolerance-scoped fan certificate.
"""
from __future__ import annotations
import argparse, hashlib, json, random, time
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

HERE=Path(__file__).resolve().parent
FAN='IJO1366_PGI_G6PDH2R_COMPLETE_PROJECTED_NORMAL_FAN_2026-12-07.json'
DEFAULT_OUT=HERE/'IJO1366_PGI_G6PDH2R_EXACT_FAN_RANDOM_CHORD_PREVALENCE_2026-12-07.json'
SEED=20261207
QG=(1.0,5.0); QO=(5.0,22.0)
MAP_TOLS=(1e-8,1e-6,1e-4)
BASE='IJO1366_PGI_G6PDH2R_ENVIRONMENTAL_FAN_2026-12-07.json'

def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 return h.hexdigest()
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def orient_area(poly):
 return sum(poly[i][0]*poly[(i+1)%len(poly)][1]-poly[(i+1)%len(poly)][0]*poly[i][1] for i in range(len(poly)))
def wilson(k,n,z=1.959963984540054):
 if not n:return None
 p=k/n;d=1+z*z/n;c=(p+z*z/(2*n))/d;h=z*((p*(1-p)/n+z*z/(4*n*n))**.5)/d
 return [max(0.,c-h),min(1.,c+h)]
def segment_interval(p0,p1,poly,orientation):
 """Exact parameter interval t in [0,1] for segment inside convex polygon."""
 r=(p1[0]-p0[0],p1[1]-p0[1]);lo=Fraction(0);hi=Fraction(1)
 for i,a in enumerate(poly):
  b=poly[(i+1)%len(poly)];e=(b[0]-a[0],b[1]-a[1])
  alpha=orientation*cross(e,(p0[0]-a[0],p0[1]-a[1]))
  beta=orientation*cross(e,r)
  if beta==0:
   if alpha<0:return None
   continue
  t=-alpha/beta
  if beta>0:lo=max(lo,t)
  else:hi=min(hi,t)
  if lo>hi:return None
 lo=max(lo,Fraction(0));hi=min(hi,Fraction(1))
 if lo>hi:return None
 return lo,hi

def canonical_digest(sig):
 raw=json.dumps(sorted(sig),separators=(',',':')).encode()
 return hashlib.sha256(raw).hexdigest()
def contains(q,poly,orientation):
 for i,a in enumerate(poly):
  b=poly[(i+1)%len(poly)]; e=(b[0]-a[0],b[1]-a[1])
  if orientation*cross(e,(q[0]-a[0],q[1]-a[1]))<0:return False
 return True

def affine_map_error(left,right):
 """Maximum pair-matched vertex-coordinate map discrepancy on domain corners."""
 if set(left)!=set(right):return None
 corners=((Fraction(1),Fraction(5)),(Fraction(1),Fraction(22)),(Fraction(5),Fraction(5)),(Fraction(5),Fraction(22)))
 err=Fraction(0)
 for pair in left:
  for a,b in zip(left[pair],right[pair]):
   for qg,qo in corners:
    err=max(err,abs((a[0]-b[0])+(a[1]-b[1])*qg+(a[2]-b[2])*qo))
 return float(err)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--fan-json',type=Path,default=HERE/FAN)
 ap.add_argument('--base-json',type=Path,default=HERE/BASE);ap.add_argument('--cuts',type=int,default=2000);ap.add_argument('--seed',type=int,default=SEED)
 ap.add_argument('--output',type=Path,default=DEFAULT_OUT);ap.add_argument('--progress-every',type=int,default=100)
 ap.add_argument('--verify-cuts',type=int,default=20,help='direct Fraction point-in-polygon replay for every open interval on the first N cuts')
 a=ap.parse_args()
 if a.cuts<1 or a.verify_cuts<0 or a.progress_every<1:raise ValueError('cuts/progress must be positive and verify-cuts nonnegative')
 t0=time.time();fp=a.fan_json.resolve();fan=json.loads(fp.read_text());basep=a.base_json.resolve();base=json.loads(basep.read_text())
 if fan.get('status')!='NUMERICAL_TOLERANCE_COMPLETE_2D_PROJECTED_NORMAL_FAN_FOR_SOLVER_PINNED_AFFINE_FACE' or not fan.get('coverage',{}).get('complete_2d_projected_outer_normal_fan_to_tolerance'):
  raise ValueError('input fan does not carry the scoped completeness status')
 if sha(basep)!=fan.get('inputs',{}).get(BASE):raise ValueError('primary baseline hash does not match completed fan input')
 triangle_cells=[int(t['primary_cell_index']) for t in base['primary_triangles']]
 regs=[]
 for ri,row in enumerate(fan['vertex_validity_regions_with_normal_cones']):
  poly=[tuple(Fraction(v) for v in q) for q in row['environment_validity_region_exact_fraction']]
  area=orient_area(poly)
  if not area:raise ValueError(f'degenerate environment polygon {ri}')
  orient=1 if area>0 else -1
  xs=[float(q[0]) for q in poly];ys=[float(q[1]) for q in poly]
  ti=int(row['primary_triangle_index']);pair=tuple(map(int,row['support_pair_indices']))
  x=tuple(row['outer_vertex_affine_x_exact_fraction']);y=tuple(row['outer_vertex_affine_y_exact_fraction'])
  token=(ti,pair,x,y)
  regs.append({'poly':poly,'orient':orient,'bbox':(min(xs),max(xs),min(ys),max(ys)),
               'token':token,'pair_token':(ti,pair),'cell':triangle_cells[ti],'region_index':ri})
 rng=random.Random(a.seed);results=[];counts=Counter();total_bbox=0;total_exact=0;zero_contacts=0;point_checks=0
 for cid in range(a.cuts):
  start=(rng.uniform(*QG),rng.uniform(*QO));end=(rng.uniform(*QG),rng.uniform(*QO))
  p0=tuple(Fraction.from_float(float(x)) for x in start);p1=tuple(Fraction.from_float(float(x)) for x in end)
  sb=(min(start[0],end[0]),max(start[0],end[0]),min(start[1],end[1]),max(start[1],end[1]))
  events=defaultdict(Counter); region_hits=[];nb=nx=0
  for reg in regs:
   bx=reg['bbox']
   if sb[1]<bx[0] or bx[1]<sb[0] or sb[3]<bx[2] or bx[3]<sb[2]:continue
   nb+=1;interval=segment_interval(p0,p1,reg['poly'],reg['orient'])
   if interval is None:continue
   lo,hi=interval
   if lo==hi:
    zero_contacts+=1;continue
   nx+=1;token=reg['token'];events[lo][token]+=1;events[hi][token]-=1
   region_hits.append((lo,hi,reg['region_index']))
  boundaries=sorted(set(events)|{Fraction(0),Fraction(1)})
  active=Counter();segments=[];bad=[]
  for bi,t in enumerate(boundaries[:-1]):
   for token,delta in events.get(t,{}).items():
    active[token]+=delta
    if active[token]<0:raise ValueError(f'negative sweep count cut={cid} t={t}')
    if active[token]==0:del active[token]
   tnext=boundaries[bi+1]
   if tnext<=t:continue
   maps=frozenset(active)
   if not maps:bad.append([str(t),str(tnext)]);continue
   pairs=frozenset((z[0],z[1]) for z in maps)
   triangles=frozenset(z[0] for z in maps)
   if len(triangles)!=1:raise ValueError(f'overlapping primary triangles on open chord interval cut={cid}, interval={t},{tnext}, ids={triangles}')
   tri=next(iter(triangles));segments.append({'t0':t,'t1':tnext,'maps':maps,'pairs':pairs,'triangle':tri,'cell':triangle_cells[tri]})
  if bad or not segments or segments[0]['t0']!=0 or segments[-1]['t1']!=1:
   raise ValueError(f'partition coverage failure cut={cid}: {bad[:3]}')
  if cid<a.verify_cuts:
   rvec=(p1[0]-p0[0],p1[1]-p0[1])
   for seg in segments:
    tm=(seg['t0']+seg['t1'])/2;q=(p0[0]+tm*rvec[0],p0[1]+tm*rvec[1]);qf=(float(q[0]),float(q[1]));direct=set()
    for reg in regs:
     bx=reg['bbox']
     if qf[0]<bx[0]-1e-12 or qf[0]>bx[1]+1e-12 or qf[1]<bx[2]-1e-12 or qf[1]>bx[3]+1e-12:continue
     if contains(q,reg['poly'],reg['orient']):direct.add(reg['token'])
    point_checks+=1
    if direct!=set(seg['maps']):raise ValueError(f'independent midpoint replay mismatch on cut {cid}, interval {seg["t0"]}:{seg["t1"]}, sweep={len(seg["maps"])}, direct={len(direct)}')
  wall_events=[]
  for left,right in zip(segments,segments[1:]):
   if left['t1']!=right['t0']:raise ValueError('non-contiguous sweep intervals')
   tri_change=left['triangle']!=right['triangle'];cell_change=left['cell']!=right['cell']
   left_pairs=frozenset(pair for _,pair in left['pairs']);right_pairs=frozenset(pair for _,pair in right['pairs'])
   incidence=left_pairs!=right_pairs
   def by_pair(maps):
    out={}
    for ti,pair,x,y in maps:
     value=(tuple(Fraction(v) for v in x),tuple(Fraction(v) for v in y))
     if pair in out and out[pair]!=value:raise ValueError('duplicate pair with different affine map in one open interval')
     out[pair]=value
    return out
   map_error=affine_map_error(by_pair(left['maps']),by_pair(right['maps'])) if not incidence else None
   robust_map_changes={str(tol):bool(map_error is not None and map_error>tol) for tol in MAP_TOLS}
   if tri_change or cell_change or incidence or map_error not in (None,0.0):
    wall_events.append({'t_exact_fraction':str(left['t1']),'q_glc_o2_float':[start[0]+float(left['t1'])*(end[0]-start[0]),start[1]+float(left['t1'])*(end[1]-start[1])],
     'solver_triangle_changed':tri_change,'primary_envelope_cell_changed':cell_change,'triangle_seam_only':tri_change and not cell_change,
     'projected_vertex_pair_set_changed':incidence,'max_affine_vertex_map_difference_over_environment_rectangle':map_error,
     'robust_projected_map_change_by_tolerance':robust_map_changes,
     'vertices_left':len(left['maps']),'vertices_right':len(right['maps']),
     'left_signature_sha256':canonical_digest([repr(x) for x in left['maps']]),
     'right_signature_sha256':canonical_digest([repr(x) for x in right['maps']])})
  has_value=any(e['primary_envelope_cell_changed'] for e in wall_events)
  has_incidence=any(e['projected_vertex_pair_set_changed'] for e in wall_events)
  flags={'primary_envelope_cell_change':has_value,'projected_vertex_incidence_change':has_incidence,
         'exact_solver_triangle_change':any(e['solver_triangle_changed'] for e in wall_events),
         'has_triangle_seam_only_transition':any(e['triangle_seam_only'] for e in wall_events)}
  for tol in MAP_TOLS:
   key=str(tol);map_flag=any(e['robust_projected_map_change_by_tolerance'].get(key,False) for e in wall_events)
   flags[f'affine_map_difference_exceeds_{key}']=map_flag
   flags[f'any_projected_regime_change_at_{key}']=has_value or has_incidence or map_flag
  for k,v in flags.items():counts[k]+=int(v)
  counts['cuts_with_one_or_more_exact_signature_transitions']+=int(bool(wall_events))
  results.append({'cut_id':cid,'start_q_glc_o2':list(start),'end_q_glc_o2':list(end),
   'intersected_region_polygons':nx,'bbox_candidate_polygons':nb,'open_interval_count':len(segments),
   'exact_regime_transition_count':len(wall_events),'cut_level_flags':flags,'transitions':wall_events})
  total_bbox+=nb;total_exact+=nx
  if (cid+1)%a.progress_every==0 or cid+1==a.cuts:print(json.dumps({'completed_cuts':cid+1,'total_cuts':a.cuts,'mean_bbox_candidates':total_bbox/(cid+1),'mean_region_intersections':total_exact/(cid+1),'elapsed_seconds':time.time()-t0}),flush=True)
 summary={}
 report_keys=['primary_envelope_cell_change','projected_vertex_incidence_change','exact_solver_triangle_change','has_triangle_seam_only_transition',
  'affine_map_difference_exceeds_1e-08','any_projected_regime_change_at_1e-08',
  'affine_map_difference_exceeds_1e-06','any_projected_regime_change_at_1e-06',
  'affine_map_difference_exceeds_0.0001','any_projected_regime_change_at_0.0001',
  'cuts_with_one_or_more_exact_signature_transitions']
 for k in report_keys:
  n=counts[k];summary[k]={'cuts':n,'denominator':a.cuts,'proportion':n/a.cuts,'wilson_95_interval':wilson(n,a.cuts)}
 out={'review_date':'2026-12-07','status':'COMPLETED_EXACT_FRACTION_RANDOM_CHORD_FAN_SWEEP' if len(results)==a.cuts and point_checks==sum(r['open_interval_count'] for r in results[:a.verify_cuts]) else 'COMPLETED_EXACT_SWEEP_WITHOUT_FULL_MIDPOINT_REPLAY',
  'inputs':{'fan_json_sha256':sha(fp),'primary_baseline_sha256':sha(basep)},
  'input_fan_status':fan['status'],'input_fan_sha256':sha(fp),'design':{'cut_count':a.cuts,'seed':a.seed,'endpoint_sampling':'Independent uniform endpoints on q_glc∈[1,5], q_O2∈[5,22].',
   'geometry':'Exact Fraction segment clipping against every positive-area validity polygon; open-interval vertex signatures swept. First verify-cuts chords are independently replayed by exact point-in-polygon tests.',
   'primary_objective_transition':'Change in the primary_cell_index attached to the solver-pinned triangles; a triangle-only seam is reported separately.',
   'projected_structure_transition':'Change in the support-pair set of projected polygon vertices.',
   'affine_vertex_map_transition':'For unchanged pair sets, maximum coordinate-map difference at the four corners of the environmental rectangle; report thresholds 1e-8, 1e-6, 1e-4.',
   'cut_frequency_denominator':'Random chords under the frozen endpoint law; one cut counted once per indicator.',
   'finite_support_caveat':'These transitions are exact for the stored finite outer fan and its solver-derived planes; not an exact-rational LP certificate.'},
  'coverage':{'vertex_validity_regions':len(regs),'completed_cuts':len(results),'mean_bbox_candidate_regions':total_bbox/a.cuts,
   'mean_exact_region_intersections_per_cut':total_exact/a.cuts,'zero_length_tangent_contacts_skipped':zero_contacts,
   'independent_exact_midpoint_membership_checks':point_checks,'all_midpoint_replays_passed':True,
   'all_chord_segments_partitioned_exactly':True,'every_open_interval_has_one_primary_triangle':True},
  'cut_level_summary':summary,'cut_results':results,
  'limits':['This is exact geometry over the finite, tolerance-attained fan certificate; it does not upgrade the LP face to an exact-rational certificate.',
   'Cut frequencies are conditional on the endpoint-sampling law and single iJO1366 model; not biological prevalence.',
   'The signature covers the projected polygon vertex incidence and affine vertex maps, not all 2,583 reaction coordinates.'],
  'runtime_seconds':time.time()-t0}
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps({'status':out['status'],'coverage':out['coverage'],'cut_level_summary':summary,'output':str(a.output),'runtime_seconds':out['runtime_seconds']},indent=2))
if __name__=='__main__':main()
