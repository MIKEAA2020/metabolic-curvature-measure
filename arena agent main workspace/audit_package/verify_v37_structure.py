from pathlib import Path
from collections import Counter
import re
import sys

src = Path(__file__).with_name('journal_manuscript_v37_audit_implemented.tex')
s = src.read_text()
normalized_s = ' '.join(s.split())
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
    'eno sampled-D2 event and off-event accounting': 'event-point share of $0.934488$' in s and 'sum to $1.336375$' in s and 'not at' in s and '$10^{-11}$ numerical-noise floor' in s,
    '440 distinct reaction/event count distinction': '1{,}760$ reaction-by-event entries' in s,
    '435-to-433-to-424 sample flow': '435$ genes with at least one active reaction, $433$ with' in s and '$424$ with nonzero' in s,
    'figure/table provenance map': r'Fig.~\ref{fig:m1}, Tab.~\ref{tab:walls}' in s and r'Tab.~\ref{tab:event-regimes}' in s,
    'major v7/v8/e32 result artifacts mapped': all(x in s for x in (r'Fig.~\ref{fig:v7}', r'Fig.~\ref{fig:v8}', r'Fig.~\ref{fig:e32}', 'v7_path_robustness.json', 'v8_tiebreak_robustness.json', 'e32_event_measure_stabilization.json')),
    'regulon output provenance gap disclosed': 'score-join/output crosswalk remains to be frozen' in s and 'v17_frag_anatomy.tex' in s,
    '372-check status qualified': 'has not been run against one' in s and 'does not claim that every manuscript number' in s,
    'conjectures explicitly distinguished': 'Conserved branch localization' in s and 'Metabolite-mediated restoration memory' in s,
    'no unsupported universal v37 check claim': 're-derives every manuscript number from the deposited artifacts' not in s,
    'active branch boundary accurately stated': r'audit\_package/v37\_release/' in s and 'absent from this active branch' in s and 'not part of the two-paper package' in s,
    'M1 caption describes sampled panels': '12 runs with' in s and 'Fraction of the summed sampled $D_2$' in s and 'Rank AUC' in s,
    'M1 eno off-event total is synchronized': 'off-event total $1.336375$' in s and '1.336379' not in s,
    'v5 panel-c statistic and comparator explicit': r'Spearman rank agreement ($\rho_S=+0.932$) between $\kappa^\mu$ and the precursor plain-FBA $\kappa_V$ across the 424 genes' in normalized_s,
    'coupling caption matches the three plotted panels': all(x in s for x in ('400 convex', 'determinant/fan-area identity', 'semiconvexity correction')),
    'V7 empty-arm and validation caveats': 'not estimable (n=0)' in normalized_s and 'not independent-cohort' in s and 'cross-response' in s,
    'PEP expanded on first use': s.index('phosphoenolpyruvate (PEP)') < s.index(r'\paragraph{Other conditions and platforms.}'),
    'platform defined as assay/data technology': "Here ``platform'' means" in s and 'assay/data-generation technology' in s,
    'active claim-to-artifact crosswalk exists': src.with_name('V37_ACTIVE_CLAIM_ARTIFACT_CROSSWALK.md').is_file(),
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
