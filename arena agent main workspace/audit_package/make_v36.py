from pathlib import Path
src=Path('/home/user/audit_package/journal_manuscript_v35_standalone_abstract_schematic.tex')
out=Path('/home/user/audit_package/journal_manuscript_v36_adjudicated.tex')
s=src.read_text()
def rep(old,new,label):
    global s
    n=s.count(old)
    if n != 1:
        raise SystemExit(f'{label}: expected one match, found {n}')
    s=s.replace(old,new)

rep(r'''\begin{proposition}[Two-layer structure of $D^2(-\Phi)$]\label{prop:twolayer}
Let $f$ be convex piecewise affine. (i) The singular part of $D^2 f$ is
supported on the codimension-one facets, with density
$(g^{+} - g^{-}) \otimes n = [\partial_{n} f]\; n \otimes n$ per unit facet measure; it has no
atoms: the mass in an $\varepsilon$-neighborhood of a codimension-two
vertex is $O(\varepsilon)$ (measured log--log slope $1.000$). (ii) The
Monge--Amp\`ere measure $\det D^2 f$ is atomic at codimension-two
vertices, each atom equal to the volume of the normal fan
$|\operatorname{conv}\{\nabla f(\tau) : \tau \ni \text{vertex}\}|$
(measured: constant $0.5$ under $\varepsilon$-shrinking).
\end{proposition}''',r'''\begin{proposition}[Two-layer structure of $D^2(-\Phi)$]\label{prop:twolayer}
On a two-dimensional parameter domain ($p=2$), let $f$ be convex
piecewise affine. (i) The singular part of $D^2 f$ is supported on the
codimension-one facets, with density
$(g^{+} - g^{-}) \otimes n = [\partial_{n} f]\; n \otimes n$ per unit
facet measure; it has no point atoms: the mass in an
$\varepsilon$-neighborhood of a codimension-two vertex is
$O(\varepsilon)$ (measured log--log slope $1.000$). (ii) The
Monge--Amp\`ere measure $\det D^2 f$ is atomic at the isolated
codimension-two vertices; each atom equals the two-dimensional area of
the normal fan
$|\operatorname{conv}\{\nabla f(\tau) : \tau \ni \text{vertex}\}|$
(measured: constant $0.5$ under $\varepsilon$-shrinking).
\end{proposition}''','two-layer proposition')

rep(r'''At a codimension-two vertex
$\theta_v$ of a parametric-LP value function, define the active dual
optimal face $\mathcal D^*(\theta_v)$. The Monge--Amp\`ere atom of
$-\Phi$ equals the area of the normal fan, which is the image of that
face under the dual-gradient map''',r'''For a two-parameter LP ($p=2$), at an isolated codimension-two
vertex $\theta_v$ of the value function, define the active dual
optimal face $\mathcal D^*(\theta_v)$. When its image is
full-dimensional, the Monge--Amp\`ere atom of $-\Phi$ equals the area
of the normal fan, which is the image of that face under the
dual-gradient map''','dual-face scope')

rep(r'''mass in $B_\varepsilon(v)$ is $O(\varepsilon^{p-1}) = O(\varepsilon)$''',r'''mass in $B_\varepsilon(v)$ is $O(\varepsilon)$, since this proof is
restricted to $p=2$. In general dimension, the point-vertex bound is
$O(\varepsilon^{p-1})$.''','proof scaling')

