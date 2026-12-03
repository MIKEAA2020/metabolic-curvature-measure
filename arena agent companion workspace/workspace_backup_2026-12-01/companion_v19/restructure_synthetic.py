from pathlib import Path
p=Path('companion_categorical_v19.tex');s=p.read_text();sup=Path('illustrative_supplement.tex').read_text()
a=s.index('\\subsection{Explicit instantiation of the seven forward maps}');b=s.index('\\subsection{Projected depolarizing contraction and feedback models}',a);example=s[a:b]
def chunk(start,end):
 i=example.index(start);j=example.index(end,i);return example[i:j]
realization=chunk('\\begin{definition}[A selected strict-feedback realization]','\\begin{proposition}[A concrete seven-adapter realization]')
treg=chunk('\\begin{proposition}[Lipschitz bound for the','\\begin{remark}[Instantiation of the regularization set]')
realization=realization.replace('unless the backward closure is the identity as in\nProposition~\\ref{prop:adapter-realization}.','unless the backward closure is the identity; an illustrative adapter\ninstance is described in the accompanying supplement.')
treg=treg.replace('projection onto a closed convex subset $\\mathcal K \\subseteq X$.','projection onto a nonempty closed convex subset $\\mathcal K \\subseteq X$.')
summary=r'''\subsection{Selected realizations and conditional contraction}

A strictly contractive realized endomap has a unique fixed point. The
following construction makes explicit the extra representative-level
and closure data required before such a statement applies to an optic.

'''+realization+treg+r'''An explicitly chosen seven-map family, its adapter realization,
box-invariance check, numerical comparison and the bound
$0.92^6\cdot1.15<0.698$ are given in the illustrative supplement.
They establish a result for that constructed family, not for the named
semantic domains or the distinct historical moving-cloud algorithm.

'''
s=s[:a]+summary+s[b:]
# Move a small finite simplicial illustration without weakening the higher-category caveat.
a=s.index('\\begin{remark}[A simplicial toy calculation]');b=s.index('\\subsection{Proposed higher-categorical directions}',a);hott=s[a:b];s=s[:a]+s[b:]
s=s.replace('The finite simplicial calculation of\nRemark~\\ref{rem:hott-holim} and the historical Phase III diagnostic do\nnot establish these higher-semantic claims.', 'The finite simplicial calculation in the illustrative supplement and\nthe historical Phase III diagnostic do not establish these\nhigher-semantic claims.',1)
# Descriptive, dependency-preserving rewrites for moved cross-references.
changes=[
('metric state space\n(Definition~\\ref{def:realization}), per-optic analytic Lipschitz\nconstants for the synthetic maps (Lemma~\\ref{lem:lip-per-optic}),\nthe Banach contraction of the averaged update for the chosen seven-map\ninstantiation (Theorem~\\ref{thm:unconditional-banach}), and the\ncontraction of the postselected depolarizing map', 'metric state space\n(Definition~\\ref{def:realization}), a conditional projection bound\n(Proposition~\\ref{prop:treg-lip}), and the contraction of the\npostselected depolarizing map'),
('remain to be constructed. Proposition~\\ref{prop:adapter-realization}\nprovides a genuine, deliberately nonsemantic adapter-level instance.', 'remain to be constructed. The illustrative supplement contains a\ndeliberately nonsemantic seven-adapter instance.'),
('Theorem~\\ref{thm:unconditional-banach} proves contraction for its\nselected synthetic instance, not for arbitrary realizations.', 'The illustrative supplement proves contraction for one selected\nsynthetic instance, not for arbitrary realizations.'),
('Corollary~\\ref{cor:unification}; Theorem~\\ref{thm:unconditional-banach}\nproves a bound for a selected example.', 'Corollary~\\ref{cor:unification}; the illustrative supplement proves\na bound for a selected example.'),
('\\section{Independent Per-Optic Lipschitz Constants and Unconditional Banach Contraction}\\label{sec:lipschitz}', '\\section{Conditional Contraction and Projected Models}\\label{sec:lipschitz}'),
('regularized update $T_{\\mathrm{reg}}$ is contractive \\emph{provided}\nthe per-optic product $\\prod_{i=1}^{7}\\Lip(f_{i})<1$. For a selected synthetic model this section\nverifies the bound by giving explicit analytic Lipschitz constants for\nseven maps and computing the product analytically. Sampled pairwise\nquotients in five dimensions provide consistency checks, not proofs\nof the global bound. A separate calculation establishes', 'regularized update $T_{\\mathrm{reg}}$ is contractive \\emph{provided}\nthe full realized map is contractive; a product of forward-map\nconstants suffices only when the complete closure satisfies the\ncorresponding bound. An illustrative seven-map calculation is in the\nsupplement; it does not establish the semantic map. A separate\ncalculation establishes'),
('Theorem~\\ref{thm:unconditional-banach} gives a contraction for the\nchosen seven-map regularized update. Theorem~\\ref{thm:zeno-contraction}', 'The illustrative supplement gives a contraction for a chosen\nseven-map regularized update. Theorem~\\ref{thm:zeno-contraction}'),
('separately in Theorem~\\ref{thm:unconditional-banach}; the source\nimplementations are distinct, as detailed in', 'separately in the illustrative supplement; the source implementations\nare distinct, as detailed in'),
('object. The seven synthetic forward maps are defined on $\\mathbb R^d$;\ntheir composite preserves $X=[-1.5,1.5]^{d}$. The historical', 'object. A selected seven-map synthetic family and its invariant box\nare described in the illustrative supplement. The historical'),
('Let $f_1,\\ldots,f_7:\\mathbb R^d\\to\\mathbb R^d$ be seven synthetic maps on $\\mathbb R^d$, with composite $T$ mapping the compact', 'Let $f_1,\\ldots,f_7:\\mathbb R^d\\to\\mathbb R^d$ be seven Lipschitz maps, with composite $T$ mapping the compact'),
('The selected seven-map and nonlinear feedback--Zeno models have\nconditional fixed-point results;', 'The nonlinear feedback--Zeno model has a conditional fixed-point\nresult; the selected seven-map illustration is in the supplement;'),
('Illustrative L1 and wall models are collected separately in \\texttt{illustrative\\_supplement.pdf}; they are not evidence for application-specific semantic or physical identifications.', 'Illustrative L1, wall, seven-map and simplicial constructions are\ncollected in \\texttt{illustrative\\_supplement.pdf}; they are not\nevidence for application-specific semantic or physical identifications.'),
('contain the present v18 revision.', 'contain the present v19 revision.'),
('Availability of a final archived v18 package remains to be established.', 'Availability of a final archived v19 package remains to be established.'),
('%  companion_categorical_v18.tex -- theory paper with separate illustrative supplement.', '%  companion_categorical_v19.tex -- theory paper with separate illustrative supplement.')]
for old,new in changes:
 assert old in s,old[:120];s=s.replace(old,new,1)
