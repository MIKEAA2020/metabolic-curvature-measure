"""Render v16 Claim G comparison from exact formulas and deposited CSV."""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
with (root/'evidence/claim_g/claim_g_zeno_results_original.csv').open(newline='') as f:
 rows=list(csv.DictReader(f))
t=np.array([float(r['tau']) for r in rows]);q=np.array([float(r['post_measurement_change']) for r in rows]);c=np.array([float(r['classical_change']) for r in rows]);mask=t<=.1
fig,(a,b)=plt.subplots(1,2,figsize=(10,4.2),constrained_layout=True)
a.loglog(t[mask],q[mask],'o',ms=3,color='#176d95',label='Quantum, deposited')
a.loglog(t[mask],c[mask],'^',ms=3,color='#bd653a',label='Classical, deposited')
a.loglog(t[mask],t[mask]**2,'--',color='#176d95',alpha=.65,label=r'$\tau^2$')
a.loglog(t[mask],2*t[mask],'--',color='#bd653a',alpha=.65,label=r'$2\tau$')
a.set(title='One interval: deposited data',xlabel=r'Interval $\tau$',ylabel='Trace / total-variation distance');a.legend(fontsize=8);a.grid(alpha=.2)
n=np.unique(np.logspace(1,4,30).astype(int));tau=1/n
repeated=-np.expm1(n*np.log(np.cos(2*tau)))/2
b.loglog(tau,repeated,'o',ms=3,color='#176d95',label='Repeated nonselective measurements')
b.loglog(tau,tau,'--',color='#bd653a',label=r'$t\tau$ ($t=1$)')
b.set(title='Fixed total time: analytic calculation',xlabel=r'Interval $\tau=1/N$',ylabel='Trace distance from initial state');b.legend(fontsize=8);b.grid(alpha=.2)
fig.savefig(root/'claim_g_zeno_plot_v16.png',dpi=180)
