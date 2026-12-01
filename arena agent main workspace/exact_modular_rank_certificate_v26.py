#!/usr/bin/env python3
"""Exact modular full-column-rank certificates for all 16 V6 triangles.

Rebuilds the rational active-constraint matrices directly from raw locked
BiGG JSON (no COBRApy/LPEngine imports). Bound-fixed columns are selected
from the saved stage-3 reduced-cost witnesses using the explicit 1e-10 rule
used in the numerical uniqueness audit. For each resulting rational matrix B
with n free columns, full rank mod a prime p not dividing any denominator
proves rank_Q(B)=n. The report includes the prime, selected original row IDs,
and nonzero determinant residue of an n-by-n minor. This certifies the
matrix-rank step exactly, conditional on the numerically selected active set.
"""
from pathlib import Path
from decimal import Decimal
from fractions import Fraction
import hashlib,json
import numpy as np

ROOT=Path('/home/user'); MODEL=ROOT/'revision_reproducibility/data/bigg_models/iJO1366.json'
WIT=ROOT/'v6_glc_o2_lshaped_global_witnesses.npz'; CERT=ROOT/'v6_glc_o2_lshaped_global_certificate.json'
OUT=ROOT/'v6_glc_o2_exact_rank_certificate_v26.json';GLPK=ROOT/'v6_glc_o2_lshaped_glpk_crosscheck_v26.json'
P=1_000_003
try:
 import sympy as sp
 if not sp.isprime(P): raise RuntimeError('chosen modulus is not prime')
except ImportError:
 raise RuntimeError('SymPy required only to confirm primality of the fixed modulus')
model=json.loads(MODEL.read_text(),parse_float=Decimal,parse_int=Decimal)
rxns=model['reactions'];mets=model['metabolites'];R=len(rxns);M=len(mets)
ridx={r['id']:i for i,r in enumerate(rxns)};midx={m['id']:i for i,m in enumerate(mets)}
# Raw decimal tokens become exact rationals. Any row-wise nonzero scaling is
# rank invariant; we reduce rational entries directly modulo P.
Srows=[{} for _ in range(M)]
for j,r in enumerate(rxns):
 for mid,val in r['metabolites'].items():
  q=Fraction(val)
  if q:Srows[midx[mid]][j]=q
pz=np.load(WIT);cert=json.loads(CERT.read_text());glpk=json.loads(GLPK.read_text());qrows=np.asarray(pz['q'],float);qkeys=[tuple(np.round(q,12)) for q in qrows]
def qid(q):return qkeys.index(tuple(np.round(q,12)))
def modq(x):
 q=x if isinstance(x,Fraction) else Fraction(x)
 if q.denominator%P==0:raise ValueError(f'modulus divides denominator {q.denominator}')
 return (q.numerator%P)*pow(q.denominator%P,P-2,P)%P

def rank_and_minor(rows,ncols,labels):
 """Sparse row Gaussian elimination over GF(P); retain exact minor receipt."""
 A=[{int(c):int(v)%P for c,v in row.items() if int(v)%P} for row in rows]
 rowlabels=list(labels);m=len(A);rank=0;det=1;selected=[];pivcols=[]
 # Columns are processed in ascending order; row pivots are selected among
 # remaining rows using minimum current sparsity to limit fill-in.
 for col in range(ncols):
  candidates=[r for r in range(rank,m) if A[r].get(col,0)]
  if not candidates:continue
  r=min(candidates,key=lambda z:len(A[z]))
  if r!=rank:
   A[rank],A[r]=A[r],A[rank];rowlabels[rank],rowlabels[r]=rowlabels[r],rowlabels[rank]
   det=(-det)%P
  pivot=A[rank][col]%P;det=(det*pivot)%P;inv=pow(pivot,P-2,P)
  prow=A[rank]
  # Eliminate this pivot from all remaining rows.
  for rr in range(rank+1,m):
   a=A[rr].get(col,0)
   if not a:continue
   fac=(a*inv)%P;row=A[rr]
   for c,v in prow.items():
    nv=(row.get(c,0)-fac*v)%P
    if nv:row[c]=nv
    else:row.pop(c,None)
  selected.append(rowlabels[rank]);pivcols.append(col);rank+=1
  if rank==ncols:break
 return {'rank_mod_p':rank,'n_columns':ncols,'full_column_rank_mod_p':rank==ncols,'determinant_mod_p':int(det) if rank==ncols else None,'selected_original_row_ids':selected if rank==ncols else [],'pivot_columns':pivcols,'prime':P}

