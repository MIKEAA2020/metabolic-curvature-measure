from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text();needle='\\begin{proposition}[What scalar scaling cannot identify]'
insert=r'''
\begin{theorem}[Tangent maps for affine-parametric linear programs]
\label{thm:lp-tangent-map}
Let $A\in\mathbb R^{r\times n}$ have full row rank, let
$c\in\mathbb R^n$, $L:\mathbb R^n\to\mathbb R^d$ be linear, and
let $q(z)=q_0+Qz$. For $z$ in a compact set $K\subset\mathbb R^d$,
consider the standard-form linear program
\[
 \min\{c^Tw:Aw=b_0+\varepsilon q(z),\ w\ge0\}.
\]
Suppose the baseline problem at $b_0$ is feasible, has finite optimum,
and all its optimal solutions have the same output $Lw=x_0$.
Suppose also that, uniformly for $z\in K$ and all sufficiently small
$\varepsilon>0$, the perturbed programs are feasible, attain finite
optima, and all their optimal solutions have a common output
$T^\varepsilon(x_0+\varepsilon z)$ (which may depend on $z$ and
$\varepsilon$). Then there is a continuous piecewise-affine map
$P:K\to\mathbb R^d$ and $\varepsilon_K>0$ such that
\[
 T^\varepsilon(x_0+\varepsilon z)=x_0+\varepsilon P(z)
 \quad\text{for every }z\in K,\quad 0<\varepsilon<\varepsilon_K.
\]
The conclusion does not require a nondegenerate baseline, a unique
optimal basis, or uniqueness of auxiliary LP variables; it requires
uniqueness of the declared output. On an open domain, applying the
hypotheses on every compact subset gives locally uniform convergence
of the rescaled maps required by
Proposition~\ref{prop:adjustment-tangent-commutator}.
\end{theorem}
\begin{proof}
For each invertible basis $B$ of $A$, its basic candidate is
$w_B(b)$ with basic coordinates $A_B^{-1}b$ and nonbasic coordinates
zero. There are finitely many bases. Call a basis dual feasible when
its reduced costs are nonnegative; a primal- and dual-feasible basis
is optimal, and every feasible finite standard-form LP has an optimal
dual-feasible basis.

Let $\mathcal B_0$ be the dual-feasible bases primal feasible at
$b_0$. Boundedness of $q(K)$ and finiteness of the bases give a common
small $\varepsilon_K$ such that no dual-feasible basis outside
$\mathcal B_0$ becomes feasible and every positive basic coordinate
at $b_0$ stays positive. Thus a basis in $\mathcal B_0$ is feasible at
$b_0+\varepsilon q(z)$ precisely when its zero basic coordinates have
nonnegative entries in $A_B^{-1}q(z)$. These finitely many closed
polyhedral conditions do not depend on $\varepsilon$.

All baseline optimal basic candidates have output $x_0$. On a region
where $B$ is eligible, the output is exactly
$x_0+\varepsilon L\widetilde w_B(q(z))$, where
$\widetilde w_B(q)$ has basic entries $A_B^{-1}q$ and nonbasic entries
zero. The assumed output uniqueness makes all eligible expressions
agree on overlaps. Consequently they define a single piecewise-affine
$P$, independent of $\varepsilon$. Continuity follows because a
sequence in $K$ has a subsequence in one of the finitely many closed
eligibility regions; on that region the affine expression is
continuous and agrees with the unique value at its limit. The exact
identity implies uniform convergence on $K$.
\end{proof}

\begin{corollary}[Conditional bridge for sequential L1 adjustments]
\label{cor:l1moma-tangent}
Suppose each of the three adjustment families $T_i^\varepsilon$,
$T_j^\varepsilon$, and $T_{ij}^\varepsilon$ admits a fixed-matrix,
fixed-objective standard-form LP representation of
Theorem~\ref{thm:lp-tangent-map}, with the same baseline output $x_0$,
affine right-hand sides in $(\varepsilon,\varepsilon z)$, and its
feasibility and unique-output hypotheses on neighborhoods containing
$0$, $P_i(0)$ and $P_j(0)$ as needed. Then the rescaled adjustment maps
converge locally uniformly, and the open-path mismatch obeys
\[
 T_{ij}^\varepsilon T_i^\varepsilon(x_0)-
 T_{ij}^\varepsilon T_j^\varepsilon(x_0)
 =\varepsilon\bigl(P_{ij}(P_i(0))-P_{ij}(P_j(0))\bigr)+o(\varepsilon).
\]
This applies to L1-MOMA formulations whenever these explicit LP
hypotheses are actually verified, including cases with degenerate
baseline bases. It does not infer them from a solver's single selected
optimum or from a fitted scalar slope.
\end{corollary}
\begin{proof}
Apply Theorem~\ref{thm:lp-tangent-map} on compact neighborhoods of
the relevant points, then Proposition~\ref{prop:adjustment-tangent-commutator}.
Continuity of the limiting $P_{ij}$ handles the inner arguments.
\end{proof}

\begin{example}[Explicit sequential L1 order dependence]
\label{ex:l1-order-kink-bridge}
In $\mathbb R_{\ge0}^2$, let the first adjustment minimize
$\|x-a\|_1$ subject to $x_1\ge\varepsilon$, the second minimize it
subject to $x_1+2x_2\ge2\varepsilon$, and the combined adjustment
impose both inequalities. Starting at $a=(0,0)$, the unique single
outputs are $(\varepsilon,0)$ and $(0,\varepsilon)$. The corresponding
unique combined outputs are $(\varepsilon,\varepsilon/2)$ and
$(\varepsilon,\varepsilon)$, respectively. Hence their open-path
vector mismatch is $(0,-\varepsilon/2)$ and its L1 norm is
$\varepsilon/2$ exactly for $\varepsilon>0$.

To connect this \emph{specific} optimization example to the wall
model below, choose $v(x)=(0,\tfrac12 x_+)$ in
Theorem~\ref{thm:kink-wall-bridge}. Its selected translation connection
has displacement $(0,-\varepsilon/2)$ around the stated rectangle,
exactly the same vector as the optimization mismatch. This is a
constructed mathematical identification, not an identification of the
archived M4a optimization or any physical connection.
\end{example}
\begin{proof}
For the second single adjustment, $x_1+2x_2\ge2\varepsilon$ and
$x\ge0$ imply $x_1+x_2\ge\varepsilon$, with equality only at
$(0,\varepsilon)$. The first single solution is immediate. Starting
from $(\varepsilon,0)$, the combined inequality requires
$(x_1-\varepsilon)+2x_2\ge\varepsilon$, so the L1 distance is at
least $\varepsilon/2$, uniquely attained by
$(\varepsilon,\varepsilon/2)$. Starting from $(0,\varepsilon)$,
$x_1\ge\varepsilon$ forces L1 distance at least $\varepsilon$,
uniquely attained at $(\varepsilon,\varepsilon)$. The wall equality
then follows by substituting its jump $J=(0,1/2)$ into
Theorem~\ref{thm:kink-wall-bridge}.
\end{proof}

'''
assert needle in s;s=s.replace(needle,insert+needle,1)
s=s.replace('Proving local uniform convergence of the actual optimization maps,\nresolving their selection and degeneracies, and recording the vector\nstates would provide a testable bridge to that proposition.', 'Theorem~\\ref{thm:lp-tangent-map} supplies sufficient LP conditions\nfor the required locally uniform tangent maps, including degenerate\nbases; Example~\\ref{ex:l1-order-kink-bridge} constructs a complete\noptimization-to-wall toy bridge. For the deposited model those\nconditions, flux selection and degeneracies remain unverified, and\nthe vector states must be recorded before identifying its coefficient.')
needle='The historical fit code and data are\nidentified in the accompanying revision evidence.'
replacement='The historical fit code and data are\nidentified in the accompanying revision evidence. Its pinned L1-MOMA\nengine minimizes an unweighted sum of positive and negative deviation\nvariables with a $5000$ cap on each; the separately generated weights\nused by the engine for other objectives do not appear in this MOMA\nobjective. The wild-type-relative bounds are affine in $\\varepsilon$\nfor fixed reaction indices and reference flux.'
assert needle in s;s=s.replace(needle,replacement,1)
p.write_text(s)
