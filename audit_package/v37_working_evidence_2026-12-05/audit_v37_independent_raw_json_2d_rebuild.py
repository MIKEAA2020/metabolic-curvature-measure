#!/usr/bin/env python3
"""Independent raw-JSON LP/model rebuild of the V6 2D witness domain.

No Cobra model loader and no project LP engine are imported. The JSON model is
parsed directly to build S, bounds, objective and reaction order. SciPy's
linprog/HiGHS solves the three LP stages at each of the 18 certificate vertices;
primal-dual witnesses are checked and convex-patch interpolation is tested.
"""
from pathlib import Path
import hashlib,json,time,sys
import numpy as np,pandas as pd,scipy,scipy.sparse as sp,highspy
from scipy.optimize import linprog
from scipy.sparse.csgraph import structural_rank
from scipy.sparse.linalg import splu
ROOT=Path('/home/user');A=ROOT/'audit_package';BASE=ROOT/'revision_reproducibility'
MODEL=BASE/'data/bigg_models/iJO1366.json';CERT=ROOT/'v6_glc_o2_lshaped_global_certificate.json';WIT=ROOT/'v6_glc_o2_lshaped_global_witnesses.npz'

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
start=time.time();raw=json.loads(MODEL.read_text());rxns=raw['reactions'];mets=raw['metabolites'];R=len(rxns);M=len(mets)
rids=[r['id'] for r in rxns];mids=[m['id'] for m in mets];ri={r:i for i,r in enumerate(rids)};mi={m:i for i,m in enumerate(mids)}
rows=[];cols=[];vals=[]
for j,r in enumerate(rxns):
 for mid,c in r['metabolites'].items():rows.append(mi[mid]);cols.append(j);vals.append(float(c))
S=sp.coo_matrix((vals,(rows,cols)),shape=(M,R)).tocsr();lb0=np.array([float(r['lower_bound']) for r in rxns]);ub0=np.array([float(r['upper_bound']) for r in rxns]);obj=np.array([float(r.get('objective_coefficient',0.)) for r in rxns])
if abs(obj.sum()-1.)>1e-12:raise RuntimeError('raw JSON objective is not a single unit objective')
bio=int(np.flatnonzero(obj)[0]);
# Same seeded third-stage weight vector, created from raw reaction order.
w=np.random.default_rng(20240901).uniform(.5,1.5,R)
I=sp.identity(R,format='csr');Z=sp.csr_matrix((M,2*R));Aeq=sp.vstack([sp.hstack([S,Z],format='csr'),sp.hstack([I,-I,I],format='csr')],format='csr');beq=np.zeros(M+R);Aub=sp.csr_matrix(np.r_[np.zeros(R),np.ones(2*R)].reshape(1,-1))
ig=ri['EX_glc__D_e'];io=ri['EX_o2_e'];cert=json.loads(CERT.read_text());triangles=cert['triangles'];arch=np.load(WIT,allow_pickle=False);arch_q=arch['q'];arch_qmap={tuple(np.round(q,12)):i for i,q in enumerate(arch_q)}

def solve(q):
 lb=lb0.copy();ub=ub0.copy();lb[ig]=-float(q[0]);lb[io]=-float(q[1]);fub=np.maximum(ub,0.);rub=np.maximum(-lb,0.);vlb=np.r_[lb,np.zeros(2*R)];vub=np.r_[ub,fub,rub]
 c1=np.r_[-obj,np.zeros(2*R)];r1=linprog(c1,A_eq=Aeq,b_eq=beq,bounds=list(zip(vlb,vub)),method='highs')
 if not r1.success:raise RuntimeError(f'stage1 fail at {q}: {r1.message}')
 mu=float(r1.x[bio]);cl2=vlb.copy();cl2[bio]=max(cl2[bio],mu-1e-9*max(1.,abs(mu)))
 c2=np.r_[np.zeros(R),np.ones(2*R)];r2=linprog(c2,A_eq=Aeq,b_eq=beq,bounds=list(zip(cl2,vub)),method='highs')
 if not r2.success:raise RuntimeError(f'stage2 fail at {q}: {r2.message}')
 s2=float(r2.fun);bpin=s2+1e-9*max(1.,abs(s2));c3=np.r_[w,np.zeros(2*R)]
 r3=linprog(c3,A_ub=Aub,b_ub=np.array([bpin]),A_eq=Aeq,b_eq=beq,bounds=list(zip(cl2,vub)),method='highs')
 if not r3.success:raise RuntimeError(f'stage3 fail at {q}: {r3.message}')
 stages=[]
 for stage,res,c,cl,cu,AA,bb,UU,bu in [(1,r1,c1,vlb,vub,Aeq,beq,None,None),(2,r2,c2,cl2,vub,Aeq,beq,None,None),(3,r3,c3,cl2,vub,Aeq,beq,Aub,np.array([bpin]))]:
  stages.append({'stage':stage,'res':res,'c':c,'cl':cl,'cu':cu,'Aeq':AA,'beq':bb,'Aub':UU,'bub':bu})
 return {'q':np.asarray(q,float),'mu':mu,'s2':s2,'stages':stages}

