#!/usr/bin/env python3
"""Assemble companion_categorical_v54_SI.tex using the Split-to-Modules pipeline.

- Partitions the 28 bridge files across S1-S3 (22+4+2); the reader guide
      lives in the Main text
- S4: synthetic stress tests, contraction battery, Smooth Envelope, Terminal-Coalgebra,
      and the merged higher-categorical directions block
- S5: external anchor, network benchmarks, solver-tolerance protocols
- S6: Code & Certificate Index (before \\appendix)
- S7: Reproduction protocols and verification scripts
- Appendix A: Proof of the Terminal-Coalgebra Theorem
- Adds xr-hyper to import Main's labels with a MAIN- prefix, and rewrites refs to
  Main-only labels in the assembled SI and in bridge copies under si_modules/bridges/
- Original files are never modified (bridge copies are written under si_modules/bridges/)
- All block extractions are validated against the expected heading line, so a drift in the
  superseded source SI raises an error instead of silently producing a corrupted SI.
"""
import os
import re
from pathlib import Path

root = Path.cwd()  # manuscript dir
# The superseded pre-S1-S8 SI is the frozen source for the block extraction.
# It lives under the backup directory so it is not mistaken for the release SI.
original_si = root / ".backup_before_si_reorg" / "superseded_si" / "companion_categorical_v54_SI.tex"
main_tex = root / "companion_categorical_v54.tex"

if not original_si.exists():
    raise RuntimeError(f"Superseded source SI not found: {original_si}")
if not main_tex.exists():
    raise RuntimeError(f"Main manuscript not found: {main_tex}")

si_text = original_si.read_text(encoding="utf-8")
si_lines = si_text.splitlines(keepends=True)

# ---- 1. Preamble (up to and including \begin{document}) ----
doc_start_idx = None
for i, line in enumerate(si_lines):
    if r"\begin{document}" in line:
        doc_start_idx = i
        break
if doc_start_idx is None:
    raise RuntimeError("Could not find \\begin{document} in the superseded source SI")
preamble_lines = si_lines[:doc_start_idx + 1]
preamble = "".join(preamble_lines)
_doc_idx = preamble.index("\\documentclass")
preamble = (
    "% =====================================================================\n"
    "%  companion_categorical_v54_SI.tex -- Supplementary Information (v54).\n"
    "%  Sections S1--S7 and Appendix A; cross-references to the Main text use\n"
    "%  the MAIN- prefix (xr-hyper).\n"
    "% =====================================================================\n"
) + preamble[_doc_idx:]

# Add xr-hyper before hyperref and \externaldocument before \begin{document}
preamble = preamble.replace(
    r"\usepackage[colorlinks=true",
    r"\usepackage{xr-hyper}" + "\n" + r"\usepackage[colorlinks=true",
    1,
)
if r"\externaldocument" not in preamble:
    preamble = preamble.replace(
        r"\begin{document}",
        r"\externaldocument[MAIN-]{companion_categorical_v54}" + "\n" + r"\begin{document}",
        1,
    )

# ---- 2. Extract modules from the superseded SI by line ranges (validated) ----
def extract_block(start_ln, end_ln, expected_first_line=None):
    """Extract lines [start_ln, end_ln] inclusive (1-indexed).

    If expected_first_line is given, the first extracted line must match it
    exactly (ignoring the trailing newline); otherwise a RuntimeError is raised
    so that a shift in the source file cannot silently corrupt the output.
    """
    if not (1 <= start_ln <= end_ln <= len(si_lines)):
        raise RuntimeError(
            f"Invalid extraction range [{start_ln}, {end_ln}] for source of {len(si_lines)} lines"
        )
    if expected_first_line is not None:
        actual = si_lines[start_ln - 1].rstrip("\n")
        if actual != expected_first_line:
            raise RuntimeError(
                f"SI source drift at line {start_ln}: expected {expected_first_line!r}, got {actual!r}"
            )
    return "".join(si_lines[start_ln - 1:end_ln])


S5_BLOCKS = [
    (5102, 5462, r"\subsection{Projected depolarizing contraction and feedback models}"),
    (5462, 5784, r"\subsection{Selected quantum, IFS, and sector interfaces}"),
    (5784, 6059, r"\subsection{A sector-preserving finite rate--distortion interface}"),
    (6059, 6188, r"\subsection{A selected rate--distortion to Fisher-geometry interface}"),
    (6298, 6371, r"\subsection{Claim F: the non-abelian commuting-control test}"),
    (6461, 6796, r"\subsection{The \texorpdfstring{$n=4$}{n=4} non-abelian regime}\label{sec:verdict-n4}"),
    (6796, 6887, r"\subsection{Stress test of Claim D's heavy-tail index}"),
    (6887, 7024, r"\subsection{Exact open-path Brownian area and the \texorpdfstring{$3/2$}{3/2} component}"),
    (7024, 7290, r"\subsection{The CPTP--Zeno lift and the Claim G scaling verdict}"),
    (7290, 7511, r"\subsection{The contraction battery of the composite \texorpdfstring{$T$}{T}}"),
    (7511, 7821, r"\section{The Smooth Envelope of Algorithmic Rate-Distortion"),
    (8189, 8307, r"\subsection{Filtered-colimit construction at scale (\texorpdfstring{$|M| > 10$}{|M| > 10})}"),
    (8309, 9097, r"\section{The Terminal-Coalgebra Characterization of the Maximal"),
    (10078, 10230, r"\subsection{Recovery paths, phase averaging and higher structure}"),
    (10230, 10258, r"\subsection{Proposed higher-categorical directions}"),
]

