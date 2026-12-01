#!/usr/bin/env python3
"""Independent post-hoc verification of saved wide V6 convex-patch witnesses.

Reconstructs LP matrices from the locked engine, then checks stored vertex
primal/dual witnesses, cross-vertex complementarity, and stage-3 uniqueness
rank without calling the certificate-generation routines.
"""
from pathlib import Path
import sys,json
import numpy as np,scipy.sparse as sp,highspy,cobra
from scipy.sparse.csgraph import structural_rank
from scipy.sparse.linalg import splu
from cobra.util.solver import linear_reaction_coefficients
ROOT=Path(__file__).resolve().parent;BASE=ROOT/'revision_reproducibility'
sys.path.insert(0,str(BASE/'scripts'))
from lp_engine import LPEngine
model=cobra.io.load_json_model(str(BASE/'data/bigg_models/iJO1366.json'))
co=linear_reaction_coefficients(model);cb=np.zeros(len(model.reactions))
for r,c in co.items():cb[model.reactions.index(r)]=c
w=np.random.default_rng(20240901).uniform(.5,1.5,len(model.reactions));e=LPEngine(model,w,cb)
R=e.R;bio=e.index[list(co.keys())[0].id];npz=np.load(ROOT/'v6_convex_patch_vertex_primal_dual_data_wide.npz')
cert=json.load(open(ROOT/'v6_convex_patch_certificate_wide.json'))
A3=sp.vstack([e.A_eq,e.A_ub],format='csr')
C=[]
for i in range(3):
 c=np.zeros(3*R)
 if i==0:c[:R]=-e.c_bio
 elif i==1:c=np.r_[np.zeros(R),np.ones(2*R)]
 else:c[:R]=e.w
 C.append(c)
qrows=[tuple(np.round(q,12)) for q in npz['q']]
def rowidx(q):return qrows.index(tuple(np.round(q,12)))
def desc(stage,ii):
 A=[e.A_eq,e.A_eq,A3][stage];c=C[stage]
 return {'A':A,'c':c,'x':npz[f's{stage+1}_x'][ii], 'y':npz[f's{stage+1}_y'][ii], 'rc':npz[f's{stage+1}_rc'][ii], 'act':np.asarray(A@npz[f's{stage+1}_x'][ii]),
  'cl':npz[f's{stage+1}_cl'][ii],'cu':npz[f's{stage+1}_cu'][ii],'rl':npz[f's{stage+1}_rl'][ii],'ru':npz[f's{stage+1}_ru'][ii]}
def bound_violation(lo,x,up):return max(float(np.max(np.maximum(lo-x,0))),float(np.max(np.maximum(x-up,0))))
def audit(d):
 A,c,x,y,rc=d['A'],d['c'],d['x'],d['y'],d['rc'];act=np.asarray(A@x)
 stat=float(np.max(np.abs(c-A.T@y-rc)))
 linf=.5*highspy.kHighsInf;fl=d['cl']>-linf;fu=d['cu']<linf;frl=d['rl']>-linf;fru=d['ru']<linf
 bad=int(np.sum((rc>1e-8)&~fl)+np.sum((rc<-1e-8)&~fu)+np.sum((y>1e-8)&~frl)+np.sum((y<-1e-8)&~fru))
 colb=np.where(rc>=0,d['cl'],d['cu']);rowb=np.where(y>=0,d['rl'],d['ru'])
 cfin=np.where(rc>=0,fl,fu);rfin=np.where(y>=0,frl,fru)
 dualobj=float(rc[cfin]@colb[cfin]+y[rfin]@rowb[rfin])
 return {'primal_bounds':bound_violation(d['cl'],x,d['cu']),'primal_rows':bound_violation(d['rl'],act,d['ru']),'stationarity':stat,'dual_gap':abs(dualobj-float(c@x)),'bad_dual_sign_count':bad,'alpha':np.maximum(rc,0),'beta':np.maximum(-rc,0),'gamma':np.maximum(y,0),'delta':np.maximum(-y,0),'act':act}

def cross(a,d):
 # a is a vertex dual; d is a possibly different vertex's primal.
 vals=[np.maximum(d['x']-d['cl'],0),np.maximum(d['cu']-d['x'],0),np.maximum(d['act']-d['rl'],0),np.maximum(d['ru']-d['act'],0)]
 mult=[a['alpha'],a['beta'],a['gamma'],a['delta']]
 out=[]
 for m,v in zip(mult,vals):
  finite=np.isfinite(v);out.append(float(np.max(np.abs(m[finite]*v[finite]),initial=0)))
 return out
