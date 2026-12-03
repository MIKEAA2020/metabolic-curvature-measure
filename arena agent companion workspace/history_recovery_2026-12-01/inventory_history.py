from pathlib import Path
import re,zipfile,csv,collections
history=Path('/home/user/uploads/metabolic companion chat history.txt')
s=history.read_text(errors='replace').replace('\\_','_').replace('\\/','/')
with zipfile.ZipFile('/tmp/arena-workspace/hydrate.zip') as z: snapshot=set(z.namelist())
byname=collections.defaultdict(list)
for x in sorted(snapshot):
 if not x.startswith('contraction_source_repo/.git/'):byname[x.rsplit('/',1)[-1]].append(x)
pat=re.compile(r'(?<![\w/])(?:[\w.\-]+/)*[\w.\-]+\.(?:tex|bib|pdf|md|py|csv|json|png|txt|zip|npy|npz|docx|log|aux|bbl|blg|out|toc)(?![\w.])',re.I)
counts=collections.Counter(pat.findall(s)); rows=[]
for term,n in sorted(counts.items()):
 candidate=term
 if candidate.startswith('Read') and '/' not in candidate: candidate=candidate[4:]
 matches=byname.get(candidate.rsplit('/',1)[-1],[])
 exact=candidate in snapshot
 rows.append([term,str(n),candidate,'exact path' if exact else 'basename only' if matches else 'absent', '; '.join(matches[:12])])
out=Path('/home/user/recovered_from_history/history_filename_inventory.csv')
with out.open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['history filename token','mentions','normalized candidate','pre-cleanup snapshot match','matching paths (max 12)']);w.writerows(rows)
writes=re.findall(r'^Wrote((?:[\w.-]+/)*[\w.-]+\.(?:md|tex|pdf|py|txt|csv|json|bib|zip))\d* lines',s,re.M)
print('unique filename tokens',len(rows),'exact path',sum(r[3]=='exact path' for r in rows),'basename only',sum(r[3]=='basename only' for r in rows),'no match',sum(r[3]=='absent' for r in rows));print('Wrote entries',len(writes),'absent pre-cleanup:',[x for x in writes if x not in snapshot]);print('unmatched normalized tokens:')
for r in rows:
 if r[3]=='absent':print(r[2],r[1])