S6_BLOCKS = [
    (10281, 10417, r"\subsection{A projected-dynamics bridge for the deposited simulator}"),
    (10417, 10562, r"\subsection{Reproduction and refinement of the deposited H/I/J protocol}"),
    (10562, 10590, r"\subsection{Test protocol}"),
    (10590, 10731, r"\subsection{The designed progression}"),
    (10731, 10757, r"\subsection{Persistent-homology screening of sampled trajectories}"),
    (11536, 12035, r"\subsection{Canonical Vertex Selection and Solver-Tolerance Integrity}"),
    (12035, 12429, r"\subsection{Benchmark against the structural closure instruments}"),
]

S7_HEADING = r"\section*{S7 Code and Certificate Index}"
APPENDIX_A_HEADING = r"\section{Proof of the Terminal-Coalgebra Theorem}"

HISTORICAL_WALL_SIMULATIONS_BLOCK = r"""\subsection{Historical wall-simulation checks and output records}
\label{sec:si-historical-wall-sims}
The four remarks below preserve the numerical details of the historical
unmatched wall-simulation runs for traceability. Their shared
untransformed connection and nonconstant transitions do not in general
satisfy the matching condition and therefore do not verify
Theorem~\ref{MAIN-thm:stratified-holonomy}. They are retained as
candidate physical-reset diagnostics; the associated plotting and table
outputs sit outside the \texttt{companion\_v54\_work/} directory under
\texttt{v37\_repo\_work/download/} (see Supplementary Section~S6).

\begin{remark}[Non-abelian extension to $G_C = SO(3)$, the $n=4$
prototype's policy fiber]
\label{rem:2cat-gluing-so3}
The historical calculation uses the $SO(3)$ generator matrices and
an equal symmetric-gauge connection on both strata,
$A_\pm=(F/2)(x\,dy-y\,dx)T_z$, with the independent reset
$g_{+-}(x,0)=\exp(a_1xT_y)$. The archive reports agreement between
an ordered-product expression and its segmentwise implementation at
five loop sizes. These are consistency checks for that reset model,
not verification of the matched wall theorem.

The reported off-diagonal entry $H_{02}$ is not, by itself, a
noncommutativity witness. In the deposited rectangular formula,
setting $F=0$ makes every stratum transport the identity but yields
$H=\exp(-a_1\varepsilon T_y)$ and
$H_{02}=-\sin(a_1\varepsilon)$. Thus its leading reset contribution
is $-a_1\varepsilon$, already present with zero curvature, rather
than the previously claimed order-$a_1F\varepsilon^3$ mixing slope.
An order-sensitive witness must compare reversed products or subtract
an explicitly defined commuting/reset baseline. The statement follows
exactly from the source's two reset points and has also been checked
against its analytic function at selected sizes.
This historical calculation does not establish the matched hypotheses
of Theorem~\ref{MAIN-thm:stratified-holonomy}. Outputs (located in
\texttt{v37\_repo\_work/download/}):
\texttt{two\_cat\_gluing\_so3.png},
\texttt{two\_cat\_gluing\_so3.csv}, and
\texttt{two\_cat\_gluing\_so3.txt}.
\end{remark}

\begin{remark}[Third verification regime: non-abelian $G_C = CO(3)$ for
endogenous reversibility]
\label{rem:2cat-gluing-co3}
A historical reset calculation was also reported in the \emph{third}
structure-group regime of Definition~\ref{MAIN-def:struct}, $G_C = CO(3)
= \mathbb{R}_+ \times SO(3)$, corresponding to endogenous reversibility
in the policy-fiber hierarchy. The Lie algebra $\mathfrak{co}(3) =
\mathbb{R} S \oplus \mathfrak{so}(3)$ decomposes as a direct sum of the
\emph{central} scaling direction $S = I_3$ ($[S, \,\cdot\,] = 0$) and the
non-abelian rotation part $\mathfrak{so}(3)$. The two-stratum base and
stratum connection match the $SO(3)$ setup, but the boundary transition
is now a $CO(3)$-valued map
\begin{equation}\label{eq:co3-transition}
 g_{+-}(x, 0) \;=\; \exp\bigl(\alpha(x)\,T_y + \beta(x)\,S\bigr)
 \;=\; R_y\bigl(\alpha(x)\bigr) \cdot \Lambda\bigl(\beta(x)\bigr),
\end{equation}
where $\Lambda(\beta) = e^{\beta}\,I_3$ is uniform scaling by $e^{\beta}$,
$\alpha(x) = a_1 x$ is the rotation amplitude (as in the $SO(3)$ test),
and $\beta(x) = b_1 x$ is the scaling amplitude (new in $CO(3)$). The
boundary reset thus combines a $T_y$-direction rotation with an $S$-direction
scaling; since $S$ is central, the scaling factors compose multiplicatively
(abelian), while the rotations compose non-commutatively (as in the $SO(3)$
regime). The $CO(3)$ holonomy is consequently a product of non-abelian
rotation matrices and abelian scaling factors, with $\det(H) =
\lambda_{\mathrm{total}}^3 > 0$ and $H^\top H = \lambda_{\mathrm{total}}^2
\cdot I_3$ (conformal orthogonality: $CO(3)$ preserves angles up to uniform
scaling). The numerical verification confirms: (a)
$\|H_{\mathrm{num}} - H_{\mathrm{an}}\|_F < 10^{-10}$ for all tested
$\varepsilon \in \{0.05, 0.1, 0.2, 0.4, 0.8\}$; (b)
$\det(H_{\mathrm{num}}) = \lambda_{\mathrm{total}}^3$ to within $10^{-9}$;
(c) $\|H_{\mathrm{num}}^\top H_{\mathrm{num}} -
\lambda_{\mathrm{total}}^2 I_3\|_F < 10^{-9}$; (d) the abelian limit
($\alpha = \beta = 0$) recovers $H = \exp(-F\varepsilon^2 T_z)$ (same
as the $SO(3)$ abelian limit, since the scaling direction contributes
nothing when the boundary transition vanishes); (e) the pure-scaling
limit ($\alpha = 0$, $\beta \neq 0$) yields, for the source's stated
counterclockwise traversal, $H=\exp(-F\varepsilon^2T_z)
\Lambda(-b_1\varepsilon)$, not the archived printed
$\Lambda(+b_1\varepsilon)$. The source's comparison computes its
scale from the accumulated crossing log rather than from the printed
plus-sign expression. At $F=2$, $b_1=0.4$ and $\varepsilon=0.2$, the
source output is within $7\times10^{-14}$ of the minus-sign formula
but about $0.277$ from the plus-sign formula in Frobenius norm. These
checks concern the reset model, not matched-transition validity. Outputs
(located in \texttt{v37\_repo\_work/download/}):
\texttt{two\_cat\_gluing\_co3.png},
\texttt{two\_cat\_gluing\_co3.csv}, and
\texttt{two\_cat\_gluing\_co3.txt}.
\end{remark}

\begin{remark}[Triangular loop geometry]
\label{rem:2cat-gluing-so3-triangular}
To investigate dependence on loop geometry, the historical $SO(3)$
calculation was also reported for a
\emph{triangular} loop with vertices
$V_1 = (0, +\varepsilon)$, $V_2 = (+\varepsilon, -\varepsilon)$,
$V_3 = (-\varepsilon, -\varepsilon)$ (traversed clockwise). The
triangle is geometrically distinct from the rectangle: it has three
vertices and edges rather than four, but both are simple closed curves; boundary crossings at
\emph{non-perpendicular} angles (the triangle's edges cross the $x$-axis at
oblique angles, not vertically); an \emph{asymmetric} distribution of stratum
pieces ($3$ pieces in $S_-$, $2$ in $S_+$; the rectangular loop splits
its $4$ pieces symmetrically with $2$ per stratum). The triangle has signed area $-2\varepsilon^2$ for that
orientation, and area magnitude $2\varepsilon^2$. The boundary crossings occur at $p_1 = (\varepsilon/2,
0)$ on edge $V_1 \to V_2$ and $p_3 = (-\varepsilon/2, 0)$ on edge $V_3
\to V_1$, giving $5$ stratum pieces in total: edge $1a$ ($V_1 \to p_1$
in $S_+$), edge $1b$ ($p_1 \to V_2$ in $S_-$), edge $2$ ($V_2 \to V_3$
entirely in $S_-$), edge $3a$ ($V_3 \to p_3$ in $S_-$), edge $3b$ ($p_3
\to V_1$ in $S_+$). The piecewise formula gives $H = \mathrm{Hol}_{S_+}(3b)
\cdot g(p_3)^{-1} \cdot \mathrm{Hol}_{S_-}(3a) \cdot
\mathrm{Hol}_{S_-}(2) \cdot \mathrm{Hol}_{S_-}(1b) \cdot g(p_1) \cdot
\mathrm{Hol}_{S_+}(1a)$, with each $\mathrm{Hol}$ a $T_z$-rotation by the
line integral of $A = (F/2)(x\,dy - y\,dx)$. The archive reports: (a)
$\|H_{\mathrm{num}} - H_{\mathrm{an}}\|_F < 10^{-10}$ for all $\varepsilon
\in \{0.05, 0.1, 0.2, 0.4, 0.8\}$ (machine precision); (b)
$\det(H_{\mathrm{num}}) = +1$ and $H_{\mathrm{num}}^\top H_{\mathrm{num}}
= I$ (genuine $SO(3)$); (c) the abelian limit ($\alpha = 0$) recovers
$H = \exp(-F\,\mathrm{Area}_{\rm signed}(\triangle)T_z)
=\exp(+2F\varepsilon^2T_z)$ under the stated clockwise ordering and
$\dot U=-A(\dot\gamma)U$ convention; the source labels the vertex order counterclockwise and compares
against the opposite sign, despite executing the clockwise order.
At $F=2$ and $\varepsilon=0.2$, the source numeric output differs
from its printed opposite-sign target by about $0.451$ in Frobenius
norm and from the correct signed-area formula by $1.4\times10^{-13}$.
Its printed PASS for this comparison is unconditional. The nonzero
entry $H_{02}$ is not alone a witness of noncommutation.
This historical triangular calculation does not prove validity for
arbitrary loop geometry. Outputs (located in
\texttt{v37\_repo\_work/download/}):
\texttt{two\_cat\_gluing\_so3\_triangular.png},
\texttt{two\_cat\_gluing\_so3\_triangular.csv}, and
\texttt{two\_cat\_gluing\_so3\_triangular.txt}.
\end{remark}

\begin{remark}[Pentagon, circle, and ellipse loop geometries]
\label{rem:2cat-gluing-so3-topology}
The historical $SO(3)$ calculation also reports three further
loop shapes, geometrically distinct from both the rectangular and triangular
loops:
\begin{itemize}[leftmargin=*, itemsep=2pt]
\item \emph{Pentagon} ($5$-vertex regular polygon, inscribed in a
circle of radius $\varepsilon$): a polygonal loop with higher vertex
count than the triangle ($3$) or rectangle ($4$). Pentagon area:
$(5/2) \varepsilon^2 \sin(2\pi/5) \approx 2.38 \varepsilon^2$ (at
$\varepsilon = 1$). Pentagon boundary crossings: $2$ (the polygon
spans both strata), but with $5$ edges contributing to the piecewise
decomposition.
\item \emph{Circle} (smooth non-polygonal curve, $200$ equal-angle
sample points starting at angle $\pi/n$ to avoid placing a sample
exactly on the boundary): a smooth curve, the analytic limit of
polygonal refinement. Circle area: $\pi \varepsilon^2$.
\item \emph{Ellipse} (smooth anisotropic curve, $200$ equal-angle
sample points with semi-major axis $a = \varepsilon$ and semi-minor
axis $b = \varepsilon/2$): a loop with broken rotational symmetry,
testing that the piecewise formula extends to anisotropic loop
geometry. Ellipse area: $\pi \varepsilon \cdot (\varepsilon/2) =
\pi\varepsilon^2/2$.
\end{itemize}
For each shape the archived code takes the same two-stratum setup,
$F=2$ and $\alpha(x)=1.5x$, and reports the listed five $\varepsilon$
values. For the circle and ellipse it first forms an inscribed
$200$-vertex polygon; its nominal $2000$- and $8000$-step calculations
then linearly subdivide the \emph{same} polygon, and the ``analytic''
reference calls the same numerical routine. Their agreement below
$10^{-10}$ tests subdivision consistency, not convergence to the smooth
curve or independence of the two implementations.

For $\alpha=0$ the signed polygon area controls the exact abelian
rotation. At $\varepsilon=0.8$, separate execution of the source
functions gives Frobenius errors about $9.35\times10^{-4}$ for the
circle and $4.68\times10^{-4}$ for the ellipse against the smooth
area formulas, despite same-polygon subdivision agreement near
$10^{-13}$. Thus the archive's unconditional printed PASS does not
establish machine-precision smooth-area recovery. These discrepancies
are consistent with $200$-gon area discretization, not a contradiction
of Stokes' theorem. The code's strict sign-change crossing detector
also misses a transverse crossing when the crossing is exactly a
sample vertex; its reported two crossings apply to its chosen grids,
not arbitrary polygonal inputs. Neither this diagnostic nor the
reported off-diagonal entries establish matched wall gluing or general
geometry-independence. Outputs (located in
\texttt{v37\_repo\_work/download/}):
\texttt{two\_cat\_gluing\_so3\_topology.png},
\texttt{two\_cat\_gluing\_so3\_topology.csv}, and
\texttt{two\_cat\_gluing\_so3\_topology.txt}.
\end{remark}"""