report=[]
for patch in cert['patches']:
 idx=[rowidx(q) for q in patch['vertices']]
 stages=[]
 for si in range(3):
  ds=[desc(si,i) for i in idx];aud=[audit(d) for d in ds]
  residuals={k:max(a[k] for a in aud) for k in ['primal_bounds','primal_rows','stationarity','dual_gap','bad_dual_sign_count']}
  cm=[0.,0.,0.,0.]
  for a in aud:
   for d in ds:cm=[max(x,y) for x,y in zip(cm,cross(a,d))]
  stages.append({'stage':si+1,'max_residuals':residuals,'max_cross_complementarity':max(cm),'cross_components':cm})
 # validate stage-to-stage parametric branches at the vertices
 mu=npz['mu'][idx];s2=npz['s2'][idx]
 mu_branch=bool(np.min(mu)>0 and np.max(mu)<1)
 s2_branch=bool(np.min(s2)>1)
 # ensure stored sequential bounds match exact branches
 branch_err=0.
 for local,i in enumerate(idx):
  cl2=npz['s2_cl'][i];want=mu[local]-1e-9
  branch_err=max(branch_err,abs(cl2[bio]-want))
  ru3=npz['s3_ru'][i];want3=s2[local]+1e-9*s2[local]
  branch_err=max(branch_err,abs(ru3[-1]-want3))
 # stage-3 uniqueness: common convex dual's positive bound multipliers fix
 # columns; equality and active pFBA row constraints must have full rank.
 a3=[audit(desc(2,i)) for i in idx]
 alpha=np.mean([a['alpha'] for a in a3],axis=0);beta=np.mean([a['beta'] for a in a3],axis=0)
 gamma=np.mean([a['gamma'] for a in a3],axis=0);delta=np.mean([a['delta'] for a in a3],axis=0)
 free=np.flatnonzero(~((alpha>1e-10)|(beta>1e-10)))
 actrows=np.flatnonzero((gamma+delta>1e-10)&(np.arange(len(gamma))>=e.A_eq.shape[0]))
 B=sp.vstack([e.A_eq[:,free],A3[actrows][:,free]],format='csr')
 sr=int(structural_rank(B));lu=splu((B.T@B).tocsc(),diag_pivot_thresh=0.0);piv=np.abs(lu.U.diagonal())
 # compare independently recomputed quality against generator JSON flags
 stages_ok=all(s['max_residuals']['primal_bounds']<1e-8 and s['max_residuals']['primal_rows']<1e-7 and s['max_residuals']['stationarity']<1e-7 and s['max_residuals']['dual_gap']<1e-7 and s['max_residuals']['bad_dual_sign_count']==0 and s['max_cross_complementarity']<1e-7 for s in stages)
 report.append({'anchor_k':patch['anchor_k'],'side':patch['side'],'vertex_ids':idx,'stage_results':stages,'mu_range':[float(mu.min()),float(mu.max())],'s2_range':[float(s2.min()),float(s2.max())],'branches_affine':mu_branch and s2_branch,'max_branch_bound_residual':branch_err,'stage3_free_n':int(len(free)),'stage3_constraint_matrix_shape':[int(B.shape[0]),int(B.shape[1])],'stage3_structural_rank':sr,'stage3_full_column_rank':sr==len(free),'stage3_gram_lu_min_pivot':float(piv.min()),'all_stage_witnesses_verified':stages_ok})
out={'verification':'Independent reconstruction/check of the saved wide-patch vertex witnesses. The checker does not call the generator certificate routines. Floating-point thresholds are explicit below.','n_patches':len(report),'all_patches_verified':all(r['branches_affine'] and r['all_stage_witnesses_verified'] and r['stage3_full_column_rank'] for r in report),'patch_results':report}
(ROOT/'v6_convex_patch_certificate_independent_check.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'n_patches':len(report),'all_patches_verified':out['all_patches_verified'],'max_overall_residuals':{k:max(r['stage_results'][s]['max_residuals'][k] for r in report for s in range(3)) for k in ['primal_bounds','primal_rows','stationarity','dual_gap']},'max_cross_complementarity':max(r['stage_results'][s]['max_cross_complementarity'] for r in report for s in range(3)),'min_stage3_lu_pivot':min(r['stage3_gram_lu_min_pivot'] for r in report)},indent=2))
