from pathlib import Path
import re
p=Path('/home/user/audit_package/journal_manuscript_v25_empirical_reconciliation_draft.tex')
s=p.read_text()
# Replace only the v24 leading status block; preserve all historical v22 comments below it.
lines=s.splitlines()
lines[:7]=[
'% =====================================================================',
'% journal_manuscript_v25_empirical_reconciliation_draft.tex',
'% Forked from v24; v22, v23, and v24 remain unchanged.',
'% This pass integrates locked-kappa^mu reanalysis, outcome-source checks,',
'% operon-aware sensitivity, and definite proof/prose corrections.',
'% Not submission-ready: event decomposition, selector certificates,',
'% broader covariate tests, and full LaTeX/numeric verification remain open.',
'% =====================================================================']
s='\n'.join(lines)+'\n'

repls=[]
repls.append((r'''requires the concave class.
''', r'''requires the concave class.
''')) # no-op guard not used
old=r'''It holds in the one-signed regime
      (convex or concave data restricted to one-dimensional parameter
      families), which is the regime of the parametric-LP value function
      and of $\kmu$.'''
new=r'''It holds in the one-signed regime for scalar convex or concave data
      restricted to a one-dimensional interval: the derivative is
      monotone and total variation equals the absolute net slope change.
      This covers one-dimensional restrictions of the parametric-LP value
      function. No corresponding total-variation claim is made for the
      vector-valued selected flux map or the aggregated score $\kmu$.'''
assert old in s
s=s.replace(old,new,1)
old=r'''The parametric-LP value
function is concave, so its one-dimensional restrictions sit in this
regime, as does $\kmu$ along a $C^{1}$ trajectory.'''
new=r'''The parametric-LP value
function is concave, so its one-dimensional restrictions satisfy this
scalar one-signed result. The argument does not extend to the
vector-valued selected flux map or to $\kmu$ along a $C^{1}$ trajectory;
no total-variation convergence theorem for $\kmu$ is asserted here.'''
assert old in s
s=s.replace(old,new,1)

old=r'''At a codimension-two vertex $\theta_v$ of a parametric-LP value function,
the Monge--Amp\`ere atom of $-\Phi$ equals the area of the normal fan, and
the fan is the image of the LP dual optimal face under
$\theta \mapsto U^\top y$:
\[
\det D^2(-\Phi)(\{\theta_v\})
= \bigl|\operatorname{conv}\{\nabla C_i\}\bigr|
= \bigl|\{U^\top y : (\lambda, y) \text{ optimal dual}\}\bigr|.
\]
Machine-verified on a two-parameter max-flow LP (the phenotype phase
plane in miniature): vertex refined to machine precision by exact
triple-tie solve, $\Phi(\theta_v)$ matching the LP value to
$10^{-15}$, fan area $0.235$ vs dual-face enumeration area
$0.235000068$ ($16$ direction LPs over the dual optimal face).'''
new=r'''Let the affine bounds be $u(\theta)=u_0+U\theta$ and
$\ell(\theta)=\ell_0+L\theta$. At a codimension-two vertex
$\theta_v$ of a parametric-LP value function, define the active dual
optimal face $\mathcal D^*(\theta_v)$. The Monge--Amp\`ere atom of
$-\Phi$ equals the area of the normal fan, which is the image of that
face under the dual-gradient map
$\mathcal T(w^+,w^-)=-U^\top w^+ + L^\top w^-$:
\[
\det D^2(-\Phi)(\{\theta_v\})
= \bigl|\operatorname{conv}\{\nabla C_i\}\bigr|
= \bigl|\mathcal T(\mathcal D^*(\theta_v))\bigr|.
\]
For the verified two-parameter max-flow example, $L=0$; the dual-face
image for the superdifferential of $\Phi$ is $U^\top w^+$, and its
reflection gives the subdifferential of $-\Phi$, with the same area.
The exact triple-tie solve, LP value, chamber fan, and 16-direction
optimal-face image agree to the reported numerical tolerance; the
corrected general formula is the one displayed above.'''
assert old in s
s=s.replace(old,new,1)

