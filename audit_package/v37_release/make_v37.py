from pathlib import Path

ROOT=Path('/home/user/audit_package')
s=(ROOT/'journal_manuscript_v36_adjudicated.tex').read_text()
changes=[]
def span(start,end,new,label):
    global s
    a=s.index(start); b=s.index(end,a)
    if end == r'\end{proposition}':
        b += len(end)
    s=s[:a]+new+s[b:]
    changes.append(label)
def once(old,new,label):
    global s
    n=s.count(old)
    if n!=1: raise SystemExit(f'{label}: expected one match, got {n}')
    s=s.replace(old,new)
    changes.append(label)

# Pass 1 — repair dimension scope and make the source compile from the repository workspace tree.
once(r'\graphicspath{{./}{../download/}}',r'\graphicspath{{./}{../../download/}}','remote graphics-path resolution')
span(r'\begin{proposition}[Two-layer structure of $D^2(-\Phi)$]',r'\end{proposition}',r'''\begin{proposition}[Two-layer structure of $D^2(-\Phi)$]\label{prop:twolayer}
Let $f$ be convex piecewise affine on a $p$-dimensional parameter
domain. (i) Its distributional Hessian is a finite matrix-valued
Radon measure supported on codimension-one facets, with density
$(g^+-g^-)\otimes n=[\partial_n f]n\otimes n$ per unit facet measure.
It has no mass on lower-dimensional strata; in particular, total
variation in an $\varepsilon$-tube around a compact codimension-two
face is $O(\varepsilon)$, and around an isolated vertex is
$O(\varepsilon^{p-1})$. (ii) Its Alexandrov Monge--Amp\`ere measure
is atomic on the zero-dimensional cells, with
\[
\det D^2f(\{v\})=\mathcal L^p(\partial f(v))
=\mathcal L^p\!\left(\operatorname{conv}\{\nabla f(\tau):v\in\overline{\tau}\}\right),
\]
where $\mathcal L^p$ is $p$-dimensional Lebesgue measure; the atom is
zero if this convex hull is lower-dimensional. In the measured
$p=2$ canonical fan, the atom is $0.5$ and the vertex-tube Hessian
mass has log--log slope $1.000$.
\end{proposition}''','general-dimensional two-layer proposition')
span(r'\begin{proposition}[Dual optimal face identity]',r'\end{proposition}',r'''\begin{proposition}[Dual optimal face identity]\label{prop:dualface}
Let the affine bounds be $u(\theta)=u_0+U\theta$ and
$\ell(\theta)=\ell_0+L\theta$ for a $p$-parameter LP. At a vertex
$\theta_v$ of the concave value function, let $\mathcal D^*(\theta_v)$
be the active dual optimal face. Under the value-function
representation proved below, the $p$-dimensional Alexandrov
Monge--Amp\`ere atom of $-\Phi$ is the $p$-volume of the normal fan,
which is the image of that face under the dual-gradient map
$\mathcal T(y,w^+,w^-)=-U^\top w^+ + L^\top w^-$:
\[
\det D^2(-\Phi)(\{\theta_v\})
=\mathcal L^p(\partial(-\Phi)(\theta_v))
=\mathcal L^p\!\left(\mathcal T(\mathcal D^*(\theta_v))\right).
\]
The atom is zero when this image is lower-dimensional. For the
verified two-parameter max-flow example, $L=0$; the dual-face image
for the superdifferential of $\Phi$ is $U^\top w^+$, and its
reflection gives the subdifferential of $-\Phi$, with the same area.
The exact triple-tie solve, LP value, chamber fan, and 16-direction
optimal-face image agree to the reported numerical tolerance; the
corrected general formula is the one displayed above.
\end{proposition}''','general-dimensional dual-face proposition')
span(r'\subsection{Proof of Proposition~\ref{prop:twolayer}}',r'\subsection{Proof of Proposition~\ref{prop:maatom}}',r'''\subsection{Proof of Proposition~\ref{prop:twolayer}}

\emph{(i).} Let $\{\tau\}$ be the finite polyhedral cell decomposition
on which $f$ is affine, with gradients $g_\tau$. Cellwise integration
by parts shows that the distributional Hessian is the finite facet
measure
\[
D^2 f=\sum_F [\nabla f]_F\otimes n_F\,\HH^{p-1}|_F
=\sum_F[\partial_{n_F}f]_F n_F\otimes n_F\,\HH^{p-1}|_F.
\]
Continuity of $f$ makes tangential gradient components agree across
each facet, so the jump is normal and the density is symmetric. There
is no contribution from cell boundaries of dimension at most $p-2$. In
an $\varepsilon$-tube around a compact codimension-two face, each
incident facet has $(p-1)$-measure $O(\varepsilon)$; around an isolated
vertex the intersection measure is $O(\varepsilon^{p-1})$. Finiteness
of the facet complex gives these bounds for the total variation.

\emph{(ii).} For convex $f$, the Alexandrov measure is
$\nu_f(E)=\mathcal L^p(\partial f(E))$. At a point in the relative
interior of a $k$-cell, the active-gradient hull has dimension at most
$p-k$; its $p$-volume therefore vanishes when $k>0$. At a vertex $v$,
the subdifferential is the convex hull of gradients of affine pieces
active at $v$, and its $p$-volume is the atomic mass there, including
zero volume in a degenerate fan. In the planar canonical example, the
atom is $0.5$ and vertex-tube Hessian scaling has slope $1.000$. \qed

\subsection{Proof of Proposition~\ref{prop:dualface}}

Set $g=-\Phi$. The dual feasible set is independent of $\theta$, and
for a feasible triple $d=(y,w^+,w^-)$ the negative dual objective is
\[
C_d(\theta)=-u(\theta)^\top w^+ + \ell(\theta)^\top w^-.
\]
Strong duality and affine parameter dependence give
$g(\theta)=\max_{d\in\mathcal D}C_d(\theta)$ on the stated domain.
Its affine gradient is $\nabla C_d=-U^\top w^+ + L^\top w^-=
\mathcal T(d)$; the free equality multiplier $y$ has no direct
parameter contribution. The max rule for subdifferentials yields
$\partial g(\theta_v)=\mathcal T(\mathcal D^*(\theta_v))$. Hence
\[
\det D^2(-\Phi)(\{\theta_v\})
=\mathcal L^p(\partial g(\theta_v))
=\mathcal L^p(\mathcal T(\mathcal D^*(\theta_v))).
\]
Only the image of a possibly nonunique dual-optimal face matters; if
it is lower-dimensional, the atom is zero. In the verified
2-parameter example $L=0$, so the image for $\Phi$ is a reflection
of that for $-\Phi$ and has the same area. The reported enumeration
checks that example's image against its chamber fan; it is not a
numerical verification of every parameterized LP. \qed

''','general-dimensional proofs')

