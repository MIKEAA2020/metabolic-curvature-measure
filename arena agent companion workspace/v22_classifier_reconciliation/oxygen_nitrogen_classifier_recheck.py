"""Recalculate selected-output transitive r/AUC/MCC from archived rows.
E12 convention: ln1p(kV), stratified 70/30 split seed 42, unscaled LBFGS logistic C=1.
"""
import numpy as np,pandas as pd
from pathlib import Path
from scipy.stats import pearsonr
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score,matthews_corrcoef
p=Path('ledger_evidence')
files=[('iJO oxygen -10','post_keio_o2_pfba_control_ijo_o2_10.csv'),('iJO oxygen -5','post_keio_o2_pfba_control_ijo_o2_5.csv'),('iJO oxygen -2.5','post_keio_o2_pfba_control_ijo_o2_2.5.csv'),('iML oxygen -5','post_keio_o2_pfba_control_iml_o2_5.csv'),('iML anaerobic','post_keio_o2_pfba_control_iml_o2_0.csv'),('iJO ammonium -10','post_keio_nitrogen_pfba_control_nh4_-10.csv'),('iJO ammonium -2.5','post_keio_nitrogen_pfba_control_nh4_-2.5.csv'),('iJO glutamate -10','post_keio_nitrogen_pfba_control_glu_-10.csv'),('iML ammonium -2.5','post_keio_nitrogen_pfba_control_iml_nh4_-2.5.csv'),('iML glutamate -10','post_keio_nitrogen_pfba_control_iml_glu_-10.csv')]
for name,file in files:
 d=pd.read_csv(p/file);x=np.log1p(d.kV.to_numpy());y=d.y_essential.to_numpy().astype(int);Xtr,Xte,ytr,yte=train_test_split(x.reshape(-1,1),y,test_size=.3,random_state=42,stratify=y);m=LogisticRegression(C=1,solver='lbfgs',max_iter=200).fit(Xtr,ytr)
 print(name,'n',len(d),'r',round(pearsonr(x,d.delta_b).statistic,6),'AUC',round(roc_auc_score(yte,m.predict_proba(Xte)[:,1]),6),'MCC',round(matthews_corrcoef(yte,m.predict(Xte)),6),'coefficient',round(m.coef_[0,0],4))
print('Stored rows and one split only; not independent optimization or external phenotype prediction.')
