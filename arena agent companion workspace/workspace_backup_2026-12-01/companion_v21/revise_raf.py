from pathlib import Path
p=Path('companion_categorical_v21.tex');s=p.read_text();a=s.index('\\begin{theorem}[A typed RAF reachability--channel bridge]');c=s.index('\\begin{theorem}[A state-carrying optic for nested projection channels]',a);d=s.index('\\begin{theorem}[A state-carrying optic for the coupled RAF channel]',c);e=s.index('\\begin{remark}[Numerical verification]',d)
prefix=s[a:c];oldgeneric=s[c:d];suffix=s[d:e]
general=r'''\begin{theorem}[State carrying, channel order, and conditional intertwining]
\label{thm:nested-channel-state-optic}
Let $P$ be any set, $D:P\to P$ any map, and $\{\mathcal E_A\}_{A\in P}$
CPTP maps on a fixed finite-dimensional Hilbert space. Put
$C=P\times\mathrm{Eff}(\mathcal H)$, and take the Set adapter with
forward $D$ and backward $v(A,E)=(D(A),\mathcal E_A^*(E))$.
Write $A_k=D^k(A)$ and $\mathcal E_k=\mathcal E_{A_k}$. For $n\ge1$,
its $n$-fold normal form satisfies
\[
 u_n(S,(A,E))=D^n(S),\qquad
 v_n(A,E)=\bigl(A_n,\mathcal E_{n-1}^*\cdots\mathcal E_0^*(E)\bigr).
\]
For the coupled dynamics $T(S,\rho)=(D(S),\mathcal E_S(\rho))$
with $S_0=A$, the actual $n$-step pullback is instead
$\mathcal E_0^*\cdots\mathcal E_{n-1}^*(E)$. Thus intertwining for all
states and effects at a given $n$ holds exactly when these two
superoperator products agree. It holds for all $n$ if the channels
along that orbit commute pairwise; no idempotence, monotonicity, or
stabilization is needed.

In particular, if $P$ is a poset, $D$ is deflationary, and
$\mathcal E_A\mathcal E_B=\mathcal E_B\mathcal E_A=\mathcal E_A$
whenever $A\le B$, then both products collapse to
$\mathcal E_{n-1}^*$, recovering the nested-projection case. Mere
idempotence of the individual channels does not ensure intertwining.
\end{theorem}
\begin{proof}
The adjoint of each CPTP map sends effects to effects. Iterating the
adapter's backward map gives the first product, in the displayed
order, by direct substitution. The coupled state at step $n$ is
$\mathcal E_{n-1}\cdots\mathcal E_0(\rho_0)$; taking its adjoint
reverses that product, giving the actual pullback. Equality of traces
for all density matrices and effects is equivalent to equality of
these linear maps, since density matrices span the Hermitian operators.
Pairwise commutation makes the two orders equal. Under nested
absorption the orbit is descending and both products reduce to the
smallest-indexed projection, meaning the one indexed by $A_{n-1}$.

For failure under idempotence alone, let $P=\{0,1\}$, $D(0)=1$,
and let the two channels measure the standard basis of
$\mathbb C^3$ and reprepare labels according to $q_0=(0,0,2)$ and
$q_1=(0,1,1)$. They are CPTP and idempotent. For the effect projecting
onto $\{0\}$, the adapter product at $n=2$ is the identity effect,
but the actual pullback is the projection onto $\{0,1\}$. Taking the
initial state supported on label $2$ distinguishes them.
\end{proof}

\begin{remark}[Scope and selected illustrations]
The order criterion is intrinsic to the declared adapter and coupled
update; it does not select either from domain semantics. The
accompanying illustrative supplement constructs a food-anchor RAF
channel and a separate residual-dependent coend optic, including a
fixed-versus-reselected feedback counterexample. Those chosen models
are not physical biological reset laws or a realization of the seven
semantic interfaces.
\end{remark}

'''
s=s[:a]+general+s[e:]
s=s.replace('The powerset-restriction adapter lift is explicit in\nTheorem~\\ref{thm:raf-powerset-adapter}; the strict-feedback pruning/channel construction is given in\nTheorem~\\ref{thm:raf-reachability-channel}. A residual-dependent coend optic is given in\nTheorem~\\ref{thm:raf-coend-optic}; its broader seven-domain and\ngeometric-curvature interpretations require further construction.', 'The powerset-restriction adapter lift is explicit in\nTheorem~\\ref{thm:raf-powerset-adapter}. A selected pruning/channel\nencoding and a residual-dependent optic appear in the illustrative\nsupplement; seven-domain and geometric-curvature interpretations\nrequire further construction.')
old='Proposition~\\ref{prop:raf-static-coend-feedback} shows concretely\nthat composing the earlier fixed-feedback coend optic need not\nreproduce reselected backward observables even when forward pruning\nagrees. Theorem~\\ref{thm:raf-state-carrying-optic} constructs a\ndifferent state-carrying adapter that does intertwine the declared\ncoupled model, with explicit diagonal boundary selection and nested\nchannel assumptions; a canonical general solution remains open.'
new='The illustrative supplement shows that composing a selected fixed-feedback\ncoend optic need not reproduce reselected backward observables even\nwhen forward pruning agrees. Theorem~\\ref{thm:nested-channel-state-optic}\ngives an exact order criterion for a different state-carrying adapter\nand its coupled update; it intertwines for commuting orbit channels.\nA canonical domain-derived selection remains open.'
assert old in s;s=s.replace(old,new)
s=s.replace('present v20 revision','present v21 revision').replace('archived v20 package','archived v21 package').replace('companion_categorical_v20.tex --','companion_categorical_v21.tex --',1);p.write_text(s)
# Preserve the earlier nested theorem in the supplement, where its application references it.
prefix=prefix.replace('Remark~\\ref{rem:optic-strict}', 'the main manuscript\'s strict-feedback type convention').replace('Definition~\\ref{def:optic}', 'the Set coend-optic definition recalled above')
context=r'''
\section{Selected RAF reachability channels and feedback optics}
Let $X$ and $U$ be finite molecule and reaction sets, and let
$\varnothing\ne F\subseteq X$ be food. For $A\subseteq U$, write
$\mathrm{cl}_A(F)$ for the food-generated closure using reactants of
reactions in $A$, and let $D(A)$ retain those reactions in $A$ whose
reactants and at least one specified catalyst lie in that closure.
The main manuscript proves that $D$ is monotone and deflationary and
that its stabilized iterate $P(A)$ is the greatest fixed subset of
$A$; its nonempty fixed subsets are RAFs.

We use the main manuscript's Set coend-optic convention: a
representative $(R,f,g)$ from $(M,C)$ to itself has
$f:M\times R\to M$ and $g:C\to C\times R$. Writing
$g(c)=(v(c),r(c))$, its normal form is
$u(m,c)=f(m,r(c))$, $v(c)$. Composition is
$(u_2,v_2)\circ(u_1,v_1)=( (m,c)\mapsto
u_2(u_1(m,v_2(c)),c),v_1v_2)$. A Set optic is an adapter exactly
when its forward normal form factors through $M$; the backward map
of an adapter composes by ordinary function composition. Strict
feedback representatives instead have $f:M\times R\to M$ and
$g:R\times C\to C$, without supplying a canonical residual selector.

The food-anchor channel below is a chosen measure-and-prepare model;
it is not an assertion that biochemical systems implement such a
channel. Exact agreement within this model does not identify the other
semantic interfaces or geometric curvature.

'''
sp=Path('illustrative_supplement.tex');supp=sp.read_text().replace('Accompanying the v20 companion manuscript','Accompanying the v21 companion manuscript',1).replace('\\usepackage{graphicx}','\\usepackage{graphicx}\n\\usepackage{enumitem}',1)
# Place before pinned intervention, which now follows and is self-contained.
marker='\\section{A pinned-network pruning and channel calculation}'
assert marker in supp;supp=supp.replace(marker,context+prefix+oldgeneric+suffix+marker,1);sp.write_text(supp)
print('moved selected cluster; strengthened the generic adapter theorem')
