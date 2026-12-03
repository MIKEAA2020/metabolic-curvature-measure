"""Finite-branch examples for envelope/curvature identity and switch caveat."""
import numpy as np
Vmax=3.; budget=2.
# E(p)=max(0,p); its active branches at p=0 are both r=0.
branches=[(0.,0.),(0.,1.)] # values, vertical derivatives at origin
active=[j for j,(v,g) in enumerate(branches) if v==max(x[0] for x in branches)]
F=[-1.,1.]
KE=max(max(max(branches[j][1]*f for j in active),0.) for f in F)/Vmax
k=max(max(max(branches[j][1]*f,0.)/(budget-branches[j][0]) for j in active) for f in F)
assert abs(k-Vmax*KE/budget)<1e-14
print('switch: KE',KE,'active-margin kappa',k,'identity',Vmax*KE/budget)
for f in F:
 for eps in [.2,.1,.05,.025]:
  a=eps**2;p=a*f; E=max(0,p); h=budget-E; loss=max(budget-h,0)/budget
  predicted=a*max(max(branches[j][1]*f for j in active),0)/budget
  assert abs(loss-predicted)<1e-14
  print('orientation',f,'eps',eps,'relative loss',loss,'predicted',predicted)
# Inactive branch can dominate the all-branch ratio despite zero envelope statistic.
branches=[(0.,0.),(-1.,1.)]; active=[0];
KE=max(max(branches[0][1]*f,0) for f in F)/Vmax
ka=max(max(max(branches[j][1]*f,0)/(budget-branches[j][0]) for j in active) for f in F)
kal=max(max(max(branches[j][1]*f,0)/(budget-branches[j][0]) for j in range(len(branches))) for f in F)
assert KE==ka==0 and abs(kal-1/3)<1e-14
print('inactive-branch example: KE',KE,'active kappa',ka,'all-branch kappa',kal)
# Unique-active neighbourhood E=p locally, h=2-p.
for p in [.1,.2]:
 h=2-p; ke=1/Vmax; kap=1/h;assert np.isclose(kap,Vmax*ke/h)
print('unique-active identity verified; finite examples are sanity checks only')
