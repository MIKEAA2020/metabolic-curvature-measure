#!/usr/bin/env python3
"""Independent reconstruction of the finite two-rectangle V6 LP cover."""
from pathlib import Path
import json,sys
import numpy as np,scipy.sparse as sp,highspy,cobra
from scipy.sparse.csgraph import structural_rank
from scipy.sparse.linalg import splu
from cobra.util.solver import linear_reaction_coefficients
ROOT=Path(__file__).resolve().parent;BASE=ROOT/'revision_reproducibility';sys.path.insert(0,str(BASE/'scripts'))
from lp_engine import LPEngine
model=cobra.io.load_json_model(str(BASE/'data/bigg_models/iJO1366.json'));co=linear_reaction_coefficients(model);cb=np.zeros(len(model.reactions))
for r,c in co.items():cb[model.reactions.index(r)]=c
w=np.random.default_rng(20240901).uniform(.5,1.5,len(model.reactions));e=LPEngine(model,w,cb);R=e.R;bio=e.index[list(co.keys())[0].id];ig=e.index['EX_glc__D_e'];io=e.index['EX_o2_e']
pz=np.load(ROOT/'v6_glc_o2_lshaped_global_witnesses.npz');cert=json.loads((ROOT/'v6_glc_o2_lshaped_global_certificate.json').read_text());A3=sp.vstack([e.A_eq,e.A_ub],format='csr');qrows=[tuple(np.round(q,12)) for q in pz['q']]
def qid(q):return qrows.index(tuple(np.round(q,12)))
C=[]
for s in range(3):
 c=np.zeros(3*R)
 if s==0:c[:R]=-e.c_bio
 elif s==1:c=np.r_[np.zeros(R),np.ones(2*R)]
 else:c[:R]=e.w
 C.append(c)
def arrerr(a,b):
 a=np.asarray(a);b=np.asarray(b);fa=np.isfinite(a);fb=np.isfinite(b)
 if not np.array_equal(fa,fb) or not np.array_equal(np.isposinf(a),np.isposinf(b)) or not np.array_equal(np.isneginf(a),np.isneginf(b)):return float('inf')
 return float(np.max(np.abs(a[fa]-b[fb]),initial=0))
def desc(s,i):
 A=[e.A_eq,e.A_eq,A3][s];x=pz[f's{s+1}_x'][i]
 return {'A':A,'c':C[s],'x':x,'y':pz[f's{s+1}_y'][i],'rc':pz[f's{s+1}_rc'][i],
  'cl':pz[f's{s+1}_cl'][i],'cu':pz[f's{s+1}_cu'][i],'rl':pz[f's{s+1}_rl'][i],'ru':pz[f's{s+1}_ru'][i],'act':np.asarray(A@x)}
def viol(lo,x,up):
 lim=.5*highspy.kHighsInf;lo=np.asarray(lo);up=np.asarray(up);x=np.asarray(x);a=lo>-lim;b=up<lim
 return max(float(np.max(np.maximum(lo[a]-x[a],0),initial=0)),float(np.max(np.maximum(x[b]-up[b],0),initial=0)))
def audit(d):
 A=d['A'];x=d['x'];y=d['y'];rc=d['rc'];linf=.5*highspy.kHighsInf;act=d['act']
 fl=d['cl']>-linf;fu=d['cu']<linf;frl=d['rl']>-linf;fru=d['ru']<linf
 bad=int(np.sum((rc>1e-8)&~fl)+np.sum((rc<-1e-8)&~fu)+np.sum((y>1e-8)&~frl)+np.sum((y<-1e-8)&~fru))
 colb=np.where(rc>=0,d['cl'],d['cu']);rowb=np.where(y>=0,d['rl'],d['ru']);cf=np.where(rc>=0,fl,fu);rf=np.where(y>=0,frl,fru);dual=float(rc[cf]@colb[cf]+y[rf]@rowb[rf])
 return {'bound':viol(d['cl'],x,d['cu']),'row':viol(d['rl'],act,d['ru']),'stationarity':float(np.max(np.abs(d['c']-A.T@y-rc))),'gap':abs(dual-float(d['c']@x)),'bad_signs':bad,'alpha':np.maximum(rc,0),'beta':np.maximum(-rc,0),'gamma':np.maximum(y,0),'delta':np.maximum(-y,0)}
def cross(a,d):
 slack=[np.maximum(d['x']-d['cl'],0),np.maximum(d['cu']-d['x'],0),np.maximum(d['act']-d['rl'],0),np.maximum(d['ru']-d['act'],0)];mult=[a['alpha'],a['beta'],a['gamma'],a['delta']];v=[]
 for m,s in zip(mult,slack):
  ok=np.isfinite(s);v.append(float(np.max(np.abs(m[ok]*s[ok]),initial=0)))
 return v
