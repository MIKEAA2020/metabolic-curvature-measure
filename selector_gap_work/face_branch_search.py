"""Numerical best-bound branching on competitor distance secants.
Heuristic exploration only: FVA interval bounds and LP solutions are NOT
certified, and infeasibility status is not a rational certificate.
"""
from pathlib import Path
from fractions import Fraction as F
import json,gzip,time,heapq,sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack,hstack,eye,diags
WORK=Path('/home/user/selector_gap_work');P=Path('/home/user/companion_v41/global_selector_explore');ROOT=P.parent;ns={'__file__':str(ROOT/'optimality_certificates/build_dual_gaps.py')};src=(ROOT/'optimality_certificates/build_dual_gaps.py').read_text().split('\nresults=[];keys=')[0];exec(compile(src,'model_setup','exec'),ns)
R,M,S,box,flux,repaired,x0,ids,met,cols=[ns[k] for k in ('R','M','S','box','flux','repaired','x0','ids','met','columns')];bio=ids.index('Ec_biomass_iML1515_core_75p37M');D={(x['key'],x['stage']):x for x in json.loads(gzip.decompress((ROOT/'optimality_certificates/dual_candidates.json.gz').read_bytes()))['results']};Q={(x['key'],x['direction']):x for x in json.loads(gzip.decompress((ROOT/'optimality_certificates/range_duals.json.gz').read_bytes()))['results']};I=eye(R,format='csr');Z=csr_matrix((R,R));Z1=csr_matrix((R,1));pair=('b1852','b2029');e=F(1,8);aa=np.array(list(map(float,x0)));models=[]
for rev in (0,1):
 key='_'.join(pair)+'_eps0.125_rev'+str(rev);lo,hi=box([pair[rev]],e);jlo,jhi=box(pair,e);d=D[key,1];h1=[F(d['dual_h'].get(i,'0')) for i in ids];lm1={i:F(v) for i,v in d['dual_lambda'].items()};q1=[h1[j]+sum((lm1.get(met[i],F(0))*c for i,c in cols[j]),F(0)) for j in range(R)];U=F(d['primal_upper'])+F(1,100000);G=U-F(d['dual_lower']);L=[];H=[]
 for j in range(R):
  l=max(lo[j],x0[j]-U);u=min(hi[j],x0[j]+U);h=h1[j];q=q1[j]
  if 1+h>0:l=max(l,x0[j]-G/(1+h))
  if 1-h>0:u=min(u,x0[j]+G/(1-h))
  if q>0:u=min(u,lo[j]+G/q)
  if q<0:l=max(l,hi[j]+G/q)
  L.append(float(l));H.append(float(u))
 for z in json.loads((P/('fva_'+key+'.json')).read_text()):
  j=z['index'];L[j]=max(L[j],z['numeric_min']-1e-8);H[j]=min(H[j],z['numeric_max']+1e-8);assert L[j]<=H[j]
 direction=1 if rev==0 else -1;f=Q[key,direction];rho=F(f['rho']);h=[F(f['dual_h'].get(i,'0')) for i in ids];lm={i:F(v) for i,v in f['dual_lambda'].items()};q=[(F(direction) if j==bio else F(0))-h[j]+sum((lm.get(met[i],F(0))*c for i,c in cols[j]),F(0)) for j in range(R)];const=sum((max(q[j]*jlo[j],q[j]*jhi[j]) for j in range(R)),F(0))+rho*F(1,100000)
 competitors=[flux(repaired[key,2])]+[flux(z['nonzero_fluxes']) for z in json.loads((P/'rational_competitors.json').read_text()) if z['key']==key];Y=np.array([[float(v) for v in y] for y in competitors]);n=len(competitors);num=(n+2)*R+1
 model={'key':key,'L':np.array(L),'H':np.array(H),'Y':Y,'U':float(U),'rho':float(rho),'h':np.array(list(map(float,h))),'const':float(const),'n':n,'Aeq':hstack([S,csr_matrix((M,(n+1)*R+1))],format='csr'),'num':num}
 models.append(model)
