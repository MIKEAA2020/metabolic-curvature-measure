from pathlib import Path
p=Path('companion_categorical_v20.tex');s=p.read_text();sup=Path('illustrative_supplement.tex').read_text()
a=s.index('\\begin{theorem}[A finite envelope--margin curvature bridge]');b=s.index('\\begin{proposition}[Effective finite-family special case]',a);block=s[a:b]
replacement=r'''\begin{proposition}[A baseline obstruction for the Bregman margin]
\label{prop:bregman-envelope-obstruction}
Let $r$ and the budget margin $h_B=b-D_\phi(r,r(x_0))$ satisfy
Proposition~\ref{prop:ard-surrogate}, with $b>0$. For any smooth
vertical curvature action at $x_0$, the ratio-form curvature
$\kappa_{h_B}(x_0)$ of Definition~\ref{def:kv} is zero. Suppose also
that a small coordinate square returns the base and has vertical
transport $p_{\rm end}-p_0=\varepsilon^2F_{12}+O(\varepsilon^3)$,
with all other arguments fixed. Then its relative endpoint loss obeys
\[
 \frac{[h_B(x_0)-h_B(\theta_0,p_{\rm end})]^+}{b}
 =\frac{\phi''(r(x_0))}{2b}\,
  \bigl(D^Vr(x_0)F_{12}\bigr)^2\varepsilon^4+o(\varepsilon^4).
\]
If the displayed coefficient is positive, the leading loss is
quartic in the side length even when the curvature action is nonzero.
If an envelope satisfies $E=r$ near $x_0$ and its raw statistic
$K_E(x_0)>0$, then the ratio identity for a different margin
$h=b-E$ cannot be transferred to $h_B$ at this point.
\end{proposition}
\begin{proof}
Writing $r_0=r(x_0)$ and $D_\phi(u,r_0)=\phi(u)-\phi(r_0)
-\phi'(r_0)(u-r_0)$, the derivative in $u$ vanishes at $u=r_0$.
The chain rule gives $D^Vh_B(x_0)=0$, hence every numerator in the
ratio-form curvature is zero and $\kappa_{h_B}(x_0)=0$.
The transport hypothesis and smoothness give
$r(\theta_0,p_{\rm end})-r_0=\varepsilon^2D^Vr(x_0)F_{12}
+O(\varepsilon^3)$. The second-order Taylor expansion of $\phi$
then yields the displayed expression. Convexity makes the Bregman
divergence nonnegative, so the positive part does not alter this
loss. The final claim follows because $b>0$ while $K_E(x_0)>0$.
\end{proof}

\begin{remark}[Compatibility with the declared surrogate family]
\label{rem:bregman-envelope-obstruction-witness}
The condition $K_E(x_0)>0$ is possible within the finite-code
surrogate family: use one code of length zero, $d(p)=p^2$,
$\tau=\beta=s=1$ and distortion bound $D=0$, so
$r(p)=\psi_1(p^2)^2$. At $p_0=1$,
$r'(1)=4\psi_1(1)\psi_1'(1)>0$. On a two-dimensional Euclidean
base choose local horizontal lifts
$H_1=\partial_{\theta_1}$ and
$H_2=\partial_{\theta_2}+\theta_1\partial_p$, whose bracket is
$\partial_p$. With $E=r$ and $V_{\max}=1$, the raw statistic is
$K_E=r'(1)>0$, whereas the Bregman-budget ratio is zero at the
baseline. For $\phi(u)=u^2/2$ the quartic coefficient above is
strictly positive. This is a counterexample to an unconditional
identification, not an application-specific physical model.
\end{remark}

\begin{remark}[A different, illustrative envelope margin]
A finite envelope $E=\max_jr_j$ can instead be given the deliberately
chosen margins $h_j=b-r_j$. The accompanying illustrative supplement
proves the resulting active-branch ratio identity and a separate
pathwise estimate, with a counterexample showing why inactive branches
matter. Those calculations concern that selected margin, not the
Bregman budget above or an independently specified physical viability
margin.
\end{remark}

'''
s=s[:a]+replacement+s[b:]
old='Definition~\\ref{def:kv}; the constructed special case is given in\nTheorem~\\ref{thm:envelope-margin-bridge}.'
new='Definition~\\ref{def:kv}. A constructed-margin special case is\ndiscussed in the illustrative supplement;\nProposition~\\ref{prop:bregman-envelope-obstruction} shows why it does\nnot extend automatically to the Bregman budget of\nProposition~\\ref{prop:ard-surrogate}.'
assert old in s;s=s.replace(old,new,1)
old='Theorem~\\ref{thm:envelope-margin-bridge} proves an exact identity\nfor a finite envelope with the constructed margins $h_j=b-r_j$,\nincluding a separately typed active-family result at ties;\nProposition~\\ref{prop:envelope-switch-loop} supplies its endpoint\nmeaning. The general correspondence for independently specified\nmargins and the measure-theoretic active-atom construction in the\napplication paper \\citep{zai2026measure} remains open.'
new='A selected finite-envelope identity for margins $h_j=b-r_j$ is\nproved in the illustrative supplement. It does not transfer to the\nBregman margin of Proposition~\\ref{prop:ard-surrogate}:\nProposition~\\ref{prop:bregman-envelope-obstruction} gives an exact\nbaseline obstruction. The general correspondence for independently\nspecified margins and the measure-theoretic active-atom construction\nin the application paper \\citep{zai2026measure} remains open.'
assert old in s;s=s.replace(old,new,1)
old='Theorem~\\ref{thm:envelope-pathwise-endpoint} combines an all-branch\npathwise certificate with an active-branch endpoint curvature bound\nfor constructed finite-envelope margins, including auxiliary-state\nvariation. A single viability-weighted curvature that controls\nintermediate loop points without an independent pathwise bound remains\nopen; flat-connection counterexamples require additional information.'
new='The illustrative supplement combines an all-branch pathwise certificate\nwith an active-branch endpoint bound for a selected finite-envelope\nmargin, including auxiliary-state variation. A single viability-weighted\ncurvature that controls intermediate loop points without an independent\npathwise bound remains open; flat-connection counterexamples require\nadditional information.'
assert old in s;s=s.replace(old,new,1)
s=s.replace('Illustrative L1, wall, seven-map and simplicial constructions are','Illustrative L1, wall, finite-envelope, seven-map and simplicial\nconstructions are',1)
s=s.replace('present v19 revision','present v20 revision').replace('archived v19 package','archived v20 package').replace('%  companion_categorical_v19.tex -- theory paper with separate illustrative supplement.','%  companion_categorical_v20.tex -- theory paper with separate illustrative supplement.',1)
p.write_text(s)
# Make the moved results locally meaningful without importing main-paper labels.
block=block.replace('Definition~\\ref{def:kv}','the main manuscript\'s smooth ratio-form definition').replace('Theorem~\\ref{thm:smooth-envelope}','the main manuscript\'s envelope-directional result').replace('Theorem~\\ref{thm:smallloop}','the main manuscript\'s small-loop result')
context=r'''
\section{A selected finite-envelope budget margin}
\noindent This section studies the deliberately chosen margin $h=b-E$;
it is not the Bregman budget margin in the main manuscript and is not
identified with an independently specified physical viability margin.
For $E=\max_j r_j$ and $A(x)=\{j:r_j(x)=E(x)\}$, use the main
manuscript's normalized statistic
\[
 K_E(x)=\frac{1}{V_{\max}}\sup_{\|\omega\|=1,\ \omega\ {\rm simple}}
 \left[\max_{j\in A(x)}D^Vr_j(F_x(\omega))\right]^+.
\]
For a finite family of positive smooth margins, its ratio-form curvature
is the supremum over the same unit simple bivectors of the maximum of
$[-D^Vh_j(F_x(\omega))]^+/h_j(x)$. The horizontal lifts $H_i$ and
curvature action $F_{12}$ are those of the specified connection. Where
used below, the small-loop displacement
$p_{\rm end}-p_0=\varepsilon^2F_{12}+O(\varepsilon^3)$ is an explicit
hypothesis supplied by the main manuscript's local small-loop result.

'''
sup=sup.replace('Accompanying the v19 companion manuscript','Accompanying the v20 companion manuscript',1)
assert '\\end{document}' in sup;sup=sup.replace('\\end{document}',context+block+'\\end{document}',1);Path('illustrative_supplement.tex').write_text(sup)
print('moved finite-envelope selected margin results and added Bregman baseline obstruction')