# Preserve adjoining proofs and the selector-scope guard from the v36 appendix;
# replacing the two-layer/dual-face proof span must not silently drop them.
base_source=(ROOT/'journal_manuscript_v36_adjudicated.tex').read_text()
keep_start=base_source.index(r'\subsection{Regularity scope for the empirical selector}')
keep_end=base_source.index(r'\subsection{Proof of Proposition~\ref{prop:maatom}}',keep_start)
preserved_appendix=base_source[keep_start:keep_end]
maatom_heading=r'\subsection{Proof of Proposition~\ref{prop:maatom}}'
once(maatom_heading,preserved_appendix+maatom_heading,'restore selector scope and adjoining mathematical proofs')

# Complete the higher-dimensional simplex calculation; the general fan formula remains the convex-hull volume above.
once(r'''$2.5 \times 10^{-12}$; in $p$ dimensions, atom $=
(1/p!)|\det(j_1,\dots,j_p)|$ for simplex fans).''',r'''$2.5 \times 10^{-12}$; in $p$ dimensions, if the fan is a simplex
with gradients $n_0,\ldots,n_p$ and edge matrix
$J=[n_1-n_0,\ldots,n_p-n_0]$, its atom is
$|\det J|/p!$. For a nonsimplicial fan, the atom is the full convex-hull
volume from Proposition~\ref{prop:twolayer}, not a single determinant).''','general-dimensional simplex-volume statement')
once(r'''The simplex-fan generalization to
dimension $p$ is the same shoelace argument on a $p$-simplex fan.''',r'''In $p$ dimensions, if the normal fan is a simplex with gradients
$n_0,\ldots,n_p$, its volume is $|\det(n_1-n_0,\ldots,n_p-n_0)|/p!$
by the simplex-volume formula. A nonsimplicial fan is handled by its
convex-hull volume (or a nonoverlapping triangulation), as in
Proposition~\ref{prop:twolayer}.''','general-dimensional simplex-volume proof')

# Pass 2 — definitions, analysis hierarchy, and audit navigation.
once(r'''The gene panel is built by reaction-based sampling: solve the lexicographic trajectory on the reference physiology (glucose $5.0 \to
1.0$, oxygen $22 \to 5$; eight anchors, $8\times$ per-segment
trajectory refinement), take the $438$ reactions active
($|v| > 10^{-9}$ at any grid point) on the plain-FBA census of the
reference physiology,
classify each active reaction's GPR rule (single-gene $254$,
isozyme-OR $96$, complex-AND $36$, mixed $18$, no-GPR $34$), and
assign each gene the maximum over its associated reactions. The expression panel consists of the $433$ genes of this set carrying M3D response
data; the primary correlation uses the $424$ genes with nonzero
$\kmu$.''',r'''The gene panel is built by reaction-based sampling: solve the lexicographic trajectory on the reference physiology (glucose $5.0 \to
1.0$, oxygen $22 \to 5$; eight anchors, $8\times$ per-segment
trajectory refinement), take the $438$ reactions active
($|v| > 10^{-9}$ at any grid point) on the plain-FBA census of the
reference physiology,
classify each active reaction's GPR rule (single-gene $254$,
isozyme-OR $96$, complex-AND $36$, mixed $18$, no-GPR $34$), and
assign each gene the maximum over its associated reactions. The sample
flow is $435$ genes with at least one active reaction, $433$ with
matched M3D response data, and $424$ with nonzero $\kmu$; the nine
zero-score genes remain in the rank analysis but not the log-score
Pearson analysis.''','435-433-424 sample flow')
once(r'''quartile against PRECISE regulatory annotations with the panel as
background, Benjamini--Hochberg corrected across the testable sets
($31$ regulons, $31$ operons, $18$ iModulons); the
within-versus-across-operon curvature gap and its disjoint-reaction
GPR control use $5{,}000$-fold label permutation ($p$ reported as
$< 2 \times 10^{-4}$). The wall-coordinate, class-share, and
order-rule statistics''',r'''quartile against PRECISE regulatory annotations with the panel as
background, Benjamini--Hochberg corrected within that stated enrichment
family ($31$ regulons, $31$ operons, $18$ iModulons); the
within-versus-across-operon curvature gap and its disjoint-reaction
GPR control use $5{,}000$-fold label permutation ($p$ reported as
$< 2 \times 10^{-4}$). For interpretive hierarchy, the reference-path
M3D Pearson association is the focal gene-level result and the
log-phase partial correlation is its covariate-adjusted companion;
these labels do not imply prospective preregistration or confirmatory
status. Cross-study, enrichment, protein, and construction-order
analyses are secondary/exploratory unless a section specifies
otherwise. Reported $p$-values are nominal unless a correction family
is explicitly named. The wall-coordinate, class-share, and
order-rule statistics''','primary/exploratory and p-value labels')
once(r'''Every manuscript number traces
to a deposited artifact file and is re-derived by the automated
numeric verification described under Reproducibility
($372$ checks).''',r'''The repository contains generating scripts, source data, and selected
result artifacts for these analyses. A complete v37 number-to-artifact
crosswalk and a successful run of the previously reported 372-check
suite on one frozen v37 source package have not yet been verified;
therefore, this revision does not claim that every manuscript number
has already been re-derived from a single versioned release.''','fix unsupported blanket reproducibility claim')

