from pathlib import Path
p=Path('companion_categorical_v18.tex');s=p.read_text()
def extract(start,end):
 a=s.index(start);b=s.index(end,a);return s[a:b]
sym_example=extract('\\begin{proposition}[Symmetric L1 mismatch need not vanish]','\\begin{remark}[Invariant tie-breaks can fail to choose uniquely]')
sym_selection=extract('\\begin{remark}[Invariant tie-breaks can fail to choose uniquely]','\\begin{proposition}[A finite LP test for uniqueness of the declared output]')
l1_toy=extract('\\begin{proposition}[Explicit sequential L1 order dependence]','\\begin{proposition}[What scalar scaling cannot identify]')
kink=extract('\\begin{theorem}[A constructed kink--wall transport bridge]','\\begin{theorem}[Exchange-antisymmetric mismatch and an equivariant wall]')
sym_wall=extract('\\begin{theorem}[Exchange-antisymmetric mismatch and an equivariant wall]','\\begin{proposition}[Obstruction for an ordinarily equivariant flux kink]')
obstruction=extract('\\begin{proposition}[Obstruction for an ordinarily equivariant flux kink]','\\begin{remark}[A complete symmetry-compatible toy chain]')
sym_toy=extract('\\begin{remark}[A complete symmetry-compatible toy chain]','\\begin{remark}[What the constructed bridge does and does not identify]')
scope=extract('\\begin{remark}[What the constructed bridge does and does not identify]','\\begin{proposition}[Gaussian smoothing and finite-node resolution]')
# Make the illustrative supplement self-contained, without importing unrelated main-text labels.
kink=kink.replace('Theorem~\\ref{thm:nonabelian-wall-coefficient}','the main manuscript\'s matched-tangential wall theorem').replace('Definition~\\ref{def:kv}','the main manuscript\'s smooth-stratum curvature definition')
scope=scope.replace('Definition~\\ref{def:kv}','the main manuscript\'s smooth-stratum curvature definition')
header=r'''\documentclass[11pt,a4paper]{article}
\usepackage{amsmath,amssymb,amsthm,mathtools}
\usepackage[margin=2.4cm]{geometry}
\usepackage[colorlinks=true,linkcolor=blue,citecolor=blue,urlcolor=blue]{hyperref}
\newtheorem{theorem}{Theorem}[section]
\newtheorem{proposition}[theorem]{Proposition}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}
\newcommand{\kk}{\kappa_{\!V}}
\begin{document}
\begin{center}
{\Large Illustrative supplement: selected L1 and wall constructions}\\[0.5em]
{\large Accompanying the v18 companion manuscript}
\end{center}
\noindent These deliberately chosen examples illustrate mathematical possibilities and obstructions; they are not derived from the deposited M4a optimization, an application-specific physical connection, or a biological system. Their coincidences are not used as evidence for those identifications. The main manuscript contains the general conditional results and states what remains unproved. All numbered statements below are local to this supplement.

\section{A chosen kink--wall transport}
'''
body=kink+scope+'\\section{Finite-dimensional L1 adjustments}\n'+l1_toy+sym_example+sym_selection+'\\section{A symmetry-compatible choice and an obstruction}\n'+sym_wall+obstruction+sym_toy
Path('illustrative_supplement.tex').write_text(header+body+'\\end{document}\n')
# Move standalone illustrative examples and their selected connection construction.
for b in [sym_example,sym_selection,l1_toy]:
 assert s.count(b)==1;s=s.replace(b,'',1)
