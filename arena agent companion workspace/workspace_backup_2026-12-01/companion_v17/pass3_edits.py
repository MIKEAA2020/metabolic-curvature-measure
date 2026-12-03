from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text()
s=s.replace('the holonomy of a sequence of loops is path-independent up to\nhomotopy, and the path-ordering in the parallel-transport exponential\ncollapses to ordinary commutative multiplication.', 'the order of the corresponding holonomy factors does not matter, and\nthe path-ordering in the parallel-transport exponential collapses.\nThis does not imply homotopy invariance: nonzero curvature can make\ncontractible loops with different enclosed areas have different holonomy.')
s=s.replace('If the cost functional depends only on the\nconformal class of $g^F$ and is invariant under positive rescalings of\northonormal frames, its stabilizer contains $\\CO(r)$; if scale is\nfixed, the stabilizer reduces to $SO(r)$ or $O(r)$.', 'The conformal frame bundle has $\\CO(r)$ as its structure group;\nthis does not by itself imply that a chosen cost functional is invariant\nunder every such transformation. A cost stabilizer contains $\\CO(r)$\nonly if the functional is invariant under all of its transformations.\nFixing scale reduces the frame structure group to $SO(r)$ in the\noriented case (or $O(r)$ without orientation).')
s=s.replace('To ensure the framework provides concrete, falsifiable empirical\nutility rather than mere mathematical formalism, we establish a\nseven-level testing hierarchy: each claim makes a specific,\nquantitative prediction, and failure at any level refutes that\ncomponent of the model. The claims are ordered by cost and\ndecisiveness, so that the cheapest decisive test comes first.', 'We propose seven quantitative model checks, with an intended\nordering by cost and potential informativeness. A failed prediction\ncounts against its specified model and experimental assumptions;\nlogical dependence among the seven checks is not established merely\nby this ordering.')
s=s.replace('The viability-weighted curvature $\\kk$ of\nDefinition~\\ref{def:kv} generates\na seven-claim falsification\nhierarchy on the abelian $n=3$ prototype. Each claim is a\nspecific quantitative prediction; failure of any prediction refutes\nthe corresponding level of the hierarchy.', 'The following proposed tests mix geometric predictions and stipulated\noperational models. Their relation to the viability-weighted curvature\n$\\kk$ of Definition~\\ref{def:kv} must be established for each test;\nit is not inferred from the shared notation.')
s=s.replace('\\item[\\textbf{B.}] (Orientation reversal amplitude) The holonomy\n$H(a)=\\pi a^2$ reverses orientation when $|H|>\\pi$, i.e.\\ at\n$a_{\\mathrm{rev}}=1$.', '\\item[\\textbf{B.}] (Half-turn threshold) In the unit-curvature\nprototype the unwrapped rotation angle is $H(a)=\\pi a^2$; a first\nhalf-turn occurs at $a=1$. A rotation through $\\pi$ sends a direction\nto its opposite, but does not reverse frame orientation: every element\nof $SO(2)$ has determinant $+1$. Beyond $\\pi$ the principal angle\nis folded modulo $2\\pi$, so an unwrapped angle must be specified.')
s=s.replace('The hierarchy is cumulative: failure at level $k$ renders the\nsubsequent levels operationally meaningless but does not refute the\nunderlying categorical construction (Theorem~\\ref{thm:composition}).', 'These tests are not proved logically cumulative. Failure of one\nneed not make independently specified subsequent tests meaningless,\nnor does it automatically refute an unrelated categorical result.')
s=s.replace('foundational tests should precede expensive derivative tests. If F or G\nfails, the derivative tests are unnecessary.', 'foundational tests may precede expensive derivative tests. Whether a\nfailure invalidates another test depends on its explicitly stated\nassumptions; F and G are not established as universal prerequisites.')
a=s.index('The falsification hierarchy of Definition~\\ref{def:hierarchy} is',s.index('\\section{Empirical Verdicts'));b=s.index('\\subsection{Claim F:',a)
s=s[:a]+r'''Definition~\ref{def:hierarchy} proposes tests of several distinct
models. The historical calculations below are reported numerical
outputs; a finite computation can challenge a specified prediction
but does not automatically verify a theorem or provide experimental
validation. Except where an independent reproduction is identified,
we have not rerun the archived batteries. The exact Brownian-area and
selected synthetic fixed-point results are mathematical statements
under their own hypotheses; the semantic unification object remains
open. Data Availability records the scope and provenance of artifacts.

'''+s[b:]
s=s.replace('Direct numerical simulation with the standard $\\so(3)$ generators', 'Historical reported numerical simulation with the standard $\\so(3)$ generators')
s=s.replace('The verdict of Claim~F is positive: the commuting and\nnon-commuting control families are separated by fourteen orders of\nmagnitude in signature size ($7.82\\times 10^{-16}$ versus\n$0.1522$).', 'These are historical outputs, not independently reproduced here. The\nfirst value is an agreement residual and the second a matrix\ncommutator magnitude; their ratio is not a comparison of identical\nobservables. Moreover distinct axes need not give a nonzero\ncommutator at every angle; see Proposition~\\ref{prop:exact-so3-comm}.')
s=s.replace('Center: distinct-plane rotations (non-commuting); the non-abelian\nsignature scales with the product of the angles as predicted\n($\\sqrt{2}\\,ab$). Right: small-angle regime; the measured\ncommutator magnitude matches the predicted linear scaling.', 'Center: distinct-plane rotations; the dashed $\\sqrt{2}ab$ line is\na small-angle approximation, not a global law (the plotted points\nvisibly depart from it). Right: the reported small-angle regime.\nThe historical trials have not been independently rerun.')
s=s.replace('same-axis\nrotations commute (machine precision), distinct-plane rotations do not\n(nonzero non-abelian signature).', 'same-axis rotations commute; rotations around distinct axes need not\ncommute, although special angles can commute. The small-angle\nsignature is quantified in Lemma~\\ref{lem:comm}.')
s=s.replace('Claim~B: orientation-reversal amplitude', 'Claim~B: first half-turn amplitude (not a frame-orientation reversal)')
s=s.replace('the medium-mismatch stratum (in-silico essential, Keio\n$N$) shrinks from $217$ to $180$ genes.', 'the historical summary also reports a medium-mismatch count changing\nfrom $217$ to $180$. If that stratum means the same matched genes\nwith unchanged in-silico and Keio labels, these counts cannot both\nbe correct; a change of cohort or definition, or a numerical error,\nrequires reconciliation from the underlying records.')
s=s.replace('The flip is itself\nmedium-induced: under the corrected glucose-only medium', 'The reported flip is sensitive to the medium intervention: under\nthe corrected glucose-only medium')
s=s.replace('This is why\nevery association strengthens without a single essentiality label\nchanging, and why the cross-rebuild sign flip reverses: the\ntrehalose fluxes enter the iML1515 knockout solutions differently\nthan the iJO1366 ones, contaminating the rank comparison itself.', 'These observations are consistent with the reported association\nchanges, but do not by themselves prove a unique causal mechanism\nfor the cross-rebuild sign change. Direct inspection of matched\nfluxes and cohorts is needed.')
# Insert an exact finite-angle result immediately after the existing local lemma proof.
a=s.index('\\label{lem:comm}');b=s.index('\\end{proof}',a)+len('\\end{proof}')
insert=r'''

\begin{proposition}[Exact orthogonal-axis rotation commutator]
\label{prop:exact-so3-comm}
Let $R_1,R_2\in SO(3)$ be rotations through signed angles $a,b$
about orthogonal unit axes. With
$t=\sin^2(a/2)\sin^2(b/2)$,
\[
 \|R_1R_2-R_2R_1\|_F=4\sqrt{2}\,\sqrt{t(1-t)}.
\]
In particular this equals $\sqrt2|ab|+O((|a|+|b|)^3)$ near zero,
but the small-angle expression is not valid globally. The commutator
also vanishes at special finite angles, including when $a$ or $b$
is a multiple of $2\pi$, and when both are odd multiples of $\pi$.
\end{proposition}
\begin{proof}
Represent the rotations by unit quaternions
$q_1=\cos(a/2)+u\sin(a/2)$ and
$q_2=\cos(b/2)+v\sin(b/2)$, where the pure unit quaternions
$u,v$ are orthogonal. Their group commutator
$q=q_1q_2q_1^{-1}q_2^{-1}$ has scalar part $1-2t$ by quaternion
multiplication. Its rotation matrix $Q$ therefore has
$\operatorname{tr}Q=4(1-2t)^2-1$. Orthogonal invariance of the
Frobenius norm gives
$\|R_1R_2-R_2R_1\|_F^2=\|Q-I\|_F^2=6-2\operatorname{tr}Q
=32t(1-t)$, proving the formula. Taylor expansion gives the local
term, and the zero cases follow from $t\in[0,1]$.
\end{proof}
'''
s=s[:b]+insert+s[b:]
p.write_text(s)
