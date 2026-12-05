"""Finalize theorem status, explicit projection hypotheses, and type-consistent labels."""
from pathlib import Path
p=Path(__file__).resolve().parent.parent/'companion_categorical_v32.tex';s=p.read_text()
def replace1(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b)
replace1('''\\end{corollary}

\\begin{proposition}[Sufficient condition for fixed-point existence]''','''\\end{corollary}
\\begin{proof}
The selected realized map is a contraction of the stipulated nonempty
complete space, so Banach's fixed-point theorem gives the unique fixed
point. No conclusion about an unselected semantic map follows.
\\end{proof}

\\begin{proposition}[Sufficient condition for fixed-point existence]''')
replace1('''If the regularized realization $R(O)_{\\mathrm{reg}}$ is a
contraction on a nonempty complete invariant state space, it has a
unique fixed point by Banach's theorem~\\cite{banach1922}. This
fixed point need not be a fixed point of $R(O)$. If $R(O)$ has a
fixed point in $\\mathcal K$, then that point is also fixed by
$R(O)_{\\mathrm{reg}}$; when both maps are contractions, their unique
fixed points therefore coincide.
\\end{proposition}''','''Let $X\\subseteq\\mathbb R^d$ be nonempty, closed and convex,
$\\mathcal K\\subseteq X$ nonempty, closed and convex, $T:X\\to X$,
and $\\lambda\\in[0,1]$. Define the regularization
$T_{\\mathrm{reg}}=(1-\\lambda)T+\\lambda\\Pi_{\\mathcal K}T$, as in
\\eqref{eq:treg-def} below. If $T_{\\mathrm{reg}}$ is a contraction,
it has a unique fixed point; this point need not be fixed by $T$.
Every fixed point of $T$ lying in $\\mathcal K$ is also fixed by
$T_{\\mathrm{reg}}$. If $T$ is additionally a contraction and its
fixed point lies in $\\mathcal K$, the unique fixed points coincide.
\\end{proposition}
\\begin{proof}
Completeness of $X$ and Banach's theorem give the first assertion.
For $p=T(p)\\in\\mathcal K$, projection fixes $p$, so
$T_{\\mathrm{reg}}(p)=p$. If both maps are contractions, uniqueness
identifies their fixed points. Projection-induced displacement can
occur without the membership condition; a quantitative bound follows
in Proposition~\\ref{prop:projection-fixed-point-displacement}.
\\end{proof}''')
replace1('''\\end{proposition}

\\begin{remark}[Comparison with smooth curvature]''','''\\end{proposition}
\\begin{proof}
Projection onto $C_1(\\varepsilon)$ gives $(\\varepsilon,0)$, which
already lies in the intersection. Projection onto $C_2(\\varepsilon)$
gives $(\\varepsilon/2,\\varepsilon/2)$; its projection onto the
intersection is $(\\varepsilon,\\varepsilon/2)$ because the first
coordinate must increase by at least $\\varepsilon/2$, while this
point is feasible. Euclidean projection onto each closed convex set
is unique. The whole space leaves each endpoint unchanged.
\\end{proof}

\\begin{remark}[Comparison with smooth curvature]''')
# This includes an exhaustive enumeration, so its status is a computational report.
replace1('\\begin{proposition}[RAF inclusion enumeration at scale $|M|=13$]','\\begin{computationalresult}[RAF inclusion enumeration at scale $|M|=13$]')
a=s.index('\\begin{computationalresult}[RAF inclusion enumeration at scale');b=s.index('\\end{proposition}',a);s=s[:b]+s[b:].replace('\\end{proposition}','\\end{computationalresult}',1)
s=s.replace('Proposition~\\ref{prop:invlim-extended}','Computational result~\\ref{result:invlim-extended}').replace('\\label{prop:invlim-extended}','\\label{result:invlim-extended}')
# Existing remarks and constructions retain their status, but use type-consistent labels.
for old,new in {'prop:nonab':'rem:nonab','prop:stress':'rem:stress','prop:titer-base':'rem:titer-base','prop:titer-control':'rem:titer-control','prop:net-anchors':'rem:net-anchors','prop:persistent-homology-verdict':'rem:persistent-homology-verdict','ex:matched-nonabelian-wall':'con:matched-nonabelian-wall','ex:fisher-readout-v23':'con:fisher-readout-v23','ex:projection-first-order-v27':'prop:projection-first-order-v27'}.items():
 s=s.replace('{'+old+'}','{'+new+'}')
p.write_text(s);print('PASS: explicit regularization hypotheses and proofs; computational RAF count; typed labels')