# Replace whole constructed-wall block while retaining the abstract jump obstruction in the main text.
start=s.index('\\begin{theorem}[A constructed kink--wall transport bridge]')
end=s.index('\\begin{proposition}[Gaussian smoothing and finite-node resolution]',start)
main_obstruction=r'''\begin{proposition}[A conditional symmetry obstruction for a flux kink]
\label{prop:ordinary-equivariant-kink-obstruction}
Let $g$ be a linear involution and let $v$ be continuous and piecewise
$C^1$ with finite one-sided derivatives at zero. If
$v(-x)=gv(x)$, then its derivative jump
$J=v'(0+)-v'(0-)$ is $g$-invariant. Hence it cannot be a nonzero scalar
multiple of a $g$-anti-invariant vector.
\end{proposition}
\begin{proof}
Differentiating on the two sides gives $gv'(0+)=-v'(0-)$ and
$gv'(0-)=-v'(0+)$. Hence $gJ=J$. If $J$ were also anti-invariant,
then $J=0$ over the reals. This is a conditional statement about the
specified reflection and representations, not a verified symmetry of
an application flux map.
\end{proof}

\begin{remark}[Illustrative wall constructions and their limits]
\label{rem:kink-wall-bridge-scope}
The accompanying illustrative supplement gives a selected additive
translation connection for a kink, a matching two-dimensional L1 model,
and a reflection-compatible variant. These are intentionally chosen
constructions, not identifications with the deposited sequential
adjustments, a physical reset, or an application connection. The
connection can be rescaled without changing the flux kink, so the kink
alone cannot determine it. The supplement also gives a variant using a
\emph{twisted} flux transformation; that variant does not establish the
ordinary equivariance in
Proposition~\ref{prop:ordinary-equivariant-kink-obstruction}.
\end{remark}

'''
s=s[:start]+main_obstruction+s[end:]
old='bases; Proposition~\\ref{ex:l1-order-kink-bridge} constructs a complete\noptimization-to-wall toy bridge. For the deposited model those\nconditions, flux selection and degeneracies remain unverified, and'
new='bases. Illustrative optimization-to-wall examples are kept in the\nseparate supplement and do not establish the application bridge. For\nthe deposited model, those conditions, flux selection and degeneracies\nremain unverified, and'
assert old in s;s=s.replace(old,new,1)
old='Theorem~\\ref{thm:nonabelian-wall-coefficient}. Theorem~\\ref{thm:kink-wall-bridge} supplies an explicit but\nnoncanonical kink-to-wall-transport construction; identifying that\nconstruction with the deposited sequential adjustments or actual\nphysical transport remains a research task, not a consequence of\nsimilar exponents.'
new='Theorem~\\ref{thm:nonabelian-wall-coefficient}. The illustrative\nsupplement gives a noncanonical kink-to-wall-transport construction;\nidentifying such a construction with the deposited sequential\nadjustments or actual physical transport remains a research task, not\na consequence of similar exponents.'
assert old in s;s=s.replace(old,new,1)
old='Theorem~\\ref{thm:kink-wall-bridge} constructs a noncanonical additive\ntransport for a piecewise-smooth flux kink;\nTheorem~\\ref{thm:symmetry-kink-wall} gives a symmetry-compatible toy\nlink to selected order mismatch while\nProposition~\\ref{prop:ordinary-equivariant-kink-obstruction} identifies\na conflicting ordinary-flux symmetry. Identifying an actual'
new='The illustrative supplement presents selected additive wall models;\nProposition~\\ref{prop:ordinary-equivariant-kink-obstruction} records\na conditional incompatibility between an ordinary reflection-equivariant\nflux jump and a nonzero anti-invariant vector. Identifying an actual'
assert old in s;s=s.replace(old,new,1)
needle='the seven claims A--G of the falsification hierarchy.\n'
replacement=needle+('Illustrative L1 and wall models are collected separately in '
'\\texttt{illustrative\\_supplement.pdf}; they are not evidence for '
'application-specific semantic or physical identifications.\n')
assert needle in s;s=s.replace(needle,replacement,1)
s=s.replace('contain the present v17 revision. This working revision\'s local\n\\texttt{checks/} and \\texttt{evidence/} directories contain the added','contain the present v18 revision. The accompanying v17 working\ndirectory contains the \\texttt{checks/} and \\texttt{evidence/}\nsubdirectories with the added',1).replace('Availability of a final archived v17 package remains to be established.','Availability of a final archived v18 package remains to be established.',1)
s=s.replace('%  companion_categorical_v16.tex -- standalone theory paper.','%  companion_categorical_v18.tex -- theory paper with separate illustrative supplement.',1)
p.write_text(s)
print('v18 main and supplement created from unchanged v17; removed selected examples and proofs preserved in supplement')
