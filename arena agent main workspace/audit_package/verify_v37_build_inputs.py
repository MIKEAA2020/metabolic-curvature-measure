from pathlib import Path
import hashlib
import re
import sys

root = Path(__file__).resolve().parent
source = root / 'journal_manuscript_v37_audit_implemented.tex'
manifest = root / 'V37_BUILD_INPUTS_SHA256.txt'


def strip_tex_comments(text):
    """Remove unescaped TeX comments before looking for build commands."""
    uncommented = []
    for line in text.splitlines():
        cut = len(line)
        for i, char in enumerate(line):
            if char != '%':
                continue
            backslashes = 0
            j = i - 1
            while j >= 0 and line[j] == '\\':
                backslashes += 1
                j -= 1
            if backslashes % 2 == 0:
                cut = i
                break
        uncommented.append(line[:cut])
    return '\n'.join(uncommented)


def find_repository_root(start):
    """Return the nearest enclosing Git worktree root, or the package root."""
    for candidate in (start, *start.parents):
        if (candidate / '.git').exists():
            return candidate
    return start


def relative_to_repository(path, repository_root):
    try:
        return path.relative_to(repository_root).as_posix()
    except ValueError:
        raise ValueError(f'input is outside the repository: {path}')


if not source.is_file():
    sys.exit(f'FAIL: manuscript source not found: {source}')

tex = strip_tex_comments(source.read_text(encoding='utf-8'))
missing = []
inputs = []

# Resolve graphics using the last active \\graphicspath command. TeX comments
# are removed first so revision-history comments cannot shadow the real path.
graphicspath_pattern = re.compile(
    r'\\graphicspath\s*\{((?:\s*\{[^{}]*\}\s*)+)\}', re.DOTALL
)
graphicspaths = list(graphicspath_pattern.finditer(tex))
if graphicspaths:
    graphic_dirs = [
        (root / p.strip()).resolve()
        for p in re.findall(r'\{([^{}]*)\}', graphicspaths[-1].group(1))
    ]
else:
    graphic_dirs = [root]

for name in re.findall(r'\\includegraphics(?:\[[^]]*\])?\s*\{([^}]+)\}', tex):
    candidates = []
    for directory in graphic_dirs:
        candidate = directory / name.strip()
        if candidate.suffix:
            candidates.append(candidate)
        else:
            candidates.extend(
                candidate.with_suffix(ext)
                for ext in ('.pdf', '.png', '.jpg', '.jpeg')
            )
    found = next((p.resolve() for p in candidates if p.is_file()), None)
    if found is None:
        missing.append(f'graphic: {name.strip()}')
    elif found not in inputs:
        inputs.append(found)

# Resolve direct TeX inputs and bibliography inputs in the manuscript source.
for command in ('input', 'include', 'bibliography'):
    pattern = re.compile(rf'\\{command}\s*\{{([^}}]+)\}}')
    for name in pattern.findall(tex):
        for part in name.split(','):
            part = part.strip()
            candidate = root / part
            if command == 'bibliography' and not candidate.suffix:
                candidate = candidate.with_suffix('.bib')
            elif command in ('input', 'include') and not candidate.suffix:
                candidate = candidate.with_suffix('.tex')
            if not candidate.is_file():
                missing.append(f'{command}: {candidate}')
            elif candidate.resolve() not in inputs:
                inputs.append(candidate.resolve())

# The manuscript inputs its reference list directly; verify citation keys
# against bibitems in the resolved local TeX input(s).
ref_files = [p for p in inputs if p.suffix == '.tex' and p != source.resolve()]
if ref_files:
    bibtext = '\n'.join(p.read_text(encoding='utf-8') for p in ref_files)
    cites = set()
    citation_pattern = re.compile(
        r'\\cite[a-zA-Z*]*\s*(?:\[[^]]*\]\s*){0,2}\{([^}]*)\}'
    )
    for match in citation_pattern.finditer(tex):
        cites.update(k.strip() for k in match.group(1).split(','))
    keys = set(re.findall(r'\\bibitem(?:\[[^]]*\])?\{([^}]+)\}', bibtext))
    if cites - keys:
        missing.append('citation keys without bibitems: ' + ', '.join(sorted(cites - keys)))
else:
    missing.append('no local reference-list TeX input found')

repository_root = find_repository_root(root)
try:
    # Validate repository-relative manifest paths before writing anything.
    relative_to_repository(source.resolve(), repository_root)
    for path in inputs:
        relative_to_repository(path, repository_root)
except ValueError as error:
    missing.append(str(error))

if missing:
    print('FAIL: missing build dependencies')
    for item in missing:
        print(' -', item)
    sys.exit(1)

lines = []
for path in [source.resolve(), *sorted(inputs, key=lambda p: relative_to_repository(p, repository_root))]:
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    lines.append(f'{digest}  {relative_to_repository(path, repository_root)}')
manifest.write_text('\n'.join(lines) + '\n', encoding='utf-8')
print(f'PASS: {len(inputs)} local input files resolved; citation keys covered.')
for path in inputs:
    print(' -', relative_to_repository(path, repository_root))
print('Wrote', manifest.relative_to(repository_root))