S7_ARCHIVAL_OUTPUTS_BLOCK = r"""\subsection*{Archival outputs outside \texttt{companion\_v54\_work/}}
\noindent The historical wall-simulation outputs cited in Supplementary Section~\ref{sec:si-historical-wall-sims} reside in the inherited archive directory \texttt{v37\_repo\_work/download/} (not bundled inside the v54 working tree):
\begin{itemize}
\item \path{v37_repo_work/download/two_cat_gluing_so3.{png,csv,txt}}
\item \path{v37_repo_work/download/two_cat_gluing_co3.{png,csv,txt}}
\item \path{v37_repo_work/download/two_cat_gluing_so3_triangular.{png,csv,txt}}
\item \path{v37_repo_work/download/two_cat_gluing_so3_topology.{png,csv,txt}}
\end{itemize}"""

S8_PROVENANCE_NOTES_BLOCK = r"""\subsection*{Provenance notes relocated from the main text}
\begin{itemize}[leftmargin=*,itemsep=2pt]
\item \textbf{iML1515 Blattner locus-tag mapping.} For the \emph{E.~coli} K-12 MG1655 metabolic model \texttt{iML1515}, the two selected gene pairs discussed in Main Remark~\ref{MAIN-rem:metabolic-loop-v25} are \emph{sdhD}--\emph{nuoG} (\texttt{b0722}, \texttt{b2283}) and \emph{zwf}--\emph{gnd} (\texttt{b1852}, \texttt{b2029}); the phosphofructokinase reaction \texttt{PFK} has Boolean gene--protein--reaction (GPR) rule \texttt{b3916 or b1723}.
\item \textbf{E15 record reconciliation commit and JSON key order.} The independent join of the two archived E15 CSV tables in Main Remark~\ref{MAIN-rem:keio-record-reconciliation} was performed at repository commit \texttt{c4453495\allowbreak ccb7fc03\allowbreak d3d183e5\allowbreak 31a92b5f\allowbreak da50eaa}. In Main Computational result~\ref{MAIN-result:keio-e15}, the source JSON stores named confusion-matrix keys in the order $(\mathrm{tp},\mathrm{fp},\mathrm{tn},\mathrm{fn})$, whereas the main text displays the standardized tuple $(\mathrm{tn},\mathrm{fp},\mathrm{fn},\mathrm{tp})$.
\item \textbf{Solver substitution in the deepest iron-limitation level.} For the cysteine/glutathione ABC-exporter ATPase gene \texttt{b0887} (non-essential), the plain LP hangs under GLPK simplex cycling and was settled using the independent solver engine under both arm conventions (recorded as an engine substitution; see Section~\ref{sec:canonical-selection}).
\item \textbf{Standalone illustrative supplement.} The synthetic constructions referred to in the main text as the illustrative supplement (including the seven-adapter family with product bound $0.92^6\cdot1.15<0.698$, the additive kink--wall transport, and the finite-envelope identities) are collected in \texttt{illustrative\_supplement.tex}, archived under \texttt{companion\_v52\_work/manuscript/}.
\item \textbf{Working-tree manifest and historical archives.} Checksums for files present in the v54 working tree are recorded in \texttt{manifest/SHA256SUMS\_branch.txt}; inherited read-only checkpoints remain at \texttt{companion\_v51\_work/}, \texttt{companion\_v52\_work/}, and \texttt{companion\_v53\_work/}.
\end{itemize}"""

