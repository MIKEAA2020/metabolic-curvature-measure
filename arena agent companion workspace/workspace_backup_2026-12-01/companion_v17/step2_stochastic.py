from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text()
a=s.index('\\item[\\textbf{C.}] (Holonomy-area scaling)');b=s.index('\\item[\\textbf{E.}]',a)
s=s[:a]+r'''\item[\textbf{C.}] (Open-path area scaling) For the explicitly
specified free Brownian perturbation in Theorem~\ref{thm:levy-3half},
the mean signed area is $\pi a^2$ and the first-chaos fluctuation has
standard deviation $C_{\mathrm{fat}}a^{3/2}$ with
$C_{\mathrm{fat}}=\sqrt{5\nu}/2$. The full variance includes an
additional quadratic-chaos contribution and is given exactly by
that theorem. This open-path observable is not automatically a
closed-loop gauge-invariant holonomy. The historically fitted
$c_1a^2+c_2a^{3/2}$ is a separate phenomenological model, not its mean.
\item[\textbf{D.}] (Repeated-loop fatigue) The historical simulations
use the operational model $F_k=a_k\kappa_{\mathrm{op}}(a_k)+
C_{\mathrm{fat}}a_k^{3/2}+\eta_k$ and compare threshold crossings.
This is a test of that stipulated model, not a geometric derivation of
the deterministic term, a deterministic safety guarantee, or a
statistical bound for unrestricted noise. A probabilistic sufficient
condition under explicit variance assumptions is given in
Proposition~\ref{prop:fatigue-probability}.
'''+s[b:]
a=s.index('\\begin{remark}[Three objects, one family]');b=s.index('\\begin{remark}[Recommended experimental ordering]',a)
s=s[:a]+r'''\begin{remark}[Curvature, operational coefficient, and depth]
\label{rem:kappa-family}
The geometric $\kk$ of Definition~\ref{def:kv}, the historical
operational amplitude function $\kappa_{\mathrm{op}}(a)$, and the
loop-averaged depth $D_V(a)$ are different typed quantities. The
radial calculation $D_V(a)=a^2$ does not by itself prove
$\kappa_{\mathrm{op}}(a)=\kk=a^2$ or convert a factor of amplitude to
loop area. Deriving such an identity requires an explicit connection,
positive margin, loop normalization, and state map. Until that bridge
is established, the historical $a\kappa(a)$ in the numerical
fatigue model is a stipulated operational term.
\end{remark}

\begin{remark}[Fluctuation versus operational convention]
\label{rem:fatigue-convention}
The quantity $C_{\mathrm{fat}}a^{3/2}$ is the standard deviation of
one centered Gaussian \emph{component} of the stochastic area, not a
deterministic drift or a bound on its realizations. The historical
simulations insert it as a deterministic model term; that convention
may be tested as a phenomenological choice, but calling one standard
deviation a conservative upper envelope requires an independently
specified probability level and distribution. The full stochastic
variance also contains the second-chaos term in
Theorem~\ref{thm:levy-3half}. The value $c_2=0.0500$ is the chosen
first-chaos coefficient at $\nu=0.002$; the synthetic $n=4$ fit
$0.0526$ differs by $5.2\%$ and is a calibration-recovery check, not
an independent derivation.
\end{remark}

\begin{proposition}[A distribution-free one-sided safety bound]
\label{prop:fatigue-probability}
Let $S=\sum_{k=1}^K F_k$ be a real random variable with mean $\mu<1$
and finite variance $V$. If the model declares survival whenever
$S<1$, then
\[
 \mathbb P(S\ge1)\le\frac{V}{V+(1-\mu)^2}.
\]
In particular the upper bound is at most $\delta\in(0,1)$ if
$\mu+\sqrt{(1-\delta)V/\delta}\le1$. If survival additionally
requires every prefix to stay below one, this endpoint statement
suffices only when the $F_k$ are nonnegative almost surely; otherwise
prefix risks require separate bounds. Variances and covariances of all
noise terms must be included in $V$; independence is not presumed.
\end{proposition}
\begin{proof}
Cantelli's one-sided Chebyshev inequality applied to $S-\mu$ gives the
bound. Nonnegative increments make every prefix at most $S$.
\end{proof}

'''+s[b:]
a=s.index('\\subsection{L\\\'evy $\\alpha$-stable first-passage derivation of the');b=s.index('\\subsection{The CPTP--Zeno lift',a)
new=r'''\subsection{Exact open-path Brownian area and the $3/2$ component}
\label{sec:verdict-levy}
Let $W=(W_1,W_2)$ have independent standard Brownian components,
$\gamma_a(t)=a(\cos2\pi t,\sin2\pi t)$ for $0\le t\le1$,
and $\widetilde\gamma=\gamma_a+\sigma W$. Define the signed
\emph{open-path} Stratonovich integral
\[
 H=\frac12\int_0^1(\widetilde x\circ d\widetilde y-
                    \widetilde y\circ d\widetilde x).
\]
The two cross quadratic covariations vanish, so It\^o and
Stratonovich conventions agree for this antisymmetric expression.
Since $W(1)\ne0$ almost surely, the perturbed path is generally not
closed. A closed-path or gauge-invariant holonomy claim requires a
specified closure and a new calculation.

\begin{lemma}[Exact Brownian expansion]\label{lem:ito-expand}
For $a,\sigma>0$,
\begin{equation}\label{eq:H-expand}
 H=\pi a^2+\sigma a\,G+\sigma^2 X_2,
 \qquad X_2=\tfrac12\int_0^1(W_1\,dW_2-W_2\,dW_1),
\end{equation}
where $G$ is centered Gaussian with variance $5/4$, $X_2$ is a
centered, non-Gaussian second-Wiener-chaos variable with variance
$1/4$, and $\operatorname{Cov}(G,X_2)=0$. The expansion terminates
exactly: there are no higher-order stochastic terms.
\end{lemma}
\begin{proof}
Direct expansion gives
\[
 G=\tfrac12\int_0^1(\cos2\pi t\,dW_2-\sin2\pi t\,dW_1)
 +\pi\int_0^1(W_1\cos2\pi t+W_2\sin2\pi t)\,dt.
\]
Stochastic Fubini rewrites this as an It\^o integral with deterministic
integrands $-\sin2\pi t$ for $W_1$ and $1-\tfrac12\cos2\pi t$
for $W_2$. The It\^o isometry yields
$\operatorname{Var}G=\int_0^1[\sin^2(2\pi t)+
(1-\tfrac12\cos2\pi t)^2]dt=5/4$. The two area integrals are
orthogonal by zero cross-variation, and each has variance $1/2$;
therefore $\operatorname{Var}X_2=1/4$. Orthogonality of first and
second Wiener chaoses gives the covariance zero; they need not be
independent. Nonzero elements of the second homogeneous Wiener chaos
are not Gaussian. The integrand is quadratic in $\sigma$, so no
higher powers occur.
\end{proof}

\begin{theorem}[Exact variance and crossover]\label{thm:levy-3half}
Under the additional modeling ansatz $\sigma^2=\nu a$ with fixed
$\nu>0$,
\begin{equation}\label{eq:cfat-formula}
 \mathbb EH=\pi a^2,\qquad
 \operatorname{Var}(H)=\tfrac{5\nu}{4}a^3+\tfrac{\nu^2}{4}a^2,
 \qquad C_{\mathrm{fat}}=\tfrac{\sqrt{5\nu}}2.
\end{equation}
The first-chaos standard deviation is $C_{\mathrm{fat}}a^{3/2}$,
and the area-chaos standard deviation is $(\nu/2)a$. They are equal
at $a=\nu/5$. For fixed $\nu$ the \emph{total} standard deviation
is asymptotic to $(\nu/2)a$ as $a\downarrow0$; the first-chaos term
is larger when $a>\nu/5$.
\end{theorem}
\begin{proof}
Substitute $\sigma^2=\nu a$ into Lemma~\ref{lem:ito-expand} and use
zero covariance. Equating the two variance contributions gives the
crossover. The first-passage density alone does not imply the noise
ansatz or identify a physical fatigue observable with this area
integral; those links require independent modeling.
\end{proof}

\begin{remark}[Independent numerical check and historical fits]
\label{rem:levy-numerical}
A new independent It\^o-grid check with $24{,}000$ paths and $1500$
steps estimates the linear and area variances as $1.2488$ and
$0.2515$, against $1.25$ and $0.25$, respectively; at five amplitudes
including both sides of $a=\nu/5$, sampled total standard deviations
agree with the exact formula to within $0.3\%$ in that run. This is a
finite-grid simulation check, not a proof or a rerun of the historical
fitting code. The earlier single-power fit $1.479$ and its reported
bootstrap interval are historical model outputs; neither validates a
universal $3/2$ total-small-amplitude law nor justifies an additive
standard-deviation decomposition.
\end{remark}
\begin{figure}[htbp]
\centering
\includegraphics[width=0.85\columnwidth]{stochastic_area_v17.png}
\caption{Exact open-path Brownian-area standard deviation and its two
orthogonal-chaos components at $\nu=0.1$. The total is the root sum of
squares, not the sum of standard deviations; the components cross at
$a=\nu/5=0.02$. The figure shows analytic curves, not the historical
Monte Carlo points.}
\label{fig:levy-3half}
\end{figure}

'''
s=s[:a]+new+s[b:]
s=s.replace('the L\\\'evy-stable first-passage derivation that fixes both\nthe $3/2$ exponent and the exact coefficient of the fatigue term of\nClaims~C and~D;', 'the exact open-path Brownian-area calculation, separating the\n$3/2$ first-chaos scale from the total fluctuation law;')
s=s.replace('holonomy-area scaling and the $3/2$ fatigue correction persist\nfrom $n=3$ to $n=4$ without modification.', 'the stated radial depth law is dimension-independent. Extending\nthe open Brownian-area fluctuation model to $n=4$ requires an explicit\nnoise process and observable; its coefficient is not automatic.')
s=s.replace('& $3.1386$, $0.0526$, $13.33$ & $R^2=0.9999972$ & $\\leq 4.5\\%$', '& $3.1386$, $0.0526$, $13.33$ & $R^2=0.9999972$ & $\\leq 5.2\\%$')
s=s.replace('the synthetic scaling data and recovers it within $5\\%$', 'the synthetic scaling data and recovers it within $5.2\\%$')
s=s.replace('the derived reading of the\n$C_{\\mathrm{fat}}$ term is a standard deviation', 'the derived reading of the\n$C_{\\mathrm{fat}}$ term is a first-chaos standard deviation')
p.write_text(s)
