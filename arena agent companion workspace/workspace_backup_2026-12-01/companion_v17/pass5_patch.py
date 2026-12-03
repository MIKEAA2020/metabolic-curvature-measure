from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text()
s=s.replace('ammonium $-2.5$ & $+0.079$ & $+0.915$', 'ammonium $-2.5$ & $-0.122$ & $+0.915$')
s=s.replace('glutamate $-10$ & $-0.122$ & $+0.872$', 'glutamate $-10$ & $+0.213$ & $+0.872$')
s=s.replace('axes in both models ($r\\ge+0.843$, held-out AUC $\\ge0.979$)', 'sampled supply-axis rows in both models ($r\\ge+0.800$, held-out AUC $\\ge0.979$)')
s=s.replace('canonical-selection statistics across the six axes. Five features matter. First, canonical selection\nsharpens even the unique-optimum levels:', 'canonical-selection statistics across the six axes. Five features matter. First, the reported canonical selection\nchanges the baseline and limited-level correlations:')
s=s.replace('unique, the plain reading is already well posed (iML1515: plain', 'carbon-flux widths were reported small, the plain and selected\nreadings can nevertheless differ (iML1515: plain')
s=s.replace('its wild-type optima are unique (widths $0.0$),', 'its reported wild-type phosphoglucose-isomerase widths are $0.0$\n(which does not establish uniqueness of the full flux vector),')
s=s.replace('The association is the\ninvariant object under canonical selection on all five supply\naxes in both models', 'The reported association remains positive under selected pFBA\nsolutions across the sampled supply-axis rows in both models')
s=s.replace('Under canonical selection the\nassociation is the invariant object at every level of every axis ---\nincluding across the anaerobic regime switch, where the plain\nreading collapses ($+0.258 \\to +0.949$) and only the labels\nre-stratify.', 'These are reported finite-condition results, not a constant or\nproved invariant association. In the anaerobic row the reported\nplain and selected correlations are $+0.258$ and $+0.949$; the\nselected result also depends on solver and tie-breaking choices.')
s=s.replace('canonical vertex selection at every level, the oxygen re-run and the', 'pFBA selection at every level, the oxygen re-run and the')
s=s.replace('Canonical vertex selection --- parsimonious\nFBA for the wild type and every knockout, the objective preserved\nexactly (verified per level) and labels therefore unchanged by\nconstruction --- is the declared selection rule under which the\nstatistic is well posed.', 'The historical selection uses parsimonious FBA for wild type and\nevery knockout, with objective preservation and label agreement\nreported at the recorded numerical tolerances. The parsimony optimum\ncan itself have multiple flux vectors; specifying pFBA alone need not\nuniquely determine the statistic. A fixed tie-break and numerical\nuniqueness checks are separate requirements.')
s=s.replace('unique) selects a unique vertex by construction, so the returned\ncanonical vertex becomes a property of the declared protocol rather\nthan of the solver\'s path.', 'unique under suitable nondegeneracy assumptions) defines a\nthird-stage optimization. A fixed seed alone does not certify its\nunique optimum; numerical tolerances can leave near-ties and\nsolver-dependent outputs. Proposition~\\ref{prop:lex-generic} gives\nthe ideal exact-arithmetic generic case.')
s=s.replace('only a declared rule makes the\nstatistic well posed.', 'a declared rule plus uniqueness and numerical-stability guarantees\nwould make the selected statistic well defined.')
s=s.replace('the curvature--phenotype association is the invariant object\n(held-out AUC $\\ge 0.97$ throughout, rising to $0.9999$ under\nmoderate limitation).', 'the reported within-model association remains strong in these\nsampled cases (held-out AUC $\\ge 0.97$, rising to $0.9999$ under\nmoderate limitation); this does not establish an invariant or\nexternal phenotype prediction.')
s=s.replace('labels invariant\nunder any perturbation that preserves the growth regime;\nassociation invariant to within a graceful degradation beyond it.', 'the reported labels agree at the sampled supply levels, while\nassociation statistics vary; extension beyond those conditions\nrequires independent testing.')
s=s.replace('side the labels are unconditionally invariant: a $76\\%$ reduction', 'side the reported labels agree at the sampled levels: a $76\\%$ reduction')
s=s.replace('biology; under canonical selection the association is the invariant\nobject on all three axes (AUC $\\ge 0.979$; strengthened at the\nbaseline).', 'biology. Under selected pFBA outputs the reported association\nremains positive on these sampled conditions (AUC $\\ge0.979$);\nthis is not a proof of invariance or unique causation.')
s=s.replace('therefore threefold: essentiality labels invariant under any supply\nperturbation that preserves the growth regime, on all three axes;\nre-stratification confined to the rewired module at a regime\nswitch; and the association invariant under canonical selection,\nwith plain-FBA association readings reported only where the optimum\nis unique (carbon- or oxygen-limited).', 'limited to these sampled conditions: label changes and selected\nassociation statistics are reported for the tested regimes. Neither\ninvariance under arbitrary supply perturbations nor full-flux\nuniqueness follows from this sweep.')
s=s.replace('essentiality labels invariant\nunder any supply perturbation that preserves the growth regime, on\nall five axes (iron: Proposition~\\ref{prop:keio-iron}); re-stratification confined to the rewired module at\na regime switch or source substitution; the association invariant\nunder canonical selection at every level of every axis (and across\nthe anaerobic switch itself); and plain-FBA readings meaningful\nonly where the optimum is unique (carbon- or oxygen-limited).', 'label agreement at the tested supply levels on five axes (iron:\nProposition~\\ref{prop:keio-iron}) and the reported re-stratification\nand association statistics for the sampled regime switches. These\nfinite sweeps do not prove arbitrary-medium invariance, full-flux\nuniqueness or uniquely selected pFBA solutions.')
s=s.replace('AUC/MCC the held-out $70/30$ logistic).', 'AUC/MCC the held-out $70/30$ logistic on in-silico labels;\n$r$ uses $\\ln(1+\\kappa^{\\mathrm{flux}}_V)$ rather than an\nunqualified logarithm).')
anchor='\\begin{remark}[Matched-record reconciliation and the logarithmic floor]'
pos=s.index(anchor)
addition=r'''\begin{remark}[Preprocessing and split conventions across benchmark arms]
\label{rem:keio-transform-dictionary}
The pinned E12 scripts use $\ln(1+\kappa_V^{\rm flux})$ for
Pearson correlation with biomass loss and the transitive logistic
classifier, and raw $\kappa_V^{\rm flux}$ for the reported Spearman
rank statistic. They use a stratified $70/30$ split with seed $42$
and an unbalanced logistic fit. The pinned E15 and E16 direct scripts
instead use $\log_{10}\max(1,\kappa_V^{\rm flux})$, a stratified
$70/30$ split with seed $20260830$, and class-balanced logistic
regression. Thus the manuscript's shorthand $\log\kappa$ is not a
single shared transform; the numerical results must be read using
these conventions. The nitrogen and oxygen probe scripts follow the
same transitive/direct distinction; the phosphate, iron and maintenance
scripts import the nitrogen calibration functions. Numerical inputs,
units, floors, split, solver and selection protocol all matter.

An independent calculation from the pinned E12 CSVs reproduces the
reported $r=0.3695,0.6034$ and held-out confusion matrices
$(307,17,21,66)$ and $(318,6,10,77)$ for the two media. The E16
matched CSVs contain $1{,}331$ identical b-numbers, including six
unknown Keio calls, and have no recorded call or model-label changes
across media; their $1{,}325$ binary records reproduce the full-set
AUCs $0.4278$ and $0.8128$. For corrected-medium E16 the latter is a
full-cohort score, not the held-out AUC, which is $0.7112$ for the
pinned split and model. The historical E16 fit has negative slope,
so its held-out probability AUC uses the fitted reversed ranking;
that $0.5588$ is not the raw-score full-set AUC $0.4278$. These are
checks of deposited derived rows, not a fresh FBA simulation, an
independent external cohort, or a re-extraction of the raw Keio data.
\end{remark}

'''
s=s[:pos]+addition+s[pos:]
# Insert rigorous exact-model lexicographic result before reported numerical tie-break.
pos=s.index('\\paragraph{The deterministic tie-break.}')
lemma=r'''\begin{proposition}[Generic exact linear tie-break on a bounded face]
\label{prop:lex-generic}
Let $P\subset\mathbb R^d$ be a nonempty bounded polytope representing
the exact face remaining after the first two optimization stages. If
$w$ is sampled from a distribution absolutely continuous with respect
to Lebesgue measure, then $\min_{v\in P} w^T v$ has a unique
minimizer almost surely. This statement does not certify uniqueness
for a particular fixed realized $w$, nor stability under numerical
solver tolerances or approximate face constraints.
\end{proposition}
\begin{proof}
A bounded polytope has finitely many vertices. For any two distinct
vertices $v_i,v_j$, the weights with $w^T(v_i-v_j)=0$ form a
Lebesgue-null hyperplane. Outside the finite union of such hyperplanes,
all vertex objective values are distinct, so the smallest value is
attained at a single vertex and no other point can minimize. Absolute
continuity gives the almost-sure claim.
\end{proof}

'''
s=s[:pos]+lemma+s[pos:]
p.write_text(s)
