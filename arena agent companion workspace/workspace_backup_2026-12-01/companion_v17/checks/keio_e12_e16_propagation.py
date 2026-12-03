from pathlib import Path
import hashlib
import numpy as np,pandas as pd
from scipy.stats import pearsonr,spearmanr
from sklearn.metrics import roc_auc_score,confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
root=Path(__file__).resolve().parents[1];p=root/'evidence/keio_pass5';q=root/'evidence/keio_pass4'
files=[q/'novelty_keio_validation_e12.csv',q/'keio_glucose_only_e12.csv',p/'novelty_keio_iml1515_e16.csv',p/'keio_glucose_only_e16.csv']
for f in files:print('sha256',f.name,hashlib.sha256(f.read_bytes()).hexdigest())
for f in files[:2]:
 d=pd.read_csv(f); y=d.y_essential.to_numpy();z=np.log1p(d.kV.to_numpy());X=z.reshape(-1,1)
 print('\nE12',f.name,'n',len(d),'kV<1',sum(d.kV<1),'zero',sum(d.kV==0),'pearson log1p vs delta_b',pearsonr(z,d.delta_b).statistic,'spearman raw',spearmanr(d.kV,d.delta_b).statistic)
 Xt,Xe,yt,ye=train_test_split(X,y,test_size=.3,random_state=42,stratify=y);model=LogisticRegression(C=1.,solver='lbfgs',max_iter=200).fit(Xt,yt);print('test confusion',confusion_matrix(ye,model.predict(Xe)).ravel(),'AUC',roc_auc_score(ye,model.predict_proba(Xe)[:,1]))
a,b=map(pd.read_csv,files[2:]);print('\nE16 old/new',len(a),len(b));m=a.merge(b,on='bnum',suffixes=('_old','_new'),validate='one_to_one',indicator=True)
print('joined',len(m),'matched all',sum(m._merge=='both'),'calls changed',sum(m.keio_call_old!=m.keio_call_new),'model labels changed',sum(m.y_essential_in_silico_iML1515!=m.y_essential));assert len(m)==len(a)==len(b)==1331 and (m.keio_call_old==m.keio_call_new).all() and (m.y_essential_in_silico_iML1515==m.y_essential).all()
for f,d in zip(files[2:],[a,b]):
 d=d[d.keio_call.isin(['E','N'])];y=(d.keio_call=='E').astype(int).to_numpy();k=d.kV.to_numpy();print('\nE16',f.name,'n',len(d),'E',sum(y),'below 1',sum(k<1),'zero',sum(k==0))
 for tag,z in [('floored_log10',np.log10(np.maximum(k,1))),('log1p',np.log1p(k))]:
  print(tag,'pearson',pearsonr(z,y).statistic,'spearman',spearmanr(z,y).statistic,'auc',roc_auc_score(y,z))
  Xt,Xe,yt,ye=train_test_split(z.reshape(-1,1),y,test_size=.3,random_state=20260830,stratify=y);mod=LogisticRegression(class_weight='balanced',max_iter=200).fit(Xt,yt)
  print('  test confusion',confusion_matrix(ye,mod.predict(Xe)).ravel(),'auc',roc_auc_score(ye,mod.predict_proba(Xe)[:,1]),'coefficient',mod.coef_[0,0])
import json
plain=json.loads((p/'keio_nitrogen_source_e12_results.json').read_text())['levels']
canon=json.loads((p/'keio_nitrogen_pfba_control.json').read_text())['levels']
for level in ['nh4_-10','nh4_-5','nh4_-2.5','glu_-10','arg_-10']:
 d=pd.read_csv(p/'keio_nitrogen_source_e12_sweep.csv');d=d[d.level==level]; z=np.log1p(d.kV.to_numpy());r=pearsonr(z,d.delta_b).statistic
 old=plain[level]['transitive_calibration']['pearson_r_log_kV_delta_b'];new=canon[level]['transitive_calibration']['pearson_r_log_kV_delta_b']
 print('nitrogen',level,'CSV plain',r,'JSON plain',old,'JSON canonical',new);assert abs(r-old)<1e-10
for lv in ['nh4_-2.5','glu_-10']:
 d=pd.read_csv(p/f'keio_nitrogen_pfba_control_{lv}.csv')
 r=pearsonr(np.log1p(d.kV),d.delta_b).statistic
 target=canon[lv]['transitive_calibration']['pearson_r_log_kV_delta_b']
 print('nitrogen canonical independent CSV',lv,r,'JSON',target);assert abs(r-target)<1e-10
