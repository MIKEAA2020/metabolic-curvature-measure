from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text()
s=s.replace('The\nBregman divergence is affine-invariant in the sense that an affine\ntransformation in the primal coordinate, paired with the corresponding\naffine transformation in the dual, leaves $D_\\phi$ unchanged.', 'A fixed-generator Bregman divergence is not invariant under arbitrary\naffine maps. A sufficient condition for simultaneous invariance of\nboth arguments is established in Corollary~\\ref{cor:affine-bregman}.')
s=s.replace('source prior in the same group $G$. Bregman divergences in dual affine\ncoordinates are affine-invariant (Definition~\\ref{def:bregman}), which\nsupplies both.', 'source prior in the same group $G$. Neither condition follows from\nBregman geometry alone; both must be checked for the chosen action and\nprior.')
a=s.index('\\begin{corollary}[Affine Bregman invariance; sufficient condition]');b=s.index('\\begin{proposition}[Falsifiable precondition check]',a)
s=s[:a]+r'''\begin{corollary}[Affine Bregman invariance; sufficient condition]
\label{cor:affine-bregman}
Let $g(q)=Aq+b$ be an affine map with $g(Q)\subseteq Q$ and
$\phi\circ g=\phi+\ell$ for an affine function $\ell$. Then
$D_\phi(gp,gq)=D_\phi(p,q)$ for $p,q\in Q$, and
\[
 A^\top(\nabla^2\phi)(gq)A=(\nabla^2\phi)(q).
\]
Thus, when $g_t$ is a one-parameter affine flow satisfying these
hypotheses, it preserves the Hessian metric and meets the metric
hypothesis of Proposition~\ref{prop:noether}; potential invariance
remains a separate requirement.
\end{corollary}
\begin{proof}
Differentiation gives $A^\top\nabla\phi(gq)=\nabla\phi(q)+\nabla\ell$
and the displayed Hessian pullback formula. Substituting both
$\phi(gp)=\phi(p)+\ell(p)$ and $\phi(gq)=\phi(q)+\ell(q)$ into the
Bregman definition, the affine increment $\ell(p)-\ell(q)$ cancels
against $\nabla\ell\cdot(p-q)$. This proves simultaneous invariance
without assuming $A$ invertible; a flow is invertible on its domain.
\end{proof}

'''+s[b:]
s=s.replace('($\\mathcal L_\\xi g_\\phi = 0$, equivalently $\\mathcal L_\\xi\n(\\nabla^2 \\phi) = 0$), and (iii) that $\\xi(U) = 0$. If all three\nconditions hold, the correspondence applies; failure of any condition\nrefutes the theorem at that point.', '($\\mathcal L_\\xi g_\\phi = 0$, equivalently $\\mathcal L_\\xi\n(\\nabla^2 \\phi) = 0$), and (iii) that $\\xi(U) = 0$. If all three\nconditions hold, the correspondence applies; failure of a sufficient\nhypothesis makes this proposition inapplicable, not false.')
s=s.replace('verify positive definiteness; (ii) compute the Lie derivative\n$\\mathcal L_\\xi (\\nabla^2 \\phi)$ via Cartan\'s formula\n$\\mathcal L_\\xi T = [i_\\xi, d] T$ and verify it vanishes; (iii) compute', 'verify positive definiteness (strict convexity alone does not ensure\nit); (ii) compute the tensor Lie derivative\n$(\\mathcal L_\\xi g)_{ij}=\\xi^k\\partial_k g_{ij}+g_{kj}\\partial_i\\xi^k+g_{ik}\\partial_j\\xi^k$\nand verify it vanishes; (iii) compute')
s=s.replace('parametrized at unit speed so that','parametrized regularly so that').replace('0,\\ldots,0)$ at unit speed, $D_V(a) = a^2$.','0,\\ldots,0)$ of constant speed $2\\pi a$, $D_V(a) = a^2$.')
p.write_text(s)
