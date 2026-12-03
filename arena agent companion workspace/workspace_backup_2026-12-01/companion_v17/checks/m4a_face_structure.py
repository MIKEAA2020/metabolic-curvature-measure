"""Numerical probe of pinned M4a L1-MOMA, NOT a formal uniqueness certificate."""
import csv, json, sys, hashlib
from pathlib import Path
import numpy as np
import scipy
print('numpy',np.__version__,'scipy',scipy.__version__)
from scipy.sparse import coo_matrix,csr_matrix,hstack,vstack,eye
from scipy.optimize import linprog
sys.path.insert(0,'evidence')
from lp_engine_m4 import _parse_dnf,disabled_reactions
D=Path('evidence/m4_step3'); model=json.loads((D/'iML1515.json').read_text());vwt=np.load(D/'m1_wt_reference.npy')
rx=model['reactions'];mets={m['id']:i for i,m in enumerate(model['metabolites'])}; R=len(rx); M=len(mets)
rows=[];cols=[];vals=[]
for j,r in enumerate(rx):
 for m,a in r['metabolites'].items():rows.append(mets[m]);cols.append(j);vals.append(a)
S=coo_matrix((vals,(rows,cols)),shape=(M,R)).tocsr(); I=eye(R,format='csr'); Z=csr_matrix((M,2*R))
Aeq=vstack([hstack([S,Z]),hstack([I,-I,I])],format='csr');c=np.r_[np.zeros(R),np.ones(2*R)];lb0=np.array([r['lower_bound'] for r in rx],float);ub0=np.array([r['upper_bound'] for r in rx],float)
dnf={r['id']:(_parse_dnf(r['gene_reaction_rule']) if r['gene_reaction_rule'].strip() else []) for r in rx};index={r['id']:k for k,r in enumerate(rx)}
print('reactions',R,'metabolites',M,'WT S residual max',np.max(np.abs(S@vwt)),'WT bound max violation',max(0.,float(np.max(lb0-vwt)),float(np.max(vwt-ub0))))
for name in ('iML1515.json','m1_wt_reference.npy'):
 print(name,'SHA256',hashlib.sha256((D/name).read_bytes()).hexdigest())
def bounds(genes,eps):
 # M4a uses the union of each single-gene disabled set, not a joint-GPR reevaluation.
 idx=sorted({index[r] for g in genes for r in disabled_reactions(dnf,[g])});lb=lb0.copy();ub=ub0.copy()
 for k in idx:
  if vwt[k]>0:ub[k]=(1-eps)*vwt[k];lb[k]=(1-eps)*lb0[k]
  elif vwt[k]<0:lb[k]=(1-eps)*vwt[k];ub[k]=(1-eps)*ub0[k]
  else:lb[k]=(1-eps)*lb0[k];ub[k]=(1-eps)*ub0[k]
 return lb,ub,idx
def run(genes,eps,anchor):
 lb,ub,idx=bounds(genes,eps);limits=list(zip(np.r_[lb,np.zeros(2*R)],np.r_[ub,np.full(2*R,5000.)]));beq=np.r_[np.zeros(M),anchor]
 res=linprog(c,A_eq=Aeq,b_eq=beq,bounds=limits,method='highs',options={'presolve':True});assert res.success,res.message
 return res,limits,beq,idx
pair=('b0722','b2283'); eps=.125
si,_,_,ii=run(pair[:1],eps,vwt);sj,_,_,jj=run(pair[1:],eps,vwt);ai,bnd,beq,ij=run(pair,eps,si.x[:R]);aj,_,_,_=run(pair,eps,sj.x[:R])
print('pair',pair,'eps',eps,'disabled',len(ii),len(jj),len(ij));print('single objective',si.fun,sj.fun,'chi',np.abs(ai.x[:R]-aj.x[:R]).sum(),'d1i',np.abs(si.x[:R]-vwt).sum(),'d1j',np.abs(sj.x[:R]-vwt).sum(),'d1ij',np.abs(ai.x[:R]-vwt).sum())
for row in csv.DictReader(open('evidence/m4a_scaling.csv')):
 if (row['g1'],row['g2'])==pair and float(row['eps'])==eps:print('archived', {k:row[k] for k in ('chi','d1_i','d1_j','d1_ij')});break
