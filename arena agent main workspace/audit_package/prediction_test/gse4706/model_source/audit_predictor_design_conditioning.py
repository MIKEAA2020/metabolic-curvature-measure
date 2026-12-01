#!/usr/bin/env python3
"""Outcome-free conditioning diagnostic for the frozen M0/M1 designs."""
import json
from pathlib import Path
import numpy as np
import pandas as pd

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
f=pd.read_csv(ROOT/'model_features.csv')
b=pd.read_csv(ROOT/'m3d_baseline_expression.csv')
g=pd.read_csv(ROOT/'frozen_gene_groups_folds.csv')
d=f.merge(b,on='gene',validate='one_to_one').merge(g,on='gene',validate='one_to_one')
if len(d)!=433 or d.gene.duplicated().any(): raise RuntimeError('Panel join integrity failure')
d['score_nonzero']=(d.kappa_mu_deposited>0).astype(float)
d['log10_kappa_nonzero']=0.0
nz=d.kappa_mu_deposited>0
d.loc[nz,'log10_kappa_nonzero']=np.log10(d.loc[nz,'kappa_mu_deposited'])
rows=[]
for fold in sorted(d.outer_fold.unique()):
    train=d[d.outer_fold!=fold]
    cont=['max_associated_abs_flux_P0','baseline_m3d_mops_glucose_mean_log2','log10_kappa_nonzero']
    Xc=train[cont].to_numpy(float)
    means=Xc.mean(axis=0); scales=Xc.std(axis=0,ddof=0)
    if np.any(scales==0): raise RuntimeError('Zero-variance continuous predictor')
    Xc=(Xc-means)/scales
    X0=np.column_stack([np.ones(len(train)),Xc[:,:2]])
    X1=np.column_stack([np.ones(len(train)),Xc[:,:2],train.score_nonzero.to_numpy(float),Xc[:,2]])
    rows.append({'heldout_fold':int(fold),'n_train':int(len(train)),
      'rank_M0':int(np.linalg.matrix_rank(X0)),'columns_M0':int(X0.shape[1]),
      'condition_number_M0':float(np.linalg.cond(X0)),
      'rank_M1':int(np.linalg.matrix_rank(X1)),'columns_M1':int(X1.shape[1]),
      'condition_number_M1':float(np.linalg.cond(X1))})
report={'purpose':'predictor-only numerical design diagnostic; no GSE4706 response read',
        'continuous_scaling':'training-fold mean and population SD (ddof=0); binary nonzero indicator unscaled',
        'score_transform':'log10(kappa_mu) for nonzero genes, zero otherwise',
        'folds':rows}
(ROOT/'predictor_design_conditioning_audit.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
