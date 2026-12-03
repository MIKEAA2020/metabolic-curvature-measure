from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text()
s=s.replace('triangle is topologically distinct from the rectangle: $3$ vertices and\n$3$ edges instead of $4$ and $4$;', 'triangle is geometrically distinct from the rectangle: it has three\nvertices and edges rather than four, but both are simple closed curves;')
s=s.replace('To further validate geometry-independence, the $SO(3)$\nverification is repeated on three additional loop geometries that are geometrically distinct', 'The historical $SO(3)$ calculation also reports three further\nloop shapes, geometrically distinct')
s=s.replace('$G_C = CO(3)\n= \\mathbb{R}_+ \\ltimes SO(3)$', '$G_C = CO(3)\n= \\mathbb{R}_+ \\times SO(3)$')
a=s.index('\\begin{proposition}[Stress-test verdicts]');b=s.index('\\begin{figure}[htbp]',a)
s=s[:a]+r'''\begin{remark}[Historical finite-grid stress outputs]\label{prop:stress}
The deposited figure reports $200$ seeds per cell under the stipulated
operational fatigue model, not a physical safety experiment. It shows
$1.00$ at $(\mathrm{df},\sigma_\eta)=(3,0.01)$. Its rounded heatmap
also shows approximately $0.94$ at $(2,0.02)$ and $0.96$ at
$(3,0.02)$. Therefore the earlier assertion of at least $0.985$ for
all sampled $\mathrm{df}\ge2$, $\sigma_\eta\le0.02$ is incompatible
with the plotted values; changing only the definition of ``robust''
does not repair it. The original raw simulation and rounding have not
been independently rerun in this revision. Neither the plotted grid
nor the finite number of seeds establishes a continuous transition,
a uniform region, or a deterministic safety guarantee.

At the operating point, the historical model uses
$\mu_F=a\kappa_{\rm op}(a)+C_{\rm fat}a^{3/2}\approx0.0352$ with
$a=0.3$, $\kappa_{\rm op}(a)=a^2$ and $C_{\rm fat}=0.05$. This is a
stipulated deterministic model increment. The corresponding
first-chaos standard deviation in the separate Brownian model is not
a bound on realizations or a derived deterministic drift. The
Cantelli bound of Proposition~\ref{prop:fatigue-probability} requires
finite variance and cannot be applied to Student--$t$ cases with
$\mathrm{df}\le2$ without additional truncation or a different bound.
\end{remark}

'''+s[b:]
s=s.replace('cell. (a)~Fraction of seeds for which Claim~D\'s relative error is\nbelow $15\\%$; the robust region ($f_{\\mathrm{conf}}\\geq0.95$)\ncovers the operating scale $\\sigma_\\eta=0.01$ across all\n$\\mathrm{df}\\geq2$.', 'cell, as shown in the historical image (not independently rerun).\n(a)~Fraction of seeds for which Claim~D\'s relative error is below\n$15\\%$; image labels refer only to the sampled grid. Its entries at\n$(2,0.02)$ and $(3,0.02)$ contradict the earlier $0.985$ lower\nbound; see Remark~\\ref{prop:stress}.')
s=s.replace('these curves track within\na relative error of at most $5\\%$.', 'the plotted curves are close on this finite sample.')
s=s.replace('The analytic bounds of Lemma~\\ref{lem:lip-per-optic} are verified\nnumerically by Monte-Carlo estimation', 'The historical numerical comparison samples pairwise quotients to\ncheck consistency with Lemma~\\ref{lem:lip-per-optic}; it does not\nprove a global upper bound. It estimates')
s=s.replace('confirming the unconditional Banach contraction of\nTheorem~\\ref{thm:unconditional-banach} throughout the dimensional\nrange.', 'which is a sampled lower estimate of the actual maximal quotient,\nnot a certification of the global product bound. The analytic proof\nof Theorem~\\ref{thm:unconditional-banach} supplies that bound for\nits specified model.')
a=s.index('\\begin{proposition}[Base contraction]');b=s.index('\\begin{proposition}[Dimensional robustness of the contraction]',a)
s=s[:a]+r'''\begin{remark}[Historical base and expansion-control fits]
\label{prop:titer-base}\label{prop:titer-control}
The deposited base summary reports 40-step Hausdorff-distance tail
fits for 20 configurations and a separate eight-configuration
expansion control. In the control, the reported fitted factors are
$0.5182$ at $\lambda=0.5$ and $0.7075$ at $\lambda=0.7$. These are
finite-run statistics, not by themselves global Lipschitz constants
or a proof of asymptotic convergence. They do not establish that the
actual RPSI optic was realized or that a projection rescued an otherwise
noncontractive semantic system. The selected analytic model is treated
separately in Theorem~\ref{thm:unconditional-banach}; reconciling the
historical implementations and factors with its bound remains open.
For a uniform expansion $1.15 I_d$, the determinant is $1.15^d$,
not $1.15$ unless $d=1$; a rank-one expansion is a different map.
\end{remark}

'''+s[b:]
s=s.replace('\\begin{proposition}[Dimensional robustness of the contraction]', '\\begin{proposition}[Historical dimensional sweep outputs]')
s=s.replace('starting sets $\\times5$ Bregman strengths). The contraction\n$q<1$ is preserved in every configuration; no non-contractive\nverdict is observed.', 'starting sets $\\times5$ regularization settings). The historical\nreport records fitted $q<1$ in every configuration; these are not\ncertificates that the underlying maps are contractions.')
s=s.replace('Left: canonical $T$ (all seven optics contractive). Right: control\n$T$ with the RPSI optic $f_2$ replaced by an expansion. Log--log\nplot', 'Left: historical canonical labeled model. Right: historical\nexpansion control; neither panel constructs the semantic RPSI optic.\nThe image\'s ``Bregman rescue\'\' label is not established by this plot.\nSemilog plot')
s=s.replace('$n$. All $20$ canonical and all $8$ control configurations show\ngeometric decrease; the fits at $\\lambda\\in\\{0.5,0.7\\}$ have\n$R^{2}=1.0000$ with $q\\in[0.51,0.71]$.', '$n$. The listed fits describe the plotted finite runs; they do not\nprove global Lipschitz contraction or identify the semantic maps.')
s=s.replace('$\\times5$ Bregman strengths). All $225$ configurations are\ncontractive ($q<1$). The $d{=}10$ and $d{=}20$ rows confirm that\nthe regularized contraction persists into the high-dimensional\nregime.', '$\\times5$ reported regularization settings). The reported $q<1$\nvalues are tail fits, not proofs of global contraction; the $d=10$\nand $d=20$ rows concern only those sampled dimensions and maps.')
s=s.replace('versus iteration $n$ for $15$ configurations. All $150$\nconfigurations are contractive ($q<1$); the rotated profile\nproduces the same number of degraded tail fits as the\naxis-aligned profile, so rotating the expansion direction does not\nbreak the regularized contraction.', 'versus iteration $n$ for $15$ configurations. The historical\nsummary reports $q<1$ as a fitted factor for the $150$ cases; it\ndoes not establish contraction for the rotated maps.')
a=s.index('\\item \\emph{Sharpening the contraction bound.}');b=s.index('\\item \\emph{The ratio-form domination',a)
s=s[:a]+r'''\item \emph{Sharpening and tracing contraction bounds.} The analytic
$0.698$ bound applies to the specified synthetic maps. Historical
finite-tail fits are not global Lipschitz estimates, and some reported
factors exceed $0.698$. Audit the source implementations and each
expansion profile, and derive bounds for the actual realized
forward-and-backward maps rather than inferring them from sampled
trajectories.
'''+s[b:]
p.write_text(s)
