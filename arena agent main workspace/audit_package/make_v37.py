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
number-level crosswalk required for a frozen release. Workspace paths
are relative to the \texttt{arena agent main workspace/} tree; all paths
must be resolved against the version-specific snapshot before submission.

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
package.''',r'''The current main
branch contains working v36 materials under
\texttt{arena agent main workspace/audit\_package/}, including the
reaction-resolved \texttt{reaction\_D2\_event\_ledger\_8x.csv}; this
revision adds the v37 source and a compact principal-analysis map.
Neither directory is a curated, version-tagged, or archival release.
Completeness of the frozen v37 package, byte identity of every input,
and successful execution of the full 372-check suite have not yet been
verified. Before submission, complete the v37 number-to-artifact
crosswalk; freeze and checksum all sources; run, log, and inspect the
full verification suite and LaTeX build on that source; and issue the
version-specific release with updated figures/tables, ledger, source
package, and environment record.''','v37 release-status paragraph')

once('archives an earlier version and is not this v36 draft.','archives an earlier version and is not this v37 revision.','update archival-version comparison')

once('% journal_manuscript_v25_empirical_reconciliation_draft.tex','% journal_manuscript_v37_audit_implemented.tex\n% v37 applies the adjudicated audit corrections, restores the valid p-dimensional\n% Hessian/Monge--Ampere and dual-face statements with general proofs, adds an\n% analysis-to-artifact map and explicit conjectures, and separates historical\n% 372-check reporting from the not-yet-verified frozen v37 release. This is a\n% working revision, not an archival release; see Data Availability.\n% journal_manuscript_v25_empirical_reconciliation_draft.tex','v37 source header')

out=ROOT/'journal_manuscript_v37_audit_implemented.tex'
out.write_text(s)
(ROOT/'V37_PASS_LOG.txt').write_text('Revision v37 pass log\n\n'+''.join(f'{i}. {x}\n' for i,x in enumerate(changes,1))+f'\nSource: {SRC.name if (SRC:=ROOT/"journal_manuscript_v36_adjudicated.tex") else ""}\nOutput: {out.name}\n')
print(f'Wrote {out}; applied {len(changes)} transformations.')
for c in changes: print('-',c)
