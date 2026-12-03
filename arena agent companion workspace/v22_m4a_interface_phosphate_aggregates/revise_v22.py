from pathlib import Path
p=Path('/home/user/companion_v22/companion_categorical_v22.tex');s=p.read_text()
def replace(a,b):
 global s
 n=s.count(a)
 if n!=1:raise ValueError((n,a[:120]))
 s=s.replace(a,b,1)
def block(a,b,new):
 global s
 i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
replace('Version 17 is being integrated in dependency order. The corrected simplex lift and projected-dynamics bridge below supersede incompatible v16 statements. The recorded prior findings have been reconciled by topic, but open constructions, historical datasets, and proofs still require the separate verification and review identified below; this is not a submission-ready certification.', 'Version 22 is a research revision integrating selected external-audit corrections. Several historical numerical claims and application interfaces remain under verification; this checkpoint is not a submission-ready certification.')
block('Living and engineered adaptive systems must continuously adjust\n','\\paragraph{Approach and scope.}',r'''Living and engineered adaptive systems adjust internal controls as
external conditions change. Classical viability theory studies, among
other questions, whether trajectories can remain in a prescribed
viability set under available dynamics and controls~\citep{aubin2011}.
A complementary question is how the order of environmental changes
may affect the state reached after a cycle. Sequential adjustments can
be noncommuting, but an observed order effect is not automatically
holonomy: such an interpretation requires a specified state space,
transport rule, and comparison between the observed adjustments and
parallel transport. For a declared connection, holonomy describes
transport around a closed loop; its infinitesimal behavior is governed
by curvature.

\paragraph{The obstruction.}
An active-set switch can change a selected optimizer or the
regularity of a transport constructed from it. It does not, by itself,
remove horizontal subspaces or prevent an independently specified
connection from extending across the interface. Matching conditions,
physical resets, selector dependence and the existence of a relevant
transport are therefore separate questions. We develop local tools for
some of these cases rather than assuming that every order effect
realizes a geometric loop.

''')
replace('including a reported transcript association and a\nprotein-layer null. Its statistical and numerical claims require their','including reported transcript associations and weak protein-change\nassociations; the latter do not establish an equivalence or a general\nprotein-layer null. Its statistical and numerical claims require their')
replace('equality $D_V(a) = \\kk(a) = a^2$ in the radial prototype is a\nmodel-specific relation, not an identity.', 'radial depth calculation alone does not establish an equality with\n$\\kk$: a comparison requires a specified connection action, margin\nand normalization.')
replace('also contains reflections. A conformal reduction requires an additional\n\\emph{scale (Weyl) structure} on the policy bundle: a positive scale\nbundle $L \\to E$ together with a conformal class $[g^F]$ of the\nFisher metric and a Weyl connection preserving the conformal class.', 'also contains reflections. A metric already determines its conformal\nclass and the corresponding conformal frame bundle. A positive scale\nbundle and a Weyl connection preserving that class are additional\ndata when scale transport or endogenous scale dynamics is modeled.')
replace('S_{n+1} \\;=\\; S_{n}\\cup\\bigl\\{\\mathrm{react}(r)\\cup\\mathrm{prod}(r):\n  r\\in A,\\ \\mathrm{react}(r)\\subseteq S_{n}\\bigr\\}.', 'S_{n+1} \\;=\\; S_{n}\\cup\\bigcup\\bigl\\{\\mathrm{prod}(r):\n  r\\in A,\\ \\mathrm{react}(r)\\subseteq S_{n}\\bigr\\}.')
replace('Fix a universal Turing machine $U$, a distortion measure $d$, and a\ndistortion threshold $D\\geq 0$.', 'Fix a universal Turing machine $U$, an encoded countable reconstruction\nspace, a distortion function $d$, and a represented threshold $D\\geq 0$.')
replace('It is monotone non-increasing in $D$, bounded above by the Kolmogorov\ncomplexity $K(x)$, and upper-semicomputable by dovetailing over all\nprograms. It is a single-string, intrinsically deterministic', 'Use $+\\infty$ if the admissible set is empty. The quantity is\nmonotone non-increasing in $D$. If $d(x,x)\\leq D$ and $K$ uses\nthe same machine and output convention, it is at most $K(x)$; other\nuniversal-machine conventions generally introduce an additive constant.\nIf admissibility $d(x,\\hat x)\\leq D$ is uniformly semidecidable in\nthe represented inputs, dovetailing programs with that test enumerates\nadmissible descriptions and yields an upper semicomputable\nextended-valued quantity. Computability of real-valued $d$ and $D$\nalone need not make their weak comparison semidecidable. It is a\nsingle-string, intrinsically deterministic')
replace('and $J_y=D_y\\widetilde c$ and $J_\\theta=D_\\theta\\widetilde c$.','and $J_y=D_y\\widetilde c$ and $J_\\theta=D_\\theta\\widetilde c$.') if False else None
needle='stratum write $\\widetilde c(\\theta,y)=c(\\theta,\\phi(y))$, with\n$J_y=D_y\\widetilde c$ and $J_\\theta=D_\\theta\\widetilde c$.\n'
replace(needle,needle+r'''The minimization below measures vertical velocity relative to this
fixed product identification. It is not an intrinsic choice from a
vertical metric alone: re-minimizing after a base-dependent change of
fiber identification generally selects a different connection. A
passive coordinate change of the same connection, by contrast,
preserves its geometric horizontal distribution.
''')
needle='\\begin{proposition}[Constraint-tangent curvature and invisible margins]'
new=r'''\begin{proposition}[Background-relative constrained lift]
\label{prop:background-relative-lift}
Let $E\to B$ be a smooth bundle with an Ehresmann connection $H^0$
and a positive-definite vertical metric $g^V$. Let $c:E\to\mathbb R^m$
be smooth and suppose its vertical differential $J=D^Vc$ is
surjective on a neighborhood of the regular level $c=c_0$. For
$u\in T_\theta B$, write $h^0(u)\in H^0_e$ for the background lift
and $J^*$ for the metric adjoint of $J$, using the Euclidean metric on
$\mathbb R^m$. The unique lift tangent to $c=c_0$ that minimizes the
norm of its vertical correction to $h^0(u)$ is
\[
 h(u)=h^0(u)-J^*(JJ^*)^{-1}Dc_e\bigl(h^0(u)\bigr).
\]
These lifts define a smooth connection on the level set over $B$.
If the background changes by a vertical map $K(u)$, the new constrained
lift differs by $(I-J^*(JJ^*)^{-1}J)K(u)$.
\end{proposition}
\begin{proof}
The correction $v\in V_eE$ must satisfy
$Jv=-Dc_e(h^0(u))$. Surjectivity makes $JJ^*$ invertible. The
minimum-norm solution is $-J^*(JJ^*)^{-1}Dc_e(h^0(u))$; any other
solution differs by an element of $\ker J$, orthogonal to the image
of $J^*$. Smooth dependence and complementarity to the vertical
kernel give the connection. Substituting $h^0+K$ in the formula gives
the stated difference. In a fixed product chart with background
$\dot y=0$, this is Proposition~\ref{prop:kkt}.
\end{proof}

'''+needle
replace(needle,new)
replace('The SAVGS framework supplies an operational distinction between\nautopoietic and homeostatic systems that is falsifiable. The closure test\'s core distinction is between', 'The following model-specific intervention test is motivated by a\ndistinction between')
block('An operational curvature is deliberately \\emph{not} defined here.', '\\end{remark}',r'''An operational curvature is deliberately \emph{not} defined here. An
indicator-masked gene-knockout statistic that imports the same
essentiality label used as its outcome is circular for that prediction.
The application paper~\citep{zai2026measure} distinguishes its sampled
pathwise peak flux-response score, aggregated to genes, from the
ambient Hessian measure of the selected flux map; it does not identify
the score as an estimate or contraction of that Hessian. Weak
protein-change associations are not an equivalence test. The typed
geometric quantity in Definition~\ref{def:kv} is distinct from both
objects. A comparison requires a state map, matched normalization and
a proved bridge, which are not supplied here.
''')
replace('associations, including the protein-layer null, are observations to be\nexplained rather than proof of a buffering mechanism.', 'associations, including weak protein-change associations, do not\nestablish a protein-layer equivalence or a buffering mechanism.')
replace('At $n=4$ the policy fiber is $\\SO(3)$\n(Definition~\\ref{def:struct}), with a three-dimensional non-abelian', 'For the selected group-valued $n=4$ model the policy fiber is\n$\\SO(3)$, with a three-dimensional non-abelian')
replace('policy fiber $\\mathcal{P}=\\SO(3)$, a genuine three-dimensional\nrotational frame rather than a scalar heading. The structure group', 'policy fiber $\\mathcal{P}=\\SO(3)$, a genuine three-dimensional\nrotational frame rather than a scalar heading. This selected\ngroup-valued model is distinct from the simplex policy fiber in\nProposition~\\ref{prop:kkt}; an $SO(3)$ frame group alone does not\nidentify those fibers. The structure group')
replace('Three plain calls\nand one canonical call at the deepest level ($\\mathrm{Pi}$ $-0.1$,\nwild type $0.104$) are solver-tolerance artifacts of the biotin\ntrace-quota family --- \\emph{bioC}, \\emph{bioF}, \\emph{bioH}, and\nthe \\emph{fabZ} side-chain arm, all essential by independent-engine\nadjudication (\\S\\ref{sec:canonical-selection}) --- and are excluded\nfrom the label counts reported above.', 'The archived corrections at the deepest level are subject to the\nmodel-identifier and knockout-semantics qualification in\nSection~\\ref{sec:canonical-selection}; the affected numerical labels\nand flux-distance summaries require Boolean-GPR re-adjudication.')
block('Gene-by-gene comparison of every plain sweep level against its\n','The deepest iron-restriction levels sit at wild type',r'''The archived integrity note reports $24{,}282$ biomass-and-label
comparisons across seventeen levels and eight proposed oxygen and
phosphate corrections. Its recorded allocation is one iML1515
anaerobic call, three iJO1366 phosphate calls, and four iML1515
phosphate calls; the individual pre-correction statuses and directions
have not all been independently recovered. In the pinned iML1515
model, the phosphate patch identifier \texttt{b0778} is named
\emph{bioD}, although the patch narrative calls it \emph{bioC}. The
intended identifier must be settled from the original records.

The phosphate patch scripts in both reconstructions disable each
reaction whose gene-rule text contains the target identifier, rather
than evaluating the Boolean gene rule. In the pinned models this
incorrectly disables twelve additional reactions for \emph{fabZ}
(\texttt{b0180}) that have an alternative gene. A separate
Boolean-GPR FBA reconstruction at the iML1515 phosphate $-0.1$ condition
returns zero knockout growth at numerical precision, but does not
validate the selected pFBA flux scores or the corresponding iJO
result. The affected patches and downstream statistics require
recomputation with Boolean gene rules. Small biomass quotas near the
solver feasibility tolerance provide a plausible numerical mechanism,
but the direction and cause of every historical discrepancy are not
established by that observation. The zero-discrepancy count and
reported identical canonical scores are archive claims, not independent
certification of those re-adjudications.

''')
replace('between the $0.14$ corruption\nboundary and the $0.23$ sufficiency margin, the one band not\notherwise sampled --- and were verified directly:', 'in a low-growth region where tolerance sensitivity merits direct\nchecking; the archived report states:')
p.write_text(s)
print('completed substitutions; chars',len(s))
