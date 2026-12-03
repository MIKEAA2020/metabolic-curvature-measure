"""Validate deposited Claim G values and compare with actual Lindblad evolution.
Reads historical and adapted-run CSVs; NumPy/SciPy required.
"""
import csv
from pathlib import Path
import numpy as np
from scipy.linalg import expm
p=Path(__file__).resolve().parents[1]/'evidence/claim_g'
with (p/'claim_g_zeno_results_original.csv').open(newline='') as f:
 rows=list(csv.DictReader(f))
t=np.array([float(r['tau']) for r in rows]); post=np.array([float(r['post_measurement_change']) for r in rows]); free=np.array([float(r['free_evolution_change']) for r in rows]); classic=np.array([float(r['classical_change']) for r in rows]); mask=t<=.1
qp=np.sin(t)**2; cp=-np.expm1(-4*t)/2
for name, x, y in [('post',post,qp),('classical',classic,cp)]:
 print(name,'max analytic error',np.max(abs(x-y)),'fit alpha',np.polyfit(np.log(t[mask]),np.log(x[mask]),1)[0])
X=np.array([[0,1],[1,0]],complex); Z=np.diag([1.,-1.]);H=X;gamma=.05
rho0=np.array([[1.,0.],[0.,0.]],complex)
# Column-major vectorization: vec(A X B) = (B^T ⊗ A) vec(X).
I=np.eye(2); L=-1j*(np.kron(I,H)-np.kron(H.T,I))+gamma*(np.kron(Z.T,Z)-np.eye(4))
def exact(tau):
 r=(expm(tau*L)@rho0.reshape(4,order='F')).reshape((2,2),order='F')
 return r.real[1,1]
exactpost=np.array([exact(x) for x in t]); print('exact Lindblad small-τ fit alpha',np.polyfit(np.log(t[mask]),np.log(exactpost[mask]),1)[0]);print('split-vs-exact largest population diff over grid',max(abs(post-exactpost)))
print('one interval: post sin²τ, classical (1−exp(−4τ))/2; 15 fitting points:',int(mask.sum()))
print('fixed total t=1: nonselective repeated-measurement distance / τ')
for N in [100,1000,10000]:
 tau=1/N; d=-np.expm1(N*np.log(np.cos(2*tau)))/2
 print('N',N,'ratio',d/tau)
