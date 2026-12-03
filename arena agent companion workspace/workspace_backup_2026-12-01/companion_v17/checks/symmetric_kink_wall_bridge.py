"""Symmetric L1 order mismatch to reflection-equivariant translation wall."""
import runpy
import numpy as np
r=runpy.run_path('checks/symmetry_selected_adjustments.py');lp=r['lp'];swap=r['swap']
d=np.array([.5,-.5]);J=-d; G=np.array([[0.,1.],[1.,0.]])
assert np.allclose(G@d,-d) and np.allclose(G@J,-J)
def v(x):return J*abs(x)/2
def deriv(x):assert x!=0;return J*np.sign(x)/2
for x in [-.8,-.2,.2,.8]:
 assert np.allclose(deriv(-x),G@deriv(x)) # pulled-back A equals G A
 assert np.allclose(v(-x),-G@v(x))
 assert not np.allclose(v(-x),G@v(x))
for e in [1,.2,.01,.001]:
 a=lp(e,[0,0],'i');b=lp(e,[0,0],'j');delta=lp(e,a,'ij')-lp(e,b,'ij')
 wall=-e*(deriv(e)-deriv(-e));centered=v(e)-2*v(0)+v(-e)
 assert np.allclose(delta,e*d) and np.allclose(delta,wall) and np.allclose(centered,-delta)
 assert np.allclose(G@wall,-wall) and np.isclose(sum(wall),0)
 print('eps',e,'LP mismatch',delta,'wall transport',wall,'centered kink',centered,'invariant readout',sum(wall))
# Ordinary equivariance v(-x)=Gv(x) gives invariant jump.
# Any b_plus gives b_minus=-G b_plus and J=b_plus-b_minus=(I+G)b_plus.
for seed in range(15):
 bplus=np.random.default_rng(seed).standard_normal(2);bminus=-G@bplus;j=bplus-bminus
 assert np.allclose(G@j,j)
 if np.linalg.norm(j)>1e-9:assert not np.allclose(G@j,-j)
print('ordinary flux equivariance forces swap-invariant derivative jump; anti-invariant match requires zero jump')
