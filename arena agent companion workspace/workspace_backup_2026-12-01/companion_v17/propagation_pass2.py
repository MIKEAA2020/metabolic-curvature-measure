from pathlib import Path
p=Path('companion_categorical_v17.tex');s=p.read_text()
a=s.index('The three-phase closure test (Definitions~\\ref{def:autopoiesis}',s.index('\\label{sec:network-battery}'));b=s.index('\\subsection{A projected-dynamics bridge',a)
s=s[:a]+r'''The archived network battery reports results for designed biochemical
networks and comparisons with FBA and external gene-essentiality data.
The designed progression proposes repair mechanisms; its recorded
flags alone do not establish that a particular modification caused a
recovery or that the declared reference-state closure test passed. The
fixed-model arm compares a dependency-ratio statistic with FBA
reaction deletions on the same model, using an in-sample tuned
threshold. External gene data provide a distinct comparison, not an
automatic validation of the intervention protocol. H/I/J Phase I
records have been independently reproduced under the source code's
actual initialization, reset and clipping rules
(Section~\ref{sec:hij-provenance}); other arms require their own
reproduction and controlled evaluation. Phase III is a historical
finite-sample diagnostic, not a path-space certificate.

'''+s[b:]
s=s.replace('The designed progression is complemented by a cross-domain\ntransfer statement that uses the closure structure rather than\nmerely measuring it.', 'A proposed cross-domain transfer from RAF size to a renewal rate\nrequires additional channel and timing hypotheses. The following\nno-go result explains why the RAF count alone cannot supply them.')
s=s.replace('one redundant isozyme pair breaking the named cascade.', 'one redundant isozyme pair intended to address the named cascade;\ncausal disruption and repair require matched controls.')
s=s.replace('and their mode (lc = limit-cycle oscillation, converted by\nthe historical Phase~III diagnostic; res.\\ = residual oscillation,\nnot converted), traced to\nthe deposited per-component verdict records.', 'and their historical mode labels (lc = reported limit-cycle-like\nbehavior; res.\\ = reported residual oscillation). These labels and\nPhase III conversions have not been independently verified, nor do\nthey establish a continuous-time limit cycle.')
s=s.replace('cascade-breaking role; the monotone verdict sequence is', 'proposed cascade-breaking role; the historical count sequence is')
s=s.replace('\\subsection{Fixed-model validation on iJO1366}', '\\subsection{In-model comparison on iJO1366}')
s=s.replace('\\begin{construction}[Closure test on the unmodified model]', '\\begin{construction}[Dependency-ratio comparison on the unmodified model]')
s=s.replace('\\begin{proposition}[Closure-test dependency ratios predict FBA\nessentiality]', '\\begin{proposition}[Reported dependency-ratio comparison with FBA\nessentiality]')
s=s.replace('an\nelevation factor of $4.05$ for the dynamical dependency\nstructure over the purely structural criterion.', 'a ratio of $4.05$ between these two reported $\\kappa$ values.\nThis is not a universal performance or causal-elevation factor.')
s=s.replace('at the reaction level; at the metabolite level, agreement with\ngene-level essentiality is weak ($\\kappa=-0.08$), reflecting the\nsemantic difference between regeneration after restoration\n(the closure test) and biomass maximization under knockout (FBA\ngene essentiality).', 'at the reaction level; at the metabolite level, reported agreement\nwith gene-level essentiality is weak ($\\kappa=-0.08$). Different\nentities and experimental targets are plausible contributors but\ntheir causal roles are not established by the comparison.')
s=s.replace('(published Keio fraction $\\sim18\\%$). Calibration against', '(this denominator is the modeled-gene set). Calibration against')
s=s.replace('computed by flux-balance analysis on the deposited model files --- a statistic that\ncarries no essentiality call and is therefore free of the circularity\nidentified in Remark~\\ref{rem:operational-curvature}.', 'computed by flux-balance analysis on the deposited model files.\nThe formula does not directly multiply by an essentiality label;\nit can nevertheless share model, flux-selection and knockout inputs\nwith the FBA outcome, and requires external validation.')
s=s.replace('The infinite-variance boundary $\\mathrm{df}=2$ is crossed\nsmoothly.', 'The sampled cells show no abrupt jump at $\\mathrm{df}=2$;\nthey do not establish continuity between grid points.')
s=s.replace('--- the envelope convention\nof Remark~\\ref{rem:fatigue-convention} (the derived reading of the\n$C_{\\mathrm{fat}}$ term is a first-chaos standard deviation) ---', '--- a stipulated deterministic model term, not a deterministic\nsafety envelope. In the separate Brownian model the analogous\n$C_{\\mathrm{fat}}$ term is a first-chaos standard deviation ---')
s=s.replace('the term\'s form and exponent are derived in\nTheorem~\\ref{thm:levy-3half} below; the operating value is the', 'the first-chaos scale is derived under the distinct Brownian model in\nTheorem~\\ref{thm:levy-3half}; the operational value is the')
s=s.replace('The $n=4$ battery\'s Claim-C arm plants the calibrated value in', 'The historical $n=4$ battery\'s Claim-C arm plants the calibrated value in')
s=s.replace('three-dimensional held-out margin erosion; slope', 'reported synthetic held-out margin erosion; slope')
s=s.replace('single-plane holonomy-area scaling and the\nnon-abelian commutator signature;', 'historical single-plane fit and the\nnon-abelian commutator signature; the fitted $a^{3/2}$ term is a\nphenomenological convention, not the Brownian mean;')
s=s.replace('the measured contraction factors of the Krasnoselskii--Mann-averaged\niteration across the $375$-configuration grid are systematically\nsmaller (the averaging projection contracts each iterate toward\n$\\mathcal K$, and the instantiation\'s iterates are better behaved\nthan the worst case the bound tracks). Recovering the\nempirical rates analytically is open.', 'historical tail-fit factors across the $375$-configuration grid\nare not global Lipschitz estimates, and some exceed $0.698$. The\nselected analytic contraction applies to its stated maps, not\nautomatically to every reported profile. Relating fitted rates to\nrigorous bounds and checking each profile are open.')
s=s.replace('The triangle is topologically distinct from the rectangle: $3$ vertices and\n$3$ edges instead of $4$ and $4$;', 'The triangle is geometrically distinct from the rectangle: $3$ vertices and\n$3$ edges instead of $4$ and $4$; both are simple closed curves;')
s=s.replace('$V_3 = (-\\varepsilon, -\\varepsilon)$ (traversed counterclockwise).', '$V_3 = (-\\varepsilon, -\\varepsilon)$ (traversed clockwise).')
s=s.replace('The triangle has\nsigned area $2\\varepsilon^2$ (twice the rectangular loop\'s $\\varepsilon^2$\nat the same scale).', 'The triangle has signed area $-2\\varepsilon^2$ for that\norientation, and area magnitude $2\\varepsilon^2$.')
s=s.replace('$H = \\exp(-F \\cdot \\mathrm{Area}(\\triangle) \\,T_z) = \\exp(-2 F\n\\varepsilon^2 T_z)$ (the triangle\'s larger area produces $2\\times$ the\nrectangular loop\'s rotation angle, exactly matching the area formula\n$F \\cdot \\mathrm{Area}$);', '$H = \\exp(-F\\,\\mathrm{Area}_{\\rm signed}(\\triangle)T_z)\n=\\exp(+2F\\varepsilon^2T_z)$ under the stated clockwise ordering and\n$\\dot U=-A(\\dot\\gamma)U$ convention; comparison to the historical\nreported sign requires checking its orientation convention;')
s=s.replace('To further validate geometry-independence, the $\\SO(3)$\nverification is repeated on three additional loop geometries that are geometrically distinct', 'The historical $\\SO(3)$ calculation also reports three further\nloop shapes, geometrically distinct')
s=s.replace('For each topology, the verification is run', 'For each shape, the historical calculation was reported')
s=s.replace('For all three topologies:', 'For all three shapes, the reported results were:')
s=s.replace('in all three topologies)', 'in all three shapes)')
s=s.replace(' $G_C = CO(3)\n= \\mathbb{R}_+ \\ltimes SO(3)$', ' $G_C = CO(3)\n= \\mathbb{R}_+ \\times SO(3)$')
# Signed angles need absolute values for a Frobenius norm; retain positive-amplitude specialization.
s=s.replace('\\Frob{[R_1,R_2]} \\;=\\; \\sqrt{2}\\,\\alpha_1\\alpha_2 + O(\\alpha^{3})\n  \\;=\\; \\sqrt{2}\\,(\\pi a_1^{2})(\\pi a_2^{2}) + O(\\alpha^{3}).', '\\Frob{[R_1,R_2]} \\;=\\; \\sqrt{2}\\,|\\alpha_1\\alpha_2| + O(\\alpha^{3})\n  \\;=\\; \\sqrt{2}\\,(\\pi a_1^{2})(\\pi a_2^{2}) + O(\\alpha^{3})\n  \\quad\\text{when }|\\alpha_i|=\\pi a_i^2.')
s=s.replace('for distinct $i,j$. Each standard', 'for distinct $i,j$. Here $\\alpha=\\max(|\\alpha_1|,|\\alpha_2|)$. Each standard')
s=s.replace('\\Frob{[R_1,R_2]}=\\sqrt{2}\\,\\alpha_1\\alpha_2+O(\\alpha^{3})$;', '\\Frob{[R_1,R_2]}=\\sqrt{2}\\,|\\alpha_1\\alpha_2|+O(\\alpha^{3})$;')
p.write_text(s)
