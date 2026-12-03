"""A matched non-Abelian two-sided wall, exact line segment exponentials.
CCW rectangle crosses y=0 at x=-h and h; connection A_x=X,
A_y=Y+c_side*x*Z. Uses dU=-A U and left multiplication. The test
is selected numerical evidence for a derived local expansion, not proof.
"""
import numpy as np
from scipy.linalg import expm
X=np.array([[0,0,0],[0,0,-.7],[0,.7,0.]])
Y=np.array([[0,0,.8],[0,0,0],[-.8,0,0.]])
Z=np.array([[0,-1,0],[1,0,0],[0,0,0.]])
cplus=.9;cminus=-.4
Fplus=cplus*Z+X@Y-Y@X;Fminus=cminus*Z+X@Y-Y@X
print('norm_commutator',np.linalg.norm(X@Y-Y@X),'curvature_difference',np.linalg.norm(Fplus-Fminus))
assert np.linalg.norm(X@Y-Y@X)>0 and np.linalg.norm(Fplus-Fminus)>0
last=None
for h in [.2,.1,.05,.025,.0125,.00625]:
 # bottom half clockwise? Starting (-h,0) down, right, up, left, down = CCW interior left.
 pieces=[(X,-0.),(Y+cminus*(-h)*Z,-h),(X,2*h),(Y+cminus*h*Z,h),(Y+cplus*h*Z,h),(X,-2*h),(Y+cplus*(-h)*Z,-h)]
 U=np.eye(3)
 for A,delta in pieces:U=expm(-A*delta)@U
 leading=np.eye(3)-2*h*h*(Fminus+Fplus)
 error=np.linalg.norm(U-leading,'fro');ratio=last/error if last else float('nan')
 print('h',h,'||H-I||',f'{np.linalg.norm(U-np.eye(3)):.10g}','remainder',f'{error:.10g}','halving_ratio',f'{ratio:.5g}','normalized_e2_error',f'{error/h**2:.8g}')
 last=error
 assert error<4*h**3
