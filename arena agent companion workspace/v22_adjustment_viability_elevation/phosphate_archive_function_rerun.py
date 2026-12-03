"""Execute only three archived function definitions (never patch stored CSV/JSON).
Input is the pinned iML JSON. Compare exact archive code to independent LP.
"""
import ast, hashlib, json, os, tempfile, shutil, inspect
import numpy as np, scipy, cobra
from scipy.optimize import linprog
from cobra.io import load_json_model
from pathlib import Path
root=Path('/home/user/external_audits/v21_joint_pending/glm_full');src=root/'data_review/phosphate_patch_iml_pi01.py';model=root/'iML1515.json'
t=ast.parse(src.read_text()); names={'fresh_iml','build_split_lp','highs_pfba_split'}
funcs=[n for n in t.body if isinstance(n,ast.FunctionDef) and n.name in names]
assert len(funcs)==3
IML_MINERALS=['EX_nh4_e','EX_pi_e','EX_so4_e','EX_k_e','EX_na1_e','EX_mg2_e','EX_ca2_e','EX_cl_e','EX_fe2_e','EX_fe3_e','EX_cu2_e','EX_mn2_e','EX_zn2_e','EX_cobalt2_e','EX_mobd_e','EX_ni2_e','EX_sel_e'];PI=-.1
with tempfile.TemporaryDirectory() as temp:
 REPO=temp;d=Path(temp)/'data/bigg_models';d.mkdir(parents=True);os.symlink(model,d/'iML1515.json')
 exec(compile(ast.Module(body=funcs,type_ignores=[]),str(src),'exec'),globals())
 print('source_sha256',hashlib.sha256(src.read_bytes()).hexdigest(),'model_sha256',hashlib.sha256(model.read_bytes()).hexdigest(),'SciPy',scipy.__version__,'COBRApy',cobra.__version__)
 mw=fresh_iml();S,b,c,ids,n=build_split_lp(mw);growth,wt=highs_pfba_split(S,b,c,n)
 print('WT',growth,'L1',np.abs(wt).sum(),'species',len(mw.metabolites),'reactions',n)
 for gid in ['b0778','b0180','b3412']:
  mk=fresh_iml()
  for r in mk.reactions:
   if gid in r.gene_reaction_rule:r.lower_bound=r.upper_bound=0
  S2,b2,c2,ids2,n2=build_split_lp(mk);g,v=highs_pfba_split(S2,b2,c2,n2);dv=v-wt;mask=np.abs(dv)>1e-6
  print(gid,'growth',g,'score',np.sum(dv[mask]**2),'changed',mask.sum(),'KO L1',np.abs(v).sum())
 print('Only source function bodies executed; no archive patch or records mutated; solver is current, not historical.')