# S7 Code & Certificate Index (source lines 13243-13286)
s7_block = extract_block(13243, 13286, expected_first_line=S7_HEADING)

# Appendix A proof (source lines 13175-13242)
app_a_block = extract_block(13175, 13242, expected_first_line=APPENDIX_A_HEADING)

# Declarations + Bibliography tail (from \section*{Declarations} through \end{document})
decl_idx = None
for i, line in enumerate(si_lines):
    if line.strip().startswith(r"\section*{Declarations}"):
        decl_idx = i
        break
if decl_idx is None:
    raise RuntimeError("Could not find \\section*{Declarations} in superseded source SI")
tail_block = "".join(si_lines[decl_idx:])
if r"\end{document}" not in tail_block:
    raise RuntimeError("Could not find \\end{document} in the tail of the superseded source SI")

# ---- 3. Collect label sets for Main-only reference rewriting ----
MAIN_LABELS = set(re.findall(r"\\label\{([^}]*)\}", main_tex.read_text(encoding="utf-8")))

bridge_names_all = [f for f in os.listdir(root) if f.endswith(".tex")
                     and "companion_categorical" not in f]
bridge_labels = set()
for f in bridge_names_all:
    bridge_labels.update(re.findall(r"\\label\{([^}]*)\}", (root / f).read_text(encoding="utf-8")))