# Analysis-to-artifact map, with explicit limits on what this map proves.
needle=r'''\subsection{Reproducibility}

All experiments deposit their result files and generating
scripts in the public repository cited in the Data Availability
statement.'''
insert=r'''\subsection{Analysis-to-artifact map}
\label{sec:artifact-map}
Table~\ref{tab:artifact-map} maps principal empirical units to current
repository anchors. It is a navigation aid, not the complete
number-level crosswalk required for a frozen release. Paths under
\texttt{scripts/}, \texttt{download/}, and \texttt{data/} are
repository-root-relative; workspace paths carry an explicit prefix.
Resolve each against the stated commit; path presence alone does not
establish byte identity or rerun validity.

\begin{table}[t]
\centering
\small
\caption{Principal analysis-to-artifact map. Repository paths identify
current working anchors; this table does not certify byte identity or
re-derive every manuscript value.}
\label{tab:artifact-map}
\begin{tabular}{p{0.20\linewidth}p{0.25\linewidth}p{0.45\linewidth}}
\toprule
Analysis & Model / protocol & Current repository anchors \\
\midrule
M1 curvature sweeps & iML1515 nutrient and gene-capacity sweeps; iJO1366 glucose replication & \url{scripts/m1_active_set_curvature.py}; \url{download/m1_m3/m1_summary.json}; \url{download/m1_m3/m1_points_kd_eno.csv} \\
Reaction-level $D_2$ census & 57-point locked reference path; four certified event vectors & \url{scripts/e24_measure_kappa.py}; \url{download/deepseek_bridge/v5_e24_recalibration.json}; \url{audit_package/reaction_D2_event_ledger_8x.csv} \\
M3 epistasis / order & Five double-knockout panels and sequential MOMA protocol & \url{scripts/m3_epistasis_path_dependence.py}; \url{download/m1_m3/m3_pairs.csv}; \url{download/m1_m3/m3_path.csv}; \url{download/m1_m3/m3_summary.json} \\
Reference-path certificate & iJO1366 glucose--oxygen domain $\mathcal D$ & \url{verify_v6_glc_o2_lshaped_global_certificate.py}; \url{v6_glc_o2_lshaped_global_certificate.json}; \url{v6_reference_path_segment_certificates.json} \\
M3D association & E.~coli expression panel; locked reference-path score & \url{scripts/audit_v5_numbers.py}; \url{download/deepseek_bridge/v5_number_audit.json}; M3D data and score-join artifacts under \url{revision_reproducibility/} \\
\bottomrule
\end{tabular}
\end{table}

\subsection{Reproducibility}

The public repository contains result files and generating
scripts for the principal analyses listed above.'''
once(needle,insert,'principal analysis-to-artifact map')
once('Analysis & Model / protocol & Current repository anchors \\\\', 'Figure/table or result & Model / protocol & Current repository anchors \\\\', 'label provenance-map columns')
once('M1 curvature sweeps & iML1515 nutrient', 'Fig.~\\ref{fig:m1}, Tab.~\\ref{tab:walls} & iML1515 nutrient', 'label M1 provenance targets')
once('Reaction-level $D_2$ census & 57-point', 'Text: 440-reaction census & 57-point', 'label reaction census provenance')
once('M3 epistasis / order & Five', 'Text: M3 epistasis / order & Five', 'label M3 provenance')
once('Reference-path certificate & iJO1366', 'Fig.~\\ref{fig:coupling}, Tab.~\\ref{tab:event-regimes} & iJO1366', 'label certificate provenance targets')
once('M3D association & E.~coli', 'Fig.~\\ref{fig:v5} & E.~coli', 'label association provenance target')
anchor = next(line for line in s.splitlines(True) if 'M3D data and score-join artifacts under' in line)
rows = [
    r'Fig.~\ref{fig:conceptual-map} & Three-object conceptual schematic & \url{audit_package/figures/conceptual_map.py}; \url{audit_package/figures/conceptual_map.pdf} \\',
    r'Tab.~\ref{tab:regulons} & Top-quartile PRECISE regulon enrichment & \url{scripts/v17_frag_anatomy.tex}; \url{data/precise/data/TRN.csv}; score-join/output crosswalk remains to be frozen \\',
    r'Fig.~\ref{fig:v7} & Alternate-path robustness & \url{scripts/v7_path_robustness.py}; \url{download/deepseek_bridge/v7_path_robustness.json}; \url{download/deepseek_bridge/v7_path_robustness.csv}; \url{download/deepseek_bridge/v7_path_robustness.png} \\',
    r'Fig.~\ref{fig:v8}, Tab.~\ref{tab:v8} & Tie-break robustness & \url{scripts/v8_tiebreak_robustness.py}; \url{download/deepseek_bridge/v8_tiebreak_robustness.json}; \url{download/deepseek_bridge/v8_tiebreak_robustness.csv}; \url{download/deepseek_bridge/v8_tiebreak_robustness.png} \\',
    r'Fig.~\ref{fig:e32} & Event-measure stabilization & \url{scripts/e32_event_measure_stabilization.py}; \url{download/deepseek_bridge/e32_event_measure_stabilization.json}; \url{download/deepseek_bridge/e32_event_measure_stabilization.csv}; \url{download/deepseek_bridge/e32_event_measure_stabilization.png} \\',
]
s=s.replace(anchor, anchor + '\n'.join(rows) + '\n', 1)
map_start=s.index(r'\label{tab:artifact-map}')
map_end=s.index(r'\end{table}',map_start)
map_block=s[map_start:map_end]
map_block=map_block.replace(r'\small',r'\scriptsize')
map_block=map_block.replace(r'\begin{tabular}{p{0.20\linewidth}p{0.25\linewidth}p{0.45\linewidth}}',r'\begin{tabularx}{\textwidth}{>{\raggedright\arraybackslash}p{0.18\linewidth}>{\raggedright\arraybackslash}p{0.22\linewidth}>{\raggedright\arraybackslash}X}')
map_block=map_block.replace(r'\end{tabular}',r'\end{tabularx}')
s=s[:map_start]+map_block+s[map_end:]
changes.append('format provenance table as ragged-right tabularx')
once(r'''\small
\caption{Principal analysis-to-artifact map.''',r'''\scriptsize
\caption{Principal analysis-to-artifact map.''','reduce provenance table font')
changes.append('expand provenance map to major figures and regulon table')
once(r'\url{download/m1_m3/m1_points_kd_eno.csv}',r'\url{download/m1_m3/m1_points_kd_eno.csv}; \url{download/m1_m3/fig_m1_summary.png}','map M1 figure asset')
once(r'\url{v6_reference_path_segment_certificates.json}',r'\url{v6_reference_path_segment_certificates.json}; \url{download/alexandrov_bridge/coupling_figures.png}','map coupling figure asset')
once(r'\url{revision_reproducibility/}',r'\url{revision_reproducibility/}; \url{download/association_robustness/v5_e24_recalibration.png}','map primary association figure asset')
once(r'''Independent-seed reproductions are recorded for the
refinement prototype and the stress batteries. The layer-decision,
path-robustness, and tie-break-robustness analyses, the cross-platform
arm, and the event-measure stabilization re-run in minutes each on a
single workstation. An automated suite of $372$ numeric checks
re-derives every manuscript number from the deposited artifacts and
is re-runnable end-to-end.''',r'''Independent-seed reproductions are recorded for the
refinement prototype and stress batteries. A 372-check numerical suite
has been reported for the project, but it has not been run against one
frozen v37 source snapshot in this revision. The targeted verification
results described alongside individual analyses remain scoped to those
checks; they do not yet establish that every v37 manuscript number has
been re-derived end-to-end from one versioned package.''','qualify historical 372-check claim')

