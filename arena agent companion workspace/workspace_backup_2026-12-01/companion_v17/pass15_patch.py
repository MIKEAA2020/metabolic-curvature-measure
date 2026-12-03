from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text()
s=s.replace('The\nadapter subcategory is the case $R = I$ (trivial residual).','The\ncoend adapter \emph{image} consists of classes admitting a trivial-\nresidual representative. The abstract category of adapter pairs retains\ntheir forward and backward maps; its map into the coend category need\nnot be faithful, as explained below.')
s=s.replace('On the adapter subcategory\n($R = 1$) the strict feedback form and the coend form of\nDefinition~\\ref{def:optic} coincide.', 'An abstract strict-feedback adapter $(1,f,g)$ maps to its coend\nclass, but different adapter pairs can map to the same class when the\nbackward target carrier is empty. Thus the abstract adapter category\nand its coend image should not be identified without qualification.')
needle='\\begin{corollary}[Selected strict-feedback translation]'
insert=r'''
\begin{remark}[Adapter image versus abstract adapter category]
\label{rem:adapter-image}
Let $\mathsf{Ad}(\mathbf{Set})=\mathbf{Set}\times\mathbf{Set}^{\rm op}$,
with arrows $(f:M\to M',g:C'\to C)$. Its canonical functor into the
coend category sends $(f,g)$ to the normal form $(f\pi_M,g)$.
It is not always faithful: take $M=1$, $M'=\{0,1\}$ and
$C'=\varnothing$. The two distinct choices of $f$ yield the same
unique map $M\times C'\to M'$ and the same backward map. When
$C'\ne\varnothing$, equality of such forward normal forms does imply
$f=f'$. Statements below explicitly distinguish abstract adapter
universality from coend universality.
\end{remark}

'''
assert needle in s;s=s.replace(needle,insert+needle,1)
s=s.replace('RAF sets, proved at the\nSet level with the adapter-level optic statement\n(Theorem~\\ref{thm:filtered-colimits-optic}) and verified at scale','RAF sets, proved at the\nSet level with a coend-optic colimit for coherently presented adapter\ndiagrams (Theorem~\\ref{thm:filtered-colimits-optic}) and verified at scale')
s=s.replace('union of part~(i), the adapter-level (colimit, limit) form of\npart~(ii), and the scope of the optic-level claim --- is established','union of part~(i), the abstract-adapter and coend-optic\n(colimit, limit) results of parts~(ii)--(iii) --- is established')
a=s.index('\\subsection{Componentwise filtered colimits in');b=s.index('\\begin{theorem}[A nontrivial Set-adapter lift of RAF inclusions]',a)
s=s[:a]+r'''\subsection{Colimits of adapter diagrams and Set coend optics}

The filtered RAF inclusion diagram is a special case of the following
result. Its coend universal property includes cocones with nontrivial
residuals, but its \emph{diagram arrows} are required to come from a
coherent abstract adapter diagram; arbitrary residual-bearing diagrams
are not covered.

\begin{theorem}[Colimits of coherently presented adapter diagrams]
\label{thm:filtered-colimits-optic}
Let $\mathbb I$ be any small category, and let
$F:\mathbb I\to\mathsf{Ad}(\mathbf{Set})$ be an abstract adapter
diagram with $F(i)=(M_i,C_i)$ and arrows
$(f_{ij}:M_i\to M_j,g_{ij}:C_j\to C_i)$. Set
\begin{equation}\label{eq:filtered-colim}
 M_\infty=\operatorname{colim}_{i\in\mathbb I}M_i,\qquad
 C_\infty=\operatorname{lim}_{i\in\mathbb I^{\rm op}}C_i.
\end{equation}
\begin{enumerate}[leftmargin=*,itemsep=2pt]
\item[\emph{(i)}] For a directed inclusion poset of subsets of a
common set, the forward colimit is their union; this is the RAF-level
claim of Construction~\ref{con:invlim}.
\item[\emph{(ii)}] $(M_\infty,C_\infty)$ with the canonical adapters
is the colimit in $\mathsf{Ad}(\mathbf{Set})$.
\item[\emph{(iii)}] After applying the canonical functor to coend
optics, the same cocone is a colimit in the \emph{full}
$\Optic(\mathbf{Set})$: the competing cocone legs and mediator may be
arbitrary coend optics, not just adapters.
\end{enumerate}
These statements apply in particular to filtered diagrams. They do
not assert the formula for a diagram whose arrows have arbitrary
non-adapter residual dependence, nor for a strict-feedback category
with residuals retained as additional representative-level data.
\end{theorem}
\begin{proof}
For (i), compatible maps from inclusions define a unique function on
the union by assigning to an element its image at any containing
stage; directedness makes this well defined. Part (ii) is the
componentwise colimit in $\mathbf{Set}\times\mathbf{Set}^{\rm op}$.

For (iii), let $\mu_i:M_i\to M_\infty$ be the forward colimit maps
and $\pi_i:C_\infty\to C_i$ the backward limit projections. Their
adapter classes form a cocone. Consider any coend cocone to $(N,D)$.
By Theorem~\ref{thm:optic-set-normal-form}, its $i$th leg is a
unique pair $u_i:M_i\times D\to N$, $v_i:D\to C_i$. Composing with
the diagram's adapters shows that cocone compatibility is exactly
\[
 u_j(f_{ij}(m),d)=u_i(m,d),\qquad g_{ij}v_j=v_i.
\]
For each $d\in D$, the first family factors uniquely through
$M_\infty$; these factorizations together define a unique function
$u:M_\infty\times D\to N$ with $u(\mu_i(m),d)=u_i(m,d)$.
The second family is a cone and yields a unique $v:D\to C_\infty$
with $\pi_i v=v_i$. The normal-form optic $(u,v)$ is the unique
mediator to $(N,D)$. This includes empty carriers and arbitrary
non-adapter cocone legs; no choice of residual representative is
needed.
\end{proof}

\begin{corollary}[Cartesian-closed generalization]
\label{cor:adapter-colimit-ccc}
Let $\CC$ be locally small, complete, cocomplete and cartesian closed,
and suppose the coend optic category is defined in a fixed size
universe. For any small abstract adapter diagram in
$\CC\times\CC^{\rm op}$, the pair consisting of the forward colimit
and backward limit is its colimit in the corresponding coend optic
category.
\end{corollary}
\begin{proof}
The coend relation gives the same normal form
$\CC(M\times D,N)\times\CC(D,C)$: decompose the backward map as
$(v,r)$ and reparameterize the residual by $r:D\to R$; the inverse
uses residual $D$. Composition with adapters imposes the two
compatibility conditions as above. Since $-\times D$ is a left adjoint
in a cartesian closed category, it preserves the forward colimit;
therefore compatible maps $M_i\times D\to N$ factor uniquely through
$M_\infty\times D$. The limit supplies the unique backward map
$D\to C_\infty$. The coend normal form gives the unique mediator.
\end{proof}

'''+s[b:]
s=s.replace('Its colimit in that category is\n$(U,\\mathcal P(U))$, with forward inclusions and backward restrictions.\nWhen the stages are RAFs, the construction is a typed lift of their\ninclusion diagram. It does not realize a catalytic-closure update or a\nviability decoder, and it asserts no colimit universal property against\narbitrary non-adapter optics.', 'Its colimit in that category, and the colimit of its image in the full\nSet coend-optic category, is $(U,\\mathcal P(U))$, with forward\ninclusions and backward restrictions. When the stages are RAFs, this\nis a typed lift of their inclusion diagram. It does not realize a\ncatalytic-closure update or a viability decoder.')
s=s.replace('Thus these constructions are inverse bijections. Their coordinate\nrestrictions are the limit projections, so the universal property of\nTheorem~\\ref{thm:filtered-colimits-optic}(ii) proves the claim.', 'Thus these constructions are inverse bijections. Their coordinate\nrestrictions are the limit projections, so the universal properties of\nTheorem~\\ref{thm:filtered-colimits-optic}(ii)--(iii) prove the claim.')
s=s.replace('The general strict-feedback and coend cases are not settled\nby the adapter calculation. The finite RAF enumerations test Set-level\ninclusions, not this general categorical claim.', 'Theorem~\\ref{thm:filtered-colimits-optic}(iii) does establish the\nfull coend universal property for diagrams coherently presented by\nadapters, including arbitrary coend cocones. It does not settle general\nresidual-dependent diagram arrows or strict-feedback universality. The\nfinite RAF enumerations test Set-level inclusions, not these general\ncategorical claims.')
a=s.index('\\begin{remark}[Why $\\mathbf{Set}$ suffices; what fails for general');b=s.index('\\end{remark}',a)+len('\\end{remark}')
s=s[:a]+r'''\begin{remark}[Beyond $\mathbf{Set}$]
\label{rem:set-suffices}
Corollary~\ref{cor:adapter-colimit-ccc} extends full coend universality
for adapter-presented diagrams to complete cocomplete cartesian closed
categories, subject to the coend size convention. Cartesian closure
supplies preservation of colimits by $-\times D$; mere local finite
presentability or arbitrary monoidal structure alone does not supply
that particular argument. Noncartesian monoidal optics and diagrams
with genuinely residual-dependent arrows require separate hypotheses.
\end{remark}'''+s[b:]
a=s.index('\\item \\emph{Filtered colimits beyond $\\mathbf{Set}$, and the');b=s.index('\\item \\emph{An explicit $\\infty$-optic composition.}',a)
s=s[:a]+r'''\item \emph{Colimits for residual-dependent diagrams.}
Theorem~\ref{thm:filtered-colimits-optic} now proves full coend
universality for coherently adapter-presented Set diagrams, and
Corollary~\ref{cor:adapter-colimit-ccc} extends this to a cartesian
closed setting. Construct or refute appropriate colimit formulas for
diagrams whose arrows genuinely depend on residuals, and investigate
noncartesian monoidal cases and representative-level strict feedback.
The residual-level colimit over $(i\downarrow\mathbb I)$ requires
specified residual structure maps and is not constructed here.
'''+s[b:]
p.write_text(s)
