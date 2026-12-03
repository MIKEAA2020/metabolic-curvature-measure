"""Exploratory model-internal holdout of 150 cytosolic metabolites.
Training labels: prior 50; holdout sample fixed before knockout solves. No biology validation.
"""
import argparse,csv,json
from collections import Counter
from pathlib import Path
import numpy as np
import sklearn
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import confusion_matrix,accuracy_score,balanced_accuracy_score,matthews_corrcoef
base=Path(__file__).resolve().parents[1]/'evidence';m=json.loads((base/'structural_pass28'/'iJO1366.json').read_text());rx=m['reactions'];mets=m['metabolites'];mi={x['id']:i for i,x in enumerate(mets)};ri={x['id']:i for i,x in enumerate(rx)}
train=[r for r in csv.DictReader((base/'biomass_pass31'/'producer_knockout_biomass.csv').open()) if r['medium']=='e14_declared'];assert len(train)==50 and all(r['status']=='0' for r in train)
coo=[(mi[x],j,c) for j,r in enumerate(rx) for x,c in r['metabolites'].items()];S=coo_matrix(([c for _,_,c in coo],([i for i,_,_ in coo],[j for _,j,_ in coo])),shape=(len(mets),len(rx))).tocsr();target=ri['BIOMASS_Ec_iJO1366_core_53p95M'];obj=np.zeros(len(rx));obj[target]=-1
uptake={'EX_glc__D_e':-10,'EX_o2_e':-20,'EX_nh4_e':-1000,'EX_pi_e':-1000,'EX_so4_e':-1000,'EX_mg2_e':-1000,'EX_ca2_e':-1000,'EX_cl_e':-1000,'EX_k_e':-1000,'EX_na1_e':-1000,'EX_fe2_e':-1000,'EX_mn2_e':-1000,'EX_zn2_e':-1000,'EX_cobalt2_e':-1000,'EX_cu2_e':-1000,'EX_mobd_e':-1000,'EX_ni2_e':-1000,'EX_sel_e':-1000}
bounds=[(r['lower_bound'],r['upper_bound']) for r in rx]
for r in rx:
 if r['id'].startswith('EX_'):j=ri[r['id']];bounds[j]=(0,bounds[j][1])
for k,l in uptake.items():j=ri[k];bounds[j]=(l,bounds[j][1])
seed={mid for k in uptake for mid,c in rx[ri[k]]['metabolites'].items() if c<0};scope=set(seed)
while True:
 old=set(scope)
 for r in rx:
  if r['id'].startswith('EX_'):continue
  a={mid for mid,c in r['metabolites'].items() if c<0};b={mid for mid,c in r['metabolites'].items() if c>0}
  if a<=scope:scope.update(b)
 if scope==old:break
assert len(scope)==45
import ast
source=ast.parse((base/'structural_pass27'/'novelty_structural_benchmark_e14.py').read_text());central=set(next(ast.literal_eval(n.value) for n in source.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='central_carbon_mets' for t in n.targets) and isinstance(n.value,ast.List)));assert len(central)==28

def features(mid):
 prod=[r for r in rx if r['metabolites'].get(mid,0)>0];con=[r for r in rx if r['metabolites'].get(mid,0)<0]
 return [len(prod),len(con),sum(r['lower_bound']<0 for r in prod),sum(r['upper_bound']>0 for r in prod),sum(bool(r.get('gene_reaction_rule','').strip()) for r in prod),sum(len(r['metabolites']) for r in prod),sum(len(r['metabolites']) for r in con),sum(r['upper_bound']>0 for r in con),sum(r['lower_bound']<0 for r in con),int(mid in scope),int(mid in central)]
for r in train:
 z=features(r['metabolite']);assert z[-2:]==[int(r['ne_feature']),int(r['cot_feature'])]