S3_BRIDGES = ["fixed_normal_flatness_v51", "conical_star_frame_v51",
               "whitney_common_frame_v51", "order_observable_geometry_v51"]
S4_BRIDGES = ["semantic_realization_v52", "universal_semantic_identification_v52"]
S2_BRIDGES = [
    "crossdomain_redflags_v52", "raf_channel_bridge",
    "condition_dependent_evidence_v51", "selector_complete_bridge",
    "dynamical_tracking_bridge", "sweeping_wellposed_bridge",
    "exact_feasible_bridge", "selected_path_certificate",
    "nearoptimal_selection_certificate", "anchor_robustness_bridge",
    "global_outer_certificate_bridge", "stoichiometric_propagation_bridge",
    "exact_branch_certificate_bridge", "exact_first_optima_bridge",
    "optimal_face_connection", "asymmetric_optimal_face_bridge",
    "global_selector_sign_bridge", "direct_endpoint_sign_v47",
    "joint_tolerance_sign_v48", "global_selector_tracking_v49",
    "audit_closure_v50", "all_times_viability_bridge",
]
ALL_BRIDGES = S2_BRIDGES + S3_BRIDGES + S4_BRIDGES

# Validate every listed bridge exists as a source file
missing_bridges = [b for b in ALL_BRIDGES if not (root / (b + ".tex")).exists()]
if missing_bridges:
    raise RuntimeError(f"Missing bridge source files: {missing_bridges}")

