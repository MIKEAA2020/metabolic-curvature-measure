from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text()
s=s.replace('Let $C=[0,B]^d$ with $B>0$, $P_C$ be Euclidean projection onto $C$,\nand let $f:C\\to\\mathbb R^d$ be $L$-Lipschitz with $\\|f\\|\\le M$.','Let $C\\subseteq\\mathbb R^d$ be nonempty, closed and convex, let\n$P_C$ be Euclidean projection onto $C$, and let\n$f:C\\to\\mathbb R^d$ be $L$-Lipschitz with $\\|f\\|\\le M$.\nIn particular, coordinatewise clipping is projection when\n$C=[0,B]^d$ with $B>0$.',1)
a=s.index('\\label{thm:projected-bridge}');b=s.index('\\end{proof}',a)+len('\\end{proof}')
insert=r'''

\begin{proposition}[Natural residual and conditional error bound]
\label{prop:projected-natural-residual}
For a nonempty closed convex $C\subseteq\mathbb R^d$, a continuous
$f:C\to\mathbb R^d$, and any fixed $\alpha>0$, define
\[
 R_\alpha(x)=x-P_C(x+\alpha f(x)),\qquad x\in C.
\]
Then $R_\alpha$ is continuous and $R_\alpha(x)=0$ exactly when
$f(x)\in N_C(x)$, the projected equilibrium condition. If $f$ is
$L$-Lipschitz, $R_\alpha$ is $(2+\alpha L)$-Lipschitz. A small
residual alone need not bound distance linearly to an equilibrium.

If, in addition, $f$ is strongly antimonotone with constant $m>0$,
meaning $\langle f(x)-f(y),x-y\rangle\le-m\|x-y\|^2$ for all
$x,y\in C$, and $0<\alpha<2m/L^2$, then there is a unique
projected equilibrium $x^*$ and
\[
 \|x-x^*\|\le\frac{\|R_\alpha(x)\|}{1-q},\qquad
 q=\sqrt{1-2\alpha m+\alpha^2L^2}<1.
\]
This additional global condition is not asserted for H/I/J.
\end{proposition}
\begin{proof}
The projection characterization $u=P_C(z)$ iff
$z-u\in N_C(u)$ gives the zero-residual equivalence. Projection is
nonexpansive, giving continuity and the stated Lipschitz bound. The
counterexample $C=[-1,1]$, $f(x)=-x^3$, $\alpha=1$ has the sole
equilibrium $0$ and $R_1(x)=x^3$ on $C$, so the ratio of distance to
residual is unbounded near zero.

Under strong antimonotonicity, expansion of squared norms gives
$\|(x+\alpha f(x))-(y+\alpha f(y))\|\le q\|x-y\|$.
Consequently $G=P_C(I+\alpha f)$ is a contraction on the complete
metric space $C$. Its unique fixed point is the projected equilibrium.
The bound follows from
$\|x-x^*\|\le\|x-G(x)\|+\|G(x)-G(x^*)\|$.
\end{proof}
'''
s=s[:b]+insert+s[b:]
needle='The later interval calculation described in\nRemark~\\ref{rem:projected-certificates}'
replacement=r'''For the equilibrium search, the earlier diagnostic used the continuous
natural residual $\|R_1(x)\|_\infty$ of
Proposition~\ref{prop:projected-natural-residual}, with the numerical
time scale $\alpha=1$ in the deposited units. The initial free-face
solve based on the $t=100$ inferred active set succeeded for J but
failed for H and I; H's returned point also violated an active-face
sign. A later penalty trajectory to $t=1000$ supplied different
candidate active sets for the root search. The resulting floating-point
candidate residuals were approximately $1.08\cdot10^{-13}$,
$8.17\cdot10^{-14}$ and $1.92\cdot10^{-13}$ for H, I and J; raw
rate infinity norms were approximately $997$, $1095$ and $1866$,
respectively. These residuals are not state-error bounds, and the
penalty trajectories do not prove convergence or identify all basins.
The large raw rates are dominated by the boundary constraint forces,
not by unconstrained equilibrium.

The later interval calculation described in
Remark~\ref{rem:projected-certificates}'''
assert needle in s;s=s.replace(needle,replacement,1)
p.write_text(s)
