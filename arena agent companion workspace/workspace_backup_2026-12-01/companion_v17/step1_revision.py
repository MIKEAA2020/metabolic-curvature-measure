from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text();s=s.replace('\\bibliography{companion_refs_v16}','\\bibliography{companion_refs_v17}')
marker='\\tableofcontents\n\\newpage'
notice=r'''\begin{center}\fbox{\parbox{0.9\textwidth}{\textbf{Revision checkpoint, not submission-ready.} Version 17 is being integrated in dependency order. The corrected simplex lift and projected-dynamics bridge below supersede incompatible v16 statements. Other material, including the abstract and later categorical, stochastic, and benchmark claims, remains under audit and must not be interpreted as having been revalidated in this checkpoint.}}
\end{center}

'''
assert marker in s;s=s.replace(marker,notice+marker,1)
a=s.index('On a constant-active-set stratum of $\\SAVGS$, the active viability');b=s.index('\\begin{remark}[Projected differential inclusion at constraint-switching',a)
new=r'''Let $p=\phi(y)$ be a smooth coordinate chart on the open policy
simplex, $y\in\mathbb R^{n-1}$, and put
$G_y=(D\phi)^\top G_p D\phi$, where $G_p$ denotes the ambient Fisher
quadratic form restricted to simplex tangents. On a fixed active-set
stratum write $\widetilde c(\theta,y)=c(\theta,\phi(y))$, with
$J_y=D_y\widetilde c$ and $J_\theta=D_\theta\widetilde c$.

\begin{proposition}[Fisher-minimal horizontal lift on the simplex]
\label{prop:kkt}
Suppose $\widetilde c$ and $G_y$ are sufficiently smooth, $G_y$ is
positive definite and $J_y$ has full row rank. Then for each
$\dot\theta$ the unique tangent policy velocity minimizing the Fisher
norm subject to $D\widetilde c(\dot\theta,\dot y)=0$ is
\begin{equation}\label{eq:kkt}
 \dot y^*=-G_y^{-1}J_y^\top
 (J_yG_y^{-1}J_y^\top)^{-1}J_\theta\dot\theta,
 \qquad \dot p^*=D\phi(y)\dot y^*.
\end{equation}
The empty-constraint case gives $\dot y^*=0$. For $\widetilde c,G_y$
of class $C^3$ (or any regularity sufficient to make the displayed
coefficients $C^2$), these lifts define a $C^2$ Ehresmann connection on
the local constraint manifold over the control base. Its curvature is
the vertical bracket of the horizontal lifts, with the sign fixed by
the chosen loop orientation. In general these coefficients depend on
the fiber point: they are vector fields, not automatically a
principal matrix-valued connection.
\end{proposition}
\begin{proof}
The inverse in~\eqref{eq:kkt} exists because $J_y$ has full row rank
and $G_y$ is positive definite. Lagrange multipliers give the displayed
unique minimizer. Since $\dot p^*=D\phi\dot y^*$, it lies in
$T_p\Delta^{n-1}$ and satisfies the active constraint. Surjectivity
of $J_y$ also shows that the projection of the constraint manifold to
the control base is a submersion. Its vertical space is
$\ker J_y$; the horizontal space is instead the span of the lifted
base directions. These spaces are complementary. Smooth dependence
and the stated curvature description follow from the explicit formula
and the bracket definition of an Ehresmann connection.
\end{proof}
\begin{remark}[Ambient normalization and principal reduction]
An ambient-coordinate version must include the normalization row
$\mathbf 1^\top v=0$ together with the active constraints and verify
independence and consistency, or equivalently use the tangent chart
above. Omitting this condition can produce a non-tangent velocity:
for $p=(1/2,1/2)$, $G_p=2I$, $c=p_1-\theta$ and $\dot\theta=1$,
the unconstrained ambient formula gives $(1,0)$ instead of $(1,-1)$.
Identifying this Ehresmann connection with a particular principal
connection, and its curvature with the matrix-valued wall examples,
requires a separate associated-bundle construction and is not assumed
here.
\end{remark}

'''
s=s[:a]+new+s[b:]
s=s.replace('smooth connection $A_i$ is no longer defined. The correct replacement\nis the projected differential inclusion','smooth active-set formula need not extend across the boundary. One\npossible replacement, subject to its own existence and compatibility\nhypotheses, is the projected differential inclusion',1)
s=s.replace('the boundary via the matching condition on the boundary $2$-cell.','the boundary only when a well-typed matching construction has been\nestablished; such a global gluing theorem is not inferred from the\nlocal formula alone.',1)
a=s.index('The cross-branch catalysis is essential:');b=s.index('\\end{construction}',a)
s=s[:a]+r'''Catalyst lists specify alternatives: at least one listed catalyst is
required, not all of them. In particular $r_8$ can be catalyzed by
$e$ without $i$: $\{r_1,r_2,r_3,r_4,r_5,r_6,r_8\}$ is a RAF.
The poset is genuinely branching by direct enumeration, not because
conjunctive cross-branch catalysis was imposed. The full reaction set
is itself the unique maximum RAF.
'''+s[b:]
s=s.replace('cross-branch catalysis feature absent from the original: $r_6$, $r_8$,\n$r_{10}$, $r_{11}$ each require catalysts from two distinct upstream\nbranches, demonstrating that the filtered-colimit construction handles\ngenuinely branching RAF posets, not just linear chains.', 'alternative cross-branch catalyst choices. The separately enumerated\nHasse diagram demonstrates branching; the listed catalysts are\nalternatives, not conjunctive requirements.')
s=s.replace('A small catalytic reaction network is enumerated over molecules\n$M = \\{a,b,c,d,e,f,g\\}$ with food $F = \\{a,b\\}$ and $5$ reactions. The', 'A small catalytic reaction network is enumerated over molecules\n$M = \\{a,b,c,d,e,f,g\\}$ with food $F = \\{a,b\\}$ and the five\nreactions $r_1,\\ldots,r_5$ displayed in~\\eqref{eq:extended-rxn}. The')
s=s.replace('the AcCoA failure that persists through the G--J segment; along\nthe progression,', 'the AcCoA failure recorded at G and J (the H and I deposited\nrecords instead classify AcCoA as passing); along\nthe progression,')
p.write_text(s)
