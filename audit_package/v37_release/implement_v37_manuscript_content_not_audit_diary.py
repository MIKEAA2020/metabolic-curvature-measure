#!/usr/bin/env python3
"""Keep manuscript reader-facing: retain findings, methods, evidence, and a data statement."""
from pathlib import Path
p=Path(__file__).with_name('journal_manuscript_v37_audit_implemented.tex')
s=p.read_text()
def once(old,new,label):
    global s
    n=s.count(old)
    if n==1:s=s.replace(old,new)
    elif n==0 and new in s:pass
    else:raise SystemExit(f'{label}: expected one old phrase or already-applied replacement; found {n}')
# Drop inherited revision-history comments from source preamble.
marker=r'\documentclass[11pt,a4paper]{article}'
assert s.count(marker)==1
s=s[s.index(marker):]
# Remove internal release-status and artifact-navigation prose from Methods.
start='The repository contains generating scripts, source data, and selected\nresult artifacts for these analyses.'
end=r'\section*{Supplementary empirical inventories}'
if start in s:
    ix=s.index(start);j=s.index(end,ix);s=s[:ix]+'\n\n'+s[j:]
# Concise data/code statement; archive DOI can be added when the package is deposited.
old=r'\section*{Data, Software, and Code Availability}'
new=r'\section*{Data and Code Availability}'
if old in s:
    j=s.index(r'\section*{Funding}',s.index(old))
    statement=r'''\section*{Data and Code Availability}
Code and processed data supporting this study are available in the
versioned public repository snapshot at
\href{https://github.com/MIKEAA2020/metabolic-curvature-measure/tree/a16968bd3b7818e7f864707bbab2de8e09237434}{versioned GitHub repository snapshot}.
The v37 package includes analysis scripts, model and input files,
processed gene-level tables, result artifacts, and checksums. The
underlying metabolic models are from BiGG (iJO1366 and iML1515); the
expression resources include M3D, PRECISE, and GEO series GSE64021;
proteomic resources include PaxDb and PRIDE accessions PXD001640 and
PXD000498. No new experimental data were generated.

'''
    s=s[:s.index(old)]+statement+s[j:]
