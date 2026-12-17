#!/usr/bin/env python3
"""Re-solve face nonemptiness at every vertex of the refined environment partition."""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, sys, time
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import scipy

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
BASE='IJO1366_PGI_G6PDH2R_ENVIRONMENTAL_FAN_2026-12-07.json'
ROUND2='IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND2_2026-12-07.json'
RUNNER='certify_ijo1366_projected_environmental_fan.py'
MODEL=ROOT/'data/bigg_models/iJO1366.json'
OUT=HERE/'IJO1366_PGI_G6PDH2R_SOLVER_PINNED_FACE_CELL_FEASIBILITY_2026-12-07.json'
TOL=2e-7

def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1<<20),b''): h.update(b)
 return h.hexdigest()

def load_module(p):
 spec=importlib.util.spec_from_file_location('fan_runner',p)
 mod=importlib.util.module_from_spec(spec); sys.modules[spec.name]=mod; spec.loader.exec_module(mod)
 return mod

def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--input-dir',type=Path,default=HERE); ap.add_argument('--output',type=Path,default=OUT); a=ap.parse_args()
 inp=a.input_dir.resolve(); bp=inp/BASE; rp=inp/ROUND2; runp=inp/RUNNER
 for p in (bp,rp,runp,MODEL):
  if not p.is_file(): raise FileNotFoundError(p)
 b=json.loads(bp.read_text()); r=json.loads(rp.read_text()); runner=load_module(runp); runner.MODEL_PATH=MODEL
 solver=runner.ParametricFBA(); point_cells=defaultdict(list)
 for ci,cell in enumerate(r['refined_candidate_environmental_cells']):
  ti=int(cell['primary_triangle_index'])
  for raw in cell['environment_polygon_exact_fraction']:
   q=(Fraction(raw[0]),Fraction(raw[1])); point_cells[(ti,q)].append(ci)
 rows=[]; failures=[]; max_eq=max_bnd=max_pin=max_gap=0.0; t0=time.time()
 for (ti,q),cells in sorted(point_cells.items()):
  tri=b['primary_triangles'][ti]
  phi=tuple(Fraction(x) for x in tri['solver_primal_value_plane_exact_binary_fraction'])
  try:
   rec=solver.solve_support(q,phi,(0.0,0.0)); x=runner.np.asarray(rec.result.x,dtype=runner.np.float64)
   biomass=float(solver.objective@x); pinned=float(runner.plane_value(phi,q)); pin=abs(biomass-pinned)
   eq=float(rec.max_equality_residual); bnd=float(rec.max_bound_violation)
   gap=max(0.0,float(runner.plane_value(rec.plane_upper,q))-float(rec.primal_value))
   max_eq=max(max_eq,eq); max_bnd=max(max_bnd,bnd); max_pin=max(max_pin,pin); max_gap=max(max_gap,gap)
   passed=eq<=TOL and bnd<=TOL and pin<=TOL
   rows.append({'primary_triangle_index':ti,'environment_point_exact_fraction':[str(v) for v in q],
    'incident_closed_environment_cell_indices':sorted(set(cells)),'solver_status':str(rec.result.message),
    'projected_PGI_G6PDH2r_witness':[float(x[solver.projection[0]]),float(x[solver.projection[1]])],
    'biomass_objective_value':biomass,'solver_pinned_primary_value':pinned,'objective_pin_residual':pin,
    'max_stoichiometric_and_pin_equality_residual':eq,'max_bound_violation':bnd,
    'zero_direction_primal_dual_gap':gap,'full_flux_vector_sha256_float64':hashlib.sha256(x.tobytes()).hexdigest(),
    'witness_pass_declared_tolerance':passed})
   if not passed: failures.append({'triangle':ti,'q':[str(v) for v in q],'eq':eq,'bound':bnd,'pin':pin})
  except Exception as e: failures.append({'triangle':ti,'q':[str(v) for v in q],'error':repr(e)})
 expected=int(r.get('coverage',{}).get('unique_round2_environment_partition_vertices',384))
 passed=len(rows)==len(point_cells)==expected and not failures and max(max_eq,max_bnd,max_pin)<=TOL
 out={'review_date':'2026-12-07','status':'NUMERICAL_TOLERANCE_CELL_VERTEX_FACE_FEASIBILITY_PASS' if passed else 'INCOMPLETE_CELL_VERTEX_FACE_FEASIBILITY_CHECK',
  'inputs':{Path(__file__).name:sha(Path(__file__).resolve()),BASE:sha(bp),ROUND2:sha(rp),RUNNER:sha(runp),'data/bigg_models/iJO1366.json':sha(MODEL)},
  'software':{'python':sys.version.split()[0],'cobra':runner.cobra.__version__,'numpy':runner.np.__version__,'scipy':scipy.__version__,'feasibility_residual_tolerance':TOL},
  'scope':{'model':'iJO1366','projection':['PGI','G6PDH2r'],'environment_domain':b['environmental_domain'],'primary_face_exact_rationally_certified':False,
    'interpolation_argument':'On each closed convex cell, stoichiometry is fixed and uptake bounds and the pinned primary plane are affine; convex interpolation of passing vertex witnesses gives tolerance-level feasibility throughout.'},
  'coverage':{'closed_environmental_support_cell_count':len(r['refined_candidate_environmental_cells']),
    'unique_primary_triangle_environment_vertex_pairs':len(point_cells),'successful_zero_direction_feasibility_witnesses':len(rows),
    'failed_or_out_of_tolerance_witnesses':len(failures),'support_lp_cache_entries':len(solver.support_cache),
    'max_equality_residual':max_eq,'max_bound_violation':max_bnd,'max_objective_pin_residual':max_pin,'max_zero_direction_primal_dual_gap':max_gap,
    'all_unique_partition_vertex_feasibility_checks_pass':passed,'nonemptiness_interpolates_over_all_closed_cells_to_tolerance':passed,
    'exact_rational_primary_optimal_set_certified':False},'partition_vertex_witnesses':rows,'failures':failures,
  'limitations':['Flux witnesses are floating-point LP solutions; feasibility is residual-checked, not exact rational.','The affine face pins are solver-derived and do not certify exact primary optimality.'],
  'runtime_seconds':time.time()-t0}
 a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps({'status':out['status'],**out['coverage'],'output':str(a.output),'runtime_seconds':out['runtime_seconds']},indent=2))
if __name__=='__main__': main()
