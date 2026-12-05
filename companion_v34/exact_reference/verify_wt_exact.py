"""Independent rational verifier: Python Fraction, no SymPy, no LP solver.
Checks every model metabolite and bound, plus distance from the archived IEEE
binary64 vector interpreted exactly; does NOT certify optimality or experiment.
"""
from pathlib import Path
import json,decimal,hashlib
from fractions import Fraction as Q
import numpy as np
P=Path(__file__).resolve().parent;D=P.parent/'metabolic_loop/model_data'
w=json.loads((P/'wt_rational_reconstruction.json').read_text())
modelbytes=(D/'iML1515.json').read_bytes();refbytes=(D/'m1_wt_reference.npy').read_bytes()
assert hashlib.sha256(modelbytes).hexdigest()==w['model_sha256']
assert hashlib.sha256(refbytes).hexdigest()==w['reference_sha256']
m=json.loads(modelbytes,parse_float=decimal.Decimal);rx=m['reactions'];v=w['nonzero_fluxes'];ids=[r['id'] for r in rx]
assert len(ids)==len(set(ids)) and set(v)<=set(ids)
flux=[Q(v.get(rid,'0')) for rid in ids];ref=np.load(D/'m1_wt_reference.npy')
assert len(ref)==len(flux) and np.isfinite(ref).all()
res={z['id']:Q(0) for z in m['metabolites']}
for r,x in zip(rx,flux):
 assert Q(r['lower_bound'])<=x<=Q(r['upper_bound']),r['id']
 for met,coeff in r['metabolites'].items():res[met]+=Q(coeff)*x
assert all(z==0 for z in res.values())
errors=[abs(z-Q.from_float(float(x))) for z,x in zip(flux,ref)];l1=sum(errors,Q(0));linf=max(errors)
assert l1<Q(4,10**12) and linf<Q(4,10**13)
bio=flux[ids.index('Ec_biomass_iML1515_core_75p37M')]
cutoff=Q.from_float(float(ref[ids.index('Ec_biomass_iML1515_core_75p37M')]))/2
assert bio>cutoff
print('PASS: exact rational stoichiometric balance for',len(res),'metabolites and all',len(rx),'original model bounds.')
print('Exact comparison against archived IEEE-754 input: L1 < 4e-12, Linf < 4e-13; approximate',float(l1),float(linf))
print('Biomass',float(bio),'exceeds half archived reference biomass',float(cutoff),'exactly.')
print('Model decimal tokens interpreted as exact rationals; no optimality, original exact state identity, or biological validation certified.')
