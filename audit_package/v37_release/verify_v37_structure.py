from pathlib import Path
from collections import Counter
import re
import sys

src = Path(__file__).with_name('journal_manuscript_v37_audit_implemented.tex')
s = src.read_text()
begins = Counter(re.findall(r'\\begin\{([^}]+)\}', s))
ends = Counter(re.findall(r'\\end\{([^}]+)\}', s))
labels = re.findall(r'\\label\{([^}]+)\}', s)
refs = re.findall(r'\\(?:ref|eqref|autoref)\{([^}]+)\}', s)
balance = 0
minimum = 0
for line in s.splitlines():
    line = re.sub(r'(?<!\\)%.*', '', line).replace(r'\{', '').replace(r'\}', '')
    balance += line.count('{') - line.count('}')
    minimum = min(minimum, balance)

checks = {
    'all environments paired': all(begins[x] == ends[x] for x in set(begins) | set(ends)),
    'labels unique': len(labels) == len(set(labels)),
    'all internal references resolve': not (set(refs) - set(labels)),
    'brace balance': balance == 0 and minimum >= 0,
    'general-dimensional Hessian statement': 'on a $p$-dimensional parameter' in s,
    'general-dimensional dual-face proof': r'\mathcal L^p(\mathcal T(\mathcal D^*(\theta_v)))' in s,
    'M1 12-plus-1 run inventory': 'thirteen sweep records: twelve on the' in s and 'plus a separate iJO1366 glucose replication' in s,
    'eno event and off-event accounting': 'event-point mass fraction of $0.934488$' in s and 'sum to $1.336375$' in s,
    '440 distinct reaction/event count distinction': '1{,}760$ reaction-by-event entries' in s,
    '435-to-433-to-424 sample flow': '435$ genes with at least one active reaction, $433$ with' in s and '$424$ with nonzero' in s,
    'concise data/code availability statement': 'Data and Code Availability' in s and 'a16968bd3b7818e7f864707bbab2de8e09237434' in s,
    'no project-status or release-gate prose in article': all(x not in s for x in ('372-check numerical suite', 'has not been run against one frozen', 'claim-group crosswalk has been started', 'Before submission, complete the v37 number-to-artifact crosswalk')),
    'no obsolete Zenodo DOI presented as this revision': '22941018' not in s,
    'reader-facing artifact map and reproducibility status removed': r'\subsection{Analysis-to-artifact map}' not in s and r'\subsection{Reproducibility}' not in s,
    'conjectures explicitly distinguished': 'Conserved branch localization' in s and 'Metabolite-mediated restoration memory' in s,
}
for name, ok in checks.items():
    print(f'{"PASS" if ok else "FAIL"}: {name}')
if any(begins[x] != ends[x] for x in set(begins) | set(ends)):
    print('environment mismatches:', [(x, begins[x], ends[x]) for x in sorted(set(begins) | set(ends)) if begins[x] != ends[x]])
if len(labels) != len(set(labels)):
    print('duplicate labels:', [x for x, n in Counter(labels).items() if n > 1])
if set(refs) - set(labels):
    print('undefined references:', sorted(set(refs) - set(labels)))
print(f'Labels: {len(labels)}; brace balance: {balance}; minimum: {minimum}')
sys.exit(0 if all(checks.values()) else 1)
