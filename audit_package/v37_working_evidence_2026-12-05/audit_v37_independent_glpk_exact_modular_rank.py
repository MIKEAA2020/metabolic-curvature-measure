#!/usr/bin/env python3
"""Exact modular rank receipts for GLPK-selected active sets on all V6 triangle faces.

The LP dual active-set choice is numerical; conditional on those GLPK-selected
positive-price columns/rows, this script rebuilds each active matrix over Q from
the raw decimal BiGG JSON and proves full column rank by a nonzero minor mod a
verified prime. It imports no Cobra, project LPEngine, or GLPK.
"""
from pathlib import Path
from decimal import Decimal
from fractions import Fraction
import hashlib, itertools, json, time
import numpy as np
import sympy as sy

ROOT=Path('/home/user')
MODEL=ROOT/'revision_reproducibility/data/bigg_models/iJO1366.json'
WIT=ROOT/'audit_package/V37_INDEPENDENT_GLPK_KKT_RANK.npz'
CERT=ROOT/'v6_glc_o2_lshaped_global_certificate.json'
OUT=ROOT/'audit_package/V37_INDEPENDENT_GLPK_EXACT_MODULAR_RANK.json'
P=1_000_003
if not sy.isprime(P): raise RuntimeError('fixed modulus is not prime')

model=json.loads(MODEL.read_text(),parse_float=Decimal,parse_int=Decimal)
rx=model['reactions']; mets=model['metabolites']; R=len(rx); M=len(mets)
midx={m['id']:i for i,m in enumerate(mets)}
Srows=[{} for _ in range(M)]
for j,r in enumerate(rx):
    for mid,val in r['metabolites'].items():
        q=Fraction(val)
        if q: Srows[midx[mid]][j]=q
z=np.load(WIT); Q=np.asarray(z['q'],float)
cert=json.loads(CERT.read_text()); qkeys=[tuple(np.round(q,12)) for q in Q]
def qid(q): return qkeys.index(tuple(np.round(q,12)))
def modq(x):
    q=x if isinstance(x,Fraction) else Fraction(x)
    if q.denominator % P == 0: raise ValueError(f'modulus divides denominator {q.denominator}')
    return (q.numerator % P)*pow(q.denominator % P,P-2,P) % P

def rank_minor(rows,n,labels):
    """Sparse Gaussian elimination over GF(P), retaining a square-minor receipt."""
    A=[{int(c):int(v)%P for c,v in row.items() if int(v)%P} for row in rows]
    labs=list(labels); m=len(A); rank=0; det=1; selected=[]; pivots=[]
    for col in range(n):
        cand=[i for i in range(rank,m) if A[i].get(col,0)]
        if not cand: continue
        r=min(cand,key=lambda j:len(A[j]))
        if r!=rank:
            A[rank],A[r]=A[r],A[rank]; labs[rank],labs[r]=labs[r],labs[rank]
            det=(-det)%P
        pv=A[rank][col]%P; det=det*pv%P; inv=pow(pv,P-2,P); prow=A[rank]
        for i in range(rank+1,m):
            a=A[i].get(col,0)
            if not a: continue
            fac=a*inv%P; row=A[i]
            for c,v in prow.items():
                x=(row.get(c,0)-fac*v)%P
                if x: row[c]=x
                else: row.pop(c,None)
        selected.append(labs[rank]); pivots.append(col); rank+=1
        if rank==n: break
    return {'rank_mod_p':rank,'full_column_rank_mod_p':rank==n,'determinant_mod_p':int(det) if rank==n else None,'selected_original_row_ids':selected if rank==n else [],'pivot_columns':pivots}

def matrix_for_face(free,active_rows):
    cols={int(g):i for i,g in enumerate(free)}; rows=[]; labels=[]
    for mi,row0 in enumerate(Srows):
        row={cols[j]:modq(v) for j,v in row0.items() if j in cols and modq(v)}
        rows.append(row); labels.append(f'met:{mets[mi]["id"]}')
    for j in range(R):
        row={}
        for g,v in ((j,1),(R+j,-1),(2*R+j,1)):
            if g in cols: row[cols[g]]=v%P
        rows.append(row); labels.append(f'link:{rx[j]["id"]}')
    # The only inequality row in this stage-3 model is the parsimonious-flux cap.
    for tail in active_rows:
        row={}
        for j in range(R):
            for g in (R+j,2*R+j):
                if g in cols: row[cols[g]]=1
        rows.append(row); labels.append(f'active_row:{int(tail)}')
    return rows,labels

