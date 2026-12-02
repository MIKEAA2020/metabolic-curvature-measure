"""Exact, guarded Step 1B continuity/proof revision.

Run from the package directory, after the value-residual correction.
The source is written only after the pinned pre-revision hash matches.
"""
from pathlib import Path
import hashlib

p=Path('journal_manuscript_v37_audit_implemented.tex')
s=p.read_text()
expected_sha256='74f18ddfc12c4aec18be192ce601317ececb0cab700d0beafb2018e3762cce06'
actual_sha256=hashlib.sha256(s.encode()).hexdigest()
if actual_sha256 != expected_sha256:
    raise SystemExit(f'Expected pre-Step-1B source {expected_sha256}, got {actual_sha256}; no write performed')
start=s.index('\\begin{proposition}[Finite polyhedral structure of a fixed lexicographic selector]')
end=s.index('\\begin{assumption}[Boundary matching for ambient Hessian measures]', start)
new=r'''\begin{proposition}[Continuity and finite polyhedral structure of a fixed lexicographic selector]
\label{prop:lexpwa}
Let $\Theta$ be a compact polyhedron. Suppose a finite common
polyhedral refinement of $\Theta$ makes every feasible set appearing
at every stage representable, on each cell $C$, as
\[
Q_k(\theta)=\{x\in\mathbb R^n:A_kx\le b_k(\theta)\},
\]
where $A_k$ is fixed on $C$, $b_k$ is continuous and piecewise affine,
and every fiber is nonempty and compact. The initial problem
$F_0(\theta)=\{x:Ax\le b+B\theta\}$ has this form. At each of
finitely many subsequent stages, optimize a fixed linear functional
$c_k^\top x$ over the preceding feasible or optimal face; later
constraints may include exact optimal-value equalities or fixed
continuous piecewise-affine tolerance bands in preceding optimal
values. If the final-stage argoptimum is a singleton for every
$\theta\in\Theta$, then its unique element $x^*(\theta)$ is continuous
piecewise affine on a finite polyhedral subdivision of $\Theta$.

For the fixed tolerance functions in this manuscript,
$h(z)=\max\{1,|z|\}$ is continuous piecewise affine after refinement
by $z=\pm1$. Finite maxima of affine branches, including the outer
maximum with the original biomass lower bound and split-variable caps
such as $\max\{u(\theta),0\}$, are handled by the same refinement.
These refinements keep the stage constraint matrices fixed on each
cell and their right-hand sides continuous. A sufficient condition for
uniqueness of a final fixed linear objective on every cell fiber is
that its coefficient has nonzero inner product with every nonzero
edge direction in the finite union of the cell-wise feasible
polyhedra's edge-direction sets.
\end{proposition}

\begin{remark}[Why a parameter-dependent objective is different]
Let $x\in[0,1]$, let the first stage maximize $\theta x$, and let the
second stage minimize $x$ over the first-stage optimal face. The final
selected optimizer is unique for every $\theta$, but
\[
 x^*(\theta)=\begin{cases}0,&\theta\le0,\\1,&\theta>0.\end{cases}
\]
This discontinuity is outside Proposition~\ref{prop:lexpwa}: the
first-stage objective itself depends on $\theta$. It is therefore not
a counterexample to continuity for a fixed-matrix, fixed-objective
lexicographic LP.
\end{remark}

'''
s=s[:start]+new+s[end:]
# Replace assumption block
start=s.index('\\begin{assumption}[Boundary matching for ambient Hessian measures]')
end=s.index(r'\end{assumption}',start)+len(r'\end{assumption}')
new=r'''\begin{assumption}[Scope of ambient Hessian claims for the selected map]
\label{ass:lex}
For the ideal mathematical LP selector, the fixed-matrix and
continuous-right-hand-side hypotheses of Proposition~\ref{prop:lexpwa}
are required, together with uniqueness of the final optimizer at every
parameter in the domain where ambient measures are used. Under those
hypotheses, continuity is a conclusion of the proposition, not an
independent boundary-matching assumption. The floating-point solver's
tolerance-based output is not automatically identical to this exact
selector. On the fixed reference-physiology domain
$\mathcal D=([2,5]\times[9.25,22])\cup([1,2.5]\times[5,22])$, the
16-triangle primal--dual audit supports uniqueness and an affine
primal--dual representation of the computed selector to its stated
numerical tolerances. Applying the exact-selector continuity result to
the computed map is conditional on those witnesses representing the
actual selector throughout each cell. Neither global uniqueness of the
fixed-seed selector nor equivalence of the numerical solver output to
the exact selector has been established outside $\mathcal D$ or for
the genome-scale selector on its full parameter domain.
\end{assumption}'''
s=s[:start]+new+s[end:]
# Value-flux preamble
old=r'''Under Assumption~\ref{ass:lex}, the pointwise identity
$\Phi=c^\top v^*$ yields a linear relation between the ambient
distributional Hessians. This identity does not by itself identify
the empirical pathwise score with either layer, nor classify every
flux event by the dimension of its optimal face.'''
new=r'''Under Assumption~\ref{ass:lex}, the residual-corrected identity in
Theorem~\ref{thm:coupling} relates the ambient distributional Hessians
of the exact first-stage value and the selected flux map. It does not
by itself identify the empirical pathwise score with either layer, nor
classify every flux event by the dimension of its optimal face.'''
assert s.count(old)==1;s=s.replace(old,new)
# Replace methods intro paragraph
old=r'''three-stage lexicographic solver. The implementation is reproducible
under its declared tolerances and tie-break weights. Proposition~\ref{prop:lexpwa}
gives the general finite-piecewise-affine result under an explicit
unique-final-optimizer hypothesis; applying that hypothesis and the
separate continuity boundary condition to the fixed seed requires the
model-specific checks described in Appendix~\ref{sec:techproofs}. The engine uses'''
new=r'''three-stage lexicographic solver. The implementation is reproducible
under its declared tolerances and tie-break weights. Proposition~\ref{prop:lexpwa}
gives continuity and finite piecewise affinity for the exact fixed-matrix
selector when its final optimizer is unique throughout the domain. The
numerical solver output additionally requires evidence that it represents
that exact selector; model-specific evidence and scope are described in
Appendix~\ref{sec:techproofs}. The engine uses'''
assert s.count(old)==1;s=s.replace(old,new)
# Replace methods certificate language
old=r'''a separate 16-triangle certificate now verifies uniqueness and boundary
matching on $\mathcal D=([2,5]\times[9.25,22])\cup([1,2.5]\times[5,22])$,
including the full reference path and corner neighborhoods. The global
fixed-seed uniqueness and boundary-matching questions remain open
outside $\mathcal D$, in particular on the rest of the full parameter
domain (Assumption~\ref{ass:lex}).'''
new=r'''a separate 16-triangle audit supports uniqueness and an affine
primal--dual representation of the computed selector on
$\mathcal D=([2,5]\times[9.25,22])\cup([1,2.5]\times[5,22])$,
including the full reference path and corner neighborhoods, to its
stated numerical tolerances. For the ideal selector, uniqueness over a
domain is sufficient for continuity by Proposition~\ref{prop:lexpwa};
for the floating-point output, equivalence to that ideal map remains
conditional on the numerical witnesses. Uniqueness of the fixed-seed
selector remains open outside $\mathcal D$, in particular on the rest
of the full parameter domain (Assumption~\ref{ass:lex}).'''
assert s.count(old)==1;s=s.replace(old,new)
# Replace appendix regularity subsection
start=s.index('\\subsection{Regularity scope for the empirical selector}')
end=s.index('\\subsection{Proof of Theorem~\\ref{thm:coupling}}',start)
new=r'''\\subsection{Regularity scope for the empirical selector}

For the ideal selector, fixed matrices, continuous piecewise-affine
right-hand sides, nonempty compact fibers, fixed objectives, and
all-parameter uniqueness of the final optimizer imply continuity by
Proposition~\\ref{prop:lexpwa}. This replaces a separate
boundary-matching hypothesis. The numerical solver uses finite
feasibility tolerances and may not return the exact optimizer at every
parameter; the 16-triangle primal--dual audit supports its local
representation on $\\mathcal D$ only to the recorded numerical
residuals. No global claim about the numerical implementation follows
from fixed-seed reproducibility or finite-resolution path checks.

'''
# normalize doubled slash accidental raw marker: intended TeX single slash
new=new.replace('\\\\subsection','\\subsection').replace('\\\\ref','\\ref').replace('\\\\mathcal','\\mathcal')
s=s[:start]+new+s[end:]
# Replace proof subsection
start=s.index('\\subsection{Proof of Proposition~\\ref{prop:lexpwa}}')
end=s.index('\\subsection{Proof of Theorem~\\ref{thm:Bprime}(iv)}',start)
new=r'''\\subsection{Proof of Proposition~\\ref{prop:lexpwa}}

We prove continuity by induction over the stages and piecewise
affinity by the finite multiparametric-LP chamber decomposition. Fix a
cell on which the stage-$k$ matrix $A_k$ is fixed and the right-hand
side $b_k(\\theta)$ is continuous piecewise affine. For any two
parameters $\\theta,\\theta'$ in this cell, the Hoffman error bound
for the fixed matrix gives, for every $x\\in Q_k(\\theta)$,
\\[
\\operatorname{dist}(x,Q_k(\\theta'))
\\le H_k\\,\\|(A_kx-b_k(\\theta'))_+\\|
\\le H_k\\,\\|b_k(\\theta)-b_k(\\theta')\\|,
\\]
where $H_k$ depends only on $A_k$ and the chosen norms. Reversing the
roles of $\\theta$ and $\\theta'$ yields a Hausdorff bound
\\[
d_H(Q_k(\\theta),Q_k(\\theta'))
\\le H_k\\,\\|b_k(\\theta)-b_k(\\theta')\\|.
\\]
Thus the feasible-set correspondence is continuous (indeed locally
Lipschitz on each affine branch). For a fixed objective $c_k$, its
optimal value is continuous because its change is bounded by
$\\|c_k\\|_* d_H(Q_k(\\theta),Q_k(\\theta'))$.

For an exact optimal face, append the two fixed rows expressing
$c_k^\\top x=\\phi_k(\\theta)$; its right-hand side is continuous by
the preceding bound. For a tolerance band, append the corresponding
fixed inequality row with right-hand side given by the stated
continuous piecewise-affine function of $\\phi_k$. Refining at the
finitely many branch boundaries makes each resulting stage a
fixed-matrix system with continuous piecewise-affine right-hand side.
The fibers remain nonempty and compact by construction. The same
Hoffman argument applies at the next stage, proving continuity of its
value and feasible-set correspondence inductively.

A finite common refinement and the multiparametric-LP chamber theorem
give finitely many polyhedral cells on which every stage value and
optimal-face graph are polyhedral and every value is affine. At the
last stage, a singleton optimal face is a unique basic solution on
each chamber and hence is affine there. The Hoffman/Berge continuity
argument already proved that the selector itself is continuous, so
these affine formulas necessarily agree on shared cell boundaries;
matching is a consequence, not an additional hypothesis. A fixed
objective avoiding the finitely many edge-direction orthogonality
hyperplanes is sufficient for final-stage uniqueness. This proves the
claim. The argument is for the exact parametric LP selector. Finite
solver feasibility tolerances are numerical approximations and require
separate certification before being identified with that exact map.
\\qed

The earlier parameter-dependent-objective example is deliberately kept
as a scope warning only: it violates the fixed-objective hypothesis
and does not refute the proposition. The model-specific numerical
certificate on $\\mathcal D$ supports uniqueness and the affine
primal--dual representation of the computed selector to its recorded
tolerances, but it does not certify the exact numerical output over the
full genome-scale parameter domain. Accordingly, applications of
Assumption~\\ref{ass:lex} beyond $\\mathcal D$ remain conditional.

'''
# raw block uses doubled slash due to code literal; convert all paired slashes to one for TeX
new=new.replace('\\\\','\\')
s=s[:start]+new+s[end:]
old_intro=r"""A parametric LP has a finite polyhedral chamber structure under standard
feasibility and boundedness conditions \citep{borrelli2003}. The selected
optimizer need not inherit that structure automatically: we prove
piecewise affinity for a fixed finite lexicographic selector when its
final optimizer is unique on each parameter fiber. Piecewise affinity
does not imply continuity. Matching the affine selections on shared
cell faces is a separate, checkable condition; only then is the
selected map's distributional Hessian a matrix-valued Radon measure
concentrated on chamber facets."""
new_intro=r"""A parametric LP has a finite polyhedral chamber structure under standard
feasibility and boundedness conditions \citep{borrelli2003}. For a fixed-matrix,
fixed-objective lexicographic selector with continuous piecewise-affine
right-hand sides, nonempty compact fibers, and a unique final optimizer
on every parameter fiber, the selector is continuous piecewise affine
(Proposition~\ref{prop:lexpwa}); matching across chamber faces follows
from the continuity proof. The separate qualification for the
floating-point implementation is stated in Assumption~\ref{ass:lex}."""
assert s.count(old_intro)==1
s=s.replace(old_intro,new_intro)
s=s.replace('affinity by the finite multiparametric-LP chamber decomposition.', 'affinity by the finite chamber decomposition for parametric linear programs.')
p.write_text(s)
