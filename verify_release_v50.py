#!/usr/bin/env python3
"""Lightweight v50 release identity, scope, synchronization, and integrity checks."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "companion_v50"
MAIN = SRC / "companion_categorical_v50.tex"
STANDALONE = SRC / "companion_categorical_v50_standalone.tex"
MAIN_TEXT = SRC / "companion_categorical_v50.txt"
STANDALONE_TEXT = SRC / "companion_categorical_v50_standalone.txt"
AUDIT_CLOSURE = SRC / "audit_closure_v50.tex"
AUDIT_JSON = SRC / "structural_audit_v50_output.json"
SYNC_EXPORTS = SRC / "sync_exports_v50.py"
BIB = SRC / "companion_refs_v50.bib"
SUPP = SRC / "illustrative_supplement.tex"
REPRODUCE = ROOT / "REPRODUCE_V50.md"
ENVIRONMENT = ROOT / "ENVIRONMENT_V50.md"
AUDIT_INTEGRATION_REPORT = ROOT / "V50_AUDIT_INTEGRATION_REPORT.md"
BIO_EVIDENCE_REPORT = ROOT / "V50_EXISTING_OMICS_REANALYSIS.md"
BIO_EVIDENCE_REPLAY = SRC / "reanalyze_precise_omics_v50.py"
BIO_EVIDENCE_CSV = SRC / "biological_evidence_v50/precise_matched_perturbations_v50.csv"
BIO_EVIDENCE_JSON = SRC / "biological_evidence_v50/precise_matched_perturbations_v50.json"
TRACK = ROOT / "selector_gap_work/verified_v49_global_tracking.json"
MANIFEST = ROOT / "SHA256SUMS_v50.txt"


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def body_export(tex):
    """Return the body-only text export used by the release, without declarations."""
    lines = tex.splitlines(keepends=True)
    intro = next((i for i, line in enumerate(lines)
                  if line.startswith(r"\section{Introduction}")), None)
    require(intro is not None, "introduction section exists in source")
    start = (intro - 1 if intro and
             lines[intro - 1].lstrip().startswith("% ===") else intro)
    declarations = next((i for i in range(intro, len(lines))
                         if lines[i].startswith(r"\section*{Declarations}")), None)
    require(declarations is not None,
            "declarations boundary exists in source for body export")
    return "".join(lines[start:declarations]).rstrip() + "\n\n\\end{document}\n"


def labeled_environment(source, environment, label):
    """Extract one simple LaTeX environment by its label, not global text search."""
    begin_token = re.escape("\\begin{" + environment + "}")
    end_token = "\\end{" + environment + "}"
    label_token = "\\label{" + label + "}"
    for match in re.finditer(begin_token, source):
        end = source.find(end_token, match.start())
        if end < 0:
            continue
        block = source[match.start():end + len(end_token)]
        if label_token in block:
            return block
    raise AssertionError(f"missing {environment} environment labelled {label}")


def delimited_block(source, start_token, end_token, description):
    start = source.find(start_token)
    require(start >= 0, f"missing start of {description}")
    end = source.find(end_token, start)
    require(end >= 0, f"missing end of {description}")
    return source[start:end + len(end_token)]


def following_proof(source, proposition, description):
    start = source.find(proposition)
    require(start >= 0, f"missing proposition for {description}")
    statement_end = source.find(r"\end{proposition}", start)
    require(statement_end >= 0, f"unterminated proposition for {description}")
    statement_end += len(r"\end{proposition}")
    proof_start = source.find(r"\begin{proof}", statement_end)
    proof_end = source.find(r"\end{proof}", proof_start)
    require(proof_start >= 0 and proof_end >= 0,
            f"missing adjacent proof for {description}")
    gap = source[statement_end:proof_start]
    gap = re.sub(r"(?m)(?<!\\)%.*$", "", gap)
    require(not gap.strip(), f"proof is not adjacent for {description}")
    return source[proof_start:proof_end + len(r"\end{proof}")]


def check_manifest():
    entries = []
    for number, line in enumerate(MANIFEST.read_text().splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        fields = line.split(None, 1)
        require(len(fields) == 2 and re.fullmatch(r"[0-9a-fA-F]{64}", fields[0]),
                f"malformed SHA-256 manifest record at line {number}")
        expected, relative = fields
        relative = relative.lstrip("*")
        path = ROOT / relative
        require(path.is_file(), f"manifest file missing: {relative}")
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        require(actual == expected.lower(), f"manifest hash mismatch: {relative}")
        entries.append(relative)
    require(entries, "nonempty SHA-256 manifest")
    require(len(entries) == len(set(entries)),
            "SHA-256 manifest contains unique paths")
    required = {
        "ENVIRONMENT_V50.md", "REPRODUCE_V50.md",
        "V50_AUDIT_INTEGRATION_REPORT.md", "V50_EXISTING_OMICS_REANALYSIS.md",
        "verify_release_v50.py",
        "companion_v50/reanalyze_precise_omics_v50.py",
        "companion_v50/biological_evidence_v50/precise_matched_perturbations_v50.csv",
        "companion_v50/biological_evidence_v50/precise_matched_perturbations_v50.json",
        "data/precise/README.md", "data/precise/data/A.csv",
        "data/precise/data/metadata.csv",
        "data/precise/data/curated_enrichments.csv",
        "data/schmidt2016/README.md",
        "data/schmidt2016/schmidt2016_s6_map.csv",
        "data/schmidt2016/schmidt2016_s7_fc.csv",
        "data/schmidt2016/schmidt2016_s8_fc.csv",
        "scripts/novelty_v20_e27_schmidt_replication.py",
        "download/novelty_v20_e27_schmidt_replication.csv",
        "download/novelty_v20_e27_schmidt_replication_results.json",
        "companion_v50/audit_closure_v50.tex",
        "companion_v50/companion_categorical_v50.tex",
        "companion_v50/companion_categorical_v50.txt",
        "companion_v50/companion_categorical_v50_standalone.tex",
        "companion_v50/companion_categorical_v50_standalone.txt",
        "companion_v50/structural_audit_v50.py",
        "companion_v50/structural_audit_v50_output.json",
        "companion_v50/sync_exports_v50.py",
        "companion_v50/verify_autopoiesis_contrast_v50.py",
        "selector_gap_work/verify_v49_global_tracking.py",
        "selector_gap_work/verified_v49_global_tracking.json",
    }
    require(required <= set(entries),
            "SHA-256 manifest covers all repaired sources and validation records")
    return len(entries)


main = MAIN.read_text()
standalone = STANDALONE.read_text()
audit_closure = AUDIT_CLOSURE.read_text()
reproduction = REPRODUCE.read_text()
environment = ENVIRONMENT.read_text()
audit_integration_report = AUDIT_INTEGRATION_REPORT.read_text()
bio_evidence_report = BIO_EVIDENCE_REPORT.read_text()
main_text = MAIN_TEXT.read_text()
standalone_text = STANDALONE_TEXT.read_text()

# Release identity and claim-scope guards.
require("\\bibliography{companion_refs_v50}" in main,
        "main bibliography identity")
require("not the present v50 revision" in main,
        "availability version identity")
require("Research checkpoint (v50" in main, "checkpoint identity")
require("D_\\varphi(\\mathrm{dist}_D(R)" not in main,
        "stale ill-typed RAF residual")
require("$U_\\Delta<0$" in main and "$L_\\Delta\\ge0$" in main,
        "strict low-growth boundary convention")
require("un-adjudicated numerical summaries" in main,
        "historical aggregate adjudication scope")
require("companion_categorical_v50.tex" in BIB.read_text(),
        "bibliography header source identity")
require("Accompanying the v50 companion manuscript" in SUPP.read_text(),
        "supplement version identity")

# Scope-specific mathematical contracts: test each claim inside the
# environment that owns it, so stray prose elsewhere cannot satisfy a check.
def normalize_ws(text):
    """Normalize TeX source whitespace while preserving mathematical tokens."""
    return re.sub(r"\s+", " ", text)

finite_handoff_raw = labeled_environment(
    audit_closure, "proposition", "prop:finite-depth-handoff-v50")
finite_handoff = normalize_ws(finite_handoff_raw)
for fragment in (
    "This equality alone is not a sign conclusion.",
    r"for every }(z^{\rm f},z^{\rm r})",
    r"\bar\varepsilon\eta",
    r"$\eta=0$ gives a weak sign",
    "separately certified positive lower bound",
):
    require(fragment in finite_handoff,
            f"finite-depth proposition missing scoped condition: {fragment}")
finite_handoff_proof = normalize_ws(following_proof(
    audit_closure, finite_handoff_raw, "finite-depth handoff"))
for fragment in (
    "common affine offset cancels",
    "The tangent theorem supplies this scaling identity",
    "not an ordering of the readout",
):
    require(fragment in finite_handoff_proof,
            f"finite-depth proof missing algebraic limitation: {fragment}")
require("the finite-depth sign is a consequence of the" not in audit_closure,
        "obsolete unsupported finite-depth sign inference")

static_definition = normalize_ws(
    labeled_environment(main, "definition", "def:static-flux-balance"))
dynamic_definition = normalize_ws(
    labeled_environment(main, "definition", "def:dynamical-realization"))
static_kinetic_raw = labeled_environment(
    main, "proposition", "prop:static-dynamic-closure")
static_kinetic_proposition = normalize_ws(static_kinetic_raw)
autopoiesis_definition = normalize_ws(
    labeled_environment(main, "definition", "def:autopoiesis"))
for fragment in (
    r"\mathcal B_\Gamma=",
    r"v\in\mathcal V_\Gamma",
    r"u\in\mathcal U_{\mathrm{food}}",
    "Nv-Dx+u=0",
    "ordinary $Nv=0$",
    "u_i=0",
    "positive-throughput rows",
    "a positive optimum is equivalent to a strictly positive feasible point",
    r"x_i-\theta_i\ge\lambda s_i",
):
    require(fragment in static_definition,
            f"static LP definition missing: {fragment}")
require("v(x)" not in static_definition,
        "static LP does not silently impose kinetic realization")
for fragment in (
    r"v(x^\star)=v^\star",
    r"Nv^\star-Dx^\star+u^\star=0",
    r"u^\star\in\mathcal U_{\mathrm{food}}",
    "the LP does not impose $v=v(x)$",
    r"x_i^\star>\theta",
):
    require(fragment in dynamic_definition,
            f"dynamic-realization definition missing: {fragment}")
require(r"\theta_i" not in dynamic_definition,
        "essential-positive kinetic threshold uses the declared scalar theta")
for fragment in (
    "Necessity is asserted only for an LP",
    "flux and input",
    "Static LP feasibility without the",
    "does not imply a kinetic steady",
):
    require(fragment in static_kinetic_proposition,
            f"static/kinetic proposition missing: {fragment}")
static_kinetic_proof = normalize_ws(following_proof(
    main, static_kinetic_raw, "static necessity/kinetic sufficiency"))
for fragment in (
    "dynamic steady-state equation is exactly the LP balance row",
    "both the degradation term and admissible food input",
    "the realization equalities make the declared",
):
    require(fragment in static_kinetic_proof,
            f"static/kinetic proof missing balance argument: {fragment}")
for fragment in (
    "every food-input value restricted",
    "The baseline $(x^*,v(x^*),u^*)$",
    r"u^*\in\mathcal U_{\mathrm{food}}",
    r"\theta=x_{\mathrm{thresh}}",
    r"Assume $x_i^*>\theta$ for all",
    "intervention inputs must continue to",
    "exclude prohibited direct replacements",
):
    require(fragment in autopoiesis_definition,
            f"autopoiesis test missing: {fragment}")
require(r"\theta_i" not in autopoiesis_definition,
        "essential-component intervention thresholds share one theta")
for fragment in (
    "pass this finite-horizon operational screen",
    "The target endpoint in step~(iii) is a survival flag",
    "none is, by itself, a causal contrast or rescue",
    "including a continued-knockout control",
    "not biological autopoiesis",
):
    require(fragment in autopoiesis_definition,
            f"maintenance-screen scope missing: {fragment}")
require(r"\|x^R(T_R)-x^*\|" in autopoiesis_definition and
        "pre-restoration distance" in autopoiesis_definition,
        "screen records a terminal restoration endpoint and starting distance")
require("at least one such $t$" not in autopoiesis_definition,
        "screen cannot select an arbitrary transient return time")

recovery_proposition = normalize_ws(labeled_environment(
    main, "proposition", "prop:closure-viability"))
require("fixed-time terminal capture set" in recovery_proposition and
        r"\|y(T_R)-x^*\|\le\delta" in recovery_proposition,
        "screen restoration and capture proposition use a terminal reference endpoint")
require("for some $t\\in[0,T]$" not in recovery_proposition,
        "capture proposition does not restore the obsolete any-time condition")

closure_criteria = normalize_ws(labeled_environment(
    main, "definition", "def:closure-criteria"))
require("not counterfactual evidence" in closure_criteria and
        "not, by themselves, a biological autopoiesis verdict" in closure_criteria,
        "structural/steady-state closure is not a biological causal verdict")

causal_contrast = normalize_ws(labeled_environment(
    main, "definition", "def:autopoiesis-causal-contrast"))
for fragment in (
    r"u^*\in\mathcal U_{\mathrm{food}}",
    "dynamically realized steady state",
    r"x_i^*>\theta",
    "at kinetic-term level",
    "state which redundant routes remain active",
    "same constant $u^*$ and hold all other nonintervention controls at their predeclared baseline values in every arm",
    "no arm may supply a prohibited preassembled replacement",
    "Both start at $x^*$",
    "target-specific scalar readout",
    "larger values mean more of the declared target function",
    "$q_j(x)=x_j$",
    r"$\delta^{\mathrm{eff}}_j>0$",
    r"$\delta^{\mathrm{start}}_j>\delta^{\mathrm{tol}}_j\ge0$",
    r"$\delta^{\mathrm{gain}}_j>0$",
    r"L_j=\max_{0\le t\le T_K}",
    "terminal knockout deficit",
    "$x^R(s)$ re-enables exactly the declared repair terms",
    "$x^O(s)$ leaves them disabled",
    "both start at $x^K(T_K)$",
    r"\sup_{s\in W_R}d_R(s)",
    r"\inf_{s\in W_R}\bigl(d_O(s)-d_R(s)\bigr)",
    "continued-knockout counterfactual by a positive margin",
    "No threshold crossing is required",
    "finite set of unvalidated samples is not a continuous-time certificate",
    "does not establish a biological causal mechanism",
):
    require(fragment in causal_contrast,
            f"paired target-effect/rescue definition missing: {fragment}")
require(r"\min_{0\le s\le T_R}" not in causal_contrast,
        "rescue is not an arbitrary minimum over the restoration interval")
require("reset food" in causal_contrast and
        "unmatched external rescue" in causal_contrast,
        "paired arms forbid unmatched inputs, resets, or hidden rescue")

intervention_scope_remark = normalize_ws(delimited_block(
    main, r"\begin{remark}[What the intervention can and cannot identify]",
    r"\end{remark}", "intervention-scope remark"))
for fragment in (
    "is a survival flag",
    "The downstream drop-and-return conditions are prescribed trajectory patterns",
    "single return to a reference would not distinguish restoration from spontaneous return",
    "a nonzero terminal knockout deficit",
    "a continued-knockout control",
    "validated mapping from the pathway intervention and readout",
    "verified target engagement and off-target controls",
    "independent biological replication",
    "Whole-organism autopoiesis would additionally require independent evidence",
    "separate pathwise-viability result for all essential components",
    "does not establish this contrast",
):
    require(fragment in intervention_scope_remark,
            f"intervention-scope remark missing identifiability condition: {fragment}")

intervention_intro = normalize_ws(delimited_block(
    main, r"\subsection{Intervention-based maintenance screen and causal contrast}",
    r"\begin{definition}[Static flux-balance linear program]",
    "intervention-section introduction"))
require("input-matched sham, knockout, continued-knockout and restoration trajectories" in intervention_intro,
        "intervention introduction names every required matched trajectory")

phase3_target = normalize_ws(labeled_environment(
    main, "definition", "def:autopoiesis-phase3"))
require("contractibility itself is a topological property" in phase3_target and
        "does not establish a biological causal mechanism" in phase3_target,
        "Phase III path topology is not promoted to causal evidence")
network_scope = normalize_ws(delimited_block(
    main, r"\section{Operational Network Benchmarks of the Closure Test}",
    r"\subsection{A projected-dynamics bridge for the deposited simulator}",
    "network-benchmark scope"))
require("new paired criterion has not been run on these benchmark data" in network_scope and
        "matched sham, continued-knockout and restoration trajectories" in network_scope,
        "historical network outputs are not presented as the paired test")

causal_examples = normalize_ws(labeled_environment(
    main, "remark", "rem:closure-endpoint-no-drop"))
for fragment in (
    r"$x^*=2$",
    r"$\theta=1$",
    r"$T_K=(\log2)/2$",
    r"\dot x=2-x",
    r"\dot x=-x",
    r"$\sqrt2>1$",
    r"2-\sqrt2>1/2",
    r"x^R(s)=2-(2-\sqrt2)e^{-s}",
    r"x^O(s)=\sqrt2 e^{-s}",
    r"\delta^{\mathrm{gain}}_j=1",
    r"(2-\sqrt2)e^{-1}<\frac14",
    r"2(1-e^{-1})>1",
    "old minimum-over-the-whole-restoration-interval",
    r"$T_K=2\pi$",
    "returned exactly to $z^*$ before restoration",
    "nominated redundant kinetic term is identically zero on the tested state domain",
    "has zero realized flux",
    "the knockout loss and terminal deficit are zero",
):
    require(fragment in causal_examples,
            f"causal/threshold counterexample missing: {fragment}")
supplement = normalize_ws(SUPP.read_text())
require("A recoverable knockout that fails the target endpoint" in supplement and
        "not a proof that this abstract model is a biological autopoietic system" in supplement,
        "supplement retains the complementary false-negative example")

extended_residual = normalize_ws(labeled_environment(
    main, "definition", "def:extended-code-residual"))
algorithmic_remark = normalize_ws(delimited_block(
    main, r"\begin{remark}[Algorithmic distance and positive margins]",
    r"\end{remark}", "algorithmic-distance remark"))
for fragment in (
    r"a,b<+\infty",
    r"a=b=+\infty",
    r"\text{exactly one of }a,b\text{ is infinite}",
    r"\bar D_2(a,b)=\bar d_\infty(a,b)^2",
    "separate smoothing and positivity construction",
    "$C^2$ viability margin",
):
    require(fragment in extended_residual,
            f"extended residual definition missing: {fragment}")
for fragment in (
    "Only on this finite-valued domain",
    r"D_\phi(\distD(x),\distD(x_0))",
    "ordinary $D_\\phi$ expression is undefined",
    "only a Set-level scalar, not a smooth Bregman divergence",
    "neither is a strictly positive reference margin",
):
    require(fragment in algorithmic_remark,
            f"algorithmic-distance remark missing: {fragment}")

# The standalone TeX file is the exact inlining of main source inputs.
input_pattern = re.compile(r"(?m)^\\input\{([^}]+)\}\s*$")
def inline_input(match):
    name = match.group(1)
    body = (SRC / f"{name}.tex").read_text().rstrip("\n")
    return f"% ----- begin {name}.tex -----\n{body}\n% ----- end {name}.tex -----"
expanded = input_pattern.sub(inline_input, main)
require(standalone == expanded,
        "standalone source matches current main source and bridge inputs")

# Both body-only exports must be regenerated from their paired source files.
require(main_text == body_export(main),
        "main text export matches current main-source body")
require(standalone_text == body_export(standalone),
        "standalone text export matches current standalone body")
for text_name, text in (("main", main_text), ("standalone", standalone_text)):
    require(r"\label{def:static-flux-balance}" in text,
            f"{text_name} text export includes the static LP repair")
    require("ordinary $D_\\phi$ expression is undefined" in text,
            f"{text_name} text export includes the finite-domain residual")
    require("baseline $(x^*,v(x^*),u^*)$" in text and
            "exclude prohibited direct replacements" in text,
            f"{text_name} text export includes the kinetic/input scope")
require("This equality alone is not a sign conclusion." in standalone_text,
        "standalone text export includes finite-depth sign qualification")
sync_run = subprocess.run(
    [sys.executable, str(SYNC_EXPORTS), "--check"], cwd=ROOT,
    capture_output=True, text=True)
require(sync_run.returncode == 0,
        "export generator confirms all derived files are current: " +
        sync_run.stderr)

# Reproduction notes explicitly preserve the PDF/source distinction.
require("From `companion_v50_release/`" not in reproduction and
        "have **not** been rebuilt" in reproduction,
        "reproduction paths and current PDF/source caveat")
require("sync_exports_v50.py" in reproduction and
        "body-only" in reproduction,
        "documented export synchronization procedure")
require("reanalyze_precise_omics_v50.py --check" in reproduction and
        "does not establish biological autopoiesis" in reproduction,
        "documented, scoped existing-data omics replay")
require("do not demonstrate" in bio_evidence_report and
        "target-specific maintenance/rescue test" in bio_evidence_report and
        "No new experiment is proposed or required" in bio_evidence_report,
        "biological evidence report preserves causal scope and no-new-wet-lab constraint")
require("180/180/16" in reproduction and
        "no tex engine is available" in reproduction.lower(),
        "checked-in PDF counts are not represented as a current source build")
require("earlier tex build record" in environment.lower() and
        "179 pages each" in environment and
        "180/180/16" in environment and
        "no tex engine" in environment.lower(),
        "environment record distinguishes historical build and current PDFs")

# Compare the checked-in structural-audit JSON with a live rerun and enforce
# the main zero-defect fields without treating orphan/heuristic counts as proof.
audit_run = subprocess.run(
    [sys.executable, "structural_audit_v50.py"], cwd=SRC,
    check=True, capture_output=True, text=True)
audit_report = json.loads(AUDIT_JSON.read_text())
require(audit_report == json.loads(audit_run.stdout),
        "saved structural-audit output matches a fresh run")
for key in ("missing_refs", "wrong_type_refs", "theorem_like_without_proof",
            "cited_not_in_bib", "figures_missing"):
    require(audit_report[key] == [], f"structural audit {key} is empty")
audit_counts = (f"{audit_report['lines']:,} main-source lines, "
                f"{audit_report['labels']} labels, and "
                f"{audit_report['refs']} references")
require(audit_counts in environment and audit_counts in audit_integration_report,
        "environment and audit report record the current structural-audit counts")

# Keep abstract cap and all declared bridge inputs reproducible.
abstract_match = re.search(r"\\textbf\{Abstract\.\}(.*?)\\par", main, re.S)
require(abstract_match is not None, "abstract is present")
abstract = abstract_match.group(1)
require("allowing the empty set" in abstract,
        "abstract preserves the empty-set RAF case")
prose = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^]]*\])?(?:\{([^{}]*)\})?",
               r"\1", abstract)
prose = re.sub(r"[${}]", " ", prose)
words = re.findall(r"\b[\w’'–-]+\b", prose)
require(len(words) < 250, f"abstract has {len(words)} prose words")
for match in re.finditer(r"^\\input\{([^}]+)\}", main, re.M):
    require((SRC / f"{match.group(1)}.tex").is_file(),
            f"missing input {match.group(1)}.tex")

# Preserve the exact v49 tracking result used by the v50 scope statement.
track = json.loads(TRACK.read_text())
require(track["status"] == "PASS", "v49 tracking certificate")
require(track["tracked_difference_upper"] ==
        "-286696402177/1000000000000000", "tracked exact bound")
require(track["K_min"] == 5, "tracking gain threshold")

autopoiesis_replay = subprocess.run(
    [sys.executable, str(SRC / "verify_autopoiesis_contrast_v50.py")],
    cwd=ROOT, capture_output=True, text=True)
require(autopoiesis_replay.returncode == 0,
        "autopoiesis counterexample/margin replay: " + autopoiesis_replay.stderr)

bio_replay = subprocess.run(
    [sys.executable, str(BIO_EVIDENCE_REPLAY), "--check"], cwd=ROOT,
    capture_output=True, text=True)
require(bio_replay.returncode == 0,
        "existing-data omics replay matches saved outputs: " + bio_replay.stderr)
bio_results = json.loads(BIO_EVIDENCE_JSON.read_text())
require(bio_results["design"]["fixed_exploratory_matched_contrasts"] == 15 and
        len(bio_results["design"]["unique_target_genes"]) == 12 and
        bio_results["output_csv_rows"] == 1380 and
        len(bio_results["excluded_candidate_contrasts"]) == 3,
        "existing-data omics replay retains its recorded design and exclusions")
e27 = bio_results["archived_schmidt_proteome_summary_recheck"]
require(e27["schmidt_triplicate_protein_exhaustion"]["n"] == 366 and
        abs(e27["schmidt_triplicate_protein_exhaustion"]["pearson_r_replayed_from_archived_gene_csv"] + 0.082508770518) < 1e-12 and
        e27["m3d_transcript_same_protein_subset"]["n"] == 365 and
        e27["gse64021_transcript_same_protein_subset"]["n"] == 207,
        "archived E27 transcript/protein correlation summary is rechecked")

manifest_entries = check_manifest()
print(f"PASS v50 release identity and {len(words)}-word abstract")
print("PASS scoped finite-depth proof, static/kinetic balance, shared threshold, paired target-effect/control/rescue scope, and residual contracts")
print(autopoiesis_replay.stdout.rstrip())
print(bio_replay.stdout.rstrip())
print("PASS standalone TeX and both body-only text exports are synchronized")
print("PASS current structural audit: zero missing refs, wrong-type refs, uncited keys, missing figures, or unproved theorem-like environments")
print("PASS exact tracking certificate", track["tracked_difference_upper"])
print(f"PASS SHA-256 integrity manifest ({manifest_entries} records)")