# Independently check exact rectangle triangulation and vertex LP data.
required_regions={'upper_oxygen':{'q_glc':[2.0,3.5,5.0],'q_o2':[9.25,15.625,22.0]},'lower_glucose':{'q_glc':[1.0,1.75,2.5],'q_o2':[5.0,13.5,22.0]}}
domain_spec_ok=(cert.get('regions')==required_regions)
expected={}
for name,reg in cert['regions'].items():
 gs=reg['q_glc'];os=reg['q_o2'];tris=[]
 for i in range(len(gs)-1):
  for j in range(len(os)-1):
   p00=(gs[i],os[j]);p10=(gs[i+1],os[j]);p01=(gs[i],os[j+1]);p11=(gs[i+1],os[j+1]);tris += [tuple(sorted((p00,p10,p11))),tuple(sorted((p00,p11,p01)))]
 expected[name]=set(tuple(tuple(np.round(q,12)) for q in tri) for tri in tris)
actual={k:set() for k in expected};branch_max=0.;results=[];Klist=[]
for tr in cert['triangles']:
 name=tr['region'];qs=[tuple(np.round(q,12)) for q in tr['vertices']];actual[name].add(tuple(sorted(qs)));ids=[qid(q) for q in qs];qverts=np.asarray(tr['vertices']);mu=pz['mu'][ids];s2=pz['s2'][ids]
 ds=[]
 for jj,i in enumerate(ids):
  q=np.asarray(tr['vertices'][jj]);lb=e.lb0.copy();ub=e.ub0.copy();lb[ig]=-q[0];lb[io]=-q[1]
  cl=np.r_[lb,np.zeros(R),np.zeros(R)];cu=np.r_[ub,np.maximum(ub,0),np.maximum(-lb,0)]
  cl2=cl.copy();cl2[bio]=max(cl[bio],mu[jj]-1e-9*max(1.,abs(mu[jj])))
  LPs=[(cl,cu,e.b_eq0,e.b_eq0),(cl2,cu,e.b_eq0,e.b_eq0),(cl2,cu,np.r_[e.b_eq0,[-highspy.kHighsInf]],np.r_[e.b_eq0,[s2[jj]+1e-9*max(1.,abs(s2[jj]))]])]
  for si,(a,b,c,d) in enumerate(LPs):
   wi=desc(si,i);branch_max=max(branch_max,arrerr(wi['cl'],a),arrerr(wi['cu'],b),arrerr(wi['rl'],c),arrerr(wi['ru'],d))
   if si==0:
    if abs(float(wi['c']@wi['x'])+mu[jj])>1e-7:branch_max=max(branch_max,abs(float(wi['c']@wi['x'])+mu[jj]))
   elif si==1:
    if abs(float(wi['c']@wi['x'])-s2[jj])>1e-7:branch_max=max(branch_max,abs(float(wi['c']@wi['x'])-s2[jj]))
   ds.append(wi)
 stages=[]
 for si in range(3):
  z=[ds[j*3+si] for j in range(3)];au=[audit(d) for d in z];cm=[0.,0.,0.,0.]
  for a in au:
   for d in z:cm=[max(x,y) for x,y in zip(cm,cross(a,d))]
  stages.append({'max_residuals':{k:max(x[k] for x in au) for k in ['bound','row','stationarity','gap','bad_signs']},'cross_complementarity':max(cm),'cross_parts':cm})
 mu_affine=bool(min(mu)>0 and max(mu)<1);s2_affine=bool(min(s2)>1)
 # Stage-3 uniqueness from endpoint convex duals.
 aa=[audit(z) for z in [ds[2],ds[5],ds[8]]];alpha=np.mean([x['alpha'] for x in aa],axis=0);beta=np.mean([x['beta'] for x in aa],axis=0);gamma=np.mean([x['gamma'] for x in aa],axis=0);delta=np.mean([x['delta'] for x in aa],axis=0)
 free=np.flatnonzero(~((alpha>1e-10)|(beta>1e-10)));actrows=np.flatnonzero((gamma+delta>1e-10)&(np.arange(len(gamma))>=e.A_eq.shape[0]));B=sp.vstack([e.A_eq[:,free],A3[actrows][:,free]],format='csr');sr=int(structural_rank(B));piv=np.abs(splu((B.T@B).tocsc(),diag_pivot_thresh=0.0).U.diagonal())
 vv=np.stack([pz['s3_x'][i,:R] for i in ids]);K=np.column_stack([vv[1]-vv[0],vv[2]-vv[0]])@np.linalg.inv(np.column_stack([qverts[1]-qverts[0],qverts[2]-qverts[0]]));Klist.append(K)
 stages_ok=all(x['max_residuals']['bound']<1e-8 and x['max_residuals']['row']<1e-7 and x['max_residuals']['stationarity']<1e-7 and x['max_residuals']['gap']<1e-7 and x['max_residuals']['bad_signs']==0 and x['cross_complementarity']<1e-7 for x in stages)
 results.append({'region':name,'triangle_index':tr['triangle_index'],'stage_checks':stages,'mu_range':[float(min(mu)),float(max(mu))],'s2_range':[float(min(s2)),float(max(s2))],'fixed_tolerance_branches':mu_affine and s2_affine,'stage3_full_column_rank':sr==len(free),'stage3_gram_min_pivot':float(piv.min()),'all_witness_checks_pass':stages_ok})
