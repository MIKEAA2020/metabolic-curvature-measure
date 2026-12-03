import json,os,numpy as np
from collections import Counter
from scipy import stats
BASE='/home/user/audit1_gitcheck'; model=json.load(open(BASE+'/extracted/data_iML1515.json'))
RXNS={r['id']:r for r in model['reactions']}; METS={m['id']:m for m in model['metabolites']}; RXN_IDS=[r['id'] for r in model['reactions']]; R_IDX={r:i for i,r in enumerate(RXN_IDS)}
CURRENCY={"h2o","h","pi","ppi","co2","o2","atp","adp","amp","gtp","gdp","gmp","ctp","cdp","cmp","utp","udp","ump","itp","idp","imp","nad","nadh","nadp","nadph","fad","fadh2","q8","q8h2","mql8","mqn8","h2o2","fe2","fe3","mn2","mg2","k","na1","cl","ca2","cu2","zn2","ni2","ni1","ni3","mobd","cobalt2","so4","nh4","no3","no2","tungs6","sel","cbl1","5mthf"}
BD=Counter()
for r in model['reactions']:
 for b in {m.rsplit('_',1)[0] for m in r['metabolites']}:BD[b]+=1
Dstar=float(np.quantile([BD[b] for b in BD if b not in CURRENCY],.9))
sw=['iml_glucose','iml_o2','kd_eno','kd_gltA','kd_gnd','kd_pfkA','kd_pgi','kd_ppc','kd_rpe','kd_tktA','kd_zwf']
share=np.zeros(len(RXN_IDS))
for name in sw:
 d=np.load(BASE+f'/extracted/download/m1_m3/m1_{name}.npz',allow_pickle=True); ids=[str(x) for x in d['rxn_ids']]; V=d['V']; m=np.abs(V[2:]-2*V[1:-1]+V[:-2]).sum(axis=0); tot=m.sum(); idx=np.array([R_IDX.get(r,-1) for r in ids]);ok=idx>=0;sh=np.zeros(len(RXN_IDS));sh[idx[ok]]=m[ok]/tot;share+=sh
share/=len(sw)
def adj(d,excl=True):
 a=[]
 for rid in RXN_IDS:
  bs={m.rsplit('_',1)[0] for m in RXNS[rid]['metabolites']}
  a.append(any((not excl or b not in CURRENCY) and BD[b]>=d for b in bs))
 return np.array(a)
def calc(d,excl=True,nperm=10000):
 a=adj(d,excl);obs=share[a].sum()/share.sum(); rng=np.random.default_rng(20261201); null=np.array([share[rng.permutation(len(share))][a].sum()/share.sum() for _ in range(nperm)]);p=(null>=obs-1e-15).mean();x=share[a];y=share[~a];u,pm=stats.mannwhitneyu(x,y,alternative='greater');auc=u/(len(x)*len(y));return a.mean(),obs,p,pm,auc
print('Dstar',Dstar,'n reaction',len(RXN_IDS),'positive share sum',share.sum())
for d,exc in [(Dstar,True),(6,True),(10,True),(16,True),(6,False)]:print(d,exc,calc(d,exc))
for d in [6,9,10,16]:
 a=adj(d,True); print('internal',d,'branch counts etc')