rep(r'''To verify that second-order responses concentrate at active-set
boundaries, we executed thirteen high-resolution parameter sweeps on
the genome-scale \emph{E.~coli} model iML1515 (Fig.~\ref{fig:m1}):
two environmental nutrient sweeps (progressive glucose uptake decline
and oxygen limitation); ten enzymatic capacity titrations of key
metabolic genes (pgi, zwf, tktA, pfkA, eno, gltA, aceA, ppc, gnd,
rpe); and one negative control sweep, titrating aceA (isocitrate
lyase) under glucose-excess conditions where the glyoxylate shunt is
inactive --- with an iJO1366 glucose replication, all solved by the
three-stage lexicographic parsimonious FBA (pFBA) engine (deterministic optimum; fixed
seeded tie-break weights resolving the vertex degeneracy of plain
pFBA). Across all eleven sweeps that crossed active-set boundaries,
$93.4$--$100.0\%$ of the total second-order
response mass concentrated precisely at active-set transitions ---
ten of the eleven at mass exactly $1.000000$ (AUC
$0.83$--$1.00$; Mann--Whitney $p \le 2 \times 10^{-3}$, with seven of
eleven crossing sweeps at $p \le 10^{-4}$; mass $0.934$--$1.0$).
Between events, the paths are piecewise affine to solver precision
(event-free segment residuals $\le 1.2 \times 10^{-10}$, with
$8 \times 10^{-14}$ on the glucose sweep; one $19$-point segment of
the eno sweep carries $4.1 \times 10^{-3}$ --- a sub-threshold kink
invisible to the operational event proxy, which is also why that
sweep's event mass is $0.934$ rather than $1.0$). The negative
control confirmed specificity: the unused-pathway
knockdown produced zero boundary crossings and zero curvature mass,
and the
single-critical-region sweep sits at the noise level $D^2 \sim
10^{-11}$.''',r'''The M1 battery comprises thirteen sweep records: twelve on the
genome-scale \emph{E.~coli} model iML1515 (two nutrient sweeps:
progressive glucose decline and oxygen limitation; and ten
gene-capacity titrations: pgi, zwf, tktA, pfkA, eno, gltA, aceA,
ppc, gnd, and rpe), plus a separate iJO1366 glucose replication.
The aceA titration is the glucose-excess negative control, not an
additional thirteenth iML1515 run. All use the three-stage
lexicographic parsimonious FBA (pFBA) engine, with deterministic
optima and fixed seeded tie-break weights resolving the vertex
degeneracy of plain pFBA. Eleven iML1515 runs crossed detected
active-set boundaries; in these, $93.4$--$100.0\%$ of total
second-order response mass fell on detected event points, with ten
runs at $1.000000$ (event-versus-nonevent rank AUC
$0.83$--$1.00$, defined as $U/(n_{\rm event}n_{\rm nonevent})$;
Mann--Whitney $p \le 2 \times 10^{-3}$, with seven of eleven at
$p \le 10^{-4}$). The iJO1366 glucose replication is reported
separately: it had two detected events but only $0.00995$ of its
measured $D_2$ mass on event points. The aceA control had no detected
boundary crossings; its total $D_2$ was $5.19\times10^{-11}$, at
the numerical-noise scale. Between detected events, the paths are
piecewise affine to solver precision (event-free segment residuals
$\le 1.2 \times 10^{-10}$, with $8 \times 10^{-14}$ on the iML1515
glucose sweep). For the eno titration, the reported 19-point
sub-threshold segment quantity is $4.1\times10^{-3}$, while the
event-point mass fraction is $0.934$ (so $0.066$ is off-event).
The segment quantity is not, by itself, a complete accounting of
that off-event fraction; the event and residual masses are kept as
separate diagnostics.''','M1 paragraph')

