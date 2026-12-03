from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text();a=s.index('\\label{prop:adjustment-tangent-commutator}');b=s.index('\\end{proof}',a)+len('\\end{proof}')
insert=r'''

\begin{proposition}[What scalar scaling cannot identify]
\label{prop:scalar-mismatch-limit}
Even the exact identity $\|\Delta(\varepsilon)\|_1=\varepsilon$ for
all $0<\varepsilon\le1$ does not imply convergence of the normalized
vector $\Delta(\varepsilon)/\varepsilon$. For example, in
$\mathbb R^2$ set
\[
 \Delta(\varepsilon)=\varepsilon\bigl(\cos^2(\log\varepsilon),
                                      \sin^2(\log\varepsilon)\bigr).
\]
Its norm is exactly $\varepsilon$, while the normalized vectors have
both $(1,0)$ and $(0,1)$ as subsequential limits. Thus scalar slope
one alone does not establish the vector limit or the locally uniform
map convergence in Proposition~\ref{prop:adjustment-tangent-commutator}.
\end{proposition}
\begin{proof}
The norm identity follows from $\cos^2+\sin^2=1$. Along
$\varepsilon_n=e^{-n\pi}$ the normalized vector is $(1,0)$; along
$\varepsilon'_n=e^{-(n+1/2)\pi}$ it is $(0,1)$. Both sequences tend to
zero. This example is a general identifiability counterexample, not a
claim that the deposited optimization maps behave this way.
\end{proof}

\begin{proposition}[Gaussian smoothing and finite-node resolution]
\label{prop:smoothing-finite-nodes}
Let $v(t)=a+bt+\sum_{j=1}^N J_j(t-t_j)_+$ with vector coefficients
$J_j$, and let $v_\sigma=v*\phi_\sigma$ for a centered Gaussian of
standard deviation $\sigma>0$. Its centered second difference satisfies
\[
 v_\sigma(t+\varepsilon)-2v_\sigma(t)+v_\sigma(t-\varepsilon)
 =\sum_j J_j\int_{-\varepsilon}^{\varepsilon}
 (\varepsilon-|u|)\phi_\sigma(t+u-t_j)\,du.
\]
As $\varepsilon\downarrow0$, this vector equals
$\varepsilon^2\sum_jJ_j\phi_\sigma(t-t_j)+O(\varepsilon^4)$.
Its norm has asymptotic exponent two if the displayed coefficient is
nonzero; signed vector cancellation can make it vanish. Replacing the
Gaussian by any fixed finite weighted set of nodes makes the smoothed
surrogate piecewise affine. At a basepoint that is not a translated
kink, its centered second difference is exactly zero for all
sufficiently small $\varepsilon$.
\end{proposition}
\begin{proof}
In the distributional sense $v''=\sum_jJ_j\delta_{t_j}$, so
$v_\sigma''(t)=\sum_jJ_j\phi_\sigma(t-t_j)$. Integrating the second
derivative against the triangular kernel gives the identity. Taylor
expansion of the smooth second derivative and symmetry of that kernel
give the remainder. If the coefficient is nonzero, continuity of the
norm gives the leading quadratic law. For finite nodes, the weighted
sum is piecewise affine with finitely many translated breakpoints; away
from them it is affine in a neighborhood, where the centered second
difference vanishes. If the basepoint is itself a breakpoint, this
last conclusion need not hold. Nor does the result alone imply a
universal large-$\varepsilon$ slope or crossover.
\end{proof}
'''
s=s[:b]+insert+s[b:]
s=s.replace('not direct small-scale solver measurements. Neither M4a nor M4c alone\nestablishes equality',r'''not direct small-scale solver measurements. The exact event convolution
has a quadratic leading norm only when its vector coefficient is
nonzero, as in Proposition~\ref{prop:smoothing-finite-nodes}; neither
that exponent nor a universal large-scale slope follows solely from
the presence of kink events. The saved event CSV reports jump norms,
not the signed jump vectors needed to reconstruct their cancellation.

A source-level audit reproduced the four reported machine slopes from
the scalar M4c CSV and its censoring rule. At the smallest sampled
$\varepsilon$ for $\sigma=0.003$, the saved machine and event-model
norms are approximately $2.98\cdot10^{-12}$ and
$1.52\cdot10^{-4}$, respectively. A separate printed density diagnostic
in the source divides the first uncensored machine value by the square
of the \emph{first grid} $\varepsilon$, even when these are different
points; for $\sigma=0.003$, $0.01$ and $0.03$, this inflates that
quotient relative to using its own $\varepsilon$ by factors about
$63.2$, $63.2$ and $11.8$. This is an error in that diagnostic, not a
recalculation of the separate slope fits. The archived dense
exact-convolution grids and signed jump vectors are not saved in the
inspected outputs, so their near-two fitted slopes have not been
independently reproduced here. Neither M4a nor M4c alone
establishes equality''')
p.write_text(s)
