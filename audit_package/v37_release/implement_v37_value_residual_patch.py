#!/usr/bin/env python3
"""Apply the audited value-versus-selected-biomass correction to v37.

Run after make_v37.py and correct_v37_multiplicity.py. Exact-string
replacement guards make the patch fail closed if its source has drifted.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEX = ROOT / "journal_manuscript_v37_audit_implemented.tex"
text = TEX.read_text()

def replace_once(old: str, new: str, label: str) -> None:
    global text
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected one source match, found {count}; no write performed")
    text = text.replace(old, new)
    print("patched:", label)

replace_once(
 r'''\begin{theorem}[Conditional value--flux identity and visibility
criterion]\label{thm:coupling}
Under Assumption~\ref{ass:lex}, if $\Phi(\theta)=c^\top v^*(\theta)$,
linearity of distributional differentiation gives the identity of
symmetric matrix-valued signed Radon measures
\[
D^2 \Phi = \sum_r c_r D^2 v^*_r.
\]
At any trajectory crease where one-sided slopes exist,
$\Delta\Phi'=c^\top\Delta v'$, and
$|\Delta\Phi'|\le \|c\|_\infty\|\Delta v'\|_1$. Thus the exact
visibility criterion at the level of a slope jump is
$\Delta\Phi'=0$ iff $c^\top\Delta v'=0$. In words, the value layer sees
only the objective-weighted projection of the flux-slope jump; a
component in the null space of $c^\top$ is invisible in $\Delta\Phi'$ at
that event. This algebraic criterion
alone does not characterize whether the event is caused by a unique
optimizer switch or by a degenerate optimal face; that stronger
classification is not claimed here.

If the objective selects only biomass ($c=\gamma e_{\mathrm{bio}}$),
then $D^2\Phi=\gamma D^2v^*_{\mathrm{bio}}$. Per-gene attribution
from this objective contraction alone is not generally defined unless
an additional gene-to-objective attribution rule is specified.

The identities were numerically checked on the deposited examples:
identity error $0.0$ at the reported events and clusters of the
iML1515 cut ($\Phi=c^\top v^*$ to $10^{-9}$; Fig.~\ref{fig:coupling}).
These identity checks alone do not prove the global regularity
assumption or the withdrawn unique-optimum/degenerate-face dichotomy.
The separate finite certificate establishes selector uniqueness and
continuity only on $\mathcal D$ under the fixed reference-physiology protocol; regularity
outside that domain remains unverified.
\end{theorem}''',
 r'''\begin{theorem}[Residual-corrected value--flux Hessian coupling]
\label{thm:coupling}
On a domain where the exact first-stage value $\\Phi$ and the selected
flux map $v^*$ are both continuous piecewise affine, define the
selected-biomass function
$\widetilde\Phi(\theta)=c^\top v^*(\theta)$ and the residual
$e(\theta)=\Phi(\theta)-\widetilde\Phi(\theta)$, where $\Phi$ is the
exact first-stage value. Linearity of distributional differentiation
gives
\[
D^2\widetilde\Phi=\sum_r c_rD^2v^*_r,
\qquad
D^2\Phi=\sum_r c_rD^2v^*_r+D^2e.
\]
Thus exact pointwise value preservation ($e=0$) is sufficient for the
usual value--flux Hessian identity, but is not necessary: the Hessian
identity also holds whenever $e$ is affine on the domain. For a
trajectory event with one-sided slopes,
$\Delta\Phi'=c^\top\Delta v'+\Delta e'$, and
\[
|\Delta\Phi'|\le \|c\|_\infty\|\Delta v'\|_1+|\Delta e'|.
\]
Only when $\Delta e'=0$ does the value-layer visibility criterion
reduce to $\Delta\Phi'=0$ iff $c^\top\Delta v'=0$. This criterion
alone does not identify whether an event is caused by a unique
optimizer switch, a degenerate optimal face, or path geometry.

If the objective selects only biomass ($c=\gamma e_{\mathrm{bio}}$),
then $D^2\widetilde\Phi=\gamma D^2v^*_{\mathrm{bio}}$. Per-gene
attribution from this objective contraction alone is not generally
defined unless an additional gene-to-objective attribution rule is
specified. The theorem is conditional on continuity of the selected
map and makes no global regularity claim for a genome-scale selector.
\end{theorem}''',
 "replace pointwise conditional theorem with residual-corrected identity")

replace_once(
 r'''Under Assumption~\ref{ass:lex}, both sides of
$\Phi=c^\top v^*$ have distributional second derivatives that are
locally finite matrix-valued Radon measures. Distributional
differentiation is linear, so applying $D^2$ to the pointwise identity
gives $D^2\Phi=\sum_r c_rD^2v^*_r$. Along a path where one-sided
slopes exist, the corresponding jump identity follows by taking the
same linear combination of one-sided derivatives; the norm bound is
H\"older's inequality. If $c=\gamma e_{\mathrm{bio}}$, the sparse
objective formula follows directly. No claim about optimal-face
dimension or global regularity is part of this proof.''',
 r'''Both the exact value $\Phi$ and the selected-biomass function
$\widetilde\Phi=c^\top v^*$ are continuous piecewise affine under the
stated hypotheses, so their distributional Hessians are locally finite
matrix-valued Radon measures. Set $e=\Phi-\widetilde\Phi$ and apply
linearity of distributional differentiation to
$\Phi=\widetilde\Phi+e$; this gives both displayed measure identities.
Taking one-sided derivatives along a path gives
$\Delta\Phi'=c^\top\Delta v'+\Delta e'$. If $e$ is affine, then
$D^2e=0$ and its slope has no jump, recovering the usual coupling
identity and visibility criterion. If $c=\gamma e_{\mathrm{bio}}$,
the selected-biomass contraction follows directly. No claim about
optimal-face dimension or global regularity is part of this proof.''',
 "replace proof with residual-aware argument")

replace_once(
 r'''The common Jacobian from the 16-triangle certificate
predicts the biomass-value slope on each of the seven path segments as
$c^\top K\tau$; these slopes match the observed anchor-to-anchor slopes
to $3.3\times10^{-14}$. It predicts the six corner slope jumps as
$c^\top K(\tau_+-\tau_-)$, matching observed jumps to
$5.8\times10^{-14}$ and yielding exactly four nonzero kinks. Thus the
value-layer kinks on this path are the scalar projection of selected-flux
slope jumps.''',
 r'''The common Jacobian from the 16-triangle certificate
predicts the biomass-value slope on each of the seven path segments as
$c^\top K\tau$; these slopes match the observed anchor-to-anchor slopes
to $3.3\times10^{-14}$. It predicts the six corner slope jumps as
$c^\top K(\tau_+-\tau_-)$, matching observed jumps to
$5.8\times10^{-14}$ and yielding exactly four nonzero kinks. The exact
stage-1 value and final selected biomass are not pointwise equal here:
independent stage-1 solves and the saved stage-3 witnesses show a
$1.0\times10^{-9}$ growth gap at all 57 path points and all 18 vertices
of the 16-triangle certificate. The hybrid growth band is exactly
$10^{-9}$ throughout this domain. Because the stage-1 value and
stage-3 map are affine on each certified triangle and the residual is
the same at every vertex, the residual is constant across the domain
to the certificate's numerical precision; its sampled second
differences are at most $4.5\times10^{-14}$. Thus the derivative/Hessian
coupling is supported on this audited domain, but the pointwise identity
$\Phi=c^\top v^*$ is false. This conclusion does not extend beyond the
certified domain or to other tolerance protocols. The value-layer kinks
here are the scalar projection of selected-flux slope jumps because
the residual has no detected slope jumps.''',
 "report V6 selected-biomass residual and conditional Hessian conclusion")

replace_once(
 r'''thereafter.
Stage 3 exists for a reason:''',
 r'''thereafter.
The stated growth slack means the final selected biomass is not
assumed to equal the exact stage-1 optimum. On the audited iJO1366
reference domain, an independent re-solve finds the final biomass lower
than the stage-1 value by the full $10^{-9}$ band at all 57 path points
and all 18 vertices of the 16-triangle certificate; the residual is
constant to numerical precision there (the audit script and hashes are
in the v37 audit package). Hence the local Hessian-coupling check is
supported on that domain despite the pointwise gap. No such conclusion
is asserted for other models or outside $\mathcal D$.
Stage 3 exists for a reason:''',
 "disclose actual selected-biomass loss in Methods")

replace_once(
 r'''The
independent 16-triangle audit verifies uniqueness and boundary matching
on $\mathcal D$ to the stated solver tolerances. It does not establish
these properties outside $\mathcal D$ or for the genome-scale selector
on its full parameter domain.''',
 r'''The
independent 16-triangle audit verifies uniqueness and matching of the
computed primal--dual witness formulas on $\mathcal D$ to the stated
solver tolerances. The continuity conclusion for the actual selected
map is conditional on these affine witness formulas representing the
selector throughout each cell and agreeing on shared faces. The audit
does not establish these properties outside $\mathcal D$ or for the
genome-scale selector on its full parameter domain.''',
 "scope the numerical selector-continuity inference")

TEX.write_text(text)
log = ROOT / "V37_PASS_LOG.txt"
with log.open("a") as f:
    f.write("\n60. residual-corrected value--flux theorem and V6 1e-9 biomass-gap audit\n")
print(f"Wrote {TEX}")
