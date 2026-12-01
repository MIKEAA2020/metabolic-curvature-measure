#!/usr/bin/env python3
"""Exact modular active-rank proof on all triangles, edges, and vertices.

For each of the 16 triangles, enumerate its 7 nonempty faces. On the
relative interior of a face, convex interpolation of the HiGHS endpoint
KKT multipliers is strictly positive for the union of positive endpoint
bound/row prices for that face. Build the corresponding rational active
constraint matrix directly from raw decimal BiGG JSON and prove full column
rank with a nonzero square minor modulo p=1000003. Every face is separately
checked, so vertex/edge boundary cases are not inferred from triangle-
interior rank. The choice of positive-price set remains numerical.
"""
from pathlib import Path
from decimal import Decimal
from fractions import Fraction
import hashlib,json,itertools
import numpy as np,sympy as sy
ROOT=Path('/home/user');MODEL=ROOT/'revision_reproducibility/data/bigg_models/iJO1366.json'
WIT=ROOT/'v6_glc_o2_lshaped_global_witnesses.npz';CERT=ROOT/'v6_glc_o2_lshaped_global_certificate.json'
OUT=ROOT/'v6_glc_o2_exact_face_rank_certificate_v26.json';P=1_000_003
if not sy.isprime(P):raise RuntimeError('fixed modulus is not prime')
mod=json.loads(MODEL.read_text(),parse_float=Decimal,parse_int=Decimal);rx=mod['reactions'];mets=mod['metabolites'];R=len(rx);M=len(mets)
ridx={r['id']:i for i,r in enumerate(rx)};midx={m['id']:i for i,m in enumerate(mets)}
Srows=[{} for _ in range(M)]
for j,r in enumerate(rx):
 for mid,val in r['metabolites'].items():
  q=Fraction(val)
  if q:Srows[midx[mid]][j]=q
pz=np.load(WIT);cert=json.loads(CERT.read_text());qrows=[tuple(np.round(q,12)) for q in pz['q']]
def qid(q):return qrows.index(tuple(np.round(q,12)))
def modq(x):
 q=x if isinstance(x,Fraction) else Fraction(x)
 if q.denominator%P==0:raise ValueError('modulus divides an exact rational denominator')
 return q.numerator%P*pow(q.denominator%P,P-2,P)%P

def rank_minor(rows,n,labels):
 A=[{int(c):int(v)%P for c,v in row.items() if int(v)%P} for row in rows];labs=list(labels);m=len(A);rank=0;det=1;sel=[];pivots=[]
 for col in range(n):
  cand=[i for i in range(rank,m) if A[i].get(col,0)]
  if not cand:continue
  r=min(cand,key=lambda z:len(A[z]))
  if r!=rank:A[rank],A[r]=A[r],A[rank];labs[rank],labs[r]=labs[r],labs[rank];det=(-det)%P
  pv=A[rank][col]%P;det=det*pv%P;inv=pow(pv,P-2,P);prow=A[rank]
  for i in range(rank+1,m):
   a=A[i].get(col,0)
   if not a:continue
   fac=a*inv%P;row=A[i]
   for c,v in prow.items():
    z=(row.get(c,0)-fac*v)%P
    if z:row[c]=z
    else:row.pop(c,None)
  sel.append(labs[rank]);pivots.append(col);rank+=1
  if rank==n:break
 return {'rank_mod_p':rank,'full_column_rank':rank==n,'determinant_mod_p':int(det) if rank==n else None,'selected_rows':sel if rank==n else [],'pivot_columns':pivots}

def build_rows(free,active_tail):
 cols={int(g):i for i,g in enumerate(free)};rows=[];labels=[]
 for mi,row0 in enumerate(Srows):
  rows.append({cols[j]:modq(v) for j,v in row0.items() if j in cols and modq(v)});labels.append(f'met:{mets[mi]["id"]}')
 for j in range(R):
  row={}
  for g,v in ((j,1),(R+j,-1),(2*R+j,1)):
   if g in cols:row[cols[g]]=v%P
  rows.append(row);labels.append(f'link:{rx[j]["id"]}')
 for tail in active_tail:
  row={}
  for j in range(R):
   for g in (R+j,2*R+j):
    if g in cols:row[cols[g]]=1
  rows.append(row);labels.append(f'active_row:{int(tail)}')
 return rows,labels

