# Master revision plan for the v52 manuscript

## Purpose and editorial stance

This plan governs a new v52 manuscript prepared as a formal journal
submission. The v51 source remains unchanged. The revision is
expository and structural: it must make the mathematical claims,
methods, evidence, scope, and implications easier to verify without
weakening or inflating them.

The manuscript is not a project report, a technical diary, or an
implementation summary. Version history, audit responses, build
records, and repository mechanics belong in supplementary material
or the archival record, not in the main argument. The organizing
input is the five-step dependency rule of the Astra review, refined
by the useful parts of the other audits; none of those audits is
treated as mathematical or empirical evidence.

## Organizing principle

The revision follows the dependency order below. It is an exposition
rule, not a new theorem.

1. **Order.** State typed intervention relations and their ordered
   composition before making geometric claims.
2. **Transport.** Add reversibility, path reversal, and subdivision
   consistency as separate hypotheses, not as consequences of
   composition.
3. **Frames and walls.** Separate compatible frame changes from
   physical resets. Construct common frames only under the stated
   compatibility, coherence, and gluing hypotheses.
4. **Viability.** Treat trajectory-wide viability as a different
   quantifier from terminal feasibility and from endpoint readout
   separation.
5. **Transfer.** Permit a cross-domain conclusion only when an
   explicit relation, readout comparison, and transfer argument
   preserve the relevant structure.

## Claim and evidence policy

Every substantive statement in v52 must be locally identifiable as a
definition, assumption, proved result, exact construction, verified
certificate, numerical diagnostic, empirical observation, or
interpretation/analogy. In particular:

- state domains, codomains, admissibility, composition order, and
  quantifiers before the formula that uses them;
- distinguish sufficient conditions from necessary or sharp
  thresholds;
- do not infer a biological, causal, or semantic identification from
  a synthetic example, a shared fixed point, or shared vocabulary;
- label synthetic examples as synthetic and analogies as analogies;
- keep implementation history, audit responses, and repository status
  out of the main text;
- end each major unit with a short statement of what it establishes
  and what it does not establish.

## Landmark positioning and novelty calibration

The revision must position the manuscript against the primary
literature rather than presenting established machinery as new. The
following sources should be checked directly and cited where their
hypotheses and conclusions are used.

- **RAF theory.** Hordijk and Steel (2004, *J. Theor. Biol.* 227,
  451--461) establish the unique maximal RAF and a polynomial-time
  construction. The manuscript's filtered-colimit and
  terminal-coalgebra descriptions must be presented as
  reformulations/characterizations of that structure, not as a new
  RAF existence theorem.
- **Holonomy and curvature.** Ambrose and Singer (1953, *Trans. Amer.
  Math. Soc.* 75, 428--443) is the landmark source for the relation
  between connection curvature and holonomy in the smooth setting.
  It does not license identifying a finite noncommuting product,
  graph cycle defect, or reset with smooth curvature.
- **Stratifications.** Mather's 1970 notes on topological stability
  supply the control-data/isotopy background. Nocera and Volpe
  (2023, *Selecta Math. New Ser.* 29, 68) prove that Whitney
  stratifications admit conically smooth structures. The manuscript's
  common-frame result must be presented as a connection/coherence
  construction on top of that standard local conical input, not as a
  new proof of Whitney local triviality.
- **Viability theory.** Aubin's viability theory and the
  Aubin--Bayen--Saint-Pierre treatment of viability kernels and
  capture basins distinguish controlled invariance from individual
  trajectory bounds. The manuscript's margin estimates are not
  viability-kernel computations unless the separate invariance
  hypotheses are proved.
- **Information geometry.** Csiszár (1975, *Ann. Probab.* 3,
  146--158) supplies the classical existence and characterization
  theory for I-projections. The fixed-normal Bregman/transport
  equivalence should be presented as a specific identification within
  that established projection theory.
- **Categorical probability and optics.** Cho and Jacobs (2019,
  *Math. Struct. Comput. Sci.* 29, 938--971) give the standard
  string-diagram treatment of disintegration and Bayesian inversion.
  Clarke et al. (2024, *Compositionality* 6, 1--39) give mixed
  enriched profunctor optics. The manuscript's residual objects and
  decoders must be compared with those constructions; scalar
  invariants alone do not supply an optic or a Bayesian inverse.
