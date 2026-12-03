from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text()
s=s.replace('This is a test of that stipulated model, not a geometric derivation of\nthe deterministic term, a deterministic safety guarantee, or a\nstatistical bound for unrestricted noise.', 'The scalar stress script uses the same increments for both the\npredicted and constructed threshold crossings; this is an internal\nmodel comparison, not an independent observation, a geometric\nderivation, or a safety guarantee. The $n=4$ implementation also\nneeds the matrix correction in Proposition~\\ref{prop:euler-rotation}.')
s=s.replace('(d)~Claim~D: repeated-loop fatigue in $\\so(3)$ via matrix\nincrements $F_k\\,\\mathfrak{l}_z$; $K_{\\mathrm{pred}}=29$ and\n$K_{\\mathrm{obs}}=30$ (relative error $3.4\\%$).', '(d)~Claim~D: the historical matrix calculation reports\n$K_{\\mathrm{pred}}=29$ and $K_{\\mathrm{obs}}=30$ (relative error\n$3.4\\%$), but its product is not an $SO(3)$ rotation and the\nplotted trace-derived angle is not a rotation angle; see\nProposition~\\ref{prop:euler-rotation}.')
s=s.replace('operational fatigue model, not a physical safety experiment. It shows\n$1.00$ at $(\\mathrm{df},\\sigma_\\eta)=(3,0.01)$. Its rounded heatmap\nalso shows approximately $0.94$ at $(2,0.02)$ and $0.96$ at\n$(3,0.02)$. Therefore the earlier assertion of at least $0.985$ for\nall sampled $\\mathrm{df}\\ge2$, $\\sigma_\\eta\\le0.02$ is incompatible\nwith the plotted values; changing only the definition of ``robust\'\'\ndoes not repair it. The original raw simulation and rounding have not\nbeen independently rerun in this revision.', 'operational fatigue model, not a physical safety experiment.\nA source-level rerun of the pinned script reproduces all $55$ archived\ncells to the deposited four-decimal precision. It gives $1.000$ at\n$(\\mathrm{df},\\sigma_\\eta)=(3,0.01)$, $0.945$ at $(2,0.02)$,\nand $0.965$ at $(3,0.02)$. Therefore the earlier assertion of at\nleast $0.985$ for all sampled $\\mathrm{df}\\ge2$ and\n$\\sigma_\\eta\\le0.02$ is contradicted by the archived and reproduced\nvalues; changing the definition of ``robust\'\' does not repair it.')
needle='At the operating point, the historical model uses\n'
insert=r'''In the source, $K_{\rm pred}$ is the first index with
$\sum_{j\le k}F_j>1$, while $K_{\rm obs}$ is the first index with
$\prod_{j\le k}(1-F_j)<e^{-1}$, using the \emph{same sampled}
$F_j$ in both. Agreement is thus a coupled algebraic model check,
not a prediction against independent measured viability. If neither
threshold is reached by $K_{\max}=200$, the corresponding time is
recorded as infinite; the cell fraction counts such runs as not
confirmed, while the reported means use only runs for which both
crossings are finite.

Student--$t$ noise has unbounded support. A negative $F_j$ makes a
product factor exceed one, and $F_j>1$ makes it negative, so the
product need not remain a physical viability fraction. In the
reproduced operating cell $(3,0.01)$, $83/200$ runs have at least
one negative increment by the earlier of the two crossing times;
at $(1.5,0.10)$, $43/200$ first observed threshold crossings have a
negative product. These are diagnostics of the stipulated code, not
estimates of biological prevalence. The positive-loss comparison in
Proposition~\ref{prop:fatigue-product} requires assumptions that
this unbounded noise model does not meet almost surely.

'''
assert needle in s;s=s.replace(needle,insert+needle,1)
s=s.replace('cell, as shown in the historical image (not independently rerun).', 'cell, as shown in the historical image. The pinned source grid was\nrerun and its stored four-decimal summaries reproduced; both crossing\ntimes share the same sampled increments.')
s=s.replace('and\n$\\mathrm{df}\\le2$ in the infinite-variance regime\n--- and the noise scale across', 'and\n$\\mathrm{df}\\le2$ in the infinite-variance regime\n--- and the Student--$t$ distribution scale across')
s=s.replace('Monte-Carlo seeds per cell.\n\n\\begin{remark}[Historical finite-grid stress outputs]', 'Monte-Carlo seeds per cell. For finite $\\mathrm{df}$,\n$\\sigma_\\eta$ is the Student--$t$ scale parameter, not generally\nits standard deviation: for $\\mathrm{df}>2$ the latter is\n$\\sigma_\\eta\\sqrt{\\mathrm{df}/(\\mathrm{df}-2)}$, and it is infinite\nfor $\\mathrm{df}\\le2$. In the Gaussian limit it is the standard deviation.\n\n\\begin{remark}[Historical finite-grid stress outputs]')
s=s.replace('$(2,0.02)$ and $(3,0.02)$ contradict the earlier $0.985$ lower\nbound;', '$(2,0.02)$ and $(3,0.02)$ are $0.945$ and $0.965$ in the\nreproduced stored grid and contradict the earlier $0.985$ lower bound;')
# Add rigorous finite-product interpretation after the probabilistic theorem.
pos=s.index('\\begin{remark}[Recommended experimental ordering]')
lemma=r'''\begin{proposition}[Coupled cumulative and product thresholds]
\label{prop:fatigue-product}
Let $0\le F_k\le b<1$ for $1\le k\le N$, and set
$S_n=\sum_{k=1}^n F_k$, $V_n=\prod_{k=1}^n(1-F_k)$.
Then
\[
 0\le -\log V_n-S_n
 \le \frac{1}{2(1-b)}\sum_{k=1}^n F_k^2.
\]
If $K_S=\inf\{n\le N:S_n>1\}$ and
$K_V=\inf\{n\le N:V_n<e^{-1}\}$, with $\inf\varnothing=\infty$,
then $K_V\le K_S$ whenever $K_S<\infty$. This is a relation between
two observables of the same increment sequence; it does not assert
that the times are equal or independently measured.
\end{proposition}
\begin{proof}
For $0\le x<1$, the Taylor series yields
$-\log(1-x)-x=\sum_{j\ge2}x^j/j$, which lies between zero and
$x^2/[2(1-x)]$. Sum the inequalities. If $S_n>1$, then
$-\log V_n\ge S_n>1$, so $V_n<e^{-1}$ at that index or earlier.
\end{proof}

'''
s=s[:pos]+lemma+s[pos:]
# Add exact matrix correction before stress subsection.
pos=s.index('\\subsection{Stress test of Claim D')
mat=r'''\begin{proposition}[What the historical $n=4$ Euler product computes]
\label{prop:euler-rotation}
Let $J=T_z$ and $P_k=\prod_{j=1}^k(I-F_jJ)$ for real $F_j$.
On the $xy$ plane, $P_k$ is multiplication by
$\prod_j(1-iF_j)=r_k e^{-i\theta_k}$, with
\[
 r_k=\prod_{j=1}^k\sqrt{1+F_j^2},\qquad
 \theta_k=\sum_{j=1}^k\arctan F_j.
\]
The $z$ coordinate is unchanged. Except when every $F_j=0$,
$P_k\notin SO(3)$; its polar rotational factor has angle
$-\theta_k$ modulo $2\pi$. The archive instead evaluates
$\arccos(\operatorname{clip}((\operatorname{tr}P_k-1)/2))
=\arccos(\operatorname{clip}(r_k\cos\theta_k))$, which is not
in general that rotation angle. Using exact rotations
$\exp(-F_jJ)$ would be a different model and gives the signed
unwrapped angle $-\sum_jF_j$.
\end{proposition}
\begin{proof}
In the $xy$ plane $J$ acts as multiplication by $i$ and the factors
commute; multiply their polar forms. The $xy$ scaling $r_k$ and fixed
$z$ coordinate show $P_k^TP_k=\operatorname{diag}(r_k^2,r_k^2,1)$.
The trace identity follows directly. Exact exponentials have unit
modulus and multiply to the stated rotation.
\end{proof}

\begin{remark}[Reproduction of the archived $n=4$ Claim D run]
A targeted rerun of the pinned function reproduces its reported
$K_{\rm pred}=29$ and trace-derived $K_{\rm obs}=30$. For the same
increments, the angle of the polar rotational factor first exceeds
one at step $29$. At step $30$, its absolute angle is $1.0347$,
the source's clipped-trace value is $1.0226$, and
$\|P_{30}^TP_{30}-I\|_F\simeq0.0576$. This checks the source's
synthetic construction, not an independent biological observation or
a validation of a nonabelian fatigue law. The figure retains its
historical embedded labels; they do not override this correction.
\end{remark}

'''
s=s[:pos]+mat+s[pos:]
p.write_text(s)
