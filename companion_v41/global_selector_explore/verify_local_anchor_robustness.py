"""Exact stability extension from fixed first-stage anchors to L1 balls.
Run verify_certificates.py first to independently validate all underlying
primal/dual and box assertions; this checks the new arithmetic.
"""
from pathlib import Path
from fractions import Fraction as F
import json,gzip,subprocess,sys
P=Path(__file__).resolve().parent;ROOT=P.parent
subprocess.run([sys.executable,str(ROOT/'optimality_certificates/verify_certificates.py')],check=True,stdout=subprocess.DEVNULL)
D={(v['key'],v['direction']):v for v in json.loads(gzip.decompress((ROOT/'optimality_certificates/range_duals.json.gz').read_bytes()))['results']};summary=json.loads((ROOT/'optimality_certificates/verified_certificate_summary.json').read_text());gaps=[F(s['gap']) for s in summary['stage_gaps'] if s['stage']==1];assert max(gaps)<F(6,10**6)
radii={ ('b0722_b2283','0.125'):F(8,1000), ('b0722_b2283','0.0625'):F(4,1000), ('b0722_b2283','0.03125'):F(55,10000), ('b1852_b2029','0.125'):F(12,10000), ('b1852_b2029','0.0625'):F(14,10000), ('b1852_b2029','0.03125'):F(1,1000)}
cut=None
# Half-archived WT cutoff is exactly the float input divided by 2.
import numpy as np,decimal
model=json.loads((ROOT/'metabolic_loop/model_data/iML1515.json').read_text(),parse_float=decimal.Decimal);ids=[r['id'] for r in model['reactions']];bi=ids.index('Ec_biomass_iML1515_core_75p37M');ref=np.load(ROOT/'metabolic_loop/model_data/m1_wt_reference.npy');cut=F.from_float(float(ref[bi]))/2
out=[]
for pair in [('b0722','b2283'),('b1852','b2029')]:
 for es in ['0.125','0.0625','0.03125']:
  R=radii['_'.join(pair),es];assert R<=F(8,1000)
  base='_'.join(pair)+'_eps'+es+'_rev';f=D[base+'0',1];r=D[base+'1',-1]
  rhoF=F(f['rho']);rhoR=F(r['rho']);b=F(f['upper'])+F(r['upper'])+2*R*(rhoF+rhoR);assert b<0
  # For any perturbed anchor, d1 <= U+delta+R = original certified L+R.
  levels=[F(D[base+str(i),1]['level']) for i in (0,1)]
  assert all(l+R<22 for l in levels)
  # Lower biomass certificates, inflated for the larger a0-centered sublevel.
  for i in (0,1):
   z=D[base+str(i),-1];lower=-F(z['upper'])-2*R*F(z['rho']);assert lower-cut>F(35,100)
  # Both first-stage distances <8.008<9; use q=e^-5<1/100, J(5)<3/20.
  err=F(3,20)*(F(18,10**6)+(sum(levels)+2*R)/10000);assert b+err<0
  out.append({'pair':pair,'epsilon':str(F(es)),'anchor_radius':str(R),'reference_difference_upper':str(b),'upper_approx':float(b),'K5_error_upper':str(err),'K5_error_approx':float(err)})
  print(pair,str(F(es)),'R',float(R),'robust difference upper',float(b),'K5 error upper',float(err))
assert F(3,2)*22/95<F(35,100)
(P/'verified_local_anchor_robustness.json').write_text(json.dumps({'uniform_radius':'1/1000','joint_nearoptimality':'1/100000','first_gap_upper_with_maximum_radius':'4003/500000','case_bounds':out,'sign_gain':'K >= 5','all_times_gain':'K >= 95'},indent=2)+'\n')
print('PASS: all feasible first-stage anchors within case-specific L1 radii (at least 0.001); all 1e-5-near-optimal joint selections; strict sign and K>=5 tracking transfer.')
print('K>=95 also ensures all-times margin >0; bounds apply only inside local anchor balls, not all first-stage selections.')
