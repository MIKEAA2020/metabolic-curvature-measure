from pathlib import Path
from collections import Counter
import re
import sys

src = Path(__file__).with_name('journal_manuscript_v37_audit_integrated.tex')
s = src.read_text()
crosswalk = src.with_name('V37_ACTIVE_CLAIM_ARTIFACT_CROSSWALK.md').read_text()
normalized_s = ' '.join(s.split())
artifact_text = s.replace(r'\_', '_')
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
    'general-dimensional dual-face proof': r'\overline{\mathcal D}^{*}(\theta_v)' in s and r'\mathcal L^p' in s,
    'periodic reconstruction proof present': 'Quadratic exactness by periodicity' in s and 'Counting each quotient facet orbit once' in s,
    'value-flux residual decomposition present': r'D^2\Phi=\sum_r c_rD^2v_r^*+D^2e' in s,
    'observation and affine-score propositions present': all(x in s for x in ('prop:affine-score-reduction', 'prop:triangular-observation', 'prop:line-integrated-tv')),
    'M1 12-plus-1 run inventory': 'thirteen sweep records: twelve on the' in s and 'plus a separate iJO1366 glucose replication' in s,
    'M1 iJO1366 single support transition aligned to two stencil labels': all(x in normalized_s for x in ('between samples 114 and 115, gaining 19 reactions', 'indices $114$ and $115$', 'full binding mask has no adjacent-sample transition at either support threshold', 'not two independent chamber events or path corners')),
    'M1 thresholded event labels not presented as basis certificates': 'not certificates of LP-basis changes' in normalized_s and 'does not certify the LP basis over the full interval' in normalized_s,
    'M1 E32 slope-jump atoms distinguished from support stencils': 'finite-grid flux-slope-jump atoms, distinct from the support/bound-mask stencil labels' in normalized_s and 'neither diagnostic certifies an LP-basis or chamber change' in normalized_s,
    'M3 additive-vector null and cutoff scope explicit': all(x in normalized_s for x in ('Q_t(x+y)-Q_t(x)-Q_t(y)', 'At every tested cutoff, all three $Q_t$ terms in the null are recomputed from the deposited single-KO vectors', 'sensitivity diagnostics rather than matched-cutoff residuals', 'all three $Q_t$ terms recomputed at each cutoff', 'correlation with $J_{\\Delta v}$ is $0.789$ at $t=0$', 'not independent-pair inference', 'vector nonadditivity')),
    'M3 external cutoff and alignment audit artifacts mapped': all(x in artifact_text for x in ('verify_m3_additive_null_cutoff_sweep.py', 'M3_ADDITIVE_NULL_CUTOFF_SWEEP_2026-12-07.json', 'IJO1366_GLUCOSE_EVENT_ALIGNMENT_2026-12-07.json', 'M1_M3_EVENT_AND_ADDITIVE_NULL_AUDIT_2026-12-07.md')),
    'eno sampled-D2 event and off-event accounting': 'event-point share of $0.934488$' in normalized_s and 'sum to $1.336375$' in normalized_s and 'not at' in normalized_s and '$10^{-11}$ numerical-noise floor' in normalized_s,
    '440 distinct reaction/event count distinction': '1{,}760$ reaction-by-event entries' in s,
    '435-to-433-to-424 sample flow': '435$ genes with at least one active reaction, $433$ with' in s and '$424$ with nonzero' in s,
    'figure/table provenance map': r'Fig.~\ref{fig:m1}, Tab.~\ref{tab:walls}' in s and r'Tab.~\ref{tab:event-regimes}' in s,
    'major v7/v8/e32 result artifacts mapped': all(x in s for x in (r'Fig.~\ref{fig:v7}', r'Fig.~\ref{fig:v8}', r'Fig.~\ref{fig:e32}', 'v7_path_robustness.json', 'v8_tiebreak_robustness.json', 'e32_event_measure_stabilization.json')),
    'regulon score-join outputs mapped': all(x in s for x in ('v37_regulon_score_join.py', 'V37_REGULON_SCORE_JOIN_AUDIT.json', 'V37_REGULON_SCORE_JOINED_GENES.csv', 'V37_REGULON_SCORE_JOIN_MEMBERSHIPS.csv')),
    'multiplicity table and audit files mapped': all(x in s for x in ('tab:multiplicity', 'v37_multiplicity_audit.py', 'V37_MULTIPLICITY_AUDIT.json', 'V37_MULTIPLICITY_AUDIT.csv')) and 'V37_MULTIPLICITY_AUDIT.csv' in crosswalk,
    'multiplicity family scope and precision caveats stated': 'not preregistered or pooled into one paper-wide family' in normalized_s and 'Rounded manuscript $p$ values; $q$ values approximate' in normalized_s and 'not a complete audit of every manuscript test' in normalized_s,
    'M3 pair-count audit mapped': 'v37_pair_count_adjudication.py' in s and 'V37_PAIR_COUNT_ADJUDICATION.json' in s,
    'M3 66-versus-160 denominators distinguished': 'not restricted to the $66$' in normalized_s and 'all $160$' in normalized_s and 'post-hoc BH $q = 0.3755$' in normalized_s,
    'M1 Eno threshold sensitivity covered': 'event designation is nevertheless threshold-sensitive' in normalized_s and 'labels are non-nested' in normalized_s,
    'M3D response aggregation limits stated': 'mean-, median-, and RMS-absolute response alternatives' in normalized_s and 'post hoc construction sensitivities' in normalized_s and 'not independent validation' in normalized_s,
    'no independent proof audit claimed': 'not an independent proof audit' in crosswalk,
    '372-check status qualified': 'has not been run against one' in s and 'does not claim that every manuscript number' in s,
    'conjectures explicitly distinguished': 'Conserved branch localization' in s and 'Metabolite-mediated restoration memory' in s,
    'no unsupported universal v37 check claim': 're-derives every manuscript number from the deposited artifacts' not in s,
    'active branch boundary accurately stated': r'audit\_package/v37\_release/' in s and 'absent from this active branch' in s and 'not part of the two-paper package' in s,
    'M1 caption describes sampled panels': '12 runs with' in s and 'Fraction of the summed sampled $D_2$' in normalized_s and 'Rank AUC' in s,
    'M1 eno block and total are distinguished': 'sum to $1.336375$ in sampled $D_2$' in normalized_s and 'off-event total $1.336379$' in normalized_s,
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
