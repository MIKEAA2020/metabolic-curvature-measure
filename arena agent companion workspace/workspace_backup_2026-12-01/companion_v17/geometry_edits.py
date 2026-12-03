from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text()
s=s.replace('Liouvillian $\\mathcal{L}$ of the underlying Markov process has a spectral\ngap $\\Delta = \\min_{\\lambda\\neq 0}\\mathrm{Re}(\\lambda)$.','Liouvillian $\\mathcal{L}$ of an underlying Markov semigroup may be\nassigned the decay gap $\\Delta=\\min_{\\operatorname{Re}\\lambda<0}\n(-\\operatorname{Re}\\lambda)$ when the finite spectrum has decaying\nmodes. If it has none, no positive decay gap is asserted. A CPTP\nchannel need not itself specify a unique Liouvillian.')
a=s.index('\\begin{proposition}[Square-root embedding]');b=s.index('\\subsection{Intervention-based autopoiesis closure test}',a)
s=s[:a]+r'''\begin{proposition}[Fisher square-root embedding]\label{prop:sqrt}
The map $\psi_i=2\sqrt{p_i}$ is an isometry from the open Fisher
simplex onto the positive orthant of the sphere of radius $2$. For
$p,q$ in the simplex,
\begin{equation}\label{eq:fr}
 d_{\mathrm{FR}}(p,q)=2\arccos\Bigl(\sum_i\sqrt{p_iq_i}\Bigr).
\end{equation}
The logit coordinates satisfy
$\log(p_i/p_n)=2\log(\psi_i/\psi_n)$; they are not stereographic
coordinates. The ambient sphere has orthogonal symmetries and a local
point-stabilizer action on tangent vectors, but only transformations
preserving the positive orthant act globally on the policy domain.
A gauge-invariance conclusion additionally requires the equivariant
connection and margin hypotheses of Definition~\ref{def:kv}.
\end{proposition}
\begin{proof}
Differentiating $\psi_i=2\sqrt{p_i}$ gives
$\sum_i(d\psi_i)^2=\sum_i(dp_i)^2/p_i$, the Fisher metric on simplex
tangents. The short great-circle segment between positive-orthant
points remains in that orthant, so the spherical distance yields
\eqref{eq:fr}. The logit relation follows by substitution. Ambient
isometries do not automatically preserve a proper open subset of the
sphere, and invariant geometric scalars require the transformation
conditions stated in Definition~\ref{def:kv}.
\end{proof}

'''+s[b:]
s=s.replace('($\\liminf_{t \\to \\infty} x_j(t) > x_{\\mathrm{thresh}}$), then its\n$\\omega$-limit set is contained in $V$', '($\\liminf_{t \\to \\infty} x_i(t) > x_{\\mathrm{thresh}}$ for every\n$m_i\\in M_{\\mathrm{ess}}$), then its $\\omega$-limit set is contained in $V$')
s=s.replace('with $x_j(t) \\geq x_{\\mathrm{thresh}}$ for all $t \\geq T_0$, so\nevery accumulation point of the solution lies in the closed set\n$V$,', 'with all essential coordinates $x_i(t) \\geq x_{\\mathrm{thresh}}$\nfor all $t \\geq T_0$ (using finiteness of $M_{\\mathrm{ess}}$), so\nevery accumulation point of the solution lies in the closed set $V$,')
s=s.replace('whose structure group $G_C$ has non-abelian', 'whose structure group $G_C$ has non-abelian')
s=s.replace('The $\\infty$-categorical extension in\nhomotopy type theory carries marked proof-sketch status.', 'The proposed $\\infty$-categorical extension remains conjectural.')
# literature
s=s.replace('whose essentiality predictions\nwere validated against the experimental Keio collection at\n$93.4\\%$ accuracy on glucose minimal media by its authors; the\ncross-rebuild arm uses iML1515 \\citep{monk2017iml1515}.', 'whose glucose-medium comparison in its authors\' Table~3 gives\n$(168+1079)/1366=91.3\\%$ accuracy \\citep{orth2011}. The\ncross-rebuild arm uses iML1515 \\citep{monk2017iml1515}, whose\nreported $93.4\\%$ figure concerns a different evaluation across\n16 conditions; the two figures are not interchangeable.')
p.write_text(s)