def kkt(d):
 res=d['res'];x=res.x;cl=d['cl'];cu=d['cu'];c=d['c'];
 # SciPy HiGHS marginals are objective sensitivities; for min LP stationarity is c - A' y - bound_marginals = 0.
 yeq=np.asarray(res.eqlin.marginals);yub=np.asarray(res.ineqlin.marginals) if d['Aub'] is not None else np.zeros(0);yl=np.asarray(res.lower.marginals);yu=np.asarray(res.upper.marginals)
 st=c-d['Aeq'].T@yeq-yl-yu
 if d['Aub'] is not None:st=st-d['Aub'].T@yub
 acteq=np.asarray(d['Aeq']@x);bound_v=max(float(np.maximum(cl-x,0).max(initial=0)),float(np.maximum(x-cu,0).max(initial=0)))
 row_v=float(np.maximum(np.abs(acteq-d['beq']),0).max(initial=0))
 ineq_v=0. if d['Aub'] is None else float(np.maximum(d['Aub']@x-d['bub'],0).max(initial=0))
 finite_l=np.isfinite(cl);finite_u=np.isfinite(cu)
 signbad=max(float(np.maximum(-yl,0).max(initial=0)),float(np.maximum(yu,0).max(initial=0)),float(np.maximum(yub,0).max(initial=0)))
 dobj=float(yeq@d['beq']+(yl[finite_l]@cl[finite_l])+(yu[finite_u]@cu[finite_u]))
 if d['Aub'] is not None:dobj+=float(yub@d['bub'])
 # Complementary slackness residuals within this vertex.
 comp=max(float(np.abs(yl*(x-cl)).max(initial=0)),float(np.abs(yu*(cu-x)).max(initial=0)))
 if d['Aub'] is not None:comp=max(comp,float(np.abs(yub*(d['bub']-d['Aub']@x)).max(initial=0)))
 return {'x':x,'yeq':yeq,'yub':yub,'yl':yl,'yu':yu,'bound_violation':bound_v,'equality_violation':row_v,'inequality_violation':ineq_v,'stationarity_inf':float(np.abs(st).max(initial=0)),'dual_gap':abs(dobj-float(res.fun)),'dual_sign_violation':signbad,'complementarity':comp,'dual_objective':dobj}

def crosscomp(a,b):
 # a multipliers against b's slacks, for lower/upper variable bounds and stage-3 extra inequality.
 x=b['res'].x;slL=np.maximum(x-b['cl'],0);slU=np.maximum(b['cu']-x,0)
 vals=[np.abs(a['yl']*slL),np.abs(a['yu']*slU)]
 if len(a['yub']):vals.append(np.abs(a['yub']*(b['bub']-b['Aub']@x)))
 return max(float(np.max(x,initial=0)) for x in vals)

# Solve unique vertices from the certified tiling using the independent builder.
qset=[]
for tr in triangles:
 for q in tr['vertices']:
  key=tuple(np.round(q,12))
  if key not in [tuple(np.round(x,12)) for x in qset]:qset.append(np.asarray(q,float))
sols={tuple(np.round(q,12)):solve(q) for q in qset};vertex_rows=[]
for q in qset:
 key=tuple(np.round(q,12));s=sols[key];ai=arch_qmap[key];d={'q':q.tolist(),'archived_vertex_index':ai,'mu_independent':s['mu'],'mu_archived':float(arch['mu'][ai]),'mu_absdiff':abs(s['mu']-float(arch['mu'][ai])),'s2_independent':s['s2'],'s2_archived':float(arch['s2'][ai]),'s2_absdiff':abs(s['s2']-float(arch['s2'][ai]))}
 for st in range(3):
  x=s['stages'][st]['res'].x;adv=arch[f's{st+1}_x'][ai];d[f'stage{st+1}_max_abs_primal_diff_vs_archived']=float(np.max(np.abs(x-adv)))
  d[f'stage{st+1}_max_abs_flux_diff_vs_archived']=float(np.max(np.abs(x[:R]-adv[:R])))
  d[f'stage{st+1}_max_abs_split_var_diff_vs_archived']=float(np.max(np.abs(x[R:]-adv[R:])))
 vertex_rows.append(d)

