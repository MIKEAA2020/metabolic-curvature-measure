"""One-time, assertion-guarded propagation of adjudicated v31 audit findings."""
from pathlib import Path
import re
P=Path(__file__).resolve().parent.parent/'companion_categorical_v32.tex';s=P.read_text()
def rep(a,b):
 global s
 n=s.count(a)
 if n!=1:raise RuntimeError(f'expected 1 occurrence, got {n}: {a[:120]!r}')
 s=s.replace(a,b)
rep('%  companion_categorical_v32.tex -- theory paper with separate illustrative supplement.','%  companion_categorical_v32.tex -- theory paper with separate illustrative supplement.\n%  V32: audit-adjudicated integration; prior v31 checkpoint preserved.')
rep('''%  compile-ready submission package on Zenodo (version DOI
%  10.5281/zenodo.22940820; the deposited file is the v26
%  submission ZIP, MD5 6fa2d8d08386daeef563328fdfafad63, CC-BY
%  4.0, concept DOI 10.5281/zenodo.22940819 -- byte-verified
%  against the live Zenodo record this round);''','''%  historical submission package on Zenodo (version DOI
%  10.5281/zenodo.22940820; the ZIP has MD5
%  6fa2d8d08386daeef563328fdfafad63 and contains companion v14,
%  not the present manuscript. The historical package-series label
%  was v26, distinct from the companion manuscript version; CC-BY 4.0,
%  concept DOI 10.5281/zenodo.22940819). The record and ZIP contents
%  were checked again in the v32 audit pass;''')
rep('\\newtheorem{remark}[theorem]{Remark}','\\newtheorem{remark}[theorem]{Remark}\n\\newtheorem{computationalresult}[theorem]{Computational result}')
rep('a finitely convergent coupled RAF--channel model, and two finite RAF\nenumerations.', 'a finitely convergent coupled RAF--channel model, and three finite RAF\nenumerations.')
rep('''separate the $3/2$ first-chaos fluctuation from the total fluctuation
law and show dependence on the chosen closure. Higher-categorical composition, empirical''','''separate the $3/2$ first-chaos fluctuation from the total fluctuation
law and show dependence on the chosen closure. Sequential polyhedral
adjustments admit a selected tangent analysis and pathwise finite-depth
lift, with explicitly selector-dependent numerical examples. For an
exact moving-polyhedral flux reference, a constrained tracking law has
a unique solution and conditional margin and endpoint-transfer bounds;
the archived numerical references are not exactly certified. Historical
numerical batteries are not independent biological validation.
Higher-categorical composition, empirical''')
rep('''\\item \\textbf{The homotopy-theoretic extension}''','''\\item \\textbf{Sequential adjustment and constrained tracking}
(Sections~\\ref{sec:tangent-order-v27}--\\ref{sec:sweeping-wellposed}):
sequential L1 adjustments have an exact polyhedral tangent description,
with a path-specific finite-depth lift and selector-independent outer
bounds; these do not imply robust signs for the archived examples.
A moving-set tracking estimate and its exact polyhedral well-posedness
conditions connect selected feasible paths to an ideal constrained
controller, not to identified biological kinetics.
\\item \\textbf{The homotopy-theoretic extension}''')
s=s.replace('thm:hott-composition','conj:hott-composition').replace('cor:hott-fixedpoint','prop:hott-fixedpoint')
rep('\\label{conj:functorial-realization}\\label{rem:functorial-status}','\\label{rem:functorial-status}')
rep('''\\emph{single composition theorem}
(Theorem~\\ref{thm:composition})''','''\\emph{typed composition result}
(Theorem~\\ref{thm:composition})''')
rep('''into a seven-claim falsification hierarchy.''','''into seven model checks, ordered for possible use but not logically cumulative.''')
rep('''Section~\\ref{sec:conclusion} states the four
load-bearing conclusions''','''Sections~\\ref{sec:tangent-order-v27}--\\ref{sec:selection-reference-v29}
analyze sequential-optimization tangents, finite-depth lift and
reference/selector sensitivity. Sections~\\ref{sec:dynamical-tracking-bridge}
and~\\ref{sec:sweeping-wellposed} develop conditional tracking and
exact moving-polyhedron well-posedness. Section~\\ref{sec:conclusion} states the
load-bearing conclusions''')
rep('the claims A--G of the falsification hierarchy.','the proposed model checks A--G.')
rep('\\section{The Seven-Claim Falsification Hierarchy}\\label{sec:hierarchy}','\\section{Seven Model Checks}\\label{sec:hierarchy}')
rep('''section defines the hierarchy; Section~\\ref{sec:verdicts} executes
the battery.''','''section defines the checks; Section~\\ref{sec:verdicts} reports selected
historical synthetic calculations, not a uniform empirical battery.''')
rep('\\begin{definition}[Falsification hierarchy]','\\begin{definition}[Seven proposed model checks]')
rep('\\section{The Single Composition Theorem}\\label{sec:composition}','\\section{Conditional Optic Composition}\\label{sec:composition}')
rep('\\section{Empirical Verdicts of the Seven-Claim Hierarchy}\\label{sec:verdicts}','\\section{Selected Synthetic and Mathematical Checks}\\label{sec:verdicts}')
rep('''The first value is an agreement residual and the second a matrix
commutator magnitude;''','''The first value is an agreement residual and the second a matrix
commutator magnitude;''')
rep('''value $c_1=\\pi$ is derived (the holonomy mean of the prototype
connection);''','''For a specifically chosen unit-curvature fixed-axis connection
$A=\\frac12(x\\,dy-y\\,dx)T_z$ on the control plane, the signed
connection integral around the counterclockwise circle of radius $a$
is $\\pi a^2T_z$, so its unwrapped fixed-axis angle has magnitude
$\\pi a^2$ under the corresponding transport convention. Thus
$c_1=\\pi$ is derived for this declared prototype, not established
for an unspecified deposited application connection;''')
rep('''half-turn occurs at $a=1$. A rotation through $\\pi$ sends a direction
to its opposite, but does not reverse frame orientation:''','''half-turn occurs at $a=1$. A rotation through $\\pi$ sends each
oriented vector to its opposite (a vector half-turn), but does not
reverse the orientation of the ordered two-dimensional frame:''')
rep('''$[R_1,R_2]=0$ identically, regardless of the rotation amplitudes.
At $n=4$''','''$[R_1,R_2]=0$ identically, regardless of the rotation amplitudes.
This is a structural consequence of the selected oriented $SO(2)$
model, not a discriminating empirical test of noncommutativity.
At $n=4$''')
rep('''This section proposes an extension of the composition theorem
(Theorem~\\ref{thm:composition}) to homotopy-coherent optics and type
theory.''','''This section proposes an extension of the composition theorem
(Theorem~\\ref{thm:composition}) to homotopy-coherent optics and type
theory. Standard background on homotopy type theory and higher
categories is given in \\cite{hottbook2013,lurie2009htt,riehlverity2022};
these references provide foundations, not proofs of the semantic
identifications or the particular optic comparison conjectured here.''')
rep('''it can nevertheless share model, flux-selection and knockout inputs
with the FBA outcome, and requires external validation.''','''it can nevertheless share model, flux-selection and knockout inputs
with the FBA outcome, and requires external validation. Since computing
this score requires the knockout flux solution, it is a post-hoc
rerouting descriptor for that simulated intervention, not a predictor
available before solving or observing the knockout. The held-out gene
split does not remove this shared-model dependence.''')
rep('''$(58,265,3,36)$ on $n=362$ ($39$ essential). The rank-level''','''$(58,265,3,36)$ on $n=362$ ($39$ essential). The source JSON stores
named keys in the order $(\\mathrm{tp},\\mathrm{fp},\\mathrm{tn},\\mathrm{fn})$;
the displayed tuple instead follows the paper's declared
$(\\mathrm{tn},\\mathrm{fp},\\mathrm{fn},\\mathrm{tp})$ order.
The rank-level''')
rep('''\\input{dynamical_tracking_bridge}''','''\\input{dynamical_tracking_bridge}''')
# The supplement provides the full proof; include the exact typed result in the main text.
rep('''\\section{The Terminal-Coalgebra Characterization of the Maximal''','''\\input{raf_channel_bridge}

\\section{The Terminal-Coalgebra Characterization of the Maximal''')
rep('''\\end{enumerate}


\\appendix
\\section{Proof of the Terminal-Coalgebra Theorem}''','''\\item \\emph{Certified selected optimization and finite-depth transfer.}
The exact tangent and pathwise lifting results
(Propositions~\\ref{prop:tangent-sequential-v27} and~\\ref{prop:finite-tangent-lift-v28})
do not establish that numerical active sets or the archived wild-type
reference are exact, nor do sampled selector faces establish global
signs. Certify or repair the reference and sharpen global selector
bounds without unjustified complementarity constants; then test whether
finite-depth order effects survive all admissible selections.
\\item \\emph{Constrained tracking and identified dynamics.}
Proposition~\\ref{prop:polyhedral-sweeping} supplies well-posedness
for exact feasible moving polyhedra, while
Proposition~\\ref{prop:moving-set-tracking} gives conditional margin
and endpoint bounds. Establish certified approximate-reference
corrections, convergence-controlled simulations in both orders, and
independently justified relaxation rates or an alternative biological
mechanism; the ideal normal reaction is not itself a kinetic model.
\\end{enumerate}


\\appendix
\\section{Proof of the Terminal-Coalgebra Theorem}''')
rep('''and the earlier archived manuscript at
\\href{https://doi.org/10.5281/zenodo.22940820}{DOI 10.5281/zenodo.22940820}
provide original artifacts; that archive must not be presumed to
contain the present v32 revision.''','''and the earlier Zenodo dataset at
\\href{https://doi.org/10.5281/zenodo.22940820}{DOI 10.5281/zenodo.22940820}
provide original artifacts. Its verified ZIP contains the v14 companion
source and bibliography, not the present v32 revision. The associated
concept DOI is \\href{https://doi.org/10.5281/zenodo.22940819}{10.5281/zenodo.22940819}.''')
# Empirical numerical summaries are identified as reports, not proofs.
keys=['claimF','keio-e12','keio-e15','keio-e16','keio-glucose-only','keio-o2-limited','keio-n-source','keio-phosphate','keio-iron','keio-atpm']
for k in keys:
 label='\\label{prop:'+k+'}';p=s.find(label);assert p>=0
 start=s.rfind('\\begin{proposition}',0,p);end=s.find('\\end{proposition}',p);assert start>=0 and end>p
 frag=s[start:end+len('\\end{proposition}')];assert '\\begin{proof}' not in frag
 frag=frag.replace('\\begin{proposition}','\\begin{computationalresult}',1).replace('\\end{proposition}','\\end{computationalresult}',1).replace(label,'\\label{result:'+k+'}')
 s=s[:start]+frag+s[end+len('\\end{proposition}'):]
 s=s.replace('Proposition~\\ref{prop:'+k+'}','Computational result~\\ref{result:'+k+'}')
 s=s.replace('\\ref{prop:'+k+'}','\\ref{result:'+k+'}')
rep('''\\newcommand{\\Frob}{\\!\\operatorname{}\\!\\mathopen{}\\Vert\\cdot\\mathclose{}\\Vert_{\\!F}}''','''\\newcommand{\\Frob}{\\mathopen{}\\Vert\\cdot\\mathclose{}\\Vert_{\\!F}}''')
P.write_text(s)
print('PASS v32 audit propagation: source edits with exact assertions and 10 computational-result environments')