- **Model provenance.** Monk et al. (2017, *Nat. Biotechnol.* 35,
  904--908) is the source for iML1515. It documents the model and its
  validation context, not the manuscript's intervention order,
  dynamic closure, or biological-autopoiesis claims.

## Audit material excluded from the revision

The revision must not import the following, whether from the
pedagogical audit, the mixed-agent audit, or later additions:

- biological or clinical examples presented as evidence, including
  glycolysis/ATP thresholds, drug-dose protocols, enzyme-curvature
  signs, or claims of metabolic rescue;
- the assertion that only three domains are necessary or that the
  remaining candidate arcs are artifacts;
- the superseded all-times threshold `K >= 13` as the current bound
  (it is only the simpler global-speed bound), or any necessity or
  sharpness claim for the K thresholds;
- an intermediate-violation example at `K = 5`, unless a trajectory
  is explicitly constructed and proved;
- the claim that a Legendre transform creates non-physical saddle
  points (it preserves convexity); the valid caveat is that duality
  need not preserve interventions, viability, or readouts;
- the claim that graph loops are automatically contractible, or any
  identification of graph cycle conventions with smooth holonomy
  without a separate argument;
- CLUTRR/StepGame numbers, transformer-architecture claims, remote
  synchronization precedents, or attention/rank claims used as
  evidence for this manuscript;
- the identification of the K thresholds with residual or attention
  certificates;
- hard-coded section or page references from the audits.

## Structural revision

### 1. Front matter and reader guide

Replace the long project-style plan with a concise reader guide that
uses the five dependency steps above and points to actual section
labels. State the claim/evidence conventions once, early. Introduce
a short glossary for transport, connection, gauge, holonomy,
monodromy, curvature, reset, viability, and feasibility.

### 2. Intervention relations before geometry

Begin the technical development with typed relations and ordered
composition. For relations, use the convention that the rightmost
intervention acts first and define
\[
 R_b\circ R_a=\{(x,z):\exists y\ ((x,y)\in R_a,\ (y,z)\in R_b)\}.
\]
Distinguish composable, partially composable, noncommuting, and
noncomparable interventions. Separate relational order dependence,
state-specific order dependence, observable order dependence, and
distributional order dependence.

Use the minimal example $A(x)=0$, $B(x)=x+1$: the composites differ,
but $A$ is noninvertible, so this is order dependence rather than
holonomy. This example is a counterexample to an implication, not
evidence for an application.

### 3. Transport, frames, and resets

Define reversibility and subdivision consistency independently and
state exact versus approximate versions. Include a reversible but
refinement-inconsistent example and a noninvertible but
subdivision-consistent example, with the hypotheses verified in the
text.

Use three categories rather than two:

| Category | Object changed | Invertibility | Observable consequence |
|---|---|---|---|
| Compatible frame change | Representation or local basis | Invertible by construction | None after correct conversion |
| Reversible physical transport | State carried between fibres | Invertible on its domain | Can change relative readouts while preserving information |
| Physical reset | State, memory, or admissible future | May be noninvertible | Can change reachable outcomes |

For a nonidentity idempotent reset, prove that it cannot be
represented faithfully by an invertible operator; do not infer
idempotence from the word "reset" alone. State the gauge rule
$T'(v\leftarrow u)=g_vT(v\leftarrow u)g_u^{-1}$ and its consequence
that loop products change by basepoint conjugation. Matrix entries
are not physical observables unless frame-fixed.

### 4. Holonomy, curvature, and common frames

Introduce loop transport only after the preceding structure is in
place. Distinguish a discrete loop defect, connection holonomy, and
infinitesimal curvature. Do not infer a smooth curvature tensor from
a finite nonidentity product.

State the convention for "flat" in each setting. In particular:

- noncommuting transports can be pure gauge and have trivial loop
  products;
- nontrivial global holonomy can coexist with vanishing local
  curvature;
- a graph connection's cycle convention must not be silently
  identified with the smooth restricted/full holonomy distinction.

Present the fixed-normal flatness theorem, the finite conical-star
frame theorem, the controlled-contraction extension, and the
locally conical/Whitney reduction as separate results with their
actual hypotheses. Keep physical resets and incompatible apex labels
as separate obstructions. Do not claim a curvature bound for
non-radial control data or noncompact groups without additional
proof.

### 5. Viability and endpoint claims