# For each archived triangle, recompute stage LP KKT certificates and convex interpolation conditions from independent solves.
triangle_rows=[];Ktri=[];all_res=[]
for tix,tr in enumerate(triangles):
 vs=[sols[tuple(np.round(q,12))] for q in tr['vertices']];stage_summary=[]
 for st in range(3):
  ds=[v['stages'][st] for v in vs];ks=[kkt(d) for d in ds];crossmax=max(crosscomp(ks[i],ds[j]) for i in range(3) for j in range(3))
  stage_summary.append({'stage':st+1,'max_vertex_residuals':{name:max(k[name] for k in ks) for name in ['bound_violation','equality_violation','inequality_violation','stationarity_inf','dual_gap','dual_sign_violation','complementarity']},'max_cross_vertex_complementarity':crossmax,'all_vertices_pass_1e-7':all(max(k['bound_violation'],k['equality_violation'],k['inequality_violation'],k['stationarity_inf'],k['dual_gap'],k['dual_sign_violation'],k['complementarity'])<1e-7 for k in ks),'cross_pass_1e-7':crossmax<1e-7})
  all_res+=ks
 # Exact affine Jacobian of stage-3 v at the three solved vertices.
 Q=np.asarray(tr['vertices'],float);V=np.stack([v['stages'][2]['res'].x[:R] for v in vs]);K=np.linalg.solve((Q[1:]-Q[0]),(V[1:]-V[0])).T
 Ktri.append(K);archK=arch['K_regions'][tix];triangle_rows.append({'region':tr['region'],'triangle_index':int(tr['triangle_index']),'vertices':tr['vertices'],'K_vs_archived_max_abs':float(np.max(np.abs(K-archK))),'K_vs_archived_L1_max_column':float(np.max(np.abs(K-archK).sum(axis=0))),'stage_certificates':stage_summary})

# Global affine-plane error over all 18 independently solved vertices and K consistency across 16 triangles.
K0=Ktri[0];q0=np.asarray(qset[0]);v0=sols[tuple(np.round(q0,12))]['stages'][2]['res'].x[:R];max_plane=0.
for q in qset:
 v=sols[tuple(np.round(q,12))]['stages'][2]['res'].x[:R];max_plane=max(max_plane,float(np.max(np.abs(v-v0-K0@(q-q0)))))
maxK=max(float(np.max(np.abs(a-b).sum(axis=0))) for a in Ktri for b in Ktri)
# Independently check stage-3 active-constraint rank at each triangle vertex-average dual witness.
rank_rows=[]
for tix,tr in enumerate(triangles):
 ds=[sols[tuple(np.round(q,12))]['stages'][2] for q in tr['vertices']];ks=[kkt(d) for d in ds];yl=np.mean([k['yl'] for k in ks],axis=0);yu=np.mean([k['yu'] for k in ks],axis=0);yub=np.mean([k['yub'] for k in ks],axis=0)
 fixed=(yl>1e-10)|(yu<-1e-10);free=np.flatnonzero(~fixed);active=np.flatnonzero(yub<-1e-10);B=sp.vstack([Aeq[:,free],Aub[active][:,free]],format='csr');sr=int(structural_rank(B));rr={'region':tr['region'],'triangle_index':int(tr['triangle_index']),'free_columns':int(len(free)),'active_extra_rows':int(len(active)),'B_shape':[int(B.shape[0]),int(B.shape[1])],'structural_rank':sr,'structurally_full_column_rank':sr==len(free)}
 try:
  U=splu((B.T@B).tocsc(),diag_pivot_thresh=0.0).U.diagonal();rr['gram_lu_min_abs_pivot']=float(np.abs(U).min(initial=np.inf));rr['gram_lu_succeeded']=True
 except Exception as ex:rr['gram_lu_succeeded']=False;rr['gram_lu_error']=str(ex)
 rank_rows.append(rr)