cache={};faces=[];n_face=0
for tr in cert['triangles']:
 ids=[qid(q) for q in tr['vertices']]
 for size in (1,2,3):
  for subset in itertools.combinations(range(3),size):
   ix=[ids[k] for k in subset];rc=pz['s3_rc'][ix];yy=pz['s3_y'][ix]
   alpha=np.mean(np.maximum(rc,0),axis=0);beta=np.mean(np.maximum(-rc,0),axis=0);fixed=(alpha>1e-10)|(beta>1e-10);free=np.flatnonzero(~fixed)
   gamma=np.mean(np.maximum(yy,0),axis=0);delta=np.mean(np.maximum(-yy,0),axis=0)
   active_tail=np.flatnonzero((gamma+delta>1e-10)&(np.arange(len(gamma))>=M+R)).tolist()
   key=(fixed.tobytes(),tuple(active_tail))
   if key not in cache:
    rows,labels=build_rows(free,active_tail);rec=rank_minor(rows,len(free),labels)
    if rec['full_column_rank']:
     by={lab:row for lab,row in zip(labels,rows)};minor=rank_minor([by[lab] for lab in rec['selected_rows']],len(free),rec['selected_rows'])
    else:minor={'full_column_rank':False,'determinant_mod_p':None,'rank_mod_p':rec['rank_mod_p']}
    cache[key]={'rec':rec,'minor':minor,'nfree':len(free),'nfixed':int(fixed.sum()),'active_tail':active_tail}
   z=cache[key];ok=z['rec']['full_column_rank'] and z['minor']['full_column_rank'] and z['minor']['determinant_mod_p'] not in (None,0)
   face={'region':tr['region'],'triangle_index':tr['triangle_index'],'local_vertex_subset':list(subset),'face_dimension':size-1,'face_vertices':[tr['vertices'][k] for k in subset],'n_free_columns':z['nfree'],'n_fixed_by_positive_endpoint_duals':z['nfixed'],'active_non_equality_rows':z['active_tail'],'modular_rank':z['rec']['rank_mod_p'],'determinant_mod_p':z['minor']['determinant_mod_p'],'selected_original_row_ids':z['rec']['selected_rows'],'cache_key':hashlib.sha256(repr(key).encode()).hexdigest(),'pass':ok}
   faces.append(face);n_face+=1
   if not ok:raise RuntimeError(f"rank failure {face['region']} triangle {face['triangle_index']} face {subset}: {face['modular_rank']}/{face['n_free_columns']}")
print('faces',len(faces),'unique active matrices',len(cache),'all rank checks passed',flush=True)
out={'claim_tier':'verified (exact), conditional on numerical positive-dual active-set selection','method':'Exact rational matrix coefficients from raw finite-decimal BiGG JSON; all nonempty triangle faces are checked. A nonzero full-size minor modulo prime 1000003 proves full column rank over Q for that face active matrix. Each selected minor is identified by original row IDs and nonzero determinant residue.','prime':P,'prime_is_proven_prime':True,'n_triangles':len(cert['triangles']),'n_nonempty_faces':len(faces),'n_unique_active_matrices':len(cache),'all_faces_full_column_rank_exact':all(x['pass'] for x in faces),'active_set_selection_rule':'For each face, use union of endpoint positive reduced-cost bounds and nonzero inequality duals across the face vertices; thresholds 1e-10, as in numerical KKT audit. This choice is numerical; rank conditional on it is exact.','model_json_sha256':hashlib.sha256(MODEL.read_bytes()).hexdigest(),'witness_npz_sha256':hashlib.sha256(WIT.read_bytes()).hexdigest(),'faces':faces}
OUT.write_text(json.dumps(out,indent=2)+'\n')