Present all-times and final-time results in separate theorem boxes
with a shared setup and a quantifier table. State explicitly:

- $K=kT$ is the tracking-rate/stage-duration parameter of the pinned
  construction, not a dimension, channel count, or intervention
  budget;
- the initial-condition class, intervention schedule, horizon,
  admissible policies, constraint set, and continuous-time meaning;
- the all-times statement is a sufficient condition, not a proved
  necessary or sharp threshold;
- the final-time statement is terminal feasibility and does not imply
  intermediate viability.

Use the current certified values: the all-times theorem holds at
$K\ge9$ with the exact reference-margin certificate and
$c_b\le0.7051$; the simpler global-speed bound gives $K\ge13$ without
the projection factor; the final-time sign transfer uses $K\ge5$.
The interval certificate sharpens the $K=9$ envelope without changing
the threshold. Do not add a $K=5$ intermediate-excursion example
unless one is actually constructed and proved.

### 6. Cross-domain claims

Organize comparisons around explicit mappings, not vocabulary. Each
comparison must state the states, interventions, composition law,
observable, constraints, and what is and is not preserved, and must
be labeled exact correspondence, extension under hypotheses, or
heuristic analogy.

The red-flag discussion should use only correct counterexamples:

- a unit or coordinate rescaling can change a numerical curvature
  scalar unless the metric and connection are transformed with it;
- two systems can share a fixed point while having different
  linearizations or connections;
- a Legendre transform preserves convexity and does not create
  saddles, but it need not preserve intervention relations,
  viability, or readouts.

No cross-domain claim inherits the K thresholds without a mapping
that preserves the meaning of $K$, the admissible policies, the
constraints, and the time quantifiers.

### 7. Implications and limits

Each major section should end with two short statements: the
established implication and the boundary of that implication. The
conclusion should summarize the proved order separation, transport
results, viability bounds, and their conditional scope. It should not
contain version history, audit narratives, or claims of biological
validation.

## Examples and counterexamples to include

The revision should include a small running example that is reused
for relations, transport, a loop, a frame change or reset, and a
viability test. Each step must add exactly one new hypothesis. In
addition:

- an invertible but refinement-inconsistent transport, for example a
  step-length-dependent rotation, to separate reversibility from
  subdivision consistency;
- a noninvertible subdivision-consistent projection semigroup, to
  show that subdivision consistency does not imply invertibility;
- a pure-gauge family with noncommuting matrices and trivial loop
  products;
- a nonidentity idempotent reset, with the invertibility obstruction
  proved;
- if a flat-but-nontrivial-holonomy example is included, use a
  correct standard example such as a flat $U(1)$ connection on a
  circle and distinguish contractible from noncontractible loops.

## Treatment of the seven domains

The word "seven" must remain disambiguated. The manuscript uses it
for the seven candidate semantic arcs (RAF, RPSI, IFS, Noether,
perturbation/Blahut--Arimoto, WCIG, and the $n=3$ Fisher--Rao arc),
for the selected synthetic adapter maps, and for the model checks
A--G. These are different objects. The five-step reader guide is a
bookkeeping aid; it is not a proof that only three domains are
necessary or that the other arcs are artifacts.

## Verification and acceptance criteria

Before v52 is considered complete:

1. Every use of "holonomy," "curvature," "reversible," "consistent,"
   "invariant," and "therefore" must be checked against its local
   hypotheses and composition convention.
2. The abstract and all inherited mathematical inputs must remain
   byte-identical to v51 unless a change is separately justified.
3. All section references must use labels; no hard-coded section or
   page numbers from the audits may appear.
4. No unsupported biological example, citation, empirical magnitude,
   or necessity/sharpness claim may be introduced.
5. All-times and final-time statements must retain their distinct
   quantifiers and the current certified values.
6. The source must build cleanly, exports must be synchronized, and
   the v52 manifest and verification checks must pass.
7. An independent proof review must confirm that the revision did
   not convert conditional statements into unconditional claims.
8. A citation audit must verify that landmark results are attributed
   to primary sources and that established projection, holonomy,
   viability, RAF, optics, and stratification results are not
   presented as new contributions of the manuscript.

## Deliverables

The v52 package will contain the revised manuscript, a supplement
with the claim ledger and glossary, synchronized readable exports,
and source/evidence verification records. The v51 package is not
overwritten.