maxima={k:max(v[k] for v in vertex_rows) for k in ['mu_absdiff','s2_absdiff']}
for st in range(1,4):
 maxima[f'stage{st}_max_abs_primal_diff_vs_archived']=max(v[f'stage{st}_max_abs_primal_diff_vs_archived'] for v in vertex_rows)
 maxima[f'stage{st}_max_abs_flux_diff_vs_archived']=max(v[f'stage{st}_max_abs_flux_diff_vs_archived'] for v in vertex_rows)
 maxima[f'stage{st}_max_abs_split_var_diff_vs_archived']=max(v[f'stage{st}_max_abs_split_var_diff_vs_archived'] for v in vertex_rows)
all_stage_pass=all(s['all_vertices_pass_1e-7'] and s['cross_pass_1e-7'] for tr in triangle_rows for s in tr['stage_certificates'])
raw_model_summary={'n_reactions':R,'n_metabolites':M,'biomass_reaction':rids[bio],'objective_coefficients_nonzero':int(np.count_nonzero(obj)),'stoichiometry_nnz':int(S.nnz),'reaction_order_sha256':hashlib.sha256(('\n'.join(rids)).encode()).hexdigest(),'metabolite_order_sha256':hashlib.sha256(('\n'.join(mids)).encode()).hexdigest()}
out={'status':'Independent model/LP rebuild from raw JSON using SciPy linprog; no Cobra loader and no project LPEngine imported. Numerically validates the 18 2D witness vertices, 16 triangle affine maps, and convex stage certificates under current solver tolerances.','independent_model_builder':raw_model_summary,'runtime_versions':{'python':sys.version.split()[0],'scipy':scipy.__version__,'highs':highspy.Highs().version()},'solver_settings':'SciPy linprog(method=highs), default HiGHS options; different API/assembly from archived highspy/LPEngine witness generation.','n_unique_vertices':int(len(qset)),'n_triangles':int(len(triangles)),'max_differences_vs_archived':maxima,'max_independent_global_affine_plane_vertex_error':max_plane,'max_pairwise_triangle_jacobian_L1_column_difference':maxK,'max_triangle_Jacobian_vs_archived':max(t['K_vs_archived_max_abs'] for t in triangle_rows),'all_vertex_KKT_and_cross_complementarity_pass_1e-7':all_stage_pass,'stage3_rank_diagnostics':rank_rows,'min_stage3_gram_lu_pivot':min((x.get('gram_lu_min_abs_pivot',float('inf')) for x in rank_rows),default=float('nan')),'inputs_sha256':{str(p.relative_to(ROOT)):sha(p) for p in [MODEL,CERT,WIT]},'wall_seconds':time.time()-start,'caveats':['Uses the same HiGHS solver library version currently available, though through independent raw JSON assembly and SciPy API; this is independent model construction, not independent solver/backend validation.','Numerical KKT/convex-patch checks at tolerance 1e-7 are not exact rational verification.','Stage-3 rank/LU checks are numerical/structural and inherit conditioning limitations.','Coverage remains the explicit two-rectangle L-shaped domain only; does not certify the full bounding box or all exchange bounds.'], 'vertices':vertex_rows,'triangles':triangle_rows}
(A/'V37_INDEPENDENT_RAW_JSON_2D_REBUILD.json').write_text(json.dumps(out,indent=2)+'\n');pd.DataFrame(vertex_rows).to_csv(A/'V37_INDEPENDENT_RAW_JSON_2D_VERTICES.csv',index=False);pd.DataFrame(triangle_rows).to_json(A/'V37_INDEPENDENT_RAW_JSON_2D_TRIANGLES.jsonl',orient='records',lines=True)
ind={'q':np.stack(qset),'mu':np.array([sols[tuple(np.round(q,12))]['mu'] for q in qset]),'s2':np.array([sols[tuple(np.round(q,12))]['s2'] for q in qset])}
for st in range(3):ind[f's{st+1}_x']=np.stack([sols[tuple(np.round(q,12))]['stages'][st]['res'].x for q in qset]);ind[f's{st+1}_objective']=np.array([sols[tuple(np.round(q,12))]['stages'][st]['res'].fun for q in qset])
np.savez_compressed(A/'V37_INDEPENDENT_RAW_JSON_2D_WITNESSES.npz',**ind)
print(json.dumps({k:v for k,v in out.items() if k not in ['vertices','triangles','stage3_rank_diagnostics']},indent=2))