once(r'\texttt{scripts/e24\_measure\_kappa.py}',r'\url{scripts/e24_measure_kappa.py}','allow line breaks in generator path')
once(r'\texttt{download/deepseek\_bridge/v5\_e24\_recalibration.json}',r'\url{download/deepseek_bridge/v5_e24_recalibration.json}','allow line breaks in summary path')


# Pass 2b — precision, provenance, and compact empirical supplements.
once(r'''The GPR complexity classes over the active reactions --- single-gene
$254$, isozyme-OR $96$, complex-AND $36$, mixed $18$, no-GPR $34$ ---
are exactly the classes that drive the concavity analysis of
Proposition~\ref{prop:semiconvex}.''',r'''The GPR complexity classes over the active reactions --- single-gene
$254$, isozyme-OR $96$, complex-AND $36$, mixed $18$, no-GPR $34$ ---
are the classes represented in this active panel and treated in the
case analysis of Proposition~\ref{prop:semiconvex}; this panel count
does not estimate each class's contribution to the theorem.''','clarify GPR class scope')
once(r'''the panel shares exactly one b-number with the
$\kk$ panel ($b2097$). (iv) \emph{Non-zero variation:} every panel
gene has $\kappa_V$ variation $> 0$ over T1--T8 ($435/435$).''',r'''the panel shares exactly one b-number (\emph{E.~coli} gene locus
identifier) with the $\kk$ panel ($b2097$). (iv) \emph{Non-zero
variation:} the sample variance of each gene's eight $\kappa_V$
values over T1--T8 is positive ($435/435$).''','define b-number and kappaV variation')
once(r'''flux-jump hierarchy (value/flux mass ratio $1.7 \times 10^{-6}$).''',r'''flux-jump hierarchy. On the separate iML1515 M4c cut (M4b
codimension-two vertex), the ratio $1.69\times10^{-6}$ is the single
absolute value-slope atom $|\Delta\Phi'|=0.006439$ divided by the
sum of Euclidean norms of the 12 reaction-flux slope-jump vectors
(total $L^2$ jump mass $3807.6$); it is specific to that cut and
normalization.''','define M4c value-to-flux ratio')
once(r'''The
independent rerun also finds four value-objective kinks, all at design
corners, no interior value kink, and a value/flux strain-mass ratio
$1.45\times10^{-3}$.''',r'''The independent rerun also finds four nonzero value-objective kinks,
all at design corners, and no interior value kink. On this iJO1366
57-point, eightfold-refined reference path, the $1.4478\times10^{-3}$
ratio is the value-strain total $\sum_k|\Delta\Phi'_k|=0.4180835$
divided by the sampled flux-strain total
$\Delta t^{-1}\sum_{r,j}|v_{r,j+1}-2v_{r,j}+v_{r,j-1}|=288.768923$.
These are path-specific summaries of different objects, not a ratio
between the M4c cut's event measures.''','define reference-path value-to-flux ratio')
once(r'''Thus the
value-layer kinks on this path are the scalar projection of the same
path-tangent events, not evidence of selected-flux crease events.''',r'''Thus the
value-layer kinks on this path are the scalar projection of selected-flux
slope jumps. A \emph{path corner} is a change in the prescribed
trajectory tangent; a \emph{flux-map/chamber event} is a change in the
selected map's affine regime; and a \emph{value kink} is a nonzero
jump in the scalar biomass slope. A path corner need not be a chamber
event, and a flux-slope jump can have zero biomass projection. The six
flux slope jumps at trajectory corners therefore yield only four
nonzero value kinks; the two counts refer to distinct objects.''','distinguish path corners flux events and value kinks')

