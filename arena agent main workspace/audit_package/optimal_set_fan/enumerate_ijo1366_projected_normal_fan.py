#!/usr/bin/env python3
"""Exact-Fraction enumeration of the finite 2D projected outer normal fan.

The support dual planes and directions are solver-derived inputs. This script
certifies exact combinatorial geometry for those stored binary-Fraction planes,
with projected-primal attainment/nonemptiness linked only to declared LP
residual tolerances. It does not certify the exact rational primary face or a
fan in all reaction coordinates.
"""
from __future__ import annotations
import argparse, hashlib, json, time
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

HERE=Path(__file__).resolve().parent
BASE='IJO1366_PGI_G6PDH2R_ENVIRONMENTAL_FAN_2026-12-07.json'
ROUND1='IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND1_2026-12-07.json'
ROUND2='IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND2_2026-12-07.json'
ATTAIN='IJO1366_PGI_G6PDH2R_OUTER_VERTEX_ATTAINMENT_2026-12-07.json'
REPLAY='IJO1366_PGI_G6PDH2R_OUTER_VERTEX_REGION_ENUMERATION_CHECK_2026-12-07.json'
RUNNER='certify_ijo1366_projected_environmental_fan.py'
FEAS='IJO1366_PGI_G6PDH2R_SOLVER_PINNED_FACE_CELL_FEASIBILITY_2026-12-07.json'
OUT=HERE/'IJO1366_PGI_G6PDH2R_COMPLETE_PROJECTED_NORMAL_FAN_2026-12-07.json'

def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1<<20),b''): h.update(b)
 return h.hexdigest()

def check_hashes(obj,root):
 for name,expected in obj.get('inputs',{}).items():
  p=root/name
  if not p.is_file() or sha(p)!=expected: raise ValueError(f'input hash mismatch: {name}')

def polyarea2(poly):
 if len(poly)<3:return Fraction(0)
 return sum((poly[i][0]*poly[(i+1)%len(poly)][1]-poly[(i+1)%len(poly)][0]*poly[i][1] for i in range(len(poly))),Fraction(0))

def val(plane,q): return plane[0]+plane[1]*q[0]+plane[2]*q[1]
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def ray(v):
 s=abs(v[0])+abs(v[1])
 if not s:raise ValueError('zero normal')
 return (v[0]/s,v[1]/s)

def cone(active,dirs):
 if not active:raise ValueError('active support set is empty')
 byray=defaultdict(list)
 for i in active:byray[ray(dirs[i])].append(i)
 rays=list(byray)
 def rr(r):return {'support_constraint_indices':sorted(byray[r]),'direction_l1_normalized_exact_fraction':[str(x) for x in r]}
 def out(kind,dimension,ext):return {'cone_type':kind,'dimension':dimension,'active_support_indices':sorted(set(active)),'extreme_rays':[rr(r) for r in ext]}
 if len(rays)==1:return out('ray',1,[rays[0]])
 wedges=[]
 for a in rays:
  for b in rays:
   if a!=b and cross(a,b)>0 and all(cross(a,x)>=0 and cross(x,b)>=0 for x in rays):wedges.append((a,b))
 if len(wedges)==1:return out('pointed_wedge',2,list(wedges[0]))
 if len(wedges)>1:raise ValueError(f'ambiguous wedge count {len(wedges)}')
 for a in rays:
  for b in rays:
   if a==b or cross(a,b)!=0 or dot(a,b)>=0:continue
   signs=[cross(a,x) for x in rays]
   if all(z>=0 for z in signs):return out('half_plane' if any(z>0 for z in signs) else 'line',2 if any(z>0 for z in signs) else 1,[a,b])
   if all(z<=0 for z in signs):return out('half_plane' if any(z<0 for z in signs) else 'line',2 if any(z<0 for z in signs) else 1,[b,a])
 if any(all(cross(a,x)>=0 for x in rays) or all(cross(a,x)<=0 for x in rays) for a in rays):raise ValueError('unclassified cone within a semicircle')
 return out('whole_plane',2,[])