# Exact combinatorial coverage of both axis-aligned rectangles.
triangulation_exact=all(actual[k]==expected[k] for k in expected)
# Exact path coverage: split each segment at every rectangle boundary, then each
# subsegment lies in one closed box if its midpoint does.
way=np.array([[5.,22.],[4.2,18.5],[3.4,15.],[2.7,12.],[2.,9.],[1.5,7.],[1.2,5.5],[1.,5.]])
def in_u(q):g,o=q;return 2-1e-10<=g<=5+1e-10 and 9.25-1e-10<=o<=22+1e-10
def in_l(q):g,o=q;return 1-1e-10<=g<=2.5+1e-10 and 5-1e-10<=o<=22+1e-10
subsegments=[]
for i,(a,b) in enumerate(zip(way[:-1],way[1:])):
 ts=[0.,1.]
 for val in [2.,2.5]:
  if (a[0]-val)*(b[0]-val)<0:ts.append(float((val-a[0])/(b[0]-a[0])))
 for val in [9.25]:
  if (a[1]-val)*(b[1]-val)<0:ts.append(float((val-a[1])/(b[1]-a[1])))
 ts=sorted(set(ts))
 for t0,t1 in zip(ts[:-1],ts[1:]):
  mid=a+(b-a)*((t0+t1)/2);covered=in_u(mid) or in_l(mid);subsegments.append({'path_segment':i,'t_range':[t0,t1],'contained_in_box':bool(covered)})
path_covered=all(x['contained_in_box'] for x in subsegments)
# Independently confirm all eight previously certified corner triangles lie
# wholly in the appropriate convex rectangle (all three vertices inside).
corner=json.loads((ROOT/'v6_convex_patch_certificate_wide.json').read_text())['patches']
def in_upper(q):g,o=q;return 2-1e-12<=g<=5+1e-12 and 9.25-1e-12<=o<=22+1e-12
def in_lower(q):g,o=q;return 1-1e-12<=g<=2.5+1e-12 and 5-1e-12<=o<=22+1e-12
corner_coverage_ok=(len(corner)==8 and all((p['anchor_k']==2 and all(in_upper(q) for q in p['vertices'])) or (p['anchor_k'] in (4,5,6) and all(in_lower(q) for q in p['vertices'])) for p in corner))
# Global map consistency from all certified triangle affine Jacobians.
Kmax=float(max(np.abs(x-y).sum() for x in Klist for y in Klist))
iref=qid([5.0,22.0]);vref=pz['s3_x'][iref,:R];qarr=np.asarray(pz['q'],float);varr=pz['s3_x'][:,:R];common_plane_res=varr-vref-(qarr-qarr[iref])@Klist[0].T;global_plane_vertex_error=float(np.max(np.abs(common_plane_res)))
resid={k:max(r['stage_checks'][s]['max_residuals'][k] for r in results for s in range(3)) for k in ['bound','row','stationarity','gap']}
global_affine_ok=(Kmax<1e-7 and global_plane_vertex_error<1e-7)
allpass=domain_spec_ok and triangulation_exact and path_covered and corner_coverage_ok and branch_max<1e-10 and global_affine_ok and all(r['all_witness_checks_pass'] and r['fixed_tolerance_branches'] and r['stage3_full_column_rank'] for r in results)
out={'verification':'Separate audit using the locked LPEngine/model assembly for stage-specific bound reconstruction, with vertex KKT/duality, all cross-complementarity products, stage-3 structural-rank/sparse-Gram-LU diagnostics, fixed domain-specification check, global affine-map agreement, reference-path and prior corner-patch containment, and combinatorial rectangle coverage. This is an independent witness audit, not an independently reimplemented model builder.','n_triangles':len(results),'n_unique_vertices':len(qrows),'domain_definition_verified':domain_spec_ok,'rectangle_tiling_exact':triangulation_exact,'path_coverage_exact_by_segment_subdivision':path_covered,'all_eight_corner_triangles_covered':corner_coverage_ok,'max_reconstructed_LP_bound_error':branch_max,'global_affine_map_verified':global_affine_ok,'all_regions_verified':allpass,'worst_residuals':resid,'max_cross_complementarity':max(r['stage_checks'][s]['cross_complementarity'] for r in results for s in range(3)),'min_stage3_gram_lu_pivot':min(r['stage3_gram_min_pivot'] for r in results),'max_pairwise_triangle_K_L1_difference':Kmax,'max_common_affine_plane_vertex_flux_error':global_plane_vertex_error,'stage1_mu_global_vertex_range':[min(min(r['mu_range']) for r in results),max(max(r['mu_range']) for r in results)],'stage2_s2_global_vertex_range':[min(min(r['s2_range']) for r in results),max(max(r['s2_range']) for r in results)],'path_subsegments':subsegments,'triangles':results}
(ROOT/'v6_glc_o2_lshaped_global_independent_check_v26.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ('triangles','path_subsegments')},indent=2))
