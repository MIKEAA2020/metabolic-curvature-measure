from pathlib import Path
import hashlib
import numpy as np, pandas as pd
from scipy.stats import pearsonr,spearmanr
from sklearn.metrics import roc_auc_score,confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
p=Path(__file__).resolve().parents[1]/'evidence'/'keio_pass4'
names=['novelty_keio_direct_e15.csv','keio_glucose_only_e15.csv','novelty_keio_validation_e12.csv','keio_glucose_only_e12.csv']
for f in names: print(f,'SHA256',hashlib.sha256((p/f).read_bytes()).hexdigest())
a=pd.read_csv(p/names[0]);b=pd.read_csv(p/names[1]); old=pd.read_csv(p/names[2]);new=pd.read_csv(p/names[3])
assert len(a)==len(b)==1212 and a.bnum.is_unique and b.bnum.is_unique
m=a.merge(b,on='bnum',validate='one_to_one',suffixes=('_old','_new'),indicator=True);assert len(m)==1212 and (m._merge=='both').all()
assert (m.keio_call_old==m.keio_call_new).all() and (m.y_essential_in_silico_iJO1366==m.y_essential).all()
for name,df,ycol in [('historical',a,'y_essential_in_silico_iJO1366'),('glucose',b,'y_essential')]:
 print('\n',name,'keio calls × model label:');print(pd.crosstab(df.keio_call,df[ycol]).to_string());print('model gap E/PEC E/model N:',len(df[(df.keio_call=='E')&(df.PEC=='E')&(df[ycol]==0)]))
 d=df[df.keio_call.isin(['E','N'])]; y=(d.keio_call=='E').astype(int).to_numpy();print('floor below 1:',sum(d.kV<1),'minimum:',d.kV.min())
 for variant,z in [('deposited-floor',np.log10(np.maximum(1,d.kV.to_numpy()))),('unfloored-positive',np.log10(d.kV.to_numpy()))]:
  print(variant,'Pearson',pearsonr(z,y).statistic,'Spearman',spearmanr(z,y).statistic,'AUC',roc_auc_score(y,z))
  Xtr,Xte,ytr,yte=train_test_split(z.reshape(-1,1),y,test_size=.3,random_state=20260830,stratify=y)
  model=LogisticRegression(class_weight='balanced',max_iter=200).fit(Xtr,ytr)
  print('  heldout confusion',confusion_matrix(yte,model.predict(Xte)).ravel(),'AUC',roc_auc_score(yte,model.predict_proba(Xte)[:,1]))
m=old.merge(new,on='gene_id',validate='one_to_one',suffixes=('_old','_new'))
print('\nE12 joined',len(m),'old/new essential',old.y_essential.sum(),new.y_essential.sum(),'changed',(m.y_essential_old!=m.y_essential_new).sum())
assert len(m)==1367 and old.y_essential.sum()==new.y_essential.sum()==289 and (m.y_essential_old==m.y_essential_new).all()
