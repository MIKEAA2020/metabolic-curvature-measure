from pathlib import Path
import ast,hashlib
import numpy as np,pandas as pd
from scipy.stats import t as student_t
p=Path(__file__).resolve().parents[1]/'evidence/stochastic_pass7';path=p/'claim_d_heavytail_stress.py';print('source SHA256',hashlib.sha256(path.read_bytes()).hexdigest());tree=ast.parse(path.read_text()); defs=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ['kappa_V','per_loop_fatigue','single_run_K_pred_obs','aggregate_cell']];env={'np':np,'student_t':student_t};exec(compile(ast.Module(body=defs,type_ignores=[]),str(path),'exec'),env)
csv=pd.read_csv(p/'claim_d_heavytail_stress.csv');dfs=[1.5,2.,2.5,3.,4.,5.,7.,10.,20.,50.,np.inf];scales=[.005,.01,.02,.05,.1];worst=0; mism=[]
for i,df in enumerate(dfs):
 for j,scale in enumerate(scales):
  row=csv[(csv.df==df)&(np.isclose(csv.sigma,scale))].iloc[0];res=env['aggregate_cell'](.3,.05,df,scale,200,200,20240904+i*100+j)
  for key in ['K_pred_mean','K_obs_mean','rel_err_mean','frac_confirmed','K_obs_std']:
   d=abs(row[key]-res[key]);worst=max(worst,d)
   if d>0.000051: mism.append((df,scale,key,d))
  if row.verdict!=res['verdict']:mism.append((df,scale,'verdict'))
print('55 grid cells rerun; 4-decimal max difference',worst,'mismatches',mism);assert not mism
for df,sg in [(3.,.01),(2.,.02),(3.,.02),(1.5,.1),(np.inf,.1)]:
 i=dfs.index(df);j=scales.index(sg);children=np.random.SeedSequence(20240904+i*100+j).spawn(200)
 neg=large=neg_pre=large_pre=obs_negative=0;miss_pred=miss_obs=0
 for child in children:
  rng=np.random.default_rng(child);eta=rng.normal(0,sg,200) if np.isinf(df) else student_t.rvs(df=df,scale=sg,size=200,random_state=rng)
  F=.3**3+.05*(.3**1.5)+eta; V=np.r_[1.,np.cumprod(1-F)];p1=np.flatnonzero(np.cumsum(F)>1);p2=np.flatnonzero(V<np.exp(-1))
  stop=min(int(p1[0]+1) if len(p1) else 200,int(p2[0]) if len(p2) else 200)
  neg+=int(np.any(F<0));large+=int(np.any(F>=1));neg_pre+=int(np.any(F[:stop]<0));large_pre+=int(np.any(F[:stop]>=1));obs_negative+=int(len(p2)>0 and V[p2[0]]<0);miss_pred+=int(not len(p1));miss_obs+=int(not len(p2))
 print('df',df,'scale',sg,'runs 200 F<0 any',neg,'F>=1 any',large,'F<0 before/equal first failure',neg_pre,'F>=1 before/equal first failure',large_pre,'negative V first observed crossing',obs_negative,'no pred crossing',miss_pred,'no obs crossing',miss_obs)
print('note Student-t scale is not standard deviation; SD=scale*sqrt(df/(df-2)) only df>2')
