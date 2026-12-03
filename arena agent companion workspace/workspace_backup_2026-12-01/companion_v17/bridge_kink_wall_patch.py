from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text();needle='\\begin{proposition}[Gaussian smoothing and finite-node resolution]'
insert=r'''
\begin{theorem}[A constructed kink--wall transport bridge]
\label{thm:kink-wall-bridge}
Let $v:(-r,r)\to\mathbb R^m$ be continuous, $C^2$ on each side of
$0$ with bounded one-sided second derivatives and finite one-sided
first derivatives $a_-=v'(0-)$ and $a_+=v'(0+)$. Write
$J=a_+-a_-$. On the two half-planes $x<0$ and $x>0$ choose the
trivial affine fiber $p\in\mathbb R^m$ with translation transport
\[
 dp=-A,\qquad A=v'(x)\,dy.
\]
For $0<\varepsilon<r$, transport around the counterclockwise
rectangle with vertices $(-\varepsilon,-\varepsilon/2)$,
$(\varepsilon,-\varepsilon/2)$, $(\varepsilon,\varepsilon/2)$,
$(-\varepsilon,\varepsilon/2)$, with no additional reset at either
crossing. Let $\Delta p$ be the final minus initial fiber coordinate.
Then
\begin{align*}
 \Delta p&=-\varepsilon\bigl(v'(\varepsilon)-v'(-\varepsilon)\bigr)
             =-\varepsilon J+O(\varepsilon^2),\\
 v(\varepsilon)-2v(0)+v(-\varepsilon)
          &=\varepsilon J+O(\varepsilon^2).
\end{align*}
If $v$ is affine on each side, both remainders vanish: the negative
wall-transport displacement equals the vector centered second
\emph{difference}, and the $L^1$ norm of either is
$\varepsilon\|J\|_1$. For a chosen linear margin
$h(p)=h_0+\ell(p-p_0)$, with $h_0>0$, the leading relative positive
endpoint loss is
\[
 \frac{[h(p_0)-h(p_{\rm end})]^+}{h_0}
 =\frac{\varepsilon[\ell(J)]^+}{h_0}+O(\varepsilon^2).
\]
The latter is a margin readout of this constructed transport, not an
identification with the smooth-stratum $\kk$ of
Definition~\ref{def:kv}.
\end{theorem}
\begin{proof}
The horizontal rectangle edges contribute zero to $\int A$. The right
vertical edge contributes $\varepsilon v'(\varepsilon)$ and the left
one contributes $-\varepsilon v'(-\varepsilon)$; integrating the
translation equation gives the first identity. Bounded one-sided
second derivatives give $v'(\pm\varepsilon)=a_\pm+O(\varepsilon)$.
Integrating the one-sided derivative expansions from zero gives the
second identity. In the affine case the equalities are exact.
The linear margin formula follows from the 1-Lipschitz positive-part
function. For fixed $h_0>0$, the margin stays positive along the
entire loop for all sufficiently small $\varepsilon$, since the
one-sided derivatives are bounded and each vertical segment has
length $\varepsilon$.

Distributionally, $dA=v''(x)\,dx\wedge dy$ includes the atomic wall
term $J\delta_0(dx)\wedge dy$; in the piecewise-affine case the
one-sided smooth curvatures vanish and this defect alone gives the
linear transport. The tangential forms jump by $J\,dy$, so the
matched-tangential hypotheses of
Theorem~\ref{thm:nonabelian-wall-coefficient} do not hold when
$J\ne0$. This example is an additive translation connection, not a
matrix $SO(n)$ holonomy or a physical reset model.
\end{proof}

\begin{remark}[What the constructed bridge does and does not identify]
\label{rem:kink-wall-bridge-scope}
Theorem~\ref{thm:kink-wall-bridge} gives an explicit connection from a
flux-map kink to a closed-loop transport observable and a selected
margin readout. It is a construction, not a canonical consequence of
$v$: replacing $A$ by $c\,v'(x)dy$ leaves $v$ unchanged but multiplies
the transport by the arbitrary scalar $c$, including $c=0$. Thus the
flux kink or its scalar norm alone cannot identify a unique physical
connection, a seven-optic realization, or the M4a sequential L1-MOMA
order-mismatch vector. Verifying those identifications requires the
actual state bundle, transport law, wall transitions and optimization
map limits. Nor is the singular wall coefficient the finite smooth
$\kk$ in Definition~\ref{def:kv}: a separate regularization or
measure-valued definition is needed.

For a smooth $v_\sigma$, the same rectangle and constructed connection
instead give $-\Delta p=2\varepsilon^2v_\sigma''(0)+o(\varepsilon^2)$,
whereas the centered difference is
$\varepsilon^2v_\sigma''(0)+o(\varepsilon^2)$. The factor two is the
rectangle's width-to-height convention, and a norm-based ratio requires
$v_\sigma''(0)\ne0$. Thus even this selected bridge does not equate
finite-scale smoothed observables without their geometric conventions.
\end{remark}

'''
assert needle in s;s=s.replace(needle,insert+needle,1)
s=s.replace('Connecting the\nflux-measure coefficient, sequential adjustment maps, and an actual\ntransport model remains a research task, not a consequence of their\nsimilar exponents.', 'Theorem~\\ref{thm:kink-wall-bridge} supplies an explicit but\nnoncanonical kink-to-wall-transport construction; identifying that\nconstruction with the deposited sequential adjustments or actual\nphysical transport remains a research task, not a consequence of\nsimilar exponents.')
p.write_text(s)
