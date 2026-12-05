"""Independent exact balance, joint-bound and distance checks for 16 repaired
competitors. Reuses the independent AST/Fraction verifier from v35; no LP.
"""
from pathlib import Path
from fractions import Fraction as F
import json,numpy as np
P=Path(__file__).resolve().parent;ROOT=P.parent;source=(ROOT/'selected_repair/verify_selected_exact.py').read_text().split('\nx0=getflux')[0];ns={'__file__':str(ROOT/'selected_repair/verify_selected_exact.py')};exec(compile(source,'independent_verifier','exec'),ns)
check,getflux,dist1=ns['check'],ns['getflux'],ns['dist1'];data=json.loads((P/'rational_competitors.json').read_text());assert len(data)==16;maxerr=F(0)
for row in data:
 assert row['status']=='OK';v=getflux(row['nonzero_fluxes']);check(v,['b1852','b2029'],F(1,8));y=np.load(P/row['candidate_file'])['joint'];err=dist1(v,y);assert err<F(4,100000);maxerr=max(maxerr,err)
print('PASS: all 16 distinct stored candidates have exactly feasible rational joint replacements; each L1 distance from its binary64 source is < 0.00004; max',float(maxerr))
print('This verifies competitors only: neither numerical FVA intervals nor global relaxation optima are certified.')