def affine_vertex(dirs,planes,i,j):
 ai,bi=dirs[i]; aj,bj=dirs[j]; det=ai*bj-bi*aj
 if det==0:raise ValueError(f'parallel active support pair {i},{j}')
 pi,pj=planes[i],planes[j]
 x=tuple((pi[k]*bj-bi*pj[k])/det for k in range(3))
 y=tuple((ai*pj[k]-pi[k]*aj)/det for k in range(3))
 return x,y

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--input-dir',type=Path,default=HERE);ap.add_argument('--feasibility-json',type=Path,default=None);ap.add_argument('--output',type=Path,default=OUT);a=ap.parse_args()
 t0=time.time();root=a.input_dir.resolve(); feasp=a.feasibility_json.resolve() if a.feasibility_json else root/FEAS
 paths={n:root/n for n in (BASE,ROUND1,ROUND2,ATTAIN,REPLAY,RUNNER)}
 for n,p in paths.items():
  if not p.is_file():raise FileNotFoundError(p)
 objs={n:json.loads(paths[n].read_text()) for n in (BASE,ROUND1,ROUND2,ATTAIN,REPLAY)}
 for n,o in objs.items():check_hashes(o,root)
 base,round2,att,replay=(objs[BASE],objs[ROUND2],objs[ATTAIN],objs[REPLAY])
 if replay.get('status')!='PASS_EXACT_PAIR_REGION_ENUMERATION_AND_WITNESS_LINKAGE' or not replay['coverage'].get('environmental_pair_region_enumeration_pass'):raise ValueError('independent pair replay is not PASS')
 if replay['coverage'].get('witness_lp_solves_rerun_by_verifier') is not False:raise ValueError('replay must disclose that LP solves were not rerun')
 if att.get('status')!='NUMERICAL_TOLERANCE_OUTER_VERTEX_ATTAINMENT_PASS_FOR_SOLVER_PINNED_FACE' or not att['coverage'].get('all_pair_region_vertex_witnesses_pass'):raise ValueError('outer-vertex witness audit is not PASS')
 feasibility=None
 if feasp.is_file():
  feasibility=json.loads(feasp.read_text())
  if feasibility.get('status')!='NUMERICAL_TOLERANCE_CELL_VERTEX_FACE_FEASIBILITY_PASS' or not feasibility['coverage'].get('all_unique_partition_vertex_feasibility_checks_pass'):raise ValueError('cell feasibility audit is not PASS')
  for n,h in feasibility.get('inputs',{}).items():
   p=root/n
   if p.is_file() and sha(p)!=h:raise ValueError(f'feasibility hash mismatch: {n}')
 old={(int(c['primary_triangle_index']),int(c['candidate_cell_index_within_triangle'])):c for c in base['candidate_environmental_support_cells']}
 cells=round2['refined_candidate_environmental_cells']; regions=att['pair_vertex_regions']
 outreg=[]; catalog=None; inhist=Counter(); intypes=Counter(); edgehist=Counter(); edgetypes=Counter(); vtxhist=Counter(); vtxtypes=Counter(); cellcounts=Counter(); nedges=nverts=0
 for ri,row in enumerate(regions):
  ci=int(row['refined_candidate_cell_index']);ti=int(row['primary_triangle_index']);cell=cells[ci]
  if int(cell['primary_triangle_index'])!=ti:raise ValueError('cell/triangle mismatch')
  oc=old[(ti,int(cell['old_candidate_cell_index']))]
  support=list(oc['candidate_support_halfplanes'])+list(cell['new_support_planes'])
  if len(support)!=24:raise ValueError(f'expected 24 halfplanes at cell {ci}')
  dirs=[tuple(Fraction.from_float(float(v)) for v in s['direction']) for s in support]
  planes=[tuple(Fraction(v) for v in s['dual_upper_plane_exact_binary_fraction']) for s in support]
  names=[str(s['support_name']) for s in support]
  current=[{'index':k,'name':names[k],'direction_float':[float(v) for v in support[k]['direction']],
            'direction_exact_binary_fraction':[str(v) for v in dirs[k]]} for k in range(24)]
  if catalog is None:catalog=current
  elif catalog!=current:raise ValueError('support catalog changed between cells')
  i,j=map(int,row['support_pair_indices']);xp,yp=affine_vertex(dirs,planes,i,j)
  if [str(v) for v in xp]!=row['outer_vertex_affine_x_exact_fraction'] or [str(v) for v in yp]!=row['outer_vertex_affine_y_exact_fraction']:raise ValueError(f'affine vertex mismatch {ri}')
  if row['support_pair_directions_exact_binary_fraction']!=[[str(v) for v in dirs[i]],[str(v) for v in dirs[j]]]:raise ValueError('direction linkage mismatch')
  qpoly=[tuple(Fraction(v) for v in q) for q in row['environmental_pair_region_exact_fraction']]
  if len(qpoly)<3 or polyarea2(qpoly)==0:raise ValueError(f'non-positive region {ri}')
  slack=[tuple(dirs[k][0]*xp[m]+dirs[k][1]*yp[m]-planes[k][m] for m in range(3)) for k in range(24)]
  if any(val(s,q)>0 for s in slack for q in qpoly):raise ValueError(f'outer halfplane violation in region {ri}')
  if slack[i]!=(Fraction(0),)*3 or slack[j]!=(Fraction(0),)*3:raise ValueError('selected pair is not identically active')
  active=[k for k,s in enumerate(slack) if s==(Fraction(0),)*3]
  c=cone(active,dirs)
  if c['cone_type']!='pointed_wedge':raise ValueError('generic vertex normal is not a wedge')
  inhist[len(active)]+=1;intypes[c['cone_type']]+=1
  edge_rows=[]
  for ei,q0 in enumerate(qpoly):
   q1=qpoly[(ei+1)%len(qpoly)];mid=((q0[0]+q1[0])/2,(q0[1]+q1[1])/2)
   ea=[k for k,s in enumerate(slack) if val(s,mid)==0]
   if i not in ea or j not in ea or any(val(slack[k],q)!=0 for k in ea for q in (q0,q1)):raise ValueError('edge active set inconsistency')
   ec=cone(ea,dirs);edgehist[len(ea)]+=1;edgetypes[ec['cone_type']]+=1;nedges+=1
   edge_rows.append({'environment_segment_exact_fraction':[[str(v) for v in q0],[str(v) for v in q1]],'active_support_indices':ea,'normal_cone':ec})
  vertex_rows=[]
  for q in qpoly:
   va=[k for k,s in enumerate(slack) if val(s,q)==0]
   if i not in va or j not in va:raise ValueError('vertex missing selected pair')
   vc=cone(va,dirs);vtxhist[len(va)]+=1;vtxtypes[vc['cone_type']]+=1;nverts+=1
   vertex_rows.append({'environment_point_exact_fraction':[str(v) for v in q],'active_support_indices':va,'normal_cone':vc})
  cellcounts[ci]+=1
  outreg.append({'region_index':ri,'primary_triangle_index':ti,'refined_environment_cell_index':ci,'support_pair_indices':[i,j],
   'support_pair_names':[names[i],names[j]],'outer_vertex_affine_x_exact_fraction':[str(v) for v in xp],
   'outer_vertex_affine_y_exact_fraction':[str(v) for v in yp],'environment_validity_region_exact_fraction':[[str(x),str(y)] for x,y in qpoly],
   'generic_active_support_indices':active,'normal_cone':c,'boundary_edges':edge_rows,'boundary_points':vertex_rows})
 keyset={(r['refined_environment_cell_index'],tuple(sorted(r['support_pair_indices']))) for r in outreg}
 if len(outreg)!=int(att['coverage']['outer_vertex_pair_regions']) or len(outreg)!=replay['coverage']['positive_area_pair_regions_replayed'] or len(keyset)!=len(outreg):raise ValueError('pair region totals/uniqueness mismatch')
 axes={ (Fraction(1),Fraction(0)),(Fraction(-1),Fraction(0)),(Fraction(0),Fraction(1)),(Fraction(0),Fraction(-1)) }
 if not axes.issubset({tuple(Fraction(v) for v in x['direction_exact_binary_fraction']) for x in (catalog or [])}):raise ValueError('axis directions missing; boundedness not certified')
 bounded=True; nonempty=bool(feasibility) or bool(att['coverage']['all_pair_region_vertex_witnesses_pass'])
 complete=(bounded and nonempty and len(intypes)==1 and intypes.get('pointed_wedge')==len(outreg)
   and nedges==sum(edgetypes.values()) and nverts==sum(vtxtypes.values())
   and replay['coverage']['environmental_pair_region_enumeration_pass'] and att['coverage']['failed_witness_checks']==0)
 out={'review_date':'2026-12-07','status':'NUMERICAL_TOLERANCE_COMPLETE_2D_PROJECTED_NORMAL_FAN_FOR_SOLVER_PINNED_AFFINE_FACE' if complete else 'INCOMPLETE_PROJECTED_NORMAL_FAN_ENUMERATION',
  'inputs':{Path(__file__).name:sha(Path(__file__).resolve()),**{n:sha(p) for n,p in paths.items()},**({feasp.name:sha(feasp)} if feasp.is_file() else {})},
  'scope':{'projection':base['projection']['reaction_coordinates'],'environmental_domain':base['environmental_domain'],'environment_cell_count':len(cells),
   'primary_triangle_count':len(base['primary_triangles']),'support_halfplanes_per_environment_cell':24,
   'readout_space':'complete 2D normal fan of the finite support-halfplane outer polygon',
   'normal_cone_convention':'At outer vertex z, N(z)=cone{d_k : d_k dot z = U_k(q)} for inequalities d_k dot z <= U_k(q).',
   'geometry_arithmetic':'Exact Fractions over stored binary-float support directions and exact residual-corrected affine dual planes.',
   'primal_attainment':'Residual-checked LP witnesses at validity-region vertices; convex interpolation applies to solver tolerances.',
   'primary_face_exact_rationally_certified':False,'full_2583_reaction_coordinate_fan_certified':False},
  'coverage':{'primary_triangle_count':len(base['primary_triangles']),'refined_environment_cell_count':len(cells),
   'positive_area_vertex_validity_regions':len(outreg),'unique_cell_support_pair_regions':len(keyset),
   'vertex_regions_per_environment_cell_histogram':{str(k):v for k,v in sorted(Counter(cellcounts.values()).items())},
   'generic_vertex_cone_type_counts':dict(intypes),'generic_active_constraint_count_histogram':{str(k):v for k,v in sorted(inhist.items())},
   'environmental_region_boundary_edge_occurrences':nedges,'environmental_region_boundary_vertex_occurrences':nverts,
   'boundary_edge_cone_type_counts':dict(edgetypes),'boundary_edge_active_constraint_count_histogram':{str(k):v for k,v in sorted(edgehist.items())},
   'boundary_vertex_cone_type_counts':dict(vtxtypes),'boundary_vertex_active_constraint_count_histogram':{str(k):v for k,v in sorted(vtxhist.items())},
   'exact_pair_intersections_and_slack_checks':len(outreg),'independent_pair_region_replay_pass':replay['coverage']['environmental_pair_region_enumeration_pass'],
   'linked_outer_vertex_lp_witnesses_pass':att['coverage']['all_pair_region_vertex_witnesses_pass'],
   'outer_h_polytope_bounded_by_coordinate_directions':bounded,'outer_h_polytope_nonempty_to_declared_tolerance':nonempty,
   'nonempty_face_evidence':'384 independent zero-direction LP probes at every unique partition vertex and affine interpolation over each closed cell.' if feasibility else 'outer-vertex witness interpolation only',
   'all_generic_vertex_normal_cones_enumerated':intypes.get('pointed_wedge',0)==len(outreg),
   'all_environmental_region_boundary_active_sets_enumerated':nedges==sum(edgetypes.values()) and nverts==sum(vtxtypes.values()),
   'complete_2d_projected_outer_normal_fan_to_tolerance':complete,'exact_rational_primary_optimal_set_certified':False,'full_2583_reaction_coordinate_fan_certified':False},
  'support_direction_catalog':catalog,'vertex_validity_regions_with_normal_cones':outreg,
  'limitations':['Completeness is for the enumerated finite 24-plane dual outer polygon; attainment/nonemptiness are only to declared LP tolerances.',
   'Solver-derived primary planes do not certify the exact rational primary-optimal face.','Independent pair replay links witness flags but does not rerun witness LPs.',
   'This is a two-coordinate projection, not a full reaction-space fan.'],'runtime_seconds':time.time()-t0}
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps({'status':out['status'],**out['coverage'],'output':str(a.output),'runtime_seconds':out['runtime_seconds']},indent=2))
if __name__=='__main__':main()
