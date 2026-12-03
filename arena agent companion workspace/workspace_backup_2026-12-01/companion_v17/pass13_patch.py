from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text()
s=s.replace('with numerical\nevidence across $375$ configurations in the project repository.','The $375$ historical point-cloud configurations use different maps\nand a moving nearest-neighbor projection, and therefore do not test\nthat fixed-set operator (Remark~\\ref{rem:cloud-vs-fixed}).')
s=s.replace('seven maps, computing the product analytically, and\nverifying numerically that the bound holds throughout the dimensional\nrange $d\\in\\{2,3,5,10,20\\}$.','seven maps and computing the product analytically. Sampled pairwise\nquotients in five dimensions provide consistency checks, not proofs\nof the global bound.')
s=s.replace('$s_{i}\\in[0,1)$\nare mixing', '$s_{i}\\in[0,1]$\nare mixing')
s=s.replace('Invariance of $X=[-1.5,1.5]^{d}$ requires $C\\leq B$, i.e.\\','This particular one-step box estimate ensures invariance if\n$C\\leq B$, i.e.\\')
s=s.replace('on the enlarged box. (On the smaller box $[0,1]^{d}$ the hypothesis\nfails: the chain\'s image reaches approximately $[-1.0,1.01]^{d}$ on\nthe low side and $1.15$ on the high side.)','on the enlarged box. The intermediate expansion need not preserve\n$[0,1]^d$; this calculation alone does not decide whether the full\ncomposite preserves that smaller set for a particular choice of maps.')
s=s.replace('is verified to\nhold at the sampled dimensions $d\\in\\{2,3,5,10,20\\}$\n(Remark~\\ref{rem:lip-numerical}).','holds analytically in every finite dimension. Random-pair checks at\nfive dimensions provide only numerical consistency checks\n(Remark~\\ref{rem:lip-numerical}).')
s=s.replace('over $2{,}000$ random pairs $(x,y)\\in X\\times X$ for each of','over $2{,}000$ random pairs $(x,y)\\in[-1,1]^d\\times[-1,1]^d$ for each of')
s=s.replace('The numerical\nestimates stay below the analytic bound in every configuration; the\nworst-case numerical product across all five dimensions is\n$\\prod_{i=1}^{7}\\widehat{\\Lip}(f_{i})=0.674<0.698$ (analytic bound),\nwhich is a product of sampled lower estimates of the individual\nLipschitz constants,','The numerical\nestimates stay below the analytic bound to the source tolerance; the\nreported $0.674155$ is the product of the seven per-optic maxima\nover the five dimensions, which can come from different models. It is\na product of sampled lower estimates of the individual\nLipschitz constants,')
s=s.replace('their composite preserves $X=[-1.5,1.5]^{d}$. Historical runs\niterated it from compact starting subsets at five\naveraging strengths, with the Hausdorff distance\nbetween successive iterates fit to a geometric tail.','their composite preserves $X=[-1.5,1.5]^{d}$. The historical\npoint-cloud runs instead use different forward maps and update each\nfinite cloud by nearest neighbors in the current cloud, not projection\nonto the fixed convex set $\\mathcal K$. They fit Hausdorff distances\nbetween successive clouds; the fixed-set bound does not directly\napply to that moving-set update (Remark~\\ref{rem:cloud-vs-fixed}).')
s=s.replace('Sharper analytic bounds and a reconciliation of the reported tail\nstatistics are open.','The source-level distinction in Remark~\\ref{rem:cloud-vs-fixed}\nexplains why comparison with this fixed-set bound is not valid.\nSharper bounds on the full moving-cloud dynamics remain open.')
s=s.replace('separately in Theorem~\\ref{thm:unconditional-banach}; reconciling the\nhistorical implementations and factors with its bound remains open.', 'separately in Theorem~\\ref{thm:unconditional-banach}; the source\nimplementations are distinct, as detailed in\nRemark~\\ref{rem:cloud-vs-fixed}.')
s=s.replace('report records fitted $q<1$ in every configuration; these are not\ncertificates that the underlying maps are contractions. Of the $375$ configurations, $152$ have a\nclean geometric tail with $q<1$ and $R^{2}\\geq0.9$; $219$ reach\nmachine precision;', 'CSV labels the fits as below one, but three fitted values round to\n$1.000000$ and arise from zero tails replaced by $10^{-15}$. These\nare not certificates that the underlying maps are contractions. Of\nthe $375$ configurations, $152$ carry the code\'s confirmed label,\nand $219$ its strong-converged label (final distance below $10^{-10}$);')
s=s.replace('For $d\\in\\{10,20\\}$ the regular-grid and hypercube-corner starting\nsets are replaced by a $27$-point Halton low-discrepancy sample\nand a deterministic $8$-corner subsample, keeping the point-cloud\nsize tractable so the Hausdorff computation stays $O(N^{2}d)$. The historical summary reports fitted $q<1$ in all $375$\nconfigurations; the four listed have lower fitted $R^2$.', 'At every tested dimension the three starts are a $27$-point Halton\ncloud, a $27$-point seeded random cloud, and a deterministic corner\nsubsample of size $\\min(8,2^d)$. The Hausdorff computation uses\n$O(N^{2}d)$ work. The fit replaces zero tail distances by\n$10^{-15}$, so a numerical $q$ and $R^2$ can be dominated by a floor;\nthe four listed have lower fitted $R^2$.')
s=s.replace('The reported $q<1$\nvalues are tail fits, not proofs of global contraction;', 'The reported fit labels are not proofs of global contraction;')
s=s.replace('summary reports $q<1$ as a fitted factor for the $150$ cases; it\ndoes not establish contraction for the rotated maps.', 'summary labels these fits below one, but some rounded factors equal\none after zero-tail flooring; it does not establish contraction for\nthe rotated maps.')
s=s.replace('factors exceed $0.698$. Audit the source implementations and each\nexpansion profile, and derive bounds for the actual realized', 'factors exceed $0.698$. The source implementations and selected\nprofile checks are distinguished in Remark~\\ref{rem:cloud-vs-fixed};\nfully analyze the expansion profiles and derive bounds for the actual realized')
needle='\\begin{remark}[Historical base and expansion-control fits]'
insert=r'''
\begin{remark}[Fixed-set versus moving-cloud updates]
\label{rem:cloud-vs-fixed}
The deposited per-optic script uses the tanh maps above, whereas the
base iteration script uses different affine/sinusoidal maps and the
extension uses clipped affine/sinusoidal maps. The latter two scripts
update a finite cloud $K$ by taking, for each $z\in T(K)$, one nearest
point $p_K(z)$ \emph{in the current cloud}, then outputting
$(1-\lambda)z+\lambda p_K(z)$. The cloud changes each iteration, is
generally nonconvex, and nearest points need not be unique. This is
not the fixed convex projection in Proposition~\ref{prop:treg-lip}.

Indeed, for a singleton cloud $K=\{x\}$, the update is
$x\mapsto(1-\lambda)T(x)+\lambda x$, whose Lipschitz bound is
$\lambda+(1-\lambda)q$ if $T$ is $q$-Lipschitz. For $T(x)=qx$ with
$0<q<1$, this bound is exact and exceeds $q$ for $\lambda>0$.
For multi-point clouds there is no general continuity in Hausdorff
distance: take $T\equiv0$ and $K_\delta=\{-1,1+\delta\}$,
$L_\delta=\{-1-\delta,1\}$ in $\mathbb R$. Their input Hausdorff
distance tends to zero, but their updated singleton clouds are
$\{-\lambda\}$ and $\{\lambda\}$, at distance $2\lambda$. Thus the
fixed-convex-set contraction theorem cannot be transferred to this
algorithm without further hypotheses.

The pinned source functions reproduce the base grid control fits
$0.518237$ and $0.707457$ for $\lambda=0.5$ and $0.7$, and selected
extension rows. The reported per-optic product $0.674155$ is also
reproduced from the seeded random-pair calculation. The three source
scripts, CSVs and targeted checks are in
\texttt{evidence/contraction\_pass13/} and
\texttt{checks/contraction\_source\_audit.py}. These checks do not
reproduce every one of the $375$ source trajectories or establish
any semantic optic realization.
\end{remark}

\begin{proposition}[The historical base control is already contractive]
\label{prop:base-control-contraction}
For the unregularized two-dimensional expansion-control composite in
\texttt{t\_iteration\_simulation.py}, restricted to $[0,1]^2$, the
composite maps the square into itself and is Lipschitz with constant
at most $0.137$. Thus expansion in one component map does not make
this particular composite noncontractive.
\end{proposition}
\begin{proof}
The first source map sends the square into
$[0.05,0.65]\times[0.1,0.8]$. The expansion-control map followed by
$f_3$ sends that rectangle inside $[0,1]^2$; direct substitution of
the source formulas shows that the remaining four maps send the
resulting rectangle into the square as well. On the relevant ranges,
Euclidean Lipschitz bounds for $f_1,\ldots,f_7$ are, respectively,
\[
 0.7,\quad \sqrt{1.15^2+(0.03\pi)^2+0.55^2},\quad 0.55,\quad
 0.65+0.1\pi\sqrt2,\quad 0.7,\quad 0.5+0.05\pi,\quad 0.55.
\]
For $f_4$ the bound uses $|x|,|y|\le1$ on its input rectangle;
the sine and cosine derivatives bound the other nonlinear terms.
The product is approximately $0.136233<0.137$. Hence the bare
composite is a contraction on the square. This conclusion concerns
only the source's base control, not the extension's other profiles.
\end{proof}

'''
assert needle in s;s=s.replace(needle,insert+needle,1)
p.write_text(s)
