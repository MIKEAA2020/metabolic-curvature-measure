from pathlib import Path
import hashlib
import re
import sys

root = Path(__file__).parent
source = root / 'journal_manuscript_v37_audit_implemented.tex'
tex = source.read_text()
missing = []
inputs = []

# Resolve all local graphic inputs using the manuscript's declared graphicspath.
paths_line = next((line for line in tex.splitlines() if r'\graphicspath' in line), '')
graphic_dirs = [root / p for p in re.findall(r'\{([^{}]*)\}', paths_line)] or [root]
for name in re.findall(r'\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}', tex):
    candidates = []
    for directory in graphic_dirs:
        candidate = directory / name
        candidates.extend([candidate] if candidate.suffix else [candidate.with_suffix(ext) for ext in ('.pdf', '.png', '.jpg', '.jpeg')])
    found = next((p.resolve() for p in candidates if p.is_file()), None)
    if found is None:
        missing.append(f'graphic: {name}')
    elif found not in inputs:
        inputs.append(found)

# Resolve direct TeX inputs and bibliography inputs.
for command in ('input', 'include', 'bibliography'):
    for name in re.findall(rf'\\{command}\{{([^}}]+)\}}', tex):
        for part in name.split(','):
            part = part.strip()
            candidate = root / part
            if command == 'bibliography' and not candidate.suffix:
                candidate = candidate.with_suffix('.bib')
            elif command in ('input', 'include') and not candidate.suffix:
                candidate = candidate.with_suffix('.tex')
            if not candidate.is_file():
                missing.append(f'{command}: {candidate.relative_to(root)}')
            elif candidate.resolve() not in inputs:
                inputs.append(candidate.resolve())

# The manuscript inputs its reference list directly; verify citation keys against bibitems.
ref_files = [p for p in inputs if p.suffix == '.tex' and p != source.resolve()]
if ref_files:
    bibtext = '\n'.join(p.read_text() for p in ref_files)
    cites = set()
    for match in re.finditer(r'\\cite[a-zA-Z*]*\s*(?:\[[^]]*\]\s*){0,2}\{([^}]*)\}', tex):
        cites.update(k.strip() for k in match.group(1).split(','))
    keys = set(re.findall(r'\\bibitem(?:\[[^]]*\])?\{([^}]+)\}', bibtext))
    if cites - keys:
        missing.append('citation keys without bibitems: ' + ', '.join(sorted(cites - keys)))
else:
    missing.append('no local reference-list TeX input found')

if missing:
    print('FAIL: missing build dependencies')
    for item in missing:
        print(' -', item)
    sys.exit(1)

manifest = root / 'V37_BUILD_INPUTS_SHA256.txt'
lines = []
for p in [source.resolve(), *sorted(inputs, key=lambda x: str(x))]:
    digest = hashlib.sha256(p.read_bytes()).hexdigest()
    lines.append(f'{digest}  {p.relative_to(root.resolve())}')
manifest.write_text('\n'.join(lines) + '\n')
print(f'PASS: {len(inputs)} local input files resolved; citation keys covered.')
for p in inputs:
    print(' -', p.relative_to(root.resolve()))
print('Wrote', manifest.name)
