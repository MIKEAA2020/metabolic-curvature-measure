"""Recompute the archived E15 single split; no FBA or Keio re-extraction."""
import pandas as pd, numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, roc_auc_score, accuracy_score
from pathlib import Path
base=Path(__file__).resolve().parents[1]/'evidence'/'keio_pass26'
paths=[base/'novelty_keio_direct_e15.csv',base/'keio_glucose_only_e15.csv']
frames=[]
for name,path in zip(('historical','glucose-only'),paths):
 d=pd.read_csv(path);d=d[d.keio_call.isin(['E','N'])].copy()
 assert d.bnum.is_unique and len(d)==1206
 d['y']=(d.keio_call=='E').astype(int); d['x']=np.log10(d.kV.clip(lower=1))
 train,test=train_test_split(np.arange(len(d)),test_size=.3,random_state=20260830,stratify=d.y)
 model=LogisticRegression(class_weight='balanced',max_iter=200).fit(d[['x']].iloc[train],d.y.iloc[train])
 td=d.iloc[test].copy();td['pred']=model.predict(td[['x']]);td['prob']=model.predict_proba(td[['x']])[:,1]
 print(name,'n test',len(td),'confusion tn fp fn tp',confusion_matrix(td.y,td.pred).ravel().tolist())
 print('coefficient',model.coef_[0,0],'accuracy',accuracy_score(td.y,td.pred),'all-negative accuracy',1-td.y.mean(),'balanced accuracy',(sum((td.y==1)&(td.pred==1))/sum(td.y==1)+sum((td.y==0)&(td.pred==0))/sum(td.y==0))/2)
 print('full raw-score AUC',roc_auc_score(d.y,d.x),'test raw-score AUC',roc_auc_score(td.y,td.x),'test fitted-score AUC',roc_auc_score(td.y,td.prob))
 frames.append(td.set_index('bnum'))
a,b=frames
print('same test identities',set(a.index)==set(b.index))
assert set(a.index)==set(b.index)
b=b.loc[a.index];assert (a.y==b.y).all()
for label in (0,1):
 sub=a.y==label
 cross=pd.crosstab(a.loc[sub,'pred'],b.loc[sub,'pred']).reindex(index=[0,1],columns=[0,1],fill_value=0)
 print('label',label,'old prediction rows -> corrected prediction columns',cross.to_numpy().tolist())
print('Comparison is descriptive for this selected fixed split; no uncertainty or independent replication claimed.')
