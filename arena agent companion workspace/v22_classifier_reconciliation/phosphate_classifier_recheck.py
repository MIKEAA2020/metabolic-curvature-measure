"""Recompute archived E12-style held-out classifiers on stored pFBA rows.
Fixed row order and sklearn version matter. No new flux solver or independent labels.
"""
from pathlib import Path
import numpy as np,pandas as pd,sklearn
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score,matthews_corrcoef,confusion_matrix
P=Path('/home/user/companion_v22/ledger_evidence')
print('sklearn',sklearn.__version__,'numpy',np.__version__)
for model,levels in [('iJO',[.5,.25,.1]),('iML',[.25,.1])]:
 for x in levels:
  d=pd.read_csv(P/f'post_keio_phosphate_pfba_control_{"iml_" if model=="iML" else ""}pi_{x}.csv');X=np.log1p(d.kV.to_numpy()).reshape(-1,1);y=d.y_essential.to_numpy().astype(int)
  Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.30,random_state=42,stratify=y)
  clf=LogisticRegression(C=1,solver='lbfgs',max_iter=200).fit(Xtr,ytr);prob=clf.predict_proba(Xte)[:,1];pred=clf.predict(Xte)
  tn,fp,fn,tp=confusion_matrix(yte,pred,labels=[0,1]).ravel()
  positives=Xte[yte==1,0]; negatives=Xte[yte==0,0]; dif=positives[:,None]-negatives[None,:]; pair_auc=np.mean((dif>0)+.5*(dif==0)); assert clf.coef_[0,0]>0 and np.isclose(pair_auc,roc_auc_score(yte,prob),atol=1e-13)
  print(model,x,'n',len(y),'test',len(yte),'positive',yte.sum(),'auc',f'{roc_auc_score(yte,prob):.12f}','mcc',f'{matthews_corrcoef(yte,pred):.12f}','confusion',int(tn),int(fp),int(fn),int(tp),'coefficient',clf.coef_[0,0],'pair_auc',f'{pair_auc:.12f}')
print('One split, random seed 42, no scaling, score ln(1+kV), in-silico labels. Not external validation, fresh optimization, label verification, or original solver-environment reproduction.')
