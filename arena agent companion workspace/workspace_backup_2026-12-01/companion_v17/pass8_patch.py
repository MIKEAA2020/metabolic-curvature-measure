from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text()
s=s.replace('Two rotations about \\emph{distinct} axes (e.g.\\\n$R_z(\\alpha_1)R_x(\\alpha_2)$ vs $R_x(\\alpha_2)R_z(\\alpha_1)$) no\nlonger commute, and the small-angle commutator is', 'Rotations about \\emph{distinct} axes (e.g.\\\n$R_z(\\alpha_1)R_x(\\alpha_2)$ vs $R_x(\\alpha_2)R_z(\\alpha_1)$)\nneed not commute; special angles can still commute. The small-angle\ncommutator is')
s=s.replace('with Frobenius norm $\\sqrt{2}\\,\\alpha_1\\alpha_2$ (each', 'with leading Frobenius norm $\\sqrt{2}\\,|\\alpha_1\\alpha_2|$ (each')
s=s.replace('prediction specific to $n\\geq 4$; it cannot be tested at $n=3$ by any\nexperimental design.', 'prediction for the declared $SO(n-1)$ prototype when $n\\ge4$;\nit is absent in the declared $SO(2)$ prototype at $n=3$. Other\nmodel choices require their own analysis.')
s=s.replace('These are historical outputs, not independently reproduced here. The\nfirst value is an agreement residual', 'The pinned source function was rerun with its seed, reproducing\nthese aggregate outputs; this is a synthetic-code reproduction, not\nan independent experimental measurement. The first value is an agreement residual')
s=s.replace('The historical trials have not been independently rerun.', 'The pinned source trials have been rerun with the archived seed;\nthis is not an independent experiment.')
s=s.replace('(a)~Claim~A:\nreported synthetic held-out margin erosion;', '(a)~Claim~A:\nsynthetic in-sample margin-erosion fit (not held-out);')
s=s.replace('A & slope $=1$ & $0.9976$ & $R^2=0.9983$ & $0.24\\%$', 'A & slope $=1$ & $0.9976$ & $R^2=0.9983$ & $0.24\\%$')
s=s.replace('remaining rows use analogous synthetic-model predictions. Claim~D', 'remaining rows use analogous synthetic-model predictions. The A\nregression is fit and scored on the same 20 generated points, not a\nheld-out evaluation. Claim~D')
s=s.replace('Other rows are historical\noutputs not independently rerun in this pass.', 'Pinned source functions for A, B, C and E were rerun with their\narchived seeds; this reproduces code output, not empirical validation.')
s=s.replace('signed residuals;\n$T_{\\mathrm{loop}}=0.40$', 'different residual definitions in each condition; the numerical\ncomparison is synthetic and not a gauge-invariant controlled test;\n$T_{\\mathrm{loop}}=0.40$')
s=s.replace('The synthetic $n=4$ table reports a commutator fit coefficient', 'The reproduced synthetic $n=4$ source reports a commutator fit coefficient')
s=s.replace('archived runs have not been independently reproduced in this pass.', 'pinned A, B, C and E functions were rerun with their original seeds;\nthose reruns are not independent physical experiments.')
# Label A at target-definition level separately from source implementation.
s=s.replace('(Held-out margin erosion) $\\kk$ predicts held-out\nmargin erosion', '(Proposed held-out margin erosion) $\\kk$ predicts held-out\nmargin erosion')
s=s.replace('with linear-regression slope $\\approx 1$ and $R^2\\geq 0.9$.', 'with linear-regression slope $\\approx 1$ and $R^2\\geq 0.9$.\nThe historical $n=4$ example does not implement a held-out fit.')
pos=s.index('\\begin{proposition}[What the historical $n=4$ Euler product computes]')
text=r'''\begin{remark}[What the $n=4$ A, B, C and E scripts actually test]
\label{rem:n4-synthetic-source}
The pinned A function draws $20$ amplitudes and noises, constructs
$(a+\delta)^2$, and fits and scores a regression on those same $20$
points. No training/held-out split or independent experiment is
implemented, despite the archived plot's ``held-out'' label. B uses
synthetic angles built from $\pi a^2$ plus noise. C explicitly plants
$0.05a^{3/2}$ in its generated data before fitting the coefficient;
its commutator calculation is a separate matrix identity check.
Re-executing the pinned functions with their seeds reproduces their
reported numerical summaries, but does not validate those predictions
in an external system.

The E implementation uses a signed $z$-coordinate residual in the
loop condition, a \emph{nonnegative rotation-angle magnitude} for the
no-loop control, and a signed $y$-coordinate residual for the
noncommuting sequence. It also uses different noise scales: $0.005$
for the loop and sequence versus $0.1$ for the control. In particular,
the control magnitude is positive even under centered random rotation
noise, so its large ratio to its bootstrap standard error is not a
matched test of a signed zero-mean control. The signed coordinate
extractions are basis-dependent unless the axes and all related data
are transformed together; no general gauge-invariance follows from
the reported $T$ values. The source's noiseless sequence residual is
zero when its stipulated correction is zero, and depends on how that
correction is applied (Proposition~\ref{prop:n4-correction-order}).
The historical ratios $0.396$, $11.473$ and $22.216$ therefore do not
alone establish physical discrimination or a gauge-invariant law.
\end{remark}

\begin{proposition}[Correction-order dependence of the synthetic E residual]
\label{prop:n4-correction-order}
Let $Z(t),X(t)$ be the standard $z$- and $x$-axis rotations in $SO(3)$,
and define the source's noiseless residual for angles $A,B$ and
correction $c$ by
\[
 R(c)=Z(A+c)X(B+c)Z(-c)X(-c)\,[Z(A)X(B)]^T.
\]
Then $R(0)=I$. For the locally corrected product
$[Z(A+c)Z(-c)] [X(B+c)X(-c)]$ the residual is $I$ for every $c$.
Moreover, for the source's signed readout
$y(c)=\operatorname{atan2}(-R(c)_{20},R(c)_{00})$ near $c=0$,
\[
 y(c)=c\sin B\cos A+O(c^2).
\]
Thus the source residual can arise from its prescribed global ordering
of the noncommuting corrections; it is not forced to equal $AB$ at
$c=0$.
\end{proposition}
\begin{proof}
At $c=0$ the first product is exactly $Z(A)X(B)$. The local
corrections cancel adjacent rotations about the same axes. For the
last claim, differentiate the displayed matrix product at $c=0$:
$-R'_{20}(0)=\sin B\cos A$, while $R_{00}(0)=1$ and $R_{20}(0)=0$.
The derivative of $\operatorname{atan2}$ at $(0,1)$ gives the stated
first-order term. Smoothness supplies the remainder.
\end{proof}

'''
s=s[:pos]+text+s[pos:]
p.write_text(s)
