#!/usr/bin/env python3
"""Preserve complete manuscript-specific proofs and cite standard theorems."""
from pathlib import Path
T=Path(__file__).with_name('journal_manuscript_v37_audit_implemented.tex')
B=Path(__file__).with_name('journal_manuscript_v25_dam_refs.tex')
s=T.read_text();bib=B.read_text()
def once(text,old,new,label):
    n=text.count(old)
    if n==1:return text.replace(old,new)
    if n==0 and new in text:return text
    raise SystemExit(f'{label}: expected one old phrase or an applied replacement; old count={n}')
s=once(s,"""$\\mathcal D=([2,5]\\times[9.25,22])\\cup([1,2.5]\\times[5,22])$, the
A 16-triangle primal--dual certificate supports uniqueness and an
affine representation of the computed selector to the stated
numerical tolerances.""","""$\\mathcal D=([2,5]\\times[9.25,22])\\cup([1,2.5]\\times[5,22])$, a
16-triangle primal--dual certificate supports uniqueness and an affine
representation of the computed selector to the stated numerical
tolerances.""",'scope-assumption prose')
s=once(s,"""This appendix proves the results of the manuscript in full. Where an
argument would repeat textbook material, the standard source is cited
in lieu of reproduction; the two long technical arguments
(Assumption~\\ref{ass:lex} and the reconstruction part (iv) of
Theorem~\\ref{thm:Bprime}) are delegated to
Appendix~\\ref{sec:techproofs} and cited there.""","""This appendix gives the complete proofs of the manuscript-specific
results. Standard textbook results are invoked with citations rather
than reproved. The full proofs of Proposition~\\ref{prop:lexpwa} and
part (iv) of Theorem~\\ref{thm:Bprime} are given in
Appendix~\\ref{sec:techproofs}.""",'proof appendix introduction')
s=once(s,'The two long arguments deferred from Appendix~\\ref{sec:proofs}.','Complete proofs of Proposition~\\ref{prop:lexpwa} and part (iv) of Theorem~\\ref{thm:Bprime} follow.','technical proof introduction')
s=once(s,"""We prove continuity by induction over the stages and piecewise
affinity by the finite chamber decomposition for parametric linear programs. Fix a
cell on which the stage-$k$ matrix $A_k$ is fixed and the right-hand
side $b_k(\\theta)$ is continuous piecewise affine. For any two
parameters $\\theta,\\theta'$ in this cell, the Hoffman error bound
for the fixed matrix gives, for every $x\\in Q_k(\\theta)$,""","""We prove continuity by induction over the stages and piecewise
affinity by the finite chamber decomposition for parametric linear
programs \\citep{borrelli2003}. Fix a cell on which the stage-$k$
matrix $A_k$ is fixed and the right-hand side $b_k(\\theta)$ is
continuous piecewise affine. By Hoffman's error bound for a fixed
matrix \\citep{hoffman1952}, for every $x\\in Q_k(\\theta)$,""",'Hoffman and chamber theorem citations')
s=once(s,"""A finite common refinement and the multiparametric-LP chamber theorem
give finitely many polyhedral cells on which every stage value and
optimal-face graph are polyhedral and every value is affine. At the
last stage, a singleton optimal face is a unique basic solution on
each chamber and hence is affine there. The Hoffman/Berge continuity
argument already proved that the selector itself is continuous, so
these affine formulas necessarily agree on shared cell boundaries;
matching is a consequence, not an additional hypothesis. A fixed
objective avoiding the finitely many edge-direction orthogonality
hyperplanes is sufficient for final-stage uniqueness. This proves the
claim. The argument is for the exact parametric LP selector. Finite
solver feasibility tolerances are numerical approximations and require
separate certification before being identified with that exact map.""","""A finite common refinement and the multiparametric-LP chamber theorem
\\citep{borrelli2003} give finitely many polyhedral cells on which every
stage value and optimal-face graph are polyhedral and every value is
affine. At the last stage, the objective is continuous and the feasible
sets are nonempty compact and vary continuously in Hausdorff distance,
as proved above. Berge's maximum theorem \\citep{berge1963} therefore
makes the final argmax correspondence upper hemicontinuous with
nonempty compact values. Under the assumed singleton condition it is a
continuous single-valued map: if $\\theta_n\\to\\theta$, local Hausdorff
continuity bounds the sequence of optimizers; every convergent
subsequence has a limit in the argmax set at $\\theta$ by upper
hemicontinuity, and that set contains only $x^*(\\theta)$. Thus the
whole sequence converges to $x^*(\\theta)$. The optimizer is affine on
each chamber because there it is the unique basic solution of a
parametric linear program. Continuity forces adjacent affine formulas
to agree on shared boundaries; matching is a consequence, not an
additional hypothesis. A fixed objective avoiding the finitely many
edge-direction orthogonality hyperplanes is sufficient for
final-stage uniqueness. This proves the claim. The argument is for the
exact parametric LP selector. Finite solver feasibility tolerances are
numerical approximations and require separate certification before
being identified with that exact map.""",'full final-selector continuity proof')
T.write_text(s)
bib=once(bib,r'\begin{thebibliography}{29}',r'\begin{thebibliography}{31}','bibliography capacity')
bib=once(bib,"""\\bibitem[Borrelli et~al.(2003)]{borrelli2003}
Borrelli F, Bemporad A, Morari M (2003) Geometric algorithm for multi-parametric linear
             programming. Journal of Optimization Theory and Applications 118: 515--540.""","""\\bibitem[Berge(1963)]{berge1963}
Berge C (1963) Topological Spaces: Including a Treatment of Multi-Valued Functions, Vector Spaces, and Convexity. New York: Macmillan.
\\bibitem[Borrelli et~al.(2003)]{borrelli2003}
Borrelli F, Bemporad A, Morari M (2003) Geometric algorithm for multi-parametric linear
             programming. Journal of Optimization Theory and Applications 118: 515--540.""",'Berge reference')
bib=once(bib,"""\\bibitem[Heinrich and Rapoport(1974)]{heinrich1974}
Heinrich R, Rapoport TA (1974) A linear steady-state treatment of enzymatic chains: general
             properties, control and effector strength. European Journal of Biochemistry 42: 89--95.
\\bibitem[Huangfu and Hall(2018)]{huangfu2018}""","""\\bibitem[Heinrich and Rapoport(1974)]{heinrich1974}
Heinrich R, Rapoport TA (1974) A linear steady-state treatment of enzymatic chains: general
             properties, control and effector strength. European Journal of Biochemistry 42: 89--95.
\\bibitem[Hoffman(1952)]{hoffman1952}
Hoffman AJ (1952) On approximate solutions of systems of linear inequalities. Journal of Research of the National Bureau of Standards 49: 263--265.
\\bibitem[Huangfu and Hall(2018)]{huangfu2018}""",'Hoffman reference')
B.write_text(bib)
print('PASS: complete stage-selector proof and explicit sources for standard Hoffman/Berge/parametric-LP results are present.')
