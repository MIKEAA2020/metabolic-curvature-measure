#!/usr/bin/env python3
"""Read-only audit of M1 tktA/pfkA perturbation semantics and stored sweeps."""
from pathlib import Path
import hashlib, json
import numpy as np

ROOT=Path('/home/user')
A=ROOT/'audit_package'
model_paths=[A/'audit1_working/branch_reconstruction/source/data_iML1515.json',A/'m1_detector_inputs/data__bigg_models__iML1515.json']
script_path=A/'m1_detector_inputs/scripts__m1_active_set_curvature.py'
base_model=json.loads(model_paths[0].read_text())
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

result={'status':'read-only source/model/trajectory inspection; no LP rerun performed',
 'source_script':{'path':str(script_path.relative_to(ROOT)),'sha256':sha(script_path)},
 'model_copies':[{'path':str(p.relative_to(ROOT)),'sha256':sha(p),'bytes':p.stat().st_size} for p in model_paths],
 'model_copies_identical':model_paths[0].read_bytes()==model_paths[1].read_bytes(),
 'genes':{},'stored_sweeps':{}}
rxns=base_model['reactions']
for name in ('tktA','pfkA'):
 genes=[g for g in base_model['genes'] if g.get('name')==name]
 if len(genes)!=1: raise RuntimeError(f'expected one model gene named {name}, got {len(genes)}')
 gid=genes[0]['id']
 associated=[]
 for r in rxns:
  if gid in r.get('gene_reaction_rule',''):
   associated.append({'reaction_id':r['id'],'gpr':r.get('gene_reaction_rule','')})
 result['genes'][name]={'gene_id':gid,'associated_reactions':associated}
 for suffix in ('tktA','pfkA'):
  if suffix.lower()!=name.lower(): continue
  p=A/'audit1_working/branch_reconstruction/source/download/m1_m3'/f'm1_kd_{suffix}.npz'
  with np.load(p,allow_pickle=False) as z:
   ids=z['rxn_ids'].astype(str).tolist()
   result['stored_sweeps'][name]={'path':str(p.relative_to(ROOT)),'sha256':sha(p),'V_shape':list(z['V'].shape),'t_shape':list(z['t'].shape),'t_first':float(z['t'][0]),'t_last':float(z['t'][-1]),'n_finite_flux_rows':int(np.isfinite(z['V']).all(axis=1).sum()),'reaction_order_matches_model':ids==[r['id'] for r in rxns]}
# Extract exact perturbation operation for an auditable finding.
lines=script_path.read_text().splitlines()
result['operation_in_source']={'gene_lookup':'by_name = {g.name: g for g in model.genes}; gene = by_name.get(name)','reaction_selection':'idxs = [eng.index[r.id] for r in gene.reactions]','bound_update':'for i in idxs: lb[i] = c * base_lb[i]; ub[i] = c * base_ub[i]','sweep':'np.linspace(0.02, 0.0, 121)'}
result['finding']='The stored M1 tktA/pfkA sweeps were generated under reaction-bound co-scaling for every reaction associated to the gene. In this iML1515 model, TKT1/TKT2 and PFK each have OR GPR alternatives; their shared reaction bounds are nevertheless scaled with the target gene. This is not the single-gene GPR-capacity semantics. PFK_2 and PFK_3 have b3916-only GPRs. No conclusion about a corrected GPR-aware sweep is made here.'
out=A/'V37_M1_TKTA_PFKA_SEMANTICS.json'
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
