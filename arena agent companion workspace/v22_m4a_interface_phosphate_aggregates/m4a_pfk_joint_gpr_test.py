"""Numerical model-specific contrast of M4a union vs Boolean joint rule.
Sufficient to show effects on a selected pair, not all pairs or empirical validity.
"""
import os,ast
os.chdir('/home/user/companion_v17');s=open('checks/m4a_optimal_face_probe.py').read().split("pair=('b0722','b2283'); eps=.125")[0];d={'__name__':'__main__'};exec(compile(s,'probe','exec'),d)
np=d['np'];v=d['vwt'];r=d['rx'];index=d['index'];bounds=d['bounds'];run=d['run'];linprog=d['linprog'];c=d['c'];A=d['Aeq'];M=d['M'];R=d['R'];S=d['S'];pair=('b3916','b1723')
for e in [.125,.5,1.0]:
 a,_,_,i1=run(pair[:1],e,v);b,_,_,i2=run(pair[1:],e,v);base,_,_,ij=run(pair,e,v)
 lb,ub,idx=bounds(pair,e);k=index['PFK']
 # Boolean joint knockout disables PFK; extend the same flux-relative scaling rule.
 if v[k]>0:ub[k]=(1-e)*v[k];lb[k]=(1-e)*d['lb0'][k]
 elif v[k]<0:lb[k]=(1-e)*v[k];ub[k]=(1-e)*d['ub0'][k]
 else:lb[k]=(1-e)*d['lb0'][k];ub[k]=(1-e)*d['ub0'][k]
 lim=list(zip(np.r_[lb,np.zeros(2*R)],np.r_[ub,np.full(2*R,5000.)]));beq=np.r_[np.zeros(M),v]
 z=linprog(c,A_eq=A,b_eq=beq,bounds=lim,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
 print('epsilon',e,'single disabled counts',len(i1),len(i2),'union',len(ij),'PFK_in_union',k in ij,'WT_PFK',v[k],'original_combined_objective',base.fun,'joint_boolean_success',z.success)
 if z.success: print('joint_boolean_objective',z.fun,'joint_boolean_PFK',z.x[k],'joint_minus_original',z.fun-base.fun,'mass_inf',np.max(np.abs(S@z.x[:R])))
 z1=linprog(c,A_eq=A,b_eq=np.r_[np.zeros(M),a.x[:R]],bounds=lim,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9});z2=linprog(c,A_eq=A,b_eq=np.r_[np.zeros(M),b.x[:R]],bounds=lim,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
 if z1.success and z2.success:print('joint Boolean selected sequential chi',np.abs(z1.x[:R]-z2.x[:R]).sum(),'objectives',z1.fun,z2.fun,'residuals',np.linalg.norm(S@z1.x[:R],np.inf),np.linalg.norm(S@z2.x[:R],np.inf))
 else:print('joint Boolean sequential solve failures',z1.message,z2.message)
print('Only PFK added, since it is the sole extra joint-disabled reaction for this pair; eps=1 is the Boolean knockout endpoint. Intermediate depth is one chosen counterfactual rule.')
