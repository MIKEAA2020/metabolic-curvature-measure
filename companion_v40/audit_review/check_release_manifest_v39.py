"""Check the v39 release's recorded SHA-256 and byte lengths; no network."""
from pathlib import Path
import hashlib,json,sys
root=Path(__file__).resolve().parent.parent
manifest=json.loads((root/'release_manifest_v39.json').read_text())
assert manifest['version']=='v39'
fail=[]
for rec in manifest['files']:
 p=(root/rec['path']).resolve()
 if not p.is_relative_to(root) or not p.is_file():fail.append((rec['path'],'missing or unsafe path'));continue
 data=p.read_bytes()
 if len(data)!=rec['bytes'] or hashlib.sha256(data).hexdigest()!=rec['sha256']:fail.append((rec['path'],'size or SHA-256 mismatch'))
if fail:
 for row in fail:print('FAIL',*row)
 sys.exit(1)
print('PASS:',len(manifest['files']),'v39 files match recorded byte lengths and SHA-256 hashes.')
print('This checks file integrity, not independent archival availability or mathematical correctness.')
