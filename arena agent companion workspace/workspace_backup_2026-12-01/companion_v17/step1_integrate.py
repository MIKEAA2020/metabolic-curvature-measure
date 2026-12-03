from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text()
s=s.replace('The empty-constraint case gives $\\dot y^*=0$. For $\\widetilde c,G_y$',r'''Write the coefficient of $-\dot\theta^i$ in the $y$-velocity as
$A_i(\theta,y)$, and its vertical pushforward as $D\phi\,A_i$. The
empty-constraint case gives $\dot y^*=0$. For $\widetilde c,G_y$''')
a=s.index('\\begin{definition}[Viability-weighted curvature $\\kk$]');b=s.index('% =============================================================',a)
new=r'''\begin{definition}[Typed viability-weighted curvature $\kk$]
\label{def:kv}
Let $E\to B$ be a smooth policy bundle over a Riemannian base
$(B,g_B)$, equipped with an Ehresmann connection whose curvature
$F_{(\theta,p)}(u,v)$ is a vertical tangent vector. More generally, for
a principal connection with Lie-algebra-valued curvature, first apply
the infinitesimal action on the associated policy fiber; $F(u,v)$
below denotes the resulting vertical vector. Let $h_\alpha$ be a
finite family of $C^2$ real margins, positive on the region considered.
Define
\begin{equation}\label{eq:kv-pair}
 \kappa_\alpha(\theta,p;u,v)=
 \frac{[-D^Vh_\alpha(F(u,v))]^+}{h_\alpha(\theta,p)},
\end{equation}
and
\begin{equation}\label{eq:kv}
 \kk(\theta,p)=\sup_{\|u\wedge v\|_{g_B}=1}
   \max_\alpha\kappa_\alpha(\theta,p;u,v).
\end{equation}
The supremum is over simple unit-area bivectors (and is zero if the
base dimension is less than two). The vertical differential is taken
in the actual policy fiber; any dependence of physical state on policy
must be included by an explicit smooth state map and the chain rule.
This defines fractional leading erosion per unit base area, not
absolute erosion and not pathwise vulnerability.

Under a change of local trivialization, this scalar is invariant if
the connection and its curvature transform covariantly, the action and
state map are equivariant, and each margin is an invariant scalar. The
statement follows because the transformed vertical vector and
covector pair to the same scalar; neither the square-root embedding
nor Bregman invariance alone supplies these hypotheses.
\end{definition}
\begin{remark}[Algorithmic distance and positive margins]
The expression
\begin{equation}\label{eq:halpha}
 D_\phi(\distD(x),\distD(x_0))
\end{equation}
vanishes at $x=x_0$ and is not a strictly positive reference margin.
Moreover the finite-string integer-valued $\distD$ has no specified
nontrivial $C^2$ extension to continuous state space. It therefore
cannot be inserted into Definition~\ref{def:kv} without an encoding,
regularity and positivity construction. One possible \emph{model}
margin is a positive resource budget minus a smooth divergence, on
its positive domain; relating such a surrogate to the algorithmic
object is an open problem, not an assumed identity. The measure-valued
application analogue likewise requires a separate comparison theorem.
\end{remark}

'''
s=s[:a]+new+s[b:]
a=s.index('\\begin{proof}\nThe expansion~\\eqref{eq:holo-eps2}');b=s.index('\\end{proof}',a)+len('\\end{proof}')
s=s[:a]+r'''\begin{proof}
Expand the four local flows of the horizontal lifts around the small
square. Their second-order commutator is the vertical bracket of the
lifts, with sign fixed by loop orientation; smoothness gives a uniform
$O(\varepsilon^3)$ remainder on a sufficiently small neighborhood.
This argument applies to nonlinear Ehresmann transport and does not
require a matrix path-ordered exponential. Taylor expansion of a
$C^2$ margin at the returned base point gives the displayed leading
term when the policy-to-state map is specified and differentiable.
The term $\Delta_\alpha^{\mathrm{other}}$ represents separately
modeled non-returning contributions; it is not controlled by curvature
alone. The sufficient condition follows by bounding the stated
remainder and this separately modeled contribution.
\end{proof}'''+s[b:]
a=s.index('\\begin{proposition}[Vulnerability bound]');b=s.index('\\end{proof}',a)+len('\\end{proof}')
s=s[:a]+r'''\begin{proposition}[Relative and absolute small-loop erosion]
\label{prop:vulnerability}
Under the hypotheses of Theorem~\ref{thm:smallloop}, with positive
initial margin $h_{\alpha,0}$ and $g_B$-area $a$ for the oriented
small loop, suppose its leading curvature direction is normalized as in
Definition~\ref{def:kv}. Then the curvature contribution to the
positive absolute margin loss satisfies
\[
 [h_{\alpha,0}-h_{\alpha,\mathrm{end}}]^+
 \le h_{\alpha,0}\,\kk\,a+O(a^{3/2})
       +|\Delta_\alpha^{\mathrm{other}}|,
\]
for a fixed-shape shrinking loop. Dividing by $h_{\alpha,0}$ gives the
corresponding relative bound. The extra channel must be independently
bounded, and neither $\kk=0$ nor this endpoint estimate proves flatness
or pathwise viability.
\end{proposition}
\begin{proof}
Apply the small-loop expansion and $[x+y]^+\le[x]^++|y|$, then use
Definition~\ref{def:kv}. The factor $h_{\alpha,0}$ converts the
fractional curvature coefficient into an absolute margin change.
For fixed-shape loops $a$ is proportional to the square of the linear
size, yielding the stated order. A nonzero curvature can be invisible
to the chosen margin covectors; separately modeled channels can also
contribute even when the curvature term vanishes.
\end{proof}'''+s[b:]
p.write_text(s)
