"""iML1515 model-based closed control-loop experiment. No biological validation claimed."""
import os,sys,json,csv,hashlib,time
import numpy as np
from pathlib import Path
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,csr_matrix,hstack,vstack,eye,csc_matrix
import scipy,osqp
D=Path(__file__).resolve().parent/'model_data'
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lp_engine_m4 import _parse_dnf,disabled_reactions
m=json.loads((D/'iML1515.json').read_text());wt=np.load(D/'m1_wt_reference.npy');rx=m['reactions'];R=len(rx);mets={r['id']:i for i,r in enumerate(m['metabolites'])};M=len(mets);idx={r['id']:j for j,r in enumerate(rx)}
rows=[];cols=[];data=[]
for j,r in enumerate(rx):
 for k,v in r['metabolites'].items():rows.append(mets[k]);cols.append(j);data.append(v)
S=coo_matrix((data,(rows,cols)),shape=(M,R)).tocsr();lb0=np.array([r['lower_bound'] for r in rx],float);ub0=np.array([r['upper_bound'] for r in rx],float)
dnf={r['id']:(_parse_dnf(r['gene_reaction_rule']) if r['gene_reaction_rule'].strip() else []) for r in rx}
I=eye(R,format='csr');Z=csr_matrix((M,2*R));Aeq=vstack([hstack([S,Z]),hstack([I,-I,I])],format='csr');obj=np.r_[np.zeros(R),np.ones(2*R)]; Aq=vstack([S,I],format='csc');P=eye(R,format='csc'); bio=idx['Ec_biomass_iML1515_core_75p37M'];cutoff=.5*wt[bio]
print('versions numpy scipy osqp',np.__version__,scipy.__version__,osqp.__version__,flush=True)
print('iML1515',R,M,'biomass reference',wt[bio],'model cutoff',cutoff,flush=True)
print('SHA model,reference',*[hashlib.sha256((D/f).read_bytes()).hexdigest() for f in ('iML1515.json','m1_wt_reference.npy')],flush=True)

def bounds(genes,e):
 disabled=disabled_reactions(dnf,list(genes)); inds=sorted(idx[r] for r in disabled);lb=lb0.copy();ub=ub0.copy()
 for k in inds:
  if wt[k]>0:ub[k]=(1-e)*wt[k];lb[k]=(1-e)*lb0[k]
  elif wt[k]<0:lb[k]=(1-e)*wt[k];ub[k]=(1-e)*ub0[k]
  else:lb[k]=(1-e)*lb0[k];ub[k]=(1-e)*ub0[k]
 return lb,ub,inds

def stats(v,lb,ub):return float(max(0,np.max(lb-v),np.max(v-ub))),float(np.max(np.abs(S@v)))
def project(anchor,lb,ub,method):
 if method=='L1':
  b=np.r_[np.zeros(M),anchor];lims=list(zip(np.r_[lb,np.zeros(2*R)],np.r_[ub,np.full(2*R,5000.)]));res=linprog(obj,A_eq=Aeq,b_eq=b,bounds=lims,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9});
  if not res.success:raise RuntimeError('LP '+res.message)
  vv=res.x[:R]; details={'iterations':int(res.nit),'objective':float(res.fun)}
 else:
  q=-anchor;lo=np.r_[np.zeros(M),lb];hi=np.r_[np.zeros(M),ub];solver=osqp.OSQP();solver.setup(P=P,q=q,A=Aq,l=lo,u=hi,eps_abs=1e-7,eps_rel=1e-7,max_iter=60000,polishing=True,verbose=False,check_termination=25);r=solver.solve(raise_error=False)
  if r.info.status_val not in (1,2):raise RuntimeError('OSQP '+r.info.status)
  vv=r.x;details={'iterations':int(r.info.iter),'status':r.info.status,'primal_residual':float(r.info.prim_res),'dual_residual':float(r.info.dual_res),'objective_shiftless':float(.5*np.sum((vv-anchor)**2))}
 bv,sr=stats(vv,lb,ub); details.update(bound_violation=bv,stoich_residual=sr)
 if max(bv,sr)>3e-5:raise RuntimeError('Feasibility '+str(details))
 return vv,details

def path(pair,e,method,reverse):
 a,b=(pair[::-1] if reverse else pair); states=[wt]; details=[]
 for genes in [(a,),pair]:
  lb,ub,_=bounds(genes,e);v,d=project(states[-1],lb,ub,method);states.append(v);details.append(d)
 # Actually solve both release projections; exact feasibility would make them identities.
 # Solving also exposes finite-tolerance corrections instead of assuming exact feasibility.
 for genes in [(b,),()]:
  lb,ub,_=bounds(genes,e);anchor=states[-1];v,d=project(anchor,lb,ub,method)
  d['release_move_l1']=float(np.linalg.norm(v-anchor,1));d['release_move_l2']=float(np.linalg.norm(v-anchor,2))
  states.append(v);details.append(d)
 return states,details

out=[]
for pair in [('b0722','b2283'),('b1852','b2029')]:
 for e in [.125,.0625,.03125]:
  aa=bounds(pair[:1],e)[2];bb=bounds(pair[1:],e)[2];jj=bounds(pair,e)[2];print('pair',pair,'eps',e,'disabled counts',len(aa),len(bb),len(jj),'joint_extra',len(set(jj)-set(aa)-set(bb)),flush=True)
  for method in ['L1','L2']:
   t=time.time()
   try:
    fw,fd=path(pair,e,method,False);rv,rd=path(pair,e,method,True)
    f=fw[-1];r=rv[-1];scale=lambda z:float(z[bio]); minbio=min(map(scale,fw+rv));row={'pair':pair,'eps':e,'method':method,'l1_endpoint_difference':float(np.linalg.norm(f-r,1)),'l2_endpoint_difference':float(np.linalg.norm(f-r,2)),'forward_biomass':scale(f),'reverse_biomass':scale(r),'signed_biomass_difference':scale(f)-scale(r),'min_discrete_biomass':minbio,'model_margin_min':minbio-cutoff,'forward_return_l1':float(np.linalg.norm(f-wt,1)),'reverse_return_l1':float(np.linalg.norm(r-wt,1)),'forward_details':fd,'reverse_details':rd,'time_seconds':time.time()-t}
    out.append(row);print(json.dumps(row),flush=True)
   except Exception as ex:
    out.append({'pair':pair,'eps':e,'method':method,'error':str(ex)});print('ERROR',pair,e,method,str(ex),flush=True)
   Path('metabolic_loop_results.json').write_text(json.dumps(out,indent=2))
print('DONE. Baseline: a fixed WT-anchor selector has endpoint WT at restored controls for both orders; no physical time-dynamics or held-out validation claimed.',flush=True)
