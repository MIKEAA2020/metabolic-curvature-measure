"""Compare archived plain supply sweep labels to archived glucose baseline.
This is row arithmetic, not independent Boolean-GPR optimization.
"""
from pathlib import Path
import pandas as pd
P=Path('/home/user/companion_v22/ledger_evidence')
for model,tag in [('iJO','e12'),('iML','e16')]:
 base=pd.read_csv(P/('post_keio_glucose_only_e12.csv' if tag=='e12' else 'post_keio_glucose_only_e16_sweep.csv'))
 assert base.gene_id.is_unique
 print('\n',model,'baseline',len(base),'essential',int(base.y_essential.sum()))
 for axis,col in [('phosphate','pi_bound'),('o2','o2_bound'),('nitrogen','level')]:
  path=P/f'post_keio_{"phosphate_limited" if axis=="phosphate" else "o2_limited" if axis=="o2" else "nitrogen_source"}_{tag}_sweep.csv'
  d=pd.read_csv(path)
  if col not in d: print('columns',axis,list(d.columns));continue
  for level,g in d.groupby(col):
   if not g.gene_id.is_unique:print('duplicate',axis,level);continue
   z=base[['gene_id','y_essential']].merge(g[['gene_id','y_essential']],on='gene_id',suffixes=('_base','_level'),validate='one_to_one',how='outer',indicator=True)
   if (z._merge!='both').any():print('unmatched',axis,level,z._merge.value_counts().to_dict());continue
   flips=z[z.y_essential_base!=z.y_essential_level];gain=int(((flips.y_essential_base==0)&(flips.y_essential_level==1)).sum());loss=len(flips)-gain
   print(axis,level,'n',len(z),'essential',int(z.y_essential_level.sum()),'gains',gain,'losses',loss)
   if flips.shape[0] and len(flips)<20:print('  IDs',','.join(flips.gene_id))