# Local labels defined in the S1S8 SI content (non-bridge blocks)
local_block_text = s7_block + app_a_block
for start, next_ln, _expected in S5_BLOCKS + S6_BLOCKS:
    local_block_text += extract_block(start, next_ln - 1)
LOCAL_LABELS = set(re.findall(r"\\label\{([^}]*)\}", local_block_text)) | bridge_labels

# Labels only defined in Main (not anywhere in SI)
MAIN_ONLY = MAIN_LABELS - LOCAL_LABELS

REF_RE = re.compile(r"\\(ref|eqref|pageref|autoref|cref|Cref)\{([^}]*)\}")


def prefix_main_only(text: str) -> str:
    """Rewrite refs to Main-only labels with the MAIN- prefix (idempotent)."""
    def repl(m):
        cmd, label = m.group(1), m.group(2)
        if label in MAIN_ONLY:
            return "\\" + cmd + "{MAIN-" + label + "}"
        return m.group(0)
    return REF_RE.sub(repl, text)


def demote_headings(text: str) -> str:
    """Demote bridge \\section -> \\subsection (and, if the bridge has a
    \\section, also \\subsection -> \\subsubsection) so S1-S8 remain the only
    top-level sections without skipping heading levels."""
    has_section = any(re.match(r"^\s*\\section\{", line) for line in text.splitlines())
    out_lines = []
    for line in text.splitlines(keepends=True):
        if re.match(r"^\s*\\section\{", line):
            line = re.sub(r"^\s*\\section\{", lambda m: m.group(0).replace("\\section{", "\\subsection{"), line, count=1)
        elif has_section and re.match(r"^\s*\\subsection\{", line):
            line = re.sub(r"^\s*\\subsection\{", lambda m: m.group(0).replace("\\subsection{", "\\subsubsection{"), line, count=1)
        out_lines.append(line)
    return "".join(out_lines)


# ---- 4. Bridge copies under si_modules/bridges/ with MAIN- prefixes ----
bridges_out = root / "si_modules" / "bridges"
bridges_out.mkdir(parents=True, exist_ok=True)
prefixed_refs_in_bridges = 0
for bname in ALL_BRIDGES:
    src = root / (bname + ".tex")
    txt = src.read_text(encoding="utf-8")
    new_txt = demote_headings(prefix_main_only(txt))
    if new_txt != txt:
        prefixed_refs_in_bridges += 1
    (bridges_out / (bname + ".tex")).write_text(new_txt, encoding="utf-8")

# ---- 5. Assemble S1-S7 master ----
out = []
out.append(preamble)

# S1: Versioned bridge references (22 bridges)
out.append(r"\section{Supplementary Section S1: Versioned bridge references and historical certificate ladder}\label{sec:si-s1}")
for b in S2_BRIDGES:
    out.append(r"\input{si_modules/bridges/" + b + ".tex}")
out.append("")

# S2: Geometric descent (4 bridges)
out.append(r"\section{Supplementary Section S2: Geometric descent and common-frame}\label{sec:si-s2}")
for b in S3_BRIDGES:
    out.append(r"\input{si_modules/bridges/" + b + ".tex}")
out.append("")

# S3: Semantic realization (2 bridges)
out.append(r"\section{Supplementary Section S3: Semantic realization and identification}\label{sec:si-s3}")
for b in S4_BRIDGES:
    out.append(r"\input{si_modules/bridges/" + b + ".tex}")
out.append("")

# S4: Synthetic stress tests, contraction battery, Smooth Envelope, Terminal-Coalgebra
out.append(r"\section{Supplementary Section S4: Synthetic stress tests and contraction battery}\label{sec:si-s4}")
for start, next_ln, expected in S5_BLOCKS:
    blk = extract_block(start, next_ln - 1, expected_first_line=expected)
    # Convert top-level \section to \subsection for the Smooth Envelope and Terminal-Coalgebra blocks
    if start in (7511, 8309):
        if not blk.startswith(r"\section{"):
            raise RuntimeError(f"Expected a \\section heading at source line {start}")
        blk = re.sub(r"^\\section\{", r"\\subsection{", blk, count=1, flags=re.M)
    blk = prefix_main_only(blk)
    out.append(blk)
    out.append("")
out.append(HISTORICAL_WALL_SIMULATIONS_BLOCK)
out.append("")

# S5: External anchor, benchmarks, protocols
out.append(r"\section{Supplementary Section S5: External anchor, network benchmarks, and solver-tolerance protocols}\label{sec:si-s5}")
for start, next_ln, expected in S6_BLOCKS:
    out.append(prefix_main_only(extract_block(start, next_ln - 1, expected_first_line=expected)))
    out.append("")
out.append("")