def solve(model,path):
 L=model['L'].copy();H=model['H'].copy();Y=model['Y'];n=model['n'];rho=model['rho'];num=model['num']
 for j,side,point in path:
  if side=='L':H[j]=min(H[j],point)
  else:L[j]=max(L[j],point)
 if np.any(L>H+1e-11):return {'status':'interval-infeasible'}
 # Numerical row propagation at each branch; only an exploration, not exact.
 sm=S.tocsr()
 for iteration in range(20):
  changed=0
  for rownum in range(M):
   off,end=sm.indptr[rownum:rownum+2];jj=sm.indices[off:end];cc=sm.data[off:end]
   if len(jj)<2:continue
   l=L[jj];u=H[jj];mn=np.minimum(cc*l,cc*u);mx=np.maximum(cc*l,cc*u);lo=mn.sum();hi=mx.sum()
   for k,j in enumerate(jj):
    x=-(hi-mx[k])/cc[k];y=-(lo-mn[k])/cc[k];a=min(x,y)-2e-8;b=max(x,y)+2e-8
    if a>L[j]+1e-10:L[j]=a;changed+=1
    if b<H[j]-1e-10:H[j]=b;changed+=1
  if np.any(L>H+1e-8):return {'status':'interval-infeasible'}
  if not changed:break
 zeros=[Z]*n;arr=[hstack([I,-I,*zeros,Z1]),hstack([-I,-I,*zeros,Z1]),csr_matrix(np.r_[np.zeros(R),np.ones(R),np.zeros(n*R+1)][None,:])];rhs=[aa,-aa,np.array([model['U']])]
 for k in range(n):
  y=Y[k];width=H-L;good=width>1e-13;sl=np.zeros(R);sl[good]=(abs(H[good]-y[good])-abs(L[good]-y[good]))/width[good];bb=abs(L-y)-sl*L;blocks=[I if i==k else Z for i in range(n)];arr.append(hstack([-diags(sl),Z,*blocks,Z1]));rhs.append(bb);arr.append(hstack([Z,-I,*blocks,Z1]));rhs.append(abs(aa-y));row=np.zeros(num);row[(k+2)*R:(k+3)*R]=-1;row[-1]=1;arr.append(csr_matrix(row[None,:]));rhs.append(np.array([0.]))
 A=vstack(arr,format='csr');b=np.concatenate(rhs);obj=np.r_[-model['h'],np.zeros((n+1)*R),-rho];bounds=list(zip(L,H))+[(0,None)]*((n+1)*R+1);ans=linprog(obj,A_ub=A,b_ub=b,A_eq=model['Aeq'],b_eq=np.zeros(M),bounds=bounds,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9,'presolve':False})
 if ans.status==2:return {'status':'solver-infeasible'}
 if not ans.success:return {'status':'solver-failed','message':ans.message}
 x=ans.x[:R];s=ans.x[-1];z=ans.x[2*R:(n+2)*R].reshape(n,R);tot=z.sum(axis=1);best=None
 for k in range(n):
  if tot[k]>s+1e-7:continue
  gap=z[k]-abs(x-Y[k]);inside=(Y[k]>L+1e-10)&(Y[k]<H-1e-10);scores=np.where(inside,gap,-np.inf);j=int(np.argmax(scores))
  if np.isfinite(scores[j]) and (best is None or scores[j]>best[0]):best=(float(scores[j]),j,k,float(Y[k,j]))
 return {'status':'optimal','upper':model['const']-float(ans.fun),'candidate':best,'s':s,'path':path}

# Experimental only: replace numerical FVA with outward-rounded exact propagated boxes.
states=json.loads((WORK/'exact_face_propagated_intervals.json').read_text())['results']; extra=json.loads((WORK/'round2_repaired_competitors.json').read_text()); optima=json.loads((WORK/'verified_exact_first_stage_optima.json').read_text())
for rev,z in enumerate(states):
 m=models[rev];assert z['order']==rev;rows=[r for r in extra if r['key']==m['key'] and r['status']=='OK'];m['Y']=np.vstack([m['Y'],np.array([[float(v) for v in flux(r['nonzero_fluxes'])] for r in rows])]);m['n']=len(m['Y']);m['num']=(m['n']+2)*R+1;m['Aeq']=hstack([S,csr_matrix((M,(m['n']+1)*R+1))],format='csr');m['U']=float(F(optima[rev]['exact_optimum']))+1e-12;models[rev]['L']=np.nextafter(np.array(z['lower_ticks'],dtype=float)/z['grid'],-np.inf);models[rev]['H']=np.nextafter(np.array(z['upper_ticks'],dtype=float)/z['grid'],np.inf)

limit=int(sys.argv[1]) if len(sys.argv)>1 else 30;heaps=[[],[]];counter=0;logs=[];start=time.time()
for rev in (0,1):
 r=solve(models[rev],[]);assert r['status']=='optimal',r;heapq.heappush(heaps[rev],(-r['upper'],counter,r));counter+=1;print('root',rev,'upper',r['upper'],'candidate',r['candidate'],flush=True)
for step in range(limit):
 ub=[-heap[0][0] for heap in heaps];total=sum(ub);print('step',step,'bounds',ub,'difference upper',total,'leaves',[len(h) for h in heaps],flush=True)
 if total<0:print('NUMERIC SIGN CLOSED (not certified)',flush=True);break
 # Select the worst remaining leaf with the largest dual-weighted secant discrepancy.
 choices=[]
 for rev in (0,1):
  top=heaps[rev][0][2];c=top['candidate'];choices.append((models[rev]['rho']*c[0] if c else -1,rev))
 _,rev=max(choices);_,_,parent=heapq.heappop(heaps[rev]);cand=parent['candidate']
 if not cand:print('STALL no branchable secant gap',rev,flush=True);break
 _,j,k,point=cand
 for side in ('L','R'):
  path=parent['path']+[(j,side,point)];r=solve(models[rev],path);print(' child',rev,ids[j],side,'point',point,'status',r['status'],'upper',r.get('upper'),flush=True);logs.append({'step':step,'direction':rev,'branch_gene':ids[j],'branch_index':j,'side':side,'point':point,'result':r})
  if r['status']=='optimal':heapq.heappush(heaps[rev],(-r['upper'],counter,r));counter+=1
  elif r['status'] not in ('interval-infeasible','solver-infeasible'):raise RuntimeError(r)
 if not heaps[rev]:print('ALL BRANCHES solver-infeasible; numerical only',flush=True);break
 (WORK/'face_branch_results.json').write_text(json.dumps({'status':'numerical search, no exact global certificate','logs':logs,'upper_by_order':[-h[0][0] for h in heaps],'elapsed':time.time()-start},indent=2)+'\n')
print('DONE no valid scientific certificate until FVA bounds, branch LP duals, infeasibility and candidate split coverage are exact.',flush=True)
