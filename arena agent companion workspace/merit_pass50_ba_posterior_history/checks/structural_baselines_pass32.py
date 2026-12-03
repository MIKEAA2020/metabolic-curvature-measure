"""Exploratory structural baselines on deposited model and reconstructed labels.
5-fold out-of-fold predictions on 50 selected cases; not external validation.
"""
import argparse,csv,json
from pathlib import Path
import numpy as np
import sklearn
from sklearn.model_selection import StratifiedKFold,cross_val_predict
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score,balanced_accuracy_score,matthews_corrcoef,confusion_matrix
base=Path(__file__).resolve().parents[1]/'evidence'
model=json.loads((base/'structural_pass28'/'iJO1366.json').read_text());rx=model['reactions']
records=list(csv.DictReader((base/'biomass_pass31'/'producer_knockout_biomass.csv').open()))
records=[r for r in records if r['medium']=='e14_declared'];assert len(records)==50 and all(r['status']=='0' for r in records)
X=[];F=[];names=[]
for r in records:
 mid=r['metabolite'];producer=[v for v in rx if v['metabolites'].get(mid,0)>0];consumer=[v for v in rx if v['metabolites'].get(mid,0)<0];adj=producer+consumer
 # All features use only model stoichiometry, bounds, annotation and historical proxy bits.
 X.append([len(producer),len(consumer),sum(v['lower_bound']<0 for v in producer),sum(v['upper_bound']>0 for v in producer),sum(bool(v.get('gene_reaction_rule','').strip()) for v in producer),sum(len(v['metabolites']) for v in producer),sum(len(v['metabolites']) for v in consumer),sum(v['upper_bound']>0 for v in consumer),sum(v['lower_bound']<0 for v in consumer),int(r['ne_feature']),int(r['cot_feature'])])
 F.append([int(r['ne_feature']),int(r['cot_feature'])]);names.append(mid)
y=np.array([r['below_5pct']=='True' for r in records],int);X=np.array(X,float);F=np.array(F,float);flags=np.array([int(r['historical_flag']) for r in records]);assert y.sum()==23
folds=StratifiedKFold(n_splits=5,shuffle=True,random_state=7321)
models=[('majority',DummyClassifier(strategy='most_frequent'),X),('two_proxy_tree',DecisionTreeClassifier(max_depth=1,random_state=7321),F),('structural_logistic',make_pipeline(StandardScaler(),LogisticRegression(class_weight='balanced',max_iter=2000)),X),('structural_tree_depth2',DecisionTreeClassifier(max_depth=2,min_samples_leaf=3,class_weight='balanced',random_state=7321),X),('structural_tree_depth3',DecisionTreeClassifier(max_depth=3,min_samples_leaf=3,class_weight='balanced',random_state=7321),X)]
print('sklearn',sklearn.__version__,'50 selected cases 23 severe, 27 non-severe; stratified five-fold seed 7321')
def show(name,p):
 tn,fp,fn,tp=confusion_matrix(y,p,labels=[0,1]).ravel();print(name,'TN FP FN TP',tn,fp,fn,tp,'accuracy',round(accuracy_score(y,p),4),'balanced',round(balanced_accuracy_score(y,p),4),'MCC',round(matthews_corrcoef(y,p),4))
fold_id=np.zeros(len(y),dtype=int)
for k,(_,test) in enumerate(folds.split(X,y),start=1):fold_id[test]=k
results={}
for name,model,features in models:
 p=cross_val_predict(model,features,y,cv=folds,method='predict');results[name]=p;show(name,p)
show('historical_flag_same_sample_not_oof',flags)
print('Inputs to classifiers are structural model features only; historical flags are not used for fitting.')
print('Exploratory selected sample; no external test, preregistration, uncertainty or causal inference.')
parser=argparse.ArgumentParser();parser.add_argument('--output');args=parser.parse_args()
if args.output:
 with open(args.output,'w',newline='') as f:
  cols=['metabolite','fold','outcome','historical_flag']+list(results);w=csv.DictWriter(f,fieldnames=cols);w.writeheader()
  for i,n in enumerate(names):w.writerow({'metabolite':n,'fold':int(fold_id[i]),'outcome':int(y[i]),'historical_flag':int(flags[i]),**{k:int(v[i]) for k,v in results.items()}})