# S6: Code & Certificate Index
out.append(r"\section{Supplementary Section S6: Code \& Certificate Index}\label{sec:si-s6}")
s7_block_stripped = re.sub(r"^\\section\*?\{S7 Code and Certificate Index\}\s*\n", "", s7_block, count=1)
out.append(s7_block_stripped)
out.append("")
out.append(S7_ARCHIVAL_OUTPUTS_BLOCK)
out.append("")

# S7: Reproduction protocols
out.append(r"\section{Supplementary Section S7: Reproduction protocols and verification scripts}\label{sec:si-s7}")
out.append(r"\begin{itemize}")
verifiers = [
    "drafts/verifiers/verify_variance_coherence.py",
    "drafts/verifiers/verify_phase2_ro_rri_r12.py",
    "drafts/verifiers/verify_bayes_inversion.py",
    "drafts/verifiers/verify_r6_finite_metric.py",
    "drafts/verifiers/verify_r6_hidden_residual.py",
    "drafts/verifiers/verify_cptp_coherence.py",
    "drafts/verifiers/regression_checker.py",
    "higher_optics/residual_composition_fixture.py",
    "higher_optics/verify_two_object_day.py",
    "incidence_descent/verify/falsification_matrix.py",
    "incidence_descent/verify/verify_distributional_matching.py",
    "incidence_descent/verify/verify_incidence_cocycle.py",
    "incidence_descent/verify/verify_obstruction_fixture.py",
    "incidence_descent/verify/verify_radial_gauge.py",
]
for v in verifiers:
    out.append(r"\item \path{" + v + r"}")
out.append(r"\end{itemize}")
out.append("")
out.append(S8_PROVENANCE_NOTES_BLOCK)
out.append("")

# Appendix A: Terminal-Coalgebra proof
out.append(r"\appendix")
# Appendix A heading comes from app_a_block; add an SI-level label after it
out.append(prefix_main_only(app_a_block).replace(
    r"\section{Proof of the Terminal-Coalgebra Theorem}",
    r"\section{Proof of the Terminal-Coalgebra Theorem}\label{app:si-a}",
    1,
))
out.append("")

# Declarations + Bibliography tail
out.append(tail_block)

