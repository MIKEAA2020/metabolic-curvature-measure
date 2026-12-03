from pathlib import Path
import ast, hashlib
import numpy as np
from scipy.stats import linregress,t as student_t
p=Path(__file__).resolve().parents[1]/'evidence/stochastic_pass7/claims_ae_n4_nonabelian.py';print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest());tree=ast.parse(p.read_text());nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name not in ['make_figure','main']];env={'np':np,'linregress':linregress,'student_t':student_t};exec(compile(ast.Module(body=nodes,type_ignores=[]),str(p),'exec'),env)
A=env['claim_a_n4'](); B=env['claim_b_n4'](); C=env['claim_c_n4']();E=env['claim_e_n4']()
print('A slope',A['slope'],'R2',A['r_squared']);print('B threshold',B['observed']);print('C c1',C['c1_fit'] if 'c1_fit' in C else C['observed'],'c2',C['c2_fit'],'comm',C['c_comm_fit']);print('E T values',E['T_loop'],E['T_control'],E['T_noncommute'],'residual mean',E['seq_bias_obs'],'correction angle',E['extra']['viab_corr_angle'],'reported alpha squared',E['commutator_bias'])
assert abs(A['slope']-.9976)<.0001 and abs(B['observed']-.9992)<.0001 and abs(C['c2_fit']-.0526)<.0001
assert abs(E['T_loop']-.3959)<.0001 and abs(E['T_control']-11.4725)<.0001 and abs(E['T_noncommute']-22.2156)<.0001
z=env['rot_z'];x=env['rot_x'];a=np.pi*.3**2;geo=z(a)@x(a)
def residual(c):return (z(a+c)@x(a+c)@z(-c)@x(-c))@geo.T
for c in [0.,.001,.01,E['extra']['viab_corr_angle']]:
 M=residual(c);print('noiseless c',c,'residual norm',np.linalg.norm(M-np.eye(3)),'y atan2',np.arctan2(-M[2,0],M[0,0]))
assert np.linalg.norm(residual(0)-np.eye(3))<1e-12
c=E['extra']['viab_corr_angle'];local=(z(a+c)@z(-c))@(x(a+c)@x(-c));print('locally cancelled residual norm',np.linalg.norm(local@geo.T-np.eye(3)));assert np.linalg.norm(local@geo.T-np.eye(3))<1e-12
print('mean control positive-angle',np.mean(E['extra']['h_ctrl']),'loop signed residual mean',np.mean(E['extra']['deltas_loop']))
p=Path(__file__).resolve().parents[1]/'evidence/stochastic_pass7/claim_f_holonomy_test.py';tree=ast.parse(p.read_text());want=['so3_generator','expm_path','holonomy_magnitude','run_test'];envF={'np':np};exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in want],type_ignores=[]),str(p),'exec'),envF)
same,distinct,small=envF['run_test']();print('F same_max',max(r['path_vs_single_diff'] for r in same),'distinct min',min(r['nonabelian_signature'] for r in distinct),'mean',np.mean([r['nonabelian_signature'] for r in distinct]),'small ratio',np.mean([r['nonabelian_signature']/r['predicted_commutator_magnitude'] for r in small]));assert len(same)==50 and len(distinct)==50 and len(small)==20
for a1,b1 in [(0.28,0.28),(.7,-.3),(-.9,1.2)]:
 geo=z(a1)@x(b1)
 def yval(c):
  R=(z(a1+c)@x(b1+c)@z(-c)@x(-c))@geo.T
  return np.arctan2(-R[2,0],R[0,0])
 h=1e-6;deriv=(yval(h)-yval(-h))/(2*h);expect=np.sin(b1)*np.cos(a1)
 print('E correction derivative',a1,b1,'numeric',deriv,'analytic',expect);assert abs(deriv-expect)<1e-9
# Coordinate extraction is not a conjugacy invariant if coordinate axes are fixed.
Q=env['rot_y'](np.pi/2);R=z(.3);R2=Q@R@Q.T
r_z=lambda M: np.arctan2(M[1,0],M[0,0])
print('same rotation conjugated: fixed-z readout',r_z(R),r_z(R2),'traces',np.trace(R),np.trace(R2));assert abs(r_z(R)-r_z(R2))>.2 and abs(np.trace(R)-np.trace(R2))<1e-12