tri_results=[]
for tr in cert['triangles']:
 ids=[qid(q) for q in tr['vertices']]
 rc=pz['s3_rc'][ids];yy=pz['s3_y'][ids]
 alpha=np.mean(np.maximum(rc,0),axis=0);beta=np.mean(np.maximum(-rc,0),axis=0)
 gamma=np.mean(np.maximum(yy,0),axis=0);delta=np.mean(np.maximum(-yy,0),axis=0)
 fixed=(alpha>1e-10)|(beta>1e-10);free=np.flatnonzero(~fixed);cols={int(g):i for i,g in enumerate(free)};n=len(free)
 rows=[];labels=[]
 # Stoichiometry rows, built from raw rational JSON coefficients.
 for mi,row0 in enumerate(Srows):
  row={cols[j]:modq(v) for j,v in row0.items() if j in cols and modq(v)}
  rows.append(row);labels.append(f'met:{mets[mi]["id"]}')
 # Split-variable linking equations v_j - f_j + r_j = 0.
 for j in range(R):
  row={}
  for g,v in ((j,1),(R+j,-1),(2*R+j,1)):
   if g in cols:row[cols[g]]=v%P
  rows.append(row);labels.append(f'link:{rxns[j]["id"]}')
 # The only stage-3 inequality is the pFBA cap; include when its endpoint
 # dual is nonzero throughout the interpolated triangle.
 active_tail=np.flatnonzero((gamma+delta>1e-10)&(np.arange(len(gamma))>=M+R))
 for kk in active_tail:
  row={}
  for j in range(R):
   for g in (R+j,2*R+j):
    if g in cols:row[cols[g]]=1
  rows.append(row);labels.append(f'active_row:{int(kk)}')
 receipt=rank_and_minor(rows,n,labels)
 if receipt['full_column_rank_mod_p']:
  row_by_label={lab:row for lab,row in zip(labels,rows)}
  selected_rows=[row_by_label[lab] for lab in receipt['selected_original_row_ids']]
  minor=rank_and_minor(selected_rows,n,receipt['selected_original_row_ids'])
 else: minor={'rank_mod_p':receipt['rank_mod_p'],'determinant_mod_p':None,'full_column_rank_mod_p':False}
 # A second, separately solved GLPK dual active set is also rank-tested exactly.
 gentry=next(x for x in glpk['stage3_active_bound_mask_comparison'] if x['region']==tr['region'] and x['triangle_index']==tr['triangle_index'])
 gfixed=np.zeros(3*R,dtype=bool);gfixed[gentry['glpk_fixed_global_column_indices']]=True;gfree=np.flatnonzero(~gfixed);gcols={int(g):i for i,g in enumerate(gfree)};gn=len(gfree);grows=[];glabels=[]
 for mi,row0 in enumerate(Srows):
  grows.append({gcols[j]:modq(v) for j,v in row0.items() if j in gcols and modq(v)});glabels.append(f'met:{mi}')
 for j in range(R):
  row={}
  for g,v in ((j,1),(R+j,-1),(2*R+j,1)):
   if g in gcols:row[gcols[g]]=v%P
  grows.append(row);glabels.append(f'link:{j}')
 for kk in active_tail:
  row={}
  for j in range(R):
   for g in (R+j,2*R+j):
    if g in gcols:row[gcols[g]]=1
  grows.append(row);glabels.append(f'active_row:{int(kk)}')
 grec=rank_and_minor(grows,gn,glabels)
 if grec['full_column_rank_mod_p']:
  g_by={lab:row for lab,row in zip(glabels,grows)};gminor=rank_and_minor([g_by[lab] for lab in grec['selected_original_row_ids']],gn,grec['selected_original_row_ids'])
 else:gminor={'rank_mod_p':grec['rank_mod_p'],'determinant_mod_p':None,'full_column_rank_mod_p':False}
 result={'region':tr['region'],'triangle_index':tr['triangle_index'],'vertices':tr['vertices'],'n_columns':n,'n_fixed_by_positive_reduced_cost':int(fixed.sum()),'active_non-equality_rows':active_tail.tolist(),'selected_minor_rank_mod_p':minor['rank_mod_p'],'selected_minor_determinant_mod_p':minor['determinant_mod_p'],'glpk_n_columns':gn,'glpk_n_fixed_by_positive_reduced_cost':int(gfixed.sum()),'glpk_full_column_rank_mod_p':grec['full_column_rank_mod_p'],'glpk_minor_determinant_mod_p':gminor['determinant_mod_p'],'glpk_selected_minor_row_ids':grec['selected_original_row_ids'],**receipt}
 if not (receipt['full_column_rank_mod_p'] and receipt['determinant_mod_p'] and minor['full_column_rank_mod_p'] and minor['determinant_mod_p'] and grec['full_column_rank_mod_p'] and gminor['full_column_rank_mod_p'] and gminor['determinant_mod_p']):
  raise RuntimeError(f"exact modular rank failed: {tr['region']} triangle {tr['triangle_index']} rank {receipt['rank_mod_p']}/{n}")
 tri_results.append(result)
 print(f"{tr['region']} triangle {tr['triangle_index']}: exact rank {n}/{n} mod {P}; det={receipt['determinant_mod_p']}",flush=True)
out={'claim_tier':'exact (conditional on active-set selection)','method':'Rational LP coefficient matrix reconstructed from raw decimal tokens in locked BiGG JSON; modular full-column-rank proof over GF(p), run for the HiGHS-derived and separately GLPK-derived positive-bound active sets. A nonzero n-by-n minor modulo p certifies rank over Q exactly for each declared active matrix.','prime':P,'prime_certification':'SymPy isprime(P) returned true; fixed prime 1000003.','active_set_rule':'A variable column is fixed when mean positive endpoint lower/upper reduced cost > 1e-10, matching the certificate rank diagnostic. Tail inequality rows are included when mean absolute endpoint dual > 1e-10.','model_json_sha256':hashlib.sha256(MODEL.read_bytes()).hexdigest(),'witness_npz_sha256':hashlib.sha256(WIT.read_bytes()).hexdigest(),'n_triangles':len(tri_results),'all_full_column_rank_exact_highs_active_sets':len(tri_results)==16 and all(x['full_column_rank_mod_p'] and x['selected_minor_determinant_mod_p'] for x in tri_results),'all_full_column_rank_exact_glpk_active_sets':len(tri_results)==16 and all(x['glpk_full_column_rank_mod_p'] and x['glpk_minor_determinant_mod_p'] for x in tri_results),'triangles':tri_results}
OUT.write_text(json.dumps(out,indent=2)+'\n')
print('WROTE',OUT)
