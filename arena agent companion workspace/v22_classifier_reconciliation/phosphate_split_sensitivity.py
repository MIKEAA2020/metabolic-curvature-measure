"""Exploratory split-seed sensitivity for the same archived pFBA rows.
Train/test partitions overlap; their variation is not an independent biological CI.
"""
from pathlib import Path
import numpy as np,pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score,matthews_corrcoef,confusion_matrix
P=Path('ledger_evidence')
for model,lev in [('iJO',.1),('iML',.1)]:
 d=pd.read_csv(P/f'post_keio_phosphate_pfba_control_{"iml_" if model=="iML" else ""}pi_{lev}.csv');x=np.log1p(d.kV.to_numpy()).reshape(-1,1);y=d.y_essential.to_numpy().astype(int);scores=[]
 for seed in range(100):
  i,j=train_test_split(np.arange(len(y)),test_size=.3,random_state=seed,stratify=y)
  m=LogisticRegression(C=1,solver='lbfgs',max_iter=200).fit(x[i],y[i]);p=m.predict_proba(x[j])[:,1];z=m.predict(x[j]);scores.append((roc_auc_score(y[j],p),matthews_corrcoef(y[j],z)))
 a=np.array(scores);print(model,'seeds 0..99 auc min/median/max',*np.quantile(a[:,0],[0,.5,1]),'mcc min/median/max',*np.quantile(a[:,1],[0,.5,1]))
 i,j=train_test_split(np.arange(len(y)),test_size=.3,random_state=42,stratify=y);m=LogisticRegression(C=1,solver='lbfgs',max_iter=200).fit(x[i],y[i]);pred=m.predict(x[j]);ids=j[(pred==1)&(y[j]==0)];z=d.iloc[ids]
 print('seed42 false positives',len(ids),'gene IDs',','.join(z.gene_id.astype(str)),'KO biomass min/max',z.b_ko.min(),z.b_ko.max(),'WT',z.b_wt.iloc[0])
 print('seed42 score',float(m.coef_[0,0]),'intercept',float(m.intercept_[0]),'decision threshold kV',float(np.expm1(-m.intercept_[0]/m.coef_[0,0])))
print('100 overlapping partitions of fixed rows, exploratory split sensitivity only; not an independent test, confidence interval, or a biological validation.')