# Correct the mixed-root convention in the artifact map and make every
# workspace-only path resolve unambiguously under the remote tree.
once(r'\url{audit_package/reaction_D2_event_ledger_8x.csv}',r'\url{arena agent main workspace/audit_package/reaction_D2_event_ledger_8x.csv}','qualify workspace ledger path')
once(r'\url{verify_v6_glc_o2_lshaped_global_certificate.py}',r'\url{arena agent main workspace/verify_v6_glc_o2_lshaped_global_certificate.py}','qualify workspace certificate script path')
once(r'\url{v6_glc_o2_lshaped_global_certificate.json}',r'\url{arena agent main workspace/v6_glc_o2_lshaped_global_certificate.json}','qualify workspace certificate JSON path')
once(r'\url{v6_reference_path_segment_certificates.json}',r'\url{arena agent main workspace/v6_reference_path_segment_certificates.json}','qualify workspace segment certificate path')
once(r'\url{revision_reproducibility/}',r'\url{arena agent main workspace/revision_reproducibility/}','qualify workspace reanalysis path')
once(r'\url{audit_package/figures/conceptual_map.py}',r'\url{arena agent main workspace/audit_package/figures/conceptual_map.py}','qualify conceptual map script path')
once(r'\url{audit_package/figures/conceptual_map.pdf}',r'\url{arena agent main workspace/audit_package/figures/conceptual_map.pdf}','qualify conceptual map PDF path')

