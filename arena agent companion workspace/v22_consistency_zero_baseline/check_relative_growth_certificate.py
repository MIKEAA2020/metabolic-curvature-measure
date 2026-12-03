"""Numerical sanity checks; proof is analytic, not established by sampling."""
import numpy as np
from pathlib import Path
import pandas as pd
r=np.random.default_rng(20261201); N=200000;alpha=.05
a=r.uniform(.001,3,N);b=r.uniform(-.05,3,N); da=r.uniform(0,.1,N);db=r.uniform(0,.1,N); ah=a+r.uniform(-1,1,N)*da;bh=b+r.uniform(-1,1,N)*db
cert=(ah>da)&(np.abs(bh-alpha*ah)>db+alpha*da); mismatches=np.count_nonzero(cert&((bh<alpha*ah)!=(b<alpha*a)));assert not mismatches
print('random cases',N,'certified',cert.sum(),'certified disagreements',mismatches)
print('Boundary example: exact errors zero and b=alpha*a can be certified nonessential by exact equality, although the strict-margin sufficient test is inconclusive.')
d=pd.read_csv(Path('ledger_evidence/post_keio_o2_limited_e12_sweep.csv'));z=d[d.o2_bound==0]
print('iJO anaerobic wt',z.b_wt.iloc[0],'n',len(z),'nominal essential',z.y_essential.sum(),'max abs KO',z.b_ko.abs().max());assert len(z)==1367 and z.y_essential.sum()==70 and z.b_ko.abs().max()<1e-9
print('Stored values only; feasibility tolerance is not a certified optimum-error bound.')
