"""Check exact U(1) curvature/defect identity for a two-stratum square.
Nonidentical curvatures and nontrivial transition phase. Requires numpy,
scipy. The segment integrals are independently evaluated by quadrature.
"""
import numpy as np
from scipy.integrate import quad
FPLUS,FMINUS,alpha=3.,1.,1.5

def integrate_path(h,offset):
    # Counterclockwise from upper left; p=(-h/2,0), q=(h/2,0).
    pts=[(-h/2,h/2),(-h/2,0),(-h/2,-h/2),(h/2,-h/2),
         (h/2,0),(h/2,h/2),(-h/2,h/2)]
    integral=0.
    for i,(u,v) in enumerate(zip(pts,pts[1:])):
        u,v=np.array(u),np.array(v); d=v-u
        minus=i in (1,2,3)
        curvature=FMINUS if minus else FPLUS
        def f(t):
            x,y=u+t*d
            return curvature/2*(-y*d[0]+x*d[1])+(offset*d[0] if minus else 0.)
        integral+=quad(f,0,1,epsabs=1e-13)[0]
    return integral-alpha*h # alpha(p)-alpha(q)
for offset in (alpha,0.):
    name='matched' if offset==alpha else 'wall-defect'
    for h in (.2,.1,.05,.025):
        direct=integrate_path(h,offset)
        formula=(FPLUS+FMINUS)*h*h/2+(offset-alpha)*h
        assert abs(direct-formula)<1e-12
        print(f'{name:11} h={h:.3f} phase={direct:+.8f} formula_error={abs(direct-formula):.2g}')