# Supplementary run-level inventory and explicit sample flow. Counts and
# IDs below are derived from the commit-pinned artifacts named in the notes.
supplement=r'''\section*{Supplementary empirical inventories}

\begin{table}[htbp]
\centering
\scriptsize
\caption*{\textbf{Supplementary Table S1.} M1 run-level detector summary.
The table reports all 13 records in the deposited summary.}
\begin{tabularx}{\textwidth}{>{\raggedright\arraybackslash}p{0.19\linewidth}>{\raggedright\arraybackslash}X r r}
\toprule
Model / run & Perturbation & $n_{\rm events}$ & $D_2$ mass on event points \\
\midrule
 iML1515 / iml\_glucose & Progressive glucose-uptake decline & 10 & 1.000000 \\
 iML1515 / iml\_o2 & Oxygen limitation & 16 & 1.000000 \\
 iML1515 / kd\_aceA & aceA capacity titration; glucose-excess negative control & 0 & -- \\
 iML1515 / kd\_eno & eno capacity titration & 20 & 0.934488 \\
 iML1515 / kd\_gltA & gltA capacity titration & 18 & 1.000000 \\
 iML1515 / kd\_gnd & gnd capacity titration & 5 & 1.000000 \\
 iML1515 / kd\_pfkA & pfkA capacity titration & 8 & 1.000000 \\
 iML1515 / kd\_pgi & pgi capacity titration & 9 & 1.000000 \\
 iML1515 / kd\_ppc & ppc capacity titration & 3 & 1.000000 \\
 iML1515 / kd\_rpe & rpe capacity titration & 3 & 1.000000 \\
 iML1515 / kd\_tktA & tktA capacity titration & 3 & 1.000000 \\
 iML1515 / kd\_zwf & zwf capacity titration & 5 & 1.000000 \\
 iJO1366 / ijo\_glucose & Glucose-uptake replication & 2 & 0.009954 \\
\bottomrule
\end{tabularx}
\par\smallskip
\footnotesize\emph{Notes.} $n_{\rm events}$ is the number of detector-positive grid points (\texttt{n\_events}), not the number of distinct reactions or \texttt{n\_events\_material}. The final column is the deposited $D_2$-mass fraction on those points; it is undefined for aceA because there are no detected event points (the total $D_2$ is $5.19\times10^{-11}$). Source: repository-root \url{download/m1_m3/m1_summary.json} at commit \url{c796b8907a00f36f4e951e5ce749a48ad583b92a}.
\end{table}

\begin{table}[htbp]
\centering
\scriptsize
\caption*{\textbf{Supplementary Table S2.} Gene-panel flow and exact exclusions.}
\begin{tabularx}{\textwidth}{>{\raggedright\arraybackslash}p{0.28\linewidth}r>{\raggedright\arraybackslash}X}
\toprule
Stage & $n$ & Inclusion / exclusion detail \\
\midrule
Active-gene reference panel & 435 & At least one active reaction in the E22 reference-physiology census \\
M3D response matched & 433 & Unmatched IDs: b4468 and s0001. An inspected M3D probe-to-locus map has no rows for these IDs; that is compatible with absent outcomes but does not establish why they are absent from V6 \\
Nonzero locked pathwise score $\kmu$ & 424 & Nine zero-score rows retained for rank analysis but omitted from log-score Pearson analysis: b0007, b0008, b1676, b1854, b2464, b2889, b3572, b4069, b4094 \\
\bottomrule
\end{tabularx}
\par\smallskip
\footnotesize\emph{Notes.} The 435 E22 genes all have positive sample variance of their eight $\kappa_V$ values over T1--T8; \texttt{kappa\_V\_variance} is the sample variance across those eight condition-specific values. The two missing M3D mappings and nine zero $\kmu$ values were recomputed by set comparison of the E22 CSV and V6 locked-score CSV and checked against the probe-set description file. Sources: repository-root \url{download/novelty_v15_reaction_sampling_e22.csv}; repository-root \url{download/deepseek_bridge/v6_layer_decision.csv}; the inspected M3D probe-to-locus map is not retained in the frozen tree (see \url{data/m3d/README.md}), so the mapping explanation is provisional. Artifact paths resolve at commit \url{c796b8907a00f36f4e951e5ce749a48ad583b92a}.
\end{table}

'''
once(r'''\appendix
\section{The refinement--resolution bridge}''', supplement+r'''\appendix
\section{The refinement--resolution bridge}''','add compact empirical supplement tables')
changes.append('clarify quantitative claims and add compact run/panel supplements')


# Pass 2c — post-hoc, explicitly defined multiplicity families.
once(r'''Mann--Whitney $p \le 2 \times 10^{-3}$, with seven of eleven at
$p \le 10^{-4}$).''',r'''Mann--Whitney $p \le 2 \times 10^{-3}$ (BH-adjusted $q \le
1.7 \times 10^{-3}$ across the eleven-sweep family; all eleven
$q<0.05$), with seven at both $p \le 10^{-4}$ and $q \le 10^{-4}$.''','correct M1 sweep-test family')
once(r'''the mass (permutation $p = 0.017$; under a tighter branch-degree
threshold, $28.1\%$ of reactions carry $50.6\%$, $p = 0.002$),''',r'''the mass (permutation $p = 0.017$; BH $q = 0.0232$ across the
four tested branch-degree cutoffs; under the tighter $d^*=16$ cutoff,
$28.1\%$ of reactions carry $50.6\%$ ($p = 0.0015$, BH $q = 0.0060$),''','correct M1 branch-cutoff family')
once(r'''permutation $p = 0.0012$). The interface with the environment is''',r'''permutation $p = 0.0012$, BH $q = 0.0036$ across the three
reaction classes). The interface with the environment is''','correct M1 reaction-class family')
once(r'''moderate (Spearman $\rho = 0.442$, $p = 2.0 \times 10^{-4}$), with
matching signs in $59$ of $66$ pairs (binomial $p = 2.4 \times
10^{-11}$).''',r'''moderate (Spearman $\rho = 0.442$, $p = 2.05 \times 10^{-4}$,
BH $q = 3.08 \times 10^{-4}$), with matching signs in $59$ of $66$
pairs (binomial $p = 2.38 \times 10^{-11}$, BH $q = 7.15 \times
10^{-11}$).''','correct M3 order-diagnostic family')
once(r'''order asymmetry ($\rho = 0.07$, $p = 0.38$), although footprint overlap''',r'''order asymmetry ($\rho = 0.07$, $p = 0.3755$, BH $q = 0.3755$),
although footprint overlap''','report corrected M3 null diagnostic')
once(r'''correlation was $r=+0.395$ (nominal two-sided $p=2.6\times10^{-17}$);''',r'''correlation was $r=+0.395$ (two-sided $p=2.58\times10^{-17}$,
BH $q=7.75\times10^{-17}$ across the three M3D response
diagnostics);''','correct M3D primary response family')
once(r'''$r=+0.269$ (nominal $p=1.8\times10^{-8}$). The top-versus-bottom
score-decile mean responses were 1.92 and 0.89 (one-sided Mann--Whitney
$p=1.3\times10^{-7}$).''',r'''$r=+0.269$ ($p=1.78\times10^{-8}$, BH $q=2.68\times10^{-8}$).
The top-versus-bottom score-decile mean responses were 1.92 and 0.89
(one-sided Mann--Whitney $p=1.31\times10^{-7}$, BH $q=1.31\times10^{-7}$).''','correct M3D companion tests')
once(r'''$p = 6 \times 10^{-8}$,
      $n = 426$);''',r'''$p = 6 \times 10^{-8}$, BH $q \approx 1.2 \times 10^{-7}$ across
the two matched-path tests, $n = 426$);''','correct V7 P1 family member')
once(r'''$p = 9 \times
      10^{-4}$);''',r'''$p = 9 \times
      10^{-4}$, BH $q \approx 9 \times 10^{-4}$);''','correct V7 P2 family member')