cache={};faces=[];t0=time.time()
for tr in cert['triangles']:
    ids=[qid(q) for q in tr['vertices']]
    for size in (1,2,3):
        for subset in itertools.combinations(range(3),size):
            ix=[ids[k] for k in subset]
            rc=z['stage3_rc'][ix]; yy=z['stage3_row_dual'][ix]
            lower=np.mean(np.maximum(rc,0),axis=0); upper=np.mean(np.maximum(-rc,0),axis=0)
            fixed=(lower>1e-10)|(upper>1e-10); free=np.flatnonzero(~fixed)
            gamma=np.mean(np.maximum(yy,0),axis=0); delta=np.mean(np.maximum(-yy,0),axis=0)
            active=np.flatnonzero((gamma+delta>1e-10)&(np.arange(len(gamma))>=M+R)).tolist()
            key=(fixed.tobytes(),tuple(active))
            if key not in cache:
                rows,labels=matrix_for_face(free,active)
                rec=rank_minor(rows,len(free),labels)
                if rec['full_column_rank_mod_p']:
                    by={lab:row for lab,row in zip(labels,rows)}
                    minor=rank_minor([by[lab] for lab in rec['selected_original_row_ids']],len(free),rec['selected_original_row_ids'])
                else: minor={'full_column_rank_mod_p':False,'determinant_mod_p':None,'rank_mod_p':rec['rank_mod_p']}
                cache[key]={'n_free_columns':int(len(free)),'n_fixed_columns':int(fixed.sum()),'active_inequality_rows':active,'rank_mod_p':rec['rank_mod_p'],'full_column_rank_mod_p':rec['full_column_rank_mod_p'],'determinant_mod_p':rec['determinant_mod_p'],'selected_original_row_ids':rec['selected_original_row_ids'],'selected_minor_rank_mod_p':minor['rank_mod_p'],'selected_minor_determinant_mod_p':minor['determinant_mod_p']}
            item=cache[key]
            ok=item['full_column_rank_mod_p'] and item['selected_minor_rank_mod_p']==item['n_free_columns'] and item['selected_minor_determinant_mod_p'] not in (None,0)
            faces.append({'region':tr['region'],'triangle_index':tr['triangle_index'],'local_vertex_subset':list(subset),'face_dimension':size-1,'face_vertices':[tr['vertices'][k] for k in subset],'active_matrix_key_sha256':hashlib.sha256(repr(key).encode()).hexdigest(),'pass':bool(ok)})
            if not ok: raise RuntimeError(f"rank fail {tr['region']} triangle {tr['triangle_index']} subset {subset}: {item['rank_mod_p']}/{item['n_free_columns']}")
    print(f"{tr['region']} triangle {tr['triangle_index']}: all 7 faces pass",flush=True)

out={'claim_tier':'exact matrix-rank proof, conditional on the numerical GLPK dual active-set selection','method':'Raw finite-decimal BiGG JSON coefficients parsed to exact Fractions; each active matrix is reduced modulo the proven prime 1000003. A nonzero full-size minor modulo P proves full column rank over Q. All nonempty triangle faces are checked, including edges and vertices.','prime':P,'prime_verified_by_sympy_isprime':True,'n_triangles':len(cert['triangles']),'n_faces':len(faces),'n_unique_active_matrices':len(cache),'all_faces_full_column_rank_exact':all(x['pass'] for x in faces),'active_set_rule':'For each face, use the mean of GLPK endpoint positive lower/upper column reduced costs and nonzero inequality row duals over that face, threshold 1e-10. Active-set selection is numerical; exactness applies to rational matrix rank conditional on that declared set.','model_sha256':hashlib.sha256(MODEL.read_bytes()).hexdigest(),'glpk_witness_npz_sha256':hashlib.sha256(WIT.read_bytes()).hexdigest(),'faces':faces,'active_matrices':[{'key_sha256':hashlib.sha256(repr(k).encode()).hexdigest(),**v} for k,v in cache.items()],'wall_seconds':time.time()-t0}
OUT.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('faces','active_matrices')},indent=2))
print('WROTE',OUT)
