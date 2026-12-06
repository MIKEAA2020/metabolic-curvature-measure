"""Explore multiple valid joint-readout dual cuts at changing anchors.
All optimization and generated anchors are numerical; no sign is certified.
"""
from pathlib import Path
from fractions import Fraction as F
import json,sys,time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack,hstack,eye,diags
WORK=Path('/home/user/selector_gap_work'); OUT=Path('/home/user/companion_v41/global_selector_explore/adaptive_global_search');P=OUT.parent;ROOT=P.parent
src=(P/'branch_global_search.py').read_text().split('\nlimit=int(sys.argv[1])')[0];ns={'__file__':str(P/'branch_global_search.py')};exec(compile(src,'shared_model','exec'),ns)
R,M,S,models,box,pair,e,ids,met,cols,aa,bio=[ns[k] for k in ('R','M','S','models','box','pair','e','ids','met','cols','aa','bio')];engine=ns['ns'];I=eye(R,format='csr');Z=csr_matrix((R,R));Z1=csr_matrix((R,1));leaves=json.loads((OUT/'leaf_exact_intervals.json').read_text())['leaves'];states=[leaves[0],leaves[5]];lo,hi=box(pair,e);b2=list(zip(map(float,lo),map(float,hi)))+[(0,None)]*R;obj=engine['obj'];Aeq2=engine['Aeq'];Aub2=engine['Aub'];budget=csr_matrix(np.r_[np.zeros(R),np.ones(R)][None,:]);Aub2=vstack([Aub2,budget],format='csr');results=[];start=time.time();iters=int(sys.argv[1]) if len(sys.argv)>1 else 12
for rev in (0,1):
 m=models[rev];z=states[rev];L=np.array(z['lower_ticks'],dtype=float)/z['grid'];H=np.array(z['upper_ticks'],dtype=float)/z['grid'];n=m['n'];num=(n+2)*R+2;Y=m['Y'];zeros=[Z]*n;Z2=csr_matrix((R,2));Aeq=hstack([S,csr_matrix((M,(n+1)*R+2))],format='csr');arr=[hstack([I,-I,*zeros,Z2]),hstack([-I,-I,*zeros,Z2]),csr_matrix(np.r_[np.zeros(R),np.ones(R),np.zeros(n*R+2)][None,:])];rhs=[aa,-aa,np.array([m['U']])]
 for k in range(n):
  y=Y[k];w=H-L;good=w>1e-13;sl=np.zeros(R);sl[good]=(abs(H[good]-y[good])-abs(L[good]-y[good]))/w[good];bb=abs(L-y)-sl*L;blocks=[I if i==k else Z for i in range(n)];arr.extend([hstack([-diags(sl),Z,*blocks,Z2]),hstack([Z,-I,*blocks,Z2])]);rhs.extend([bb,abs(aa-y)]);row=np.zeros(num);row[(k+2)*R:(k+3)*R]=-1;row[-2]=1;arr.append(csr_matrix(row[None,:]));rhs.append(np.array([0.]))
 base=vstack(arr,format='csr');baseb=np.concatenate(rhs);cuts=[];cutrhs=[]
 def addcut(h,rho,const):
  row=np.zeros(num);row[:R]=-h;row[-2]=-rho;row[-1]=1;cuts.append(csr_matrix(row[None,:]));cutrhs.append(const)
 addcut(m['h'],m['rho'],m['const']);direction=1 if rev==0 else -1;bounds=list(zip(L,H))+[(0,None)]*((n+1)*R+1)+[(None,None)];objout=np.zeros(num);objout[-1]=-1
 prev=None;stagnant=0
 for it in range(iters+1):
  out=linprog(objout,A_ub=vstack([base,*cuts],format='csr'),b_ub=np.r_[baseb,cutrhs],A_eq=Aeq,b_eq=np.zeros(M),bounds=bounds,method='highs',options={'presolve':False,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
  if not out.success:raise RuntimeError((m['key'],it,out.message))
  stagnant=stagnant+1 if prev is not None and abs(float(out.x[-1])-prev)<1e-8 else 0;prev=float(out.x[-1])
  if stagnant>=2:
   print('EARLY STOP: negligible numerical objective change',m['key'],'iteration',it,flush=True);break
  a=out.x[:R];rhs2=np.r_[a,-a];joint=linprog(obj,A_ub=engine['Aub'],b_ub=rhs2,A_eq=Aeq2,b_eq=np.zeros(M),bounds=b2,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9});assert joint.success,joint.message
  c=np.zeros(2*R);c[bio]=-direction;ext=linprog(c,A_ub=Aub2,b_ub=np.r_[rhs2,joint.fun+1e-5],A_eq=Aeq2,b_eq=np.zeros(M),bounds=b2,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9});assert ext.success,ext.message
  rho=F.from_float(max(0.,-float(ext.ineqlin.marginals[-1])));hraw=-ext.ineqlin.marginals[:R]+ext.ineqlin.marginals[R:2*R];h=[max(-rho,min(rho,F.from_float(float(v)))) for v in hraw];lam=[F.from_float(float(v)) for v in ext.eqlin.marginals];q=[(F(direction) if j==bio else F(0))-h[j]+sum((lam[i]*c for i,c in cols[j]),F(0)) for j in range(R)];const=sum((max(q[j]*lo[j],q[j]*hi[j]) for j in range(R)),F(0))+rho*F(1,100000)
  print(json.dumps({'key':m['key'],'iteration':it,'cuts':len(cuts),'outer_upper_numeric':float(out.x[-1]),'extreme_readout_numeric':float(direction*ext.x[bio]),'candidate_rho':float(rho),'seconds':round(time.time()-start,2)}),flush=True)
  results.append({'key':m['key'],'iteration':it,'cuts':len(cuts),'outer_upper_numeric':float(out.x[-1]),'extreme_readout_numeric':float(direction*ext.x[bio]),'candidate_rho':float(rho)})
  np.savez_compressed(WORK/('leaf_readout_'+m['key']+'_iter'+str(it)+'.npz'),anchor=a,dual_h=np.array(list(map(float,h))),dual_lambda=np.array(list(map(float,lam))),rho=float(rho));(WORK/'leaf_multidual_results.json').write_text(json.dumps({'status':'numerical search; exact verification required','results':results},indent=2)+'\n');addcut(np.array(list(map(float,h))),float(rho),float(const))
print('All numerical; a rigorous outer-LP dual certificate and exact readout cuts are required.')