once(r'''$\kmu=0.64$) versus the rest of the panel ($0.02$; Mann--Whitney
$p=0.0016$), while the corresponding repression-target comparison
is not significant ($p=0.43$).''',r'''$\kmu=0.64$) versus the rest of the panel ($0.02$; Mann--Whitney
$p=0.0016$, BH $q\approx0.0032$ across the activation/repression
pair), while the corresponding repression-target comparison is not
significant ($p=0.43$, BH $q\approx0.43$).''','correct CRP activation/repression family')
once(r'''within-operon $|\Delta\kmu|$ is $0.044$, against $1.045$ across
operons ($381$ pairs; permutation $p < 2 \times 10^{-4}$). The''',r'''within-operon $|\Delta\kmu|$ is $0.044$, against $1.045$ across
operons ($381$ pairs; permutation $p < 2 \times 10^{-4}$, BH
$q < 2 \times 10^{-4}$ across the two operon-gap tests). The''','correct operon gap family')
once(r'''permutation $p < 2 \times 10^{-4}$), while pairs sharing a
reaction (enzyme-complex subunits; $176$ pairs) are trivially''',r'''permutation $p < 2 \times 10^{-4}$, BH $q < 2 \times 10^{-4}$),
while pairs sharing a reaction (enzyme-complex subunits; $176$ pairs) are trivially''','report second corrected operon test')
once('''Reported $p$-values are nominal unless a correction family
is explicitly named.''','''Benjamini--Hochberg correction is applied within the declared
analysis families summarized in Supplementary Table~S3: the 11 M1
sweep tests; four M1 branch-degree cutoffs; three M1 reaction classes;
three M3 order diagnostics; three diagnostics for the primary M3D
response; two matched-path partial associations; two CRP contrasts;
and two operon score-gap permutations. The regulon, operon, and
iModulon enrichment families retain their separately reported BH
corrections. These families are post hoc, not preregistered; they are
kept separate because they address distinct outcomes and experimental
units, rather than pooled into a single paper-wide family. Remaining
exploratory $p$-values are nominal and are not treated as
multiplicity-controlled discoveries.''','define post-hoc multiple-testing families')
changes.append('define and report BH-adjusted families; preserve distinct primary/exploratory scopes')

s3 = r'''\begin{table}[htbp]
\centering
\scriptsize
\caption*{\textbf{Supplementary Table S3.} Post-hoc BH corrections within analysis-defined test families.}
\begin{tabularx}{\textwidth}{>{\raggedright\arraybackslash}p{0.30\linewidth}>{\raggedright\arraybackslash}p{0.41\linewidth}>{\raggedright\arraybackslash}X}
\toprule
Family ($m$ tests) & Reported adjusted result & Family members / provenance \\
\midrule
M1 sweep event-vs-nonevent ($m=11$) & All $q\le0.001675$; 7 have $q\le10^{-4}$ & Eleven boundary-crossing sweeps \\
M1 branch-adjacency cutoffs ($m=4$) & $d^*=9$: $q=0.0232$; $d^*=16$: $q=0.0060$ & Tested $d^*=6,9,10,16$ \\
M1 reaction-class shares ($m=3$) & Internal class: $q=0.0036$ & Exchange, transport, internal \\
M3 order diagnostics ($m=3$) & Curvature/order $q=3.08\times10^{-4}$; sign concordance $q=7.15\times10^{-11}$; overlap/order $q=0.3755$ & Three reported path-order tests \\
M3D primary-response diagnostics ($m=3$) & Pearson $q=7.75\times10^{-17}$; partial $q=2.68\times10^{-8}$; decile $q=1.31\times10^{-7}$ & Same M3D carbon-depletion outcome \\
V7 matched-path partial associations ($m=2$) & P1 $q\approx1.2\times10^{-7}$; P2 $q\approx9.0\times10^{-4}$ & Rounded manuscript $p$ values; q values approximate \\
CRP activation/repression contrasts ($m=2$) & Activation $q\approx0.0032$; repression $q\approx0.43$ & Rounded manuscript $p$ values; q values approximate \\
Operon score-gap permutations ($m=2$) & Both $q<2\times10^{-4}$ & Raw permutation values available only as bounds \\
PRECISE enrichment & Existing BH families: $31$ regulons, $31$ operons, $18$ iModulons & Separately corrected in source; 11 regulons and 7 operons have $q<0.10$ \\
\bottomrule
\end{tabularx}
\par\smallskip
\footnotesize\emph{Notes.} BH is Benjamini--Hochberg. Families were declared for this revision after inspecting the analysis structure; they are not preregistered and are not one paper-wide family. Full test-level raw $p$ and adjusted $q$ values, source fields, commit pin, and limitations are in \url{V37_MULTIPLICITY_AUDIT.csv}. The rounded-input and bound-only cases are explicitly marked there. Other exploratory $p$ values remain nominal and are not treated as multiplicity-controlled discoveries.
\end{table}

'''
appendix_marker = r'\appendix' + '\n' + r'\section{The refinement--resolution bridge}'
idx = s.index(appendix_marker)
s = s[:idx] + s3 + s[idx:]
# Pass 3 — ambitious but explicitly testable conjectures, not weakened established results.
once(r'''familiar observation, the deep conservation of central branch
chemistry alongside the divergence of its transcriptional wiring:
the chemistry is where the geometry has to be; the regulation is
how each species prices crossings of it. A cross-species
prediction follows, partially checkable with the machinery
already deposited: the branch-metabolite concentration of
curvature mass should be conserved across reconstructions, while
the regulon membership of the same wall-adjacent genes diverges.''',r'''familiar observation, the deep conservation of central branch
chemistry alongside the divergence of its transcriptional wiring.
This motivates the following cross-species conjecture, consistent
with the present single-species results but not proved by them.
\begin{conjecture}[Conserved branch localization, divergent regulatory pricing]
Across independently curated reconstructions of related bacteria,
curvature mass under matched perturbation families will remain
concentrated near homologous central-carbon branch metabolites, while
regulator membership and expression response of wall-adjacent genes
will vary with species-specific regulatory architecture.
\end{conjecture}
This is testable with matched model reconstructions and
condition-specific regulatory data; it predicts conservation of
chemical localization, not equality of reaction-level mass or of
transcriptional response.''','cross-species conjecture')
once(r'''Metabolite pools,
post-translational modifications, protein abundance/turnover, and
solver-selection effects are distinct hypotheses that require direct
measurements or targeted perturbations. We therefore present
metabolite-mediated memory as a testable hypothesis, not a deduction
from the current results.''',r'''Metabolite pools,
post-translational modifications, protein abundance/turnover, and
solver-selection effects are distinct hypotheses that require direct
measurements or targeted perturbations. We state the leading candidate
mechanism as a falsifiable experimental conjecture, not as a result:
\begin{conjecture}[Metabolite-mediated restoration memory]
Under controlled nutrient transitions and genotype-restoration
cycles, prespecified branch-metabolite trajectories will explain
reproducible variation in restoration-cycle flux offsets beyond
protein abundance, enzyme activity, and condition covariates.
\end{conjecture}
The current data do not identify the physical carrier of cycle memory;
this prediction requires matched temporal measurements.''','metabolite-memory conjecture')