old=r'''Let $g = -\Phi$, convex piecewise affine
(Proposition~\ref{prop:alex}). The minimum of a linear objective
over the dual polyhedron $\mathcal{D}$ is attained at a vertex, so
$g$ is the maximum of the finitely many affine dual objectives
$C_i(\theta) = -\bigl(u(\theta)^\top w_i^{+} - \ell(\theta)^\top
w_i^{-}\bigr)$ indexed by the basic dual solutions
$(\lambda_i, y_i, w_i^{\pm})$; with the parameters carried into the
upper bounds as $u(\theta) = u_0 + U\theta$, the gradient of the
$i$-th piece is $\nabla C_i = -U^{\top} y_i$ (the bound prices $y_i$
are the sensitivity coefficients of the value function --- Danskin's
theorem \citep{danskin1967}). The pieces active at $\theta_v$ are
exactly those of the basic dual solutions optimal at $\theta_v$, and
the dual optimal face is the face of $\mathcal{D}$ on which the
$\theta_v$-objective attains the optimum, whose vertices are
precisely those basic optimal solutions \citep{ziegler1995,
borrelli2003}.

By the max rule \citep{rockafellar1970},
$\partial g(\theta_v) = \operatorname{conv}\{\nabla C_i : i \text{
active}\}$, the normal fan of $g$ at $\theta_v$; and by the
subdifferential-image formula for the Monge--Amp\`ere measure (proof
of Proposition~\ref{prop:twolayer}(ii); \citealp{gutierrez2001}),
\[
\det D^{2}(-\Phi)(\{\theta_v\}) = \nu_g(\{\theta_v\})
= |\partial g(\theta_v)| = \bigl|\operatorname{conv}\{\nabla
C_i\}\bigr|,
\]
the area of the normal fan: the first identity of the display. For
the second, the linear map $y \mapsto U^{\top}y$ sends the dual
optimal face to the polytope $\operatorname{conv}\{U^{\top}y_i\} =
-\operatorname{conv}\{\nabla C_i\}$ (linear maps commute with
convex hulls), so the two polygons are reflections of each other
through the origin and have equal area:
\[
\bigl|\operatorname{conv}\{\nabla C_i\}\bigr|
= \bigl|\bigl\{U^{\top} y : (\lambda, y) \text{ optimal
dual}\bigr\}\bigr|.
\]
The machine verification enumerates the dual optimal face directly:
vertex refined to machine precision by the exact triple-tie solve,
$\Phi(\theta_v)$ matching the LP value to $10^{-15}$, fan area
$0.235$ against dual-face enumeration area $0.235000068$ over $16$
direction LPs. \qed'''
new=r'''Let $g=-\Phi$, which is convex piecewise affine by
Proposition~\ref{prop:alex}. For a dual-feasible triple
$d=(y,w^+,w^-)$, the negative dual objective is the affine function
\[
C_d(\theta)=-u(\theta)^\top w^+ + \ell(\theta)^\top w^-.
\]
Because the dual feasible set is independent of $\theta$,
$g(\theta)=\max_{d\in\mathcal D}C_d(\theta)$. Its gradient is
\[
\nabla C_d=-U^\top w^+ + L^\top w^-;
\]
the free equality multiplier $y$ does not carry the bound-parameter
dependence. The active dual face $\mathcal D^*(\theta_v)$ consists
of the dual optima at $\theta_v$. By the max rule
\citep{rockafellar1970}, the subdifferential is the convex hull of
the active gradients, equivalently
$\partial g(\theta_v)=\mathcal T(\mathcal D^*(\theta_v))$ for the
linear map $\mathcal T(w^+,w^-)=-U^\top w^+ + L^\top w^-$. The
subdifferential-image formula for the Monge--Amp\`ere measure (proof
of Proposition~\ref{prop:twolayer}(ii); \citealp{gutierrez2001})
therefore gives
\[
\det D^{2}(-\Phi)(\{\theta_v\})=\nu_g(\{\theta_v\})
=|\partial g(\theta_v)|
=|\mathcal T(\mathcal D^*(\theta_v))|,
\]
where the last quantity is two-dimensional Lebesgue measure of the
image polygon. This also handles non-unique dual multipliers: only
their image under the dual-gradient map enters the subdifferential.
For the verified max-flow example the lower bounds are fixed ($L=0$),
so the supergradient image of $\Phi$ is $U^\top w^+$ and the
subgradient image of $-\Phi$ is its reflection. The 16-direction LP
enumeration and chamber-fan area agree to the reported tolerance for
that upper-bound-only example; it does not numerically certify every
general lower/upper-bound parameterization. \qed'''
assert old in s
s=s.replace(old,new,1)