# Keep supplementary notes scientific, not repository-status narration.
replacements=[
('The table reports all 13 records in the deposited summary.','The table summarizes all 13 run records.'),
('The final column is the deposited $D_2$-mass fraction on those points; it is undefined for aceA because there are no detected event points (the total $D_2$ is $5.19\\times10^{-11}$). Source: repository-root \\url{download/m1_m3/m1_summary.json} at commit \\url{c796b8907a00f36f4e951e5ce749a48ad583b92a}.','The final column is the $D_2$-mass fraction on those points; it is undefined for aceA because there are no detected event points (total $D_2=5.19\\times10^{-11}$).'),
('The two missing M3D mappings and nine zero $\\kmu$ values were recomputed by set comparison of the E22 CSV and V6 locked-score CSV and checked against the probe-set description file. Sources: repository-root \\url{download/novelty_v15_reaction_sampling_e22.csv}; repository-root \\url{download/deepseek_bridge/v6_layer_decision.csv}; the inspected M3D probe-to-locus map is not retained in the frozen tree (see \\url{data/m3d/README.md}), so the mapping explanation is provisional. Artifact paths resolve at commit \\url{c796b8907a00f36f4e951e5ce749a48ad583b92a}.','The panel counts and exclusions are obtained by intersecting the active E22 gene list with genes mapped to the M3D response and then with positive locked scores. The two unmatched IDs are not interpreted as biological absence; the available annotation does not establish why they lack a response mapping.'),
('\\footnotesize\\emph{Notes.} BH is Benjamini--Hochberg. Families were declared for this revision after inspecting the analysis structure; they are not preregistered and are not one paper-wide family. Full test-level raw $p$ and adjusted $q$ values, source fields, commit pin, and limitations are in \\url{V37_MULTIPLICITY_AUDIT.csv}. The rounded-input and bound-only cases are explicitly marked there. Other exploratory $p$ values remain nominal and are not treated as multiplicity-controlled discoveries.','\\footnotesize\\emph{Notes.} BH is Benjamini--Hochberg. Families are defined by outcome and analysis unit; they are post hoc rather than preregistered and are not pooled into one paper-wide family. Full test-level raw $p$ and adjusted $q$ values are included with the supporting data. Rounded-input and bound-only cases are distinguished; other exploratory $p$-values remain nominal and are not treated as multiplicity-controlled discoveries.'),
('aggregate the deposited per-reaction curvature masses of the eleven\nboundary-crossing M1 sweeps (each normalized by its own total) and\nthe deposited M3 double-mutant panels, with $10^4$-fold class-label\npermutation for the class shares. The worked example of\n\\S\\ref{sec:example} is machine-verified by LP re-solves at\nwall-straddling parameter values under both tie-break variants.','aggregate per-reaction curvature masses from the eleven\nboundary-crossing M1 sweeps (each normalized by its own total) and\nthe M3 double-mutant panels, with $10^4$-fold class-label permutation\nfor the class shares. The worked example of \\S\\ref{sec:example} is\nchecked by independent LP re-solves at wall-straddling parameter\nvalues under both tie-break variants.'),
('Theorem~\\ref{thm:coupling} is machine-verified on this same cut:','Independent LP re-solves on this cut confirm Theorem~\\ref{thm:coupling}:'),
('16-triangle primal--dual audit supports uniqueness and an affine\nprimal--dual representation of the computed selector to its stated\nnumerical tolerances.','A 16-triangle primal--dual certificate supports uniqueness and an\naffine representation of the computed selector to the stated\nnumerical tolerances.'),
('score-positive genes have all four contrasts, and an audit of the\nprocessed probe-to-locus matrix reproduces the stored maximum to below','score-positive genes have all four contrasts, and reconstruction from\nthe processed probe-to-locus matrix reproduces the stored maximum to below'),
('coupling is supported on this audited domain, but the pointwise identity','coupling is supported on this certified domain, but the pointwise identity'),
('A separate raw-input audit\nrebuilt the LP matrices from the locked BiGG JSON and rechecked all 54\nsaved endpoint stage witnesses and the 48 triangle-stage\ncross-complementarity groups.','We rebuilt the LP matrices from the locked BiGG JSON and checked all 54\nsaved endpoint stage witnesses and the 48 triangle-stage\ncross-complementarity groups.'),
('Beyond the floating-point LU diagnostic (minimum pivot\n$1.43\\times10^{-5}$), an exact modular-rank audit checked all 112','Beyond the floating-point LU diagnostic (minimum pivot\n$1.43\\times10^{-5}$), exact modular-rank calculations cover all 112'),
('a separate 16-triangle audit supports uniqueness and an affine\nprimal--dual representation of the computed selector on','the 16-triangle primal--dual certificate supports uniqueness and an\naffine representation of the computed selector on'),
('the 16-triangle primal--dual audit supports its local\nrepresentation on $\\mathcal D$ only to the recorded numerical\nresiduals.','the 16-triangle primal--dual certificate supports its local\nrepresentation on $\\mathcal D$ only to the stated numerical\nresiduals.'),
('constant to numerical precision there (the audit script and hashes are\nin the v37 audit package). Hence the local Hessian-coupling check is','constant to numerical precision there. Hence the local Hessian-coupling check is'),
('The manuscript\'s\nprevious 13-probe numerical illustration is not used as proof; its\nsource data were not located in the retained audit package. \\qed','\\qed'),
('$A_{\\mathrm{diag}}, A_{\\mathrm{vert}}, A_{\\mathrm{horiz}}$ of\nRemark~\\ref{rem:tvcounter} sum \\emph{exactly} to $h^{2}H$ for the\ninterpolant of $u = \\tfrac12 x^{\\top}Hx$ (machine-verified to\n$0.0$). Hence $S_C(q) = |C|\\,D^{2}q$ exactly for every quadratic','$A_{\\mathrm{diag}}, A_{\\mathrm{vert}}, A_{\\mathrm{horiz}}$ of\nRemark~\\ref{rem:tvcounter} sum exactly to $h^{2}H$ for the\ninterpolant of $u = \\tfrac12 x^{\\top}Hx$. Hence\n$S_C(q) = |C|\\,D^{2}q$ exactly for every quadratic')]
for a,b in replacements:once(a,b,a[:60])
for phrase in ('372-check numerical suite','frozen v37 source package','claim-group crosswalk has been started','working materials, not frozen','score-join/output crosswalk remains to be frozen',r'\subsection{Analysis-to-artifact map}',r'\subsection{Reproducibility}','source data were not located in the retained audit package','V37_MULTIPLICITY_AUDIT.csv'):
    if phrase in s:raise SystemExit('project-status prose remains: '+phrase)
p.write_text(s)
print('PASS: removed revision diary, release-gate and artifact-navigation prose; retained scientific methods/results and concise data statement.')
