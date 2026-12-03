from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text()
needle='\\begin{remark}[Algorithmic distance and positive margins]'
insert=r'''
\begin{proposition}[Computable finite-dimensional curvature support]
\label{prop:kappa-operator-norm}
At a point of Definition~\ref{def:kv}, let $(e_i)$ be an orthonormal
basis of the $d$-dimensional base tangent space, and define the
skew-symmetric matrix
$(B_\alpha)_{ij}=-D^Vh_\alpha(F(e_i,e_j))$. Then
\[
 \kk=\max_\alpha\frac{\|B_\alpha\|_{\rm op}}{h_\alpha}.
\]
The expression is independent of the chosen orthonormal frame. In
base dimension two it reduces to the maximum absolute value of the
oriented curvature--margin pairing divided by the corresponding
margin. This identifies the finite-dimensional supremum once the
connection, margins and their derivatives are actually specified; it
does not construct those data for an application.
\end{proposition}
\begin{proof}
Every simple unit bivector can be represented by an orthonormal pair
$u,v$. Reversing its orientation changes the sign of the scalar
pairing, so the supremum of its positive part equals the supremum of
its absolute value. For a skew matrix $B$,
$\sup_{u,v\ {\rm orthonormal}}|u^TBv|=\|B\|_{\rm op}$: the upper
bound is immediate, and equality follows by taking a unit maximizing
$v$ and $u=Bv/\|Bv\|$ when $B\ne0$, since $v^TBv=0$. A finite
maximum over margins commutes with the supremum. Orthogonal changes of
basis conjugate each matrix and preserve its operator norm.
\end{proof}

'''
assert needle in s;s=s.replace(needle,insert+needle,1)
a=s.index('\\begin{remark}[Pathwise viability versus endpoint viability]');b=s.index('\\end{remark}',a)+len('\\end{remark}')
s=s[:a]+r'''\begin{remark}[Pathwise viability versus endpoint viability]
\label{rem:pathwise}
A loop with a viable endpoint may pass through a non-viable state.
Two distinct routes to a pathwise guarantee are (i) a separately
verified positive-radius tube around the entire \emph{lifted} trajectory
contained in the declared viable set, or (ii) an applicable Nagumo
invariance theorem for a specified dynamical system, closed set and
all required regularity and tangent-cone hypotheses. Neither follows
from endpoint holonomy. They are not equivalent: the stationary
trajectory at $0$ in $[0,\infty)$ satisfies the tangency condition
for $\dot x=0$ but admits no positive ambient ball contained in the
set. A tube around the base loop alone is insufficient without a
specified lift and viability function on the full state. Calling a
superlevel set a viability kernel also requires a separate dynamical
invariance or viability proof.
\end{remark}'''+s[b:]
s=s.replace('the full-row-rank hypothesis of\nProposition~\\ref{prop:kkt} fails: the rank of $J_p$ jumps, and the\nsmooth active-set formula need not extend across the boundary.', 'the active constraint list can change dimension, and the smooth\nactive-set formula need not extend across the boundary. Each separate\nactive-set Jacobian can still have full row rank; failure of that\ncondition is not automatic.')
a=s.index('\\begin{theorem}[Small-loop viability--holonomy]');b=s.index('\\begin{proposition}[Relative and absolute small-loop erosion]',a)
s=s[:a]+r'''\begin{theorem}[Small-loop viability--holonomy]\label{thm:smallloop}
On a constant-active-set stratum, let the local horizontal lifts from
Proposition~\ref{prop:kkt} be $C^2$, and let
$\gamma_\varepsilon$ be an oriented coordinate square of side
$\varepsilon$ based at $\theta_0$, entirely within one stratum.
Use a local fiber chart and write its starting policy as $p_0$.
Fix a sufficiently small neighborhood in which the lifted flows exist,
and orient the square so its leading vertical bracket is $F_{12}$.
Then
\begin{equation}\label{eq:holo-eps2}
 p_{\mathrm{end}}-p_0=\varepsilon^2F_{12}(\theta_0,p_0)
 +O(\varepsilon^3).
\end{equation}
Let $H_\alpha(\theta,p,z)$ be a $C^2$ margin in local coordinates,
including any specified smooth policy-to-physical-state map, and let
$z_0,z_{\mathrm{end}}$ denote separately modeled auxiliary state
values for which the following expressions are defined. Assume
$H_\alpha(\theta_0,p_0,z_0)>0$ and set
\[
 \Delta_\alpha^{\mathrm{other}}=
 H_\alpha(\theta_0,p_{\rm end},z_{\rm end})-
 H_\alpha(\theta_0,p_{\rm end},z_0).
\]
Then
\begin{equation}\label{eq:margin-eps2}
 H_\alpha(\theta_0,p_{\rm end},z_{\rm end})-
 H_\alpha(\theta_0,p_0,z_0)
 =\varepsilon^2D_pH_\alpha(F_{12})+O(\varepsilon^3)
 +\Delta_\alpha^{\mathrm{other}},
\end{equation}
where the derivative is evaluated at $(\theta_0,p_0,z_0)$.
For sufficiently small $\varepsilon$, endpoint positivity for every
margin follows if
\begin{equation}\label{eq:sufficient-viable}
 H_\alpha(\theta_0,p_0,z_0)+\varepsilon^2D_pH_\alpha(F_{12})
 -C_\alpha\varepsilon^3-|\Delta_\alpha^{\mathrm{other}}|>0.
\end{equation}
Here $C_\alpha$ bounds the local remainder uniformly on the chosen
neighborhood. The auxiliary term is an exact accounting difference,
not an independently determined physical effect or a curvature bound;
the policy connection must remain the stated one along the loop.
\end{theorem}

\begin{proof}
Expand the four local flows of the horizontal lifts around the small
square. Their second-order commutator is the vertical bracket of the
lifts, with sign fixed by orientation; smoothness gives a uniform
$O(\varepsilon^3)$ remainder on a sufficiently small neighborhood.
This applies to nonlinear Ehresmann transport without a matrix
path-ordered exponential. Taylor expansion at the returned base point
with $z$ fixed at $z_0$ gives the leading margin term; adding the
exactly defined auxiliary difference gives the displayed identity.
Bound the local remainder and the auxiliary difference to obtain the
sufficient condition.
\end{proof}

\begin{proposition}[A separate finite-loop pathwise bound]
\label{prop:horizontal-path-margin}
In the single-stratum square setting of Theorem~\ref{thm:smallloop},
fix $z=z_0$. Let $H_i$ be the horizontal lifts of the two coordinate
directions and suppose $|H_iH_\alpha|\le M_\alpha$ on a neighborhood
containing the lifted square. Then at every point of the lift,
\[
 H_\alpha(\theta(t),p(t),z_0)\ge
 H_\alpha(\theta_0,p_0,z_0)-4M_\alpha\varepsilon.
\]
Thus strict positivity throughout the loop is ensured by
$H_\alpha(\theta_0,p_0,z_0)>4M_\alpha\varepsilon$ for every margin.
If an absolutely continuous auxiliary state varies along the loop and
$\|D_zH_\alpha\|\le L_\alpha$, subtract additionally
$L_\alpha\operatorname{Var}(z)$, provided the same horizontal-derivative
bounds hold over the relevant joint neighborhood.
\end{proposition}
\begin{proof}
Along each oriented square edge, the derivative of the fixed-$z$
margin per unit coordinate distance is $\pm H_iH_\alpha$. Integration
along any initial portion of the four edges gives total coordinate
length at most $4\varepsilon$, proving the inequality. With a varying
absolutely continuous $z$, the chain rule adds a term bounded by
$L_\alpha\int\|\dot z\|dt=L_\alpha\operatorname{Var}(z)$. These are
separate trajectory bounds, not consequences of curvature alone.
\end{proof}

'''+s[b:]
s=s.replace('initial margin $h_{\\alpha,0}$ and $g_B$-area $a$ for the oriented\nsmall loop, suppose its leading curvature direction is normalized as in\nDefinition~\\ref{def:kv}.', 'initial margin $h_{\\alpha,0}=H_\\alpha(\\theta_0,p_0,z_0)$ and\n$g_B$-area $a$ for the oriented coordinate square of that theorem.\nUse Definition~\\ref{def:kv} on the slice with $z=z_0$.')
s=s.replace('for a fixed-shape shrinking loop. Dividing by $h_{\\alpha,0}$ gives the','for the shrinking coordinate squares. Dividing by $h_{\\alpha,0}$ gives the')
s=s.replace('For fixed-shape loops $a$ is proportional to the square of the linear\nsize, yielding the stated order.', 'For coordinate squares, $a=\\varepsilon^2\\|\\partial_1\\wedge\\partial_2\\|_{g_B}+O(\\varepsilon^3)$, yielding the stated order.')
a=s.index('\\begin{remark}[What Theorem~\\ref{thm:smallloop} does and does not claim]');b=s.index('\\end{remark}',a)+len('\\end{remark}')
s=s[:a]+r'''\begin{remark}[What Theorem~\ref{thm:smallloop} does and does not claim]
\label{rem:smallloop-scope}
The endpoint bound does not imply pathwise viability. The independent
horizontal-derivative bound in Proposition~\ref{prop:horizontal-path-margin}
controls the whole loop under its own hypotheses; other sufficient
routes are described in Remark~\ref{rem:pathwise}, and are not
interchangeable. Even a flat connection can have intermediate margin
loss: on $\mathbb R^2\times\mathbb R$, use horizontal lifts
$\partial_{\theta^1}+\partial_p$ and $\partial_{\theta^2}$, start at
$p=0$, and take $H=\varepsilon/2-p$. The square loop returns $p$ to
zero, but its first edge reaches $p=\varepsilon$ and negative margin.
This example varies the starting margin with the loop size; for a
fixed strictly positive margin, the preceding finite-loop bound
ensures viability at sufficiently small scales when its hypotheses
hold. The nonnegative loss has a trivial lower bound zero; vanishing
$\kk$ only eliminates the displayed leading curvature term, not
higher-order, auxiliary or pathwise losses.
\end{remark}'''+s[b:]
s=s.replace('pathwise viability is controlled separately by the Nagumo tube\ncondition (Remarks~\\ref{rem:pathwise} and~\\ref{rem:smallloop-scope}).','pathwise viability requires a separately justified trajectory bound,\ninvariance condition or tube (Proposition~\\ref{prop:horizontal-path-margin}\nand Remarks~\\ref{rem:pathwise} and~\\ref{rem:smallloop-scope}).')
p.write_text(s)