# Probe distinct alternative near-optimal fluxes. Include bounded objective drift and constraint residuals.
rng=np.random.default_rng(20261201);tol=1e-7*max(1.,abs(ai.fun)); print('combined i-first optimal objective',ai.fun,'objective pin tolerance',tol)
for k in range(4):
 w=rng.standard_normal(R);w/=np.linalg.norm(w);direction=np.r_[w,np.zeros(2*R)]
 r=linprog(-direction,A_eq=Aeq,b_eq=beq,A_ub=csr_matrix(c[None,:]),b_ub=[ai.fun+tol],bounds=bnd,method='highs',options={'presolve':True});assert r.success,r.message
 diff=np.abs(r.x[:R]-ai.x[:R]).sum(); drift=c@r.x-ai.fun; residual=np.max(np.abs(Aeq@r.x-beq));
 print('probe',k,'L1 flux difference',diff,'objective drift',drift,'equality residual',residual)
print('Numerical near-optimal face exploration only; positive differences with a tolerance do not alone prove exact nonuniqueness.')

# Pin to the numerical solver optimum as an equality, rather than permitting a slack.
for k in range(3):
 w=rng.standard_normal(R);w/=np.linalg.norm(w);direction=np.r_[w,np.zeros(2*R)]
 Aeq2=vstack([Aeq,csr_matrix(c[None,:])],format='csr');beq2=np.r_[beq,ai.fun]
 r=linprog(-direction,A_eq=Aeq2,b_eq=beq2,bounds=bnd,method='highs',options={'presolve':True})
 print('equality pin probe',k,'success',r.success)
 if r.success:
  print('  flux L1 difference',np.abs(r.x[:R]-ai.x[:R]).sum(),'objective difference',c@r.x-ai.fun,'equality residual',np.max(np.abs(Aeq2@r.x-beq2)))

# Tighter feasibility tolerances: this changes solver configuration relative to historical source.
opts={'presolve':True,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9}
base=linprog(c,A_eq=Aeq,b_eq=beq,bounds=bnd,method='highs',options=opts); print('tight base success',base.success,'objective',base.fun if base.success else None)
if base.success:
 Aeq2=vstack([Aeq,csr_matrix(c[None,:])],format='csr');beq2=np.r_[beq,base.fun]
 for k in range(3):
  w=rng.standard_normal(R);w/=np.linalg.norm(w); direction=np.r_[w,np.zeros(2*R)]
  r=linprog(-direction,A_eq=Aeq2,b_eq=beq2,bounds=bnd,method='highs',options=opts)
  print('tight equality probe',k,'success',r.success)
  if r.success:
   print('  flux L1 difference',np.abs(r.x[:R]-base.x[:R]).sum(),'objective difference',c@r.x-base.fun,'equality residual',np.max(np.abs(Aeq2@r.x-beq2)))
   dh=r.x[:R]-base.x[:R]
   for idx in sorted(np.flatnonzero(np.abs(dh)>1e-8),key=lambda j:-abs(dh[j]))[:20]:print('    ',rx[idx]['id'],'delta',dh[idx],'base',base.x[idx],'candidate',r.x[idx],'anchor',si.x[idx])
# Reconstruct one specific tight-direction candidate using a fresh deterministic seed.
rng2=np.random.default_rng(20261201)
w=rng2.standard_normal(R);w/=np.linalg.norm(w);direction=np.r_[w,np.zeros(2*R)]
r=linprog(-direction,A_eq=Aeq2,b_eq=beq2,bounds=bnd,method='highs',options=opts);assert r.success
h=r.x-base.x; ids=np.flatnonzero(np.abs(h[:R])>1e-9);print('\nSIGNIFICANT FLUX DIFFERENCES >1e-9',len(ids));
for k in sorted(ids,key=lambda k:-abs(h[k]))[:50]:
 print(rx[k]['id'],'delta',h[k],'base',base.x[k],'candidate',r.x[k],'ref',si.x[k],'lb/ub',bnd[k], 'delta_p/m', h[R+k],h[2*R+k])
print('h stoich max',np.max(np.abs(S@h[:R])),'h linking',np.max(np.abs(h[:R]-h[R:2*R]+h[2*R:])),'h cost',c@h,'diff magnitude',sum(abs(h[:R])))
np.savez_compressed(D/'face_probe_numerical.npz',base=base.x,candidate=r.x,anchor=si.x[:R],direction=direction,eps=eps)