# Replace E25 2x2 conclusion with reanalysed locked-score evidence.
old=r'''Is the association a carbon-depletion artifact, or a platform
artifact? The question has a clean $2 \times 2$ answer: two platforms
crossed with two perturbation classes, executed with the geometric $\kk$ metric
(rank-equivalent to $\kmu$ at $\rho = 0.99998$). Carbon switch on
microarray (M3D glycerol/acetate/proline vs glucose) switch-MAX $r =
+0.196$; stress on microarray (heat shock, acid shock, ciprofloxacin)
MAX $r = +0.298$; carbohydrate-responsive transcript levels: carbon
starvation on RNA-seq (GSE64021 \citep{barrett2013} time course) MAX
$r = +0.191$; heat shock on RNA-seq MAX $r = +0.345$ ($n = 241$--$433$;
permutation $p \le 0.003$). Signed responses flip sign (stress arms
$-0.22$ to $-0.32$): the metric tracks \emph{rerouting magnitude},
not direction, on both platforms and both classes. The association is
thus neither platform-specific nor carbon-class-specific.'''
new=r'''We revisited the platform/class question using the locked $\kmu$
values rather than attaching the older E22 $\kappa_V$ results to the
new score. Recomputed from the deposited gene-level outcome tables,
with M3D and GSE64021 responses independently reconstructed from the
checksummed M3D matrix and checked-in processed RNA-seq tables, the
M3D carbon-switch MAX association is $r=+0.206$ ($n=424$; row-bootstrap
95\% CI $[0.113,0.302]$), and the non-carbon stress MAX association
is $r=+0.311$ ($n=424$; CI $[0.227,0.392]$). In GSE64021, the
four-time-point carbon-starvation MAX is $r=+0.231$ ($n=239$; row
bootstrap CI $[0.105,0.353]$), while heat-shock MAX is $r=+0.362$
($n=239$; CI $[0.244,0.474]$); the phosphorus-starvation MAX is
near zero ($r=+0.054$). The GSE carbon-starvation response averaged
across time is smaller ($r=+0.171$), and its operon-cluster bootstrap
interval for the MAX association is wide ($[0.006,0.431]$). These
MAX-over-condition outcomes are transfer summaries, not replicate-level
tests; the GSE sampling design pools cultures at collection.

The PRECISE RNA-seq carbon-switch MAX remains near zero under the
same locked score ($r=-0.044$, $n=424$; operon-cluster interval
$[-0.205,0.138]$). The positive GSE64021 starvation arm weakens a
simple microarray-only account, and the positive stress arms weaken a
simple depletion-only account, but the distinct GSE64021 and PRECISE
cohorts/designs and the near-zero PRECISE result do not identify a
platform-by-class interaction or establish platform-invariant
prediction. The defensible conclusion is heterogeneous, context-sensitive
cross-study association. Row-bootstrap intervals treat genes as
exchangeable; operon resampling is a dependence sensitivity only and
does not capture pathway/regulon dependence.'''
assert old in s
s=s.replace(old,new,1)