X=np.array([features(r['metabolite']) for r in train],float);y=np.array([r['below_5pct']=='True' for r in train],int)
models=[('majority',DummyClassifier(strategy='most_frequent')),('two_proxy_tree',DecisionTreeClassifier(max_depth=1,random_state=7321)),('structural_logistic',make_pipeline(StandardScaler(),LogisticRegression(class_weight='balanced',max_iter=2000))),('structural_tree_depth2',DecisionTreeClassifier(max_depth=2,min_samples_leaf=3,class_weight='balanced',random_state=7321)),('structural_tree_depth3',DecisionTreeClassifier(max_depth=3,min_samples_leaf=3,class_weight='balanced',random_state=7321))]
exclude={r['metabolite'] for r in train};pool=sorted(r['id'] for r in mets if r['compartment']=='c' and r['id'] not in exclude);rng=np.random.default_rng(20261201);chosen=sorted(rng.choice(pool,size=150,replace=False).tolist());assert not(set(chosen)&exclude)
basefit=linprog(obj,A_eq=S,b_eq=np.zeros(len(mets)),bounds=bounds,method='highs');assert basefit.success and -basefit.fun>1e-7
# Separate unmodified re-solve models restoration; same deterministic solver and inputs.
restore=linprog(obj,A_eq=S,b_eq=np.zeros(len(mets)),bounds=bounds,method='highs');assert restore.success
out=[]
for mid in chosen:
 prod=[j for j,r in enumerate(rx) if r['metabolites'].get(mid,0)>0];ko=bounds.copy()
 for j in prod:ko[j]=(0,0)
 fit=linprog(obj,A_eq=S,b_eq=np.zeros(len(mets)),bounds=ko,method='highs')
 q=lambda v:sum(rx[j]['metabolites'][mid]*max(v[j],0) for j in prod)
 qb=q(basefit.x);qr=q(restore.x)
 out.append({'metabolite':mid,'status':fit.status,'baseline_forward_score':qb,'restored_forward_score':qr,'historical_rule_flag':int(qb>1e-6 and qr>1e-6),'ko_biomass':(-fit.fun if fit.success else None),'ratio':(-fit.fun/-basefit.fun if fit.success else None),'severe':(int(-fit.fun/-basefit.fun<.05) if fit.success else None),'balance_residual':(float(np.linalg.norm(S@fit.x,np.inf)) if fit.success else None)})
valid=[r for r in out if r['status']==0];testX=np.array([features(r['metabolite']) for r in valid],float);testy=np.array([r['severe'] for r in valid],int)
print('scikit-learn',sklearn.__version__,'seed 20261201, pool',len(pool),'sample',len(out),'successful',len(valid),'status',dict(Counter(r['status'] for r in out)))
print('baseline biomass',-basefit.fun,'severe',sum(testy),'nonsevere',len(testy)-sum(testy),'largest balance residual',max(r['balance_residual'] for r in valid))
def printmetric(name,p):
 t=confusion_matrix(testy,p,labels=[0,1]).ravel(); print(name,'TN FP FN TP',*t,'accuracy',round(accuracy_score(testy,p),4),'balanced',round(balanced_accuracy_score(testy,p),4),'MCC',round(matthews_corrcoef(testy,p),4))
for name,model in models:
 cols=slice(-2,None) if name=='two_proxy_tree' else slice(None)
 model.fit(X[:,cols],y);pred=model.predict(testX[:,cols]);printmetric(name,pred)
 for r,p in zip(valid,pred):r[name]=int(p)
flags=np.array([r['historical_rule_flag'] for r in valid]);printmetric('reconstructed_historical_rule_model_shared',flags)
for r in valid:
 if r['severe']==1 and r['historical_rule_flag']==0:
  mid=r['metabolite'];active=[(q['id'],round(float(basefit.x[j]),9)) for j,q in enumerate(rx) if q['metabolites'].get(mid,0)>0 and abs(basefit.x[j])>1e-8]
  print('false negative',mid,'active signed flux in deleted forward-producer set',active)
print('No independent biological labels; deterministic optimum selection, default medium, 5% threshold and historical outside-domain proxy coding remain limitations.')
parser=argparse.ArgumentParser();parser.add_argument('--output');args=parser.parse_args()
if args.output:
 keys=list(out[0])+[name for name,_ in models if name not in out[0]]
 with open(args.output,'w',newline='') as f:
  writer=csv.DictWriter(f,fieldnames=keys);writer.writeheader();writer.writerows(out)
