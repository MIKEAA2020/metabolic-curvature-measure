"""Read-only reconstruction of historical row comparisons from git objects.
Does not execute the original audit script or mutate any historical file.
Requires a checkout with pinned commits and pandas. Saves raw source CSVs.
"""
import ast, hashlib, json, subprocess, os
from pathlib import Path
import pandas as pd
repo='/home/user/.cache/v22_followup_repo'
pin='2a5e4c9217a921efd92fc7a7258d0e1295eab4c2';prev='bf5e2d4'
source=Path('/home/user/external_audits/v21_joint_pending/glm_full/data_review/extend_integrity_audit.py')
module=ast.parse(source.read_text());pairnode=next(n.value for n in module.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='pairs' for t in n.targets));pairs=ast.literal_eval(pairnode)
out=Path('/home/user/companion_v22/ledger_evidence');out.mkdir(exist_ok=True)
files=set(x[1] for x in pairs)|set(x[3] for x in pairs)
def retrieve(commit,name,tag):
 result=subprocess.run(['git','-C',repo,'show',f'{commit}:download/{name}'],capture_output=True,check=True)
 b=result.stdout;f=out/(tag+'_'+name);f.write_bytes(b);return f,hashlib.sha256(b).hexdigest()
hashes={}
for name in sorted(files):
 f,h=retrieve(pin,name,'post');hashes[name]=h
records=[];all_bad=[];alln=0
for name,p,lv,c in pairs:
 df=pd.read_csv(out/('post_'+p)); cdf=pd.read_csv(out/('post_'+c))
 if lv is not None:
  col='o2_bound' if 'o2_bound' in df else ('pi_bound' if 'pi_bound' in df else 'level');df=df[df[col]==lv].copy()
 for label,t in [('plain',df),('canonical',cdf)]:
  assert not t.gene_id.isna().any() and not t.gene_id.duplicated().any(),(name,label,'null/duplicate')
  assert not t[['b_ko','y_essential']].isna().any().any(),(name,label,'null values')
 dset=set(df.gene_id);cset=set(cdf.gene_id)
 assert dset==cset,(name,'gene-set mismatch',len(dset-cset),len(cset-dset))
 m=df[['gene_id','b_ko','y_essential']].merge(cdf[['gene_id','b_ko','y_essential']],on='gene_id',suffixes=('_p','_c'),validate='one_to_one')
 big=(m.b_ko_p-m.b_ko_c).abs()>1e-6;lab=m.y_essential_p!=m.y_essential_c; hit=m[big|lab]
 maxdiff=(m.b_ko_p-m.b_ko_c).abs().max()
 rec={'level':name,'n':len(m),'biomass_discrepancies_over_1e-6':int(big.sum()),'label_discrepancies':int(lab.sum()),'max_abs_biomass_difference':float(maxdiff),'hits':hit.gene_id.tolist()};records.append(rec);alln+=len(m);all_bad.extend((name,x) for x in hit.gene_id)
 print(name,'n',len(m),'label',int(lab.sum()),'growth_diff_gt1e-6',int(big.sum()),'maxdiff',format(maxdiff,'.12g'))
print('TOTAL',alln,'rows with either discrepancy',len(all_bad))
prepath,prehash=retrieve(prev,'keio_o2_limited_e16_sweep.csv','before')
before=pd.read_csv(prepath);after=pd.read_csv(out/'post_keio_o2_limited_e16_sweep.csv')
for label,df in [('before',before),('after',after)]:
 z=df[(df['o2_bound']==0)&(df.gene_id=='b0180')];assert len(z)==1
 print('anaerobic fabZ',label,'data',z[['gene_id','o2_bound','b_wt','b_ko','y_essential','kV','n_changed']].to_dict('records')[0])
# Full anaerobic row-by-row compare to flag other alterations, where column values permit.
a=before[before.o2_bound==0];b=after[after.o2_bound==0];joined=a.merge(b,on='gene_id',suffixes=('_before','_after'),validate='one_to_one');assert len(joined)==len(a)==len(b)
changed=((joined.b_ko_before-joined.b_ko_after).abs()>1e-6)|(joined.y_essential_before!=joined.y_essential_after)
exact=(joined.b_ko_before!=joined.b_ko_after)|(joined.y_essential_before!=joined.y_essential_after)
print('anaerobic pre/post label or biomass >1e-6 changed',joined.loc[changed,'gene_id'].tolist(),'n',int(changed.sum()))
print('bitwise parsed numeric inequality count',int(exact.sum()),'includes negligible CSV round-trip differences')
(out/'comparison_summary.json').write_text(json.dumps({'post_revision':pin,'pre_revision':prev,'sha256':hashes,'pre_o2_sha256':prehash,'records':records,'n_total':alln,'n_any':len(all_bad),'prepost_o2_changed_genes':joined.loc[changed,'gene_id'].tolist()},indent=2))
print('Raw archived values; agreement does not independently prove correct knockout semantics or solver feasibility.')
