import ast,hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import expm
root=Path(__file__).resolve().parents[1]; p=root/'evidence/wall_pass6'
T_x=np.array([[0,0,0],[0,0,-1],[0,1,0]],float);T_y=np.array([[0,0,1],[0,0,0],[-1,0,0]],float);T_z=np.array([[0,-1,0],[1,0,0],[0,0,0]],float)
def load_defs(name):
 path=p/name;tree=ast.parse(path.read_text());nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef)]
 env={'np':np,'expm':expm,'T_x':T_x,'T_y':T_y,'T_z':T_z,'I3':np.eye(3),'S':np.eye(3),'F_curvature':2.,'a_1':1.5,'b_1':.4};exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),'exec'),env)
 print('SHA256',name,hashlib.sha256(path.read_bytes()).hexdigest());return env
tri=load_defs('two_cat_gluing_so3_triangular.py');top=load_defs('two_cat_gluing_so3_topology.py')
for eps in (.2,.8):
 V=np.asarray(tri['triangle_vertices'](eps));signed=.5*np.sum(V[:,0]*np.roll(V[:,1],-1)-V[:,1]*np.roll(V[:,0],-1))
 H,c=tri['triangle_holonomy_numerical_so3'](eps,2.,lambda x:0.,n_steps_per_edge=2001)
 wrong=expm(-2*2*eps**2*T_z);correct=expm(2*2*eps**2*T_z)
 errwrong=np.linalg.norm(H-wrong);errcorrect=np.linalg.norm(H-correct)
 H2=tri['triangle_holonomy_analytic_so3'](eps,2.,lambda x:1.5*x);H3,_=tri['triangle_holonomy_numerical_so3'](eps,2.,lambda x:1.5*x,2001)
 print('triangle eps',eps,'signed area',signed,'cross',c,'historical sign error',errwrong,'correct sign error',errcorrect,'reset analytic-numeric',np.linalg.norm(H2-H3))
 assert signed<0 and errcorrect<1e-10 and errwrong>1e-3 and np.linalg.norm(H2-H3)<1e-10
for name in ('circle','ellipse'):
 eps=.8; pts=top[name+'_points'](eps,200);num,c=top['numerical_holonomy'](pts,lambda x:0.,n_steps=2000);ref,_=top['analytic_holonomy'](pts,lambda x:0.,n_refine=8000)
 area=.5*sum(pts[i][0]*pts[(i+1)%len(pts)][1]-pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts)))
 true=top[name+'_area'](eps);exactpoly=expm(-2*area*T_z);smooth=expm(-2*true*T_z)
 print(name,'sample_count',len(pts),'signed poly area',area,'true area',true,'same-poly numeric vs fine',np.linalg.norm(num-ref),'vs polygon exact',np.linalg.norm(num-exactpoly),'vs smooth exact',np.linalg.norm(num-smooth),'crossings',c)
 assert np.linalg.norm(num-ref)<1e-10 and np.linalg.norm(num-exactpoly)<1e-10 and np.linalg.norm(num-smooth)>1e-5
# Vertices exactly on boundary are ignored by strict sign-change detector.
loop=[(0.,1.),(1.,0.),(0.,-1.),(-1.,0.)]
_,cross=top['numerical_holonomy'](loop,lambda x:1.5*x,n_steps=None)
print('wall-vertex transverse crossings reported',cross,'actual',2)
assert cross==0
rect=load_defs('two_cat_gluing_so3.py')
for eps in (.2,.05,.01):
 H0=rect['stratified_holonomy_analytic_so3'](.5,0.,eps,0.,lambda x:1.5*x)
 H2=rect['stratified_holonomy_analytic_so3'](.5,0.,eps,2.,lambda x:1.5*x)
 print('rect eps',eps,'F=0 H[0,2]',H0[0,2],'expected',-np.sin(1.5*eps),'F=2 H[0,2]',H2[0,2])
 assert abs(H0[0,2]+np.sin(1.5*eps))<1e-14

co=load_defs('two_cat_gluing_co3.py')
for eps in (.2,.8):
 H,c,lamlog=co['stratified_holonomy_numerical_co3'](.5,0.,eps,2.,lambda x:0.,lambda x:.4*x,2001)
 target=expm(-2*eps**2*T_z)*np.exp(-.4*eps);wrong=expm(-2*eps**2*T_z)*np.exp(.4*eps)
 print('CO3 eps',eps,'crossings',c,'log scale',lamlog,'expected',-.4*eps,'correct error',np.linalg.norm(H-target),'wrong plus-sign error',np.linalg.norm(H-wrong))
 assert abs(lamlog+.4*eps)<1e-12 and np.linalg.norm(H-target)<1e-10 and np.linalg.norm(H-wrong)>1e-2