rep(r'''We measured epistatic curvature as
$\varepsilon_{ij} = \kappa_{ij} - \kappa_i - \kappa_j$:
\begin{itemize}
\item \emph{Synthetic lethality:} all $40$ synthetic-lethal gene pairs
      (such as tktA/tktB, acnA/acnB, and metE/metH) corresponded to
      redundant isoenzyme pairs exhibiting pure emergence epistasis.
\item \emph{Footprint overlap:} across all viable double-knockout
      pairs, the magnitude of genetic interaction $|\varepsilon_{ij}|$
      correlated strongly with the overlap (Jaccard index) of their
      individual active-set footprints (Spearman $\rho_S = 0.865$,
      $J_{\mathrm{support}} = 0.800$).''',r'''For this M3 analysis, $\kappa_i$ is the single-knockout squared
flux-displacement score $\sum_{r:|\Delta v_{ir}|>10^{-6}}(\Delta
v_{ir})^2$, with $\Delta v_i=v^{(i)}-v^{(WT)}$; $\kappa_{ij}$ is
the analogous score for the double knockout. We define the additive
interaction $\varepsilon_{ij}=\kappa_{ij}-\kappa_i-\kappa_j$.
For each knockout $i$, let $S_i$ be the set of reactions whose
active/inactive status differs from wild type at the $10^{-6}$
threshold, and let $R_i=\{r:|\Delta v_{ir}|>10^{-6}\}$ be its
material flux-change set. The pairwise footprint overlaps are
$J_{\mathrm{support}}(i,j)=|S_i\cap S_j|/|S_i\cup S_j|$ and
$J_{\Delta v}(i,j)=|R_i\cap R_j|/|R_i\cup R_j|$ (zero when the
union is empty). Across all $2{,}779$ assayed double-knockout pairs
(including the $40$ synthetic-lethal pairs), Spearman correlations of
$|\varepsilon_{ij}|$ were $\rho_S=0.800$ with
$J_{\mathrm{support}}$ and $\rho_S=0.865$ with $J_{\Delta v}$.
\begin{itemize}
\item \emph{Synthetic lethality:} all $40$ synthetic-lethal gene pairs
      (such as tktA/tktB, acnA/acnB, and metE/metH) corresponded to
      redundant isoenzyme pairs exhibiting pure emergence epistasis.
\item \emph{Footprint overlap:} the two overlap correlations above
      distinguish active/inactive support changes from material flux
      displacement; they are not themselves Jaccard-index values.''','M3 definitions')

rep(r'''Nine FBA conditions were probed (baseline carbon decline; galactose,
trehalose, glycerol-3-P, and proline-N carbon sources;
anaerobic-nitrate, oxidative, and osmotic designs): active-reaction''',r'''Nine FBA conditions were probed: baseline carbon decline; galactose,
trehalose, glycerol-3-P, and proline-N carbon sources;
anaerobic-nitrate; oxidative-WT and oxidative-vulnerable designs; and
osmotic retention. Active-reaction''','nine-condition enumeration')

rep(r'''the Spearman coefficient was $\rho_S=+0.414$ when zero-score genes
were retained in the rank calculation.''',r'''the Spearman coefficient was $\rho_S=+0.414$ over all $433$
expression-panel genes, retaining the nine zero-score genes in the
rank calculation.''','Spearman n')

rep(r'''by $\kmu$ quartile and testing the top quartile ($110$ of the
$424$ nonzero-$\kmu$ genes) for enrichment''',r'''by $\kmu$ and testing genes at or above the empirical 75th-percentile
cutoff, including ties ($110$ of the $424$ nonzero-$\kmu$ genes), for
enrichment''','top quartile ties')

rep(r'''$435$ genes with at
least one active reaction, $438$ reactions active on the reference physiology, $440$
reaction-level trajectory events, $525$ genes with nonzero metric across conditions,
and $537$ the union of active reactions across conditions --- each deposited with its
own artifact file (Data Availability).''',r'''$435$ genes with at
least one active reaction, $438$ distinct reactions active on the reference physiology,
$440$ reaction-event records along the refined reference trajectory (event occurrences,
not a count of distinct reaction identities), $525$ genes with nonzero metric across
conditions, and $537$ distinct reactions in the union of active reactions across
conditions. The event ledger and the condition-union table are separate count products
(Data Availability).''','count definitions')

rep(r'''second-difference mass changes by ten orders of magnitude
(\S\ref{sec:m1}).''',r'''second-difference mass changes from $10^{-2}$ to $10^{-13}$, a factor
of $10^{11}$, under the two tested tie-breaks
(\S\ref{sec:v1}).''','cross-reference')

rep(r'''integrating along the sweep gives
the ambient crease-mass example assigns values $1$ and $2$ to''',r'''integrating along the sweep, the ambient crease-mass example assigns
values $1$ and $2$ to''','worked example grammar')

out.write_text(s)
print(f'Wrote {out} ({len(s.splitlines())} lines)')