# ---- 6. Write output ----
# Restore the three citations silently lost in an earlier split (added to the
# assembled SI directly; reapplied here so reruns are idempotent).
RESTORED_CITATIONS = [
    (
        "The compact-index Danskin theorem gives (b) and the directional max\n"
        "formula (d). For a compact family jointly $C^1$ in the state with\n"
        "continuous gradients, the Clarke max rule gives (c); the same formula\n"
        "shows Clarke regularity and equality with (d). The unit simple bivectors",
        "The compact-index Danskin theorem in the form of Milgrom and\n"
        "Segal~\\citep{milgromsegal2002} gives (b) and the directional max\n"
        "formula (d). For a compact family jointly $C^1$ in the state with\n"
        "continuous gradients, the Clarke max rule~\\citep{clarke1975} gives (c);\n"
        "the same formula shows Clarke regularity and equality with (d)\n"
        "(see~\\citep[Theorem~2.5.1]{clarke1990}). The unit simple bivectors",
    ),
]
SI_TEXT_CLEANUPS = [
    ('\\item \\textbf{Working-tree manifest and historical archives.}', '\\item \\textbf{M4c legacy density diagnostic.} A secondary density diagnostic in the legacy M4c script divides the first uncensored value by the square of the initial grid spacing rather than by its own $\\varepsilon$, inflating that quotient by factors of approximately $63.2$, $63.2$, and $11.8$ at $\\sigma=0.003$, $0.01$, and $0.03$; this affects only that diagnostic, not the reported slope fits.\n\\item \\textbf{Working-tree manifest and historical archives.}'),
    ('post-correction rows one-to-one by gene at the pinned revision: all', 'post-correction rows one-to-one by gene at the pinned commit: all'),
    ("and $0.965$ at $(3,0.02)$. Therefore the earlier assertion of at\nleast $0.985$ for all sampled $\\mathrm{df}\\ge2$ and\n$\\sigma_\\eta\\le0.02$ is contradicted by the archived and reproduced\nvalues; changing the definition of ``robust'' does not repair it. Neither the plotted grid\n", 'and $0.965$ at $(3,0.02)$. Thus the archived and reproduced values\nfall below $0.985$ at sampled points with $\\mathrm{df}\\ge2$ and\n$\\sigma_\\eta\\le0.02$. Neither the plotted grid\n'),
    ('reproduced stored grid and contradict the earlier $0.985$ lower bound; see Remark~\\ref{rem:stress}. (b)~$K_{\\mathrm{pred}}$ and\n', 'reproduced stored grid and lie below the $0.985$ level; see Remark~\\ref{rem:stress}. (b)~$K_{\\mathrm{pred}}$ and\n'),
    ('fitting code. The earlier single-power fit $1.479$ and its reported\nbootstrap interval are historical model outputs; neither validates a\n', 'fitting code. The single-power fit $1.479$ and its bootstrap\ninterval are historical model outputs; neither validates a\n'),
    ('than the previously claimed order-$a_1F\\varepsilon^3$ mixing slope.\n', 'than the order-$a_1F\\varepsilon^3$ mixing slope.\n'),
    ('is now a $CO(3)$-valued map\n', 'is a $CO(3)$-valued map\n'),
    ('network specifications and evidence accompany this revision in\n', 'network specifications and evidence accompany this work in\n'),
    ('For the equilibrium search, the earlier diagnostic used the continuous\n', 'For the equilibrium search, the diagnostic uses the continuous\n'),
    ('reproduced in this revision; they provide neither a paired target-effect\n', 'reproduced; they provide neither a paired target-effect\n'),
    ('items, not an upper bound on actual causal depth. The previously\nreported E--K ratios and monotonicity have not been independently\n', 'items, not an upper bound on actual causal depth. The reported E--K\nratios and monotonicity have not been independently\n'),
    ('$+0.213$ at glutamate $-10$. The earlier table incorrectly placed the\nfirst two values in the latter two rows. Recomputing Pearson\ncorrelations from the deposited gene-level CSVs confirms these\nassignments; separate pFBA CSVs give the corresponding selected\n', '$+0.213$ at glutamate $-10$. Recomputing Pearson correlations from the\ndeposited gene-level CSVs confirms these assignments; separate pFBA CSVs give the corresponding selected\n'),
    ('The preceding oxygen-sweep revision records the iML1515 anaerobic\n\\texttt{b0180} plain row at wild-type and knockout biomass\n$0.134109$ with label $0$; the later revision records zero knockout\nbiomass and label $1$. Across the $1{,}516$ anaerobic rows this is\nthe only label or biomass change larger than $10^{-6}$ between those\nversions. The archived oxygen repair script also uses the same\n', 'The two oxygen-sweep records differ on the iML1515 anaerobic\n\\texttt{b0180} plain row: one gives wild-type and knockout biomass\n$0.134109$ with label $0$, the other zero knockout biomass and label\n$1$. Across the $1{,}516$ anaerobic rows this is the only label or\nbiomass difference larger than $10^{-6}$. The archived oxygen repair script also uses the same\n'),
    ('and \\texttt{evidence/structural\\_pass27/}. This is a source-and-output\naudit, not a new iJO1366 simulation.\n', 'and \\texttt{evidence/structural\\_pass27/}. This checks the source and\nstored output; it is not a new iJO1366 simulation.\n'),
    ('\\noindent The v54 Main text previously cited the following file paths inline; they are consolidated here.\n', ''),
    ('\\subsection*{Provenance notes relocated from the main text}\n', '\\subsection*{Notes on data tables, serialization, and solver substitution}\n'),
    ('bibliography only; a version-specific v54 archival deposit has not\nbeen minted. (ii) The v54 working revision is held in the GitHub\nrepository \\href{https://github.com/MIKEAA2020/metabolic-curvature-measure}{github.com/MIKEAA2020/metabolic-curvature-measure},\ncommitted with SHA-256 hashes recorded in\n\\texttt{manifest/SHA256SUMS\\_branch.txt}. (iii) Inherited\n', 'bibliography only; no deposit of the present version has been made.\n(ii) The v54 source is held in the GitHub repository\n\\href{https://github.com/MIKEAA2020/metabolic-curvature-measure}{github.com/MIKEAA2020/metabolic-curvature-measure},\nwith SHA-256 hashes recorded in \\texttt{manifest/SHA256SUMS\\_branch.txt}. (iii) Inherited\n'),
]

final_text = "\n".join(out) + "\n"
for _old, _new in RESTORED_CITATIONS:
    if _old in final_text:
        final_text = final_text.replace(_old, _new, 1)
    elif _new not in final_text:
        raise RuntimeError("Citation restoration anchor not found")

for _old, _new in SI_TEXT_CLEANUPS:
    if _old in final_text:
        final_text = final_text.replace(_old, _new, 1)
    elif _new not in final_text:
        raise RuntimeError("SI cleanup anchor not found")

out_path = root / "companion_categorical_v54_SI.tex"
out_path.write_text(final_text, encoding="utf-8")
print(f"Wrote {out_path}: {len(out)} items")

# ---- 7. Verification summary ----
out_text = out_path.read_text(encoding="utf-8")
inputs = re.findall(r"\\input\{([^}]+)\}", out_text)
from collections import Counter
c = Counter(inputs)
print(f"\n\\input{{}} calls: {len(inputs)}, unique: {len(c)}")
dups = {k: v for k, v in c.items() if v > 1}
print(f"Duplicate inputs: {dups if dups else 'none'}")
print(f"MAIN- prefixed refs: {out_text.count('{MAIN-')}")
print(f"Bridge copies with MAIN- prefixes: {prefixed_refs_in_bridges}")
print(f"Main-only labels: {len(MAIN_ONLY)}")

sections = [l.strip() for l in out_text.splitlines() if l.strip().startswith("\\section{")]
print("\nSection headings:")
for s in sections:
    print(f"  {s[:95]}")