# Pass 4 — release claims are ambitious targets, not statements of completed verification.
once(r'''The current main
branch now also contains the working v36 materials under
\texttt{arena agent main workspace/audit\_package/}, including the
reaction-resolved \texttt{reaction\_D2\_event\_ledger\_8x.csv}. This
workspace snapshot is not a curated, version-tagged, or archival release.
The v36 locked-score joins, processed outcome reconstructions, dependence
sensitivities, and ledger are therefore available as working files, but
completeness of a frozen v36 package and the full 372-check suite have
not been independently verified here. Before submission, provide the
number-to-artifact crosswalk, run and record the complete checks on the
frozen source, and issue the intended version-specific release with exact
input checksums, updated figures/tables, ledger, and compiled source
package.''',r'''The inspected GitHub main snapshot at commit
\texttt{c796b8907a00f36f4e951e5ce749a48ad583b92a} contains working v36
materials under the pushed workspace tree, including the
reaction-resolved \url{reaction_D2_event_ledger_8x.csv},
locked-score joins, processed M3D data, outcome reconstructions, and
dependence-sensitivity runs. These remain working materials, not frozen
v37-release artifacts. The present v37 manuscript and its compact
principal-analysis map are local working files and have not been
published or archived. Neither workspace snapshot is a curated,
version-tagged, or archival release.
A local claim-group crosswalk has been started, but appendix proof
checks and some derived-data joins remain unmapped. Completeness of the
frozen v37 package, byte identity of every input, and successful
execution of the full 372-check suite have not yet been verified.
Before submission, complete the v37 number-to-artifact crosswalk; freeze
and checksum all sources; run, log, and inspect the full verification
suite and LaTeX build on that source; and issue the
version-specific release with updated figures/tables, ledger, source
package, and environment record.''','v37 release-status paragraph')

once('archives an earlier version and is not this v36 draft.','archives an earlier version and is not this v37 revision.','update archival-version comparison')

once('% journal_manuscript_v25_empirical_reconciliation_draft.tex','% journal_manuscript_v37_audit_implemented.tex\n% v37 applies the adjudicated audit corrections, restores the valid p-dimensional\n% Hessian/Monge--Ampere and dual-face statements with general proofs, adds an\n% analysis-to-artifact map and explicit conjectures, and separates historical\n% 372-check reporting from the not-yet-verified frozen v37 release. This is a\n% working revision, not an archival release; see Data Availability.\n% journal_manuscript_v25_empirical_reconciliation_draft.tex','v37 source header')

out=ROOT/'journal_manuscript_v37_audit_implemented.tex'
out.write_text(s)
(ROOT/'V37_PASS_LOG.txt').write_text('Revision v37 pass log\n\n'+''.join(f'{i}. {x}\n' for i,x in enumerate(changes,1))+f'\nSource: {SRC.name if (SRC:=ROOT/"journal_manuscript_v36_adjudicated.tex") else ""}\nOutput: {out.name}\n')
print(f'Wrote {out}; applied {len(changes)} transformations.')
for c in changes: print('-',c)