# Supplement remains standalone. Preserve the general prerequisites there because its proof uses them.
sup=sup.replace('\\usepackage[margin=2.4cm]{geometry}','\\usepackage[margin=2.4cm]{geometry}\n\\usepackage{graphicx}',1)
sup=sup.replace('\\newcommand{\\kk}{\\kappa_{\\!V}}','\\newcommand{\\kk}{\\kappa_{\\!V}}\n\\newcommand{\\RR}{\\mathbb{R}}\n\\newcommand{\\Lip}{\\operatorname{Lip}}',1)
sup=sup.replace('Illustrative supplement: selected L1 and wall constructions','Illustrative supplement: selected models and calculations',1).replace('Accompanying the v18 companion manuscript','Accompanying the v19 companion manuscript',1)
sup=sup.replace('These deliberately chosen examples illustrate mathematical possibilities and obstructions;', 'These deliberately chosen examples and synthetic models illustrate mathematical possibilities and obstructions;',1)
example=example.replace('\\subsection{Explicit instantiation of the seven forward maps}','\\section{Selected seven-map contraction illustration}',1)
example=example.replace('the six contracting optics: RAF, IFS,\nNoether, perturbation, WCIG, $n=3$ Fisher--Rao','six contracting maps given domain labels for illustration only')
example=example.replace('the expansion optic\n($i=2$, RPSI)','the expansion map\n($i=2$, historically labelled RPSI)')
example=example.replace('closed convex subset $\\mathcal K \\subseteq X$.','nonempty closed convex subset $\\mathcal K \\subseteq X$.')
example=example.replace('\\cite{banach1922}','')
extra='\n\\noindent The following is a chosen synthetic map family, not the actual seven semantic maps or the historical moving-cloud algorithm.\n\n'+example+'\\section{Finite simplicial illustration}\n'+hott
assert '\\end{document}' in sup;sup=sup.replace('\\end{document}',extra+'\\end{document}',1)
p.write_text(s);Path('illustrative_supplement.tex').write_text(sup)
print('Moved selected seven-map instantiation, proof, chart, and simplicial toy; preserved general realization and projection theorem in main and supplement')
