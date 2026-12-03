import re,zipfile,hashlib,collections,io,json
from pathlib import Path
history=Path('/home/user/uploads/metabolic companion chat history.txt').read_text(errors='replace'); matches=list(re.finditer(r'\b[a-fA-F0-9]{64}\b',history)); wanted={m.group().lower() for m in matches};found=collections.defaultdict(list); nested_count=0
with zipfile.ZipFile('/tmp/arena-workspace/hydrate.zip') as z:
 for info in z.infolist():
  if info.is_dir():continue
  data=z.read(info);h=hashlib.sha256(data).hexdigest()
  if h in wanted:found[h].append('snapshot/'+info.filename)
  if info.filename.endswith('.zip'):
   try:
    with zipfile.ZipFile(io.BytesIO(data)) as nested:
     for sub in nested.infolist():
      if not sub.is_dir():
       nested_count+=1;h=hashlib.sha256(nested.read(sub)).hexdigest()
       if h in wanted:found[h].append('snapshot/'+info.filename+'!/'+sub.filename)
   except Exception:pass
print('hash mentions',len(matches),'distinct',len(wanted),'matches',len(found),'nested files checked',nested_count)
for m in matches:
 h=m.group().lower();lin=history.count('\n',0,m.start())+1;line=history.splitlines()[lin-1];print(lin,h,'MATCH' if h in found else 'NOT FOUND', (' ; '.join(found.get(h,[])[:2])), 'context',line[:110])
