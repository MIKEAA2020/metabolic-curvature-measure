"""Independent SO(3) matched-frame vs physical-reset regression test.
Requires numpy and scipy. Integrates each side using its actual connection;
uses frame-coordinate transition g(p)^-1 on entry and g(q) on exit.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm, norm
Y=np.array([[0.,0.,1.],[0.,0.,0.],[-1.,0.,0.]])
Z=np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,0.]])
a,F=1.5,2.0
def g(x): return expm(a*x*Y)
def evolve(start,end,minus=False,matched=False):
    start,end=np.asarray(start),np.asarray(end); v=end-start
    def rhs(t,flat):
        x,y=start+t*v; A=F/2*(x*v[1]-y*v[0])*Z
        if minus and matched:
            G=g(x); A=G.T@A@G+a*v[0]*Y
        return (-A@flat.reshape(3,3)).ravel()
    return solve_ivp(rhs,[0,1],np.eye(3).ravel(),rtol=2e-12,atol=2e-13).y[:,-1].reshape(3,3)
def loop(h,mode):
    pts=[(-h/2,h/2),(-h/2,0),(-h/2,-h/2),(h/2,-h/2),(h/2,0),(h/2,h/2),(-h/2,h/2)]
    U=np.eye(3)
    for i,(x,y) in enumerate(zip(pts,pts[1:])):
        if i==1 and mode!='smooth': U=g(x[0]).T@U
        if i==4 and mode!='smooth': U=g(x[0])@U
        U=evolve(x,y,minus=i in (1,2,3),matched=mode=='matched')@U
    return U
for h in [.2,.1,.05,.025]:
    smooth,matched,reset=(loop(h,m) for m in ('smooth','matched','reset'))
    print(f'h={h:.3f} matching_error={norm(matched-smooth):.3g} matched_change={norm(matched-np.eye(3)):.6g} reset_change={norm(reset-np.eye(3)):.6g}')
    assert norm(matched-smooth)<1e-9
# A genuinely piecewise connection: different curvature strengths in the two
# halves, with the same matched nonconstant gauge transition on the wall.
def evolve_piecewise(start,end,minus):
    start,end=np.asarray(start),np.asarray(end); v=end-start
    strength=1.0 if minus else 3.0
    def rhs(t,flat):
        x,y=start+t*v; A=strength/2*(x*v[1]-y*v[0])*Z
        if minus:
            G=g(x); A=G.T@A@G+a*v[0]*Y
        return (-A@flat.reshape(3,3)).ravel()
    return solve_ivp(rhs,[0,1],np.eye(3).ravel(),rtol=2e-12,atol=2e-13).y[:,-1].reshape(3,3)
def loop_piecewise(h):
    pts=[(-h/2,h/2),(-h/2,0),(-h/2,-h/2),(h/2,-h/2),(h/2,0),(h/2,h/2),(-h/2,h/2)]
    U=np.eye(3)
    for i,(x,y) in enumerate(zip(pts,pts[1:])):
        if i==1: U=g(x[0]).T@U
        if i==4: U=g(x[0])@U
        U=evolve_piecewise(x,y,i in (1,2,3))@U
    return U
print('different stratum curvatures:')
for h in [.2,.1,.05,.025]:
    U=loop_piecewise(h)
    # Integrated curvature is 3*h²/2+1*h²/2=2*h² in the common frame.
    expected=expm(-2*h*h*Z)
    print(f'h={h:.3f} error={norm(U-expected):.3g} matched_change={norm(U-np.eye(3)):.6g}')
    assert norm(U-expected)<1e-9
