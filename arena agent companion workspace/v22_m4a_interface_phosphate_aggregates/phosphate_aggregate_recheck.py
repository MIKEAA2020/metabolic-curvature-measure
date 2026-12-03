"""Recompute the reported transitive Pearson entries from archived rows only."""
from pathlib import Path
import numpy as np,pandas as pd
from scipy.stats import pearsonr
P=Path('/home/user/companion_v22/ledger_evidence')
for model,levels in [('ijo',[.5,.25,.1]),('iml',[.25,.1])]:
 for x in levels:
  f=P/('post_keio_phosphate_pfba_control_'+('iml_' if model=='iml' else '')+f'pi_{x}.csv')
  a=pd.read_csv(f);s=pd.read_csv(P/('post_keio_phosphate_limited_e12_sweep.csv' if model=='ijo' else 'post_keio_phosphate_limited_e16_sweep.csv'));b=s[np.isclose(s.pi_bound,-x)]
  for label,d in [('plain',b),('pfba',a)]:
   z=d[['kV','delta_b']].replace([np.inf,-np.inf],np.nan).dropna();z=z[z.kV>=0]
   print(model,x,label,'n',len(z),'pearson ln1p(kV),delta_b',pearsonr(np.log1p(z.kV),z.delta_b).statistic)
print('No independent optimization; does not recompute held-out classifier or establish archived gene-rule correctness.')