old=r'''Does the transcriptional response propagate downstream to change
protein levels? We evaluated two quantitative proteomic datasets for
\emph{E.~coli} --- baseline protein abundance averages from the PaxDb
integrated database \citep{wang2015}, and condition-dependent
quantitative proteomics across the GSE64021 \citep{barrett2013}
starvation time courses ($n = 169$--$429$) --- and our analysis
revealed a striking biological dissociation. First, abundance
\emph{level} associates (PaxDb baseline $r = +0.334$): high-rerouting
genes are abundant proteins. Second, abundance \emph{change} does
not: in sharp contrast to mRNA, dynamic protein log-fold change
showed no correlation with $\kmu$ ($r = +0.008$ to $+0.032$), and
the transcript--protein fold-change coupling across matched
conditions was essentially zero ($r = +0.020$, $n = 799$). The
transcriptional association thus stops
at translation, consistent with buffering: rerouting capacity is
carried at the transcript level, and the translational cost is
deferred until a rerouting bottleneck actually demands it
(\S\ref{sec:e27}).'''
new=r'''We separated baseline protein abundance from condition-dependent
protein change and re-evaluated both with the locked $\kmu$ score.
Across genes with PaxDb measurements, $\log_{10}\kmu$ is positively
associated with baseline abundance ($r=+0.339$, $n=419$; operon-cluster
bootstrap 95\% CI $[0.227,0.451]$). This is a cross-sectional
association, not evidence that abundance mediates the transcript
association. In the GSE64021 spectral-count response panel, the
association with protein MAX $|\log_2 FC|$ is near zero ($r=+0.017$,
$n=169$; operon-cluster CI $[-0.128,0.181]$). These measurements are
limited and do not establish absence of a protein response or
translation buffering. The condition-dependent result is therefore
reported as inconclusive about mechanism; buffering remains a testable
hypothesis, not a conclusion.'''
assert old in s
s=s.replace(old,new,1)
old=r'''In the condition-dependent quantitative proteomics dataset of
\citet{schmidt2016} (22 conditions, triplicates, $n=366$ matched
genes), the correlation between the pathwise score and protein
fold-change summary was weakly negative ($r=-0.083$). This dataset
therefore provides no evidence of a positive score--protein
association under the reported analysis. A weak correlation alone
does not establish the absence of a biologically meaningful effect or
identify its mechanism: limited power, condition mismatch, measurement
error, turnover, and post-transcriptional regulation remain possible.
The result is observational and is compatible with translational
buffering, but does not demonstrate it.'''
new=r'''For Schmidt et al.'s condition-dependent proteome
\citep{schmidt2016}, independently reconstructed from supplementary
Table S8 and its mapping table, the $\kmu$ association with stationary
exhaustion protein MAX $|\log_2 FC|$ is $r=-0.093$ among $358$ genes
with nonzero score and protein outcome. The row-bootstrap 95\% interval
is $[-0.203,0.025]$; resampling operons gives $[-0.217,0.040]$.
The estimate is weakly negative and the interval includes zero, but it
is not an equivalence test and does not exclude moderate effects. The
GSE64021 and Schmidt results do not establish a general protein-layer
null, nor do they identify translation buffering; these mechanisms
remain open hypotheses requiring matched transcript/protein sampling
and a predeclared equivalence margin.'''
assert old in s
s=s.replace(old,new,1)

# Reconcile the E24 empirical summary to new same-score outcomes.
pattern=r'The reported predictor rank agrees closely.*?result limits claims of generality\.'
new=r'''The reported predictor rank agrees closely with the engine-matched
lexicographic squared-displacement comparator ($\rho_S\approx 1$),
but this agreement does not establish that either statistic isolates
active-set events: both are evaluated on a related trajectory/model
design. On the same M3D platform, the locked-score carbon-switch
magnitude associations are positive (glycerol $+0.195$, acetate
$+0.166$, proline $+0.175$, switch-MAX $+0.206$; $n=424$). The
PRECISE RNA-seq carbon-switch MAX remains near zero ($r=-0.044$),
while the separate GSE64021 RNA-seq carbon-starvation MAX is positive
($r=+0.231$, $n=239$) and its heat-shock MAX is $+0.362$. This
combination weakens a simple microarray-only account but leaves
substantial cohort/condition heterogeneity; neither same-platform
contrasts nor max-selected cross-study responses constitute independent
replicate-level validation or establish general predictive performance.'''
import re
s,n=re.subn(pattern,new,s,count=1,flags=re.S)
assert n==1,n

p.write_text(s)
print('wrote',p)
