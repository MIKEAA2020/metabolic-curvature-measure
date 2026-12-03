from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text()
s=s.replace('A subset $R\'\\subseteq\\mathcal{R}$ is a \\emph{reflexively\nautocatalytic food-generated (RAF) set} if (i)', 'A nonempty subset $R\'\\subseteq\\mathcal{R}$ is a \\emph{reflexively\nautocatalytic food-generated (RAF) set} if (i)')
s=s.replace('The characterization\nidentifies the classical Hordijk--Steel iterative-removal\nalgorithm~\\cite{hordijk2011,steel2004} with the\nterminal-coalgebra iteration, and it connects RAF theory to the','The characterization supplies a parallel food-closure pruning\niteration in the Hordijk--Steel framework; a step-by-step identification\nwith a particular published sequential implementation is not asserted.\nIt connects RAF theory to the')
a=s.index('With the catalyst pool taken as the closure $\\mathrm{cl}_{S}(F)$');b=s.index('\\end{definition}',a)
s=s[:a]+r'''The fixed points of $D$ are the nonempty RAFs together with the
empty set. If every reaction in $S$ has all reactants in
$\mathrm{cl}_S(F)$, then $F\cup\mathrm{prod}(S)=\mathrm{cl}_S(F)$:
each product is reached once its reactants are reached, while the
closure cannot contain molecules outside the food and selected
products. Thus replacing only the catalyst pool by the product pool
is not a weaker test when the food-closure reactant condition is
retained. By contrast, replacing the reactant-reachability test itself
by product-pool membership is weaker: with food $\{a\}$, the single
reaction $x\to x$ catalyzed by $x$ passes the latter test but is not
food-generated.
'''+s[b:]
s=s.replace('(ii)] the fixed points of $D$ are exactly the RAFs\n  contained in $U$ --- the reflexively autocatalytic,\n  food-generated subsets in the sense of', '(ii)] the nonempty fixed points of $D$ are exactly the RAFs\n  contained in $U$; the empty set is also a fixed point. These are\n  the reflexively autocatalytic, food-generated subsets in the sense of')
s=s.replace('  $\\nu D=\\bigcap_{n<\\omega}D^{n}(U)$ exists, equals the maximal\n  RAF $R_{\\max}$, and is the terminal $D$-coalgebra in the posetal\n  category $2^{U}$ of subsets of $U$;', '  $\\nu D=\\bigcap_{n<\\omega}D^{n}(U)$ exists and is the terminal\n  $D$-coalgebra in the posetal category $2^{U}$. If any RAF exists,\n  it is the unique maximal RAF $R_{\\max}$; otherwise it is empty;')
s=s.replace('  is, step for step, the Hordijk--Steel iterative-removal\n  algorithm;', '  is the stated parallel food-closure pruning algorithm;')
s=s.replace('  precomputed catalysis and closure tables, so the total work is\n  polynomial in the network size, the same order as the published\n  algorithm.', '  a food closure recomputed for the current reaction set and a scan\n  of the reaction and catalysis lists. The total work is polynomial\n  in the explicitly encoded finite network size.')
s=s.replace('These are exactly\nthe RAF conditions of Definition~\\ref{def:raf} and\nof \\citealp{hordijk2011,steel2004}, restricted to subsets of $U$.','For nonempty $S$ these are exactly the RAF conditions of\nDefinition~\\ref{def:raf}; the empty set is a fixed point by vacuity.')
s=s.replace('of any family of RAFs is again a RAF --- the catalyst pool and\nthe reactant closure only grow under unions --- so\n$R_{\\max}=\\bigcup\\{S : S\\text{ a RAF},\\ S\\subseteq U\\}$ is itself\na fixed point by (ii), hence a subset of $D^{m}(U)$; conversely\n$D^{m}(U)$ is a RAF, hence a subset of $R_{\\max}$. Therefore\n$D^{m}(U)=R_{\\max}$, and since the sequence is stable from $m$\non, $\\bigcap_{n<\\omega}D^{n}(U)=D^{m}(U)=R_{\\max}$. Terminal','of any nonempty family of RAFs is again a RAF, since the catalyst pool\nand reactant closure only grow under unions. If a RAF exists, the union\nof all RAFs is a fixed point and hence a subset of $D^{m}(U)$; the\nlatter is nonempty and is therefore a RAF, so both equal $R_{\\max}$.\nIf no RAF exists, the greatest fixed point is empty. In either case\n$\\bigcap_{n<\\omega}D^{n}(U)=D^{m}(U)$. Terminal')
s=s.replace('equals the greatest fixed point, so the terminal $D$-coalgebra is\n$\\nu D=R_{\\max}$. This is the posetal instance', 'equals the greatest fixed point, so the terminal $D$-coalgebra is\n$\\nu D$, equal to $R_{\\max}$ when a RAF exists. This is the posetal instance')
a=s.index('(iv) The Hordijk--Steel iterative-removal algorithm initializes');b=s.index('\\end{proof}',a)
s=s[:a]+r'''(iv) In each parallel round, delete a reaction if it has no
catalyst in the current food closure \emph{or} some reactant is absent
from that closure. The remaining set is exactly $D(S)$. Stabilization
was proved in (iii); no claim of step-by-step identity with a specific
published sequential implementation is needed.

(v) On each round the food closure is found by iterating reaction
scans from $F$ until no molecule is added; at most $|X|$ strict
closure updates occur. One then scans the reactions and their listed
catalysts and reactants. There are at most $|U|$ strict deletion
rounds, so this direct implementation is polynomial in the explicitly
encoded network size. Precomputing product-pool membership alone does
not compute the current food closure.
'''+s[b:]
# local evidence caveat after small-network construction
marker='\\begin{proposition}[Viability preservation under filtered colimit]'
insert=r'''\begin{remark}[Independent food-closure enumeration]
The accompanying checker iterates food reachability independently of the
deposited scripts and enumerates all nonempty subsets. It recovers all
$6$ nodes and $7$ covers for the five-reaction network, and all $16$
nodes and $21$ covers for the eleven-reaction network, exactly matching
the archived node and edge CSVs. The original enumeration scripts use
the weaker product-pool reactant test. Exhaustive comparison shows no
weak-only subsets in these two examples, but this does not make the
predicate valid for arbitrary reaction networks. The finite-set checks
do not establish an optic lift or a dynamical viability claim.
\end{remark}

'''
assert marker in s;s=s.replace(marker,insert+marker,1)
s=s.replace('As a consistency check, the viability-weighted curvature\n$\\kk(R_{\\max})$ computed via the filtered-colimit construction and\nvia the operational form of Definition~\\ref{def:kv} agrees within\nmachine precision ($10^{-9}$) on the present small network.','No equality between a geometric $\\kk$ and a separate operational\nstatistic follows from this colimit property; such an equality requires\nexplicit definitions and an independently proved comparison.')
s=s.replace('The two computations agree by\nthe universal property of the colimit (each RAF in the directed system\nis viability-preserving by construction, and the colimit inherits\nviability preservation under the two stated hypotheses). On the present\nsmall network the hypotheses are verified by direct inspection.','The argument proves this conditional Set-level margin statement only;\nit supplies no optic realization or equality of curvature measurements.')
p.write_text(s)
