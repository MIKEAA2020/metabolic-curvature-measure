# v52 integration note

## Scope

v52 is a pedagogical and claim-discipline revision of v51. The v51
source is unchanged. Inherited mathematical inputs and historical
evidence artifacts are preserved byte-for-byte; the new main-source
inputs are `pedagogical_guide_v52.tex`, `crossdomain_redflags_v52.tex`,
`semantic_realization_v52.tex`, and
`universal_semantic_identification_v52.tex`.

The v52 abstract intentionally differs from v51 in one respect: it
records the proof-status correction for the higher-categorical
claims. The Set-level/cartesian normal form and finite feedback
results remain proved; the general monoidal homotopy-coend target and
the selected higher-feedback assembly are stated as conjectures, with
the representative-level identities retained as proof sketches.

## Additions

- A dependency-ordered reader guide: intervention relations, transport,
  frames/resets, viability quantifiers, and cross-domain transfer.
- A clarification of the three uses of “seven,” with the candidate
  arcs named correctly and no reduction claim.
- A frame/transport/reset distinction and a viability-quantifier
  table. The all-times statement uses `K >= 9` with the conservation-
  law projection and exact reference margin; `K >= 13` is retained as
  the simpler global-speed bound. Final-time tracking remains
  `K >= 5`. All thresholds are sufficient, not necessary or sharp.
- Cross-domain red flags with corrected examples: coordinate/unit
  changes, shared fixed points, and Legendre duality. No biological
  or curvature claim is inferred from these examples.
- A claim-ledger and glossary supplement, together with extended
  counterexamples. The main text keeps the minimal examples needed
  for the argument and cites the supplementary file.
- A minimal running example and counterexamples in the supplement,
  separating order, reversibility, subdivision consistency, frame
  changes, resets, discrete loop defects, and flat nontrivial
  holonomy.
- An ``Established results and open problems'' table using the
  journal-facing distinction between proved results and open problems
  or future work.
- Primary-source biological examples with explicit scope limits:
  E. coli RAF structure, lactose-network hysteresis, diauxie, and
  sequence-dependent antibiotic response. These illustrate particular
  structures and do not validate the manuscript's geometric,
  dynamical-closure, or biological-autopoiesis claims.
- Visible claim-architecture repairs: the all-times/final-time
  thresholds are stated with their hypotheses in the Conclusion;
  general common-frame descent is distinguished from the proved
  restricted frame constructions; the KKT horizontal space is
  identified explicitly; the Noether section is titled as a
  Hessian-metric result; response-graph curvature is distinguished
  from transport curvature; and the Keio F1 value is corrected to
  0.7765 with sampled-axis wording.
- A concrete binary semantic realization over a common observable,
  with exact channel/Gibbs/Fisher identities, a contractive
  seven-stage cycle (`gain = 1/8`), a unique exactly enclosed fixed
  point, and a perturbation bound (`8 epsilon/7`). The realization
  does not identify unrestricted native domains, biological states,
  or experimental observables. Its decision record is proposed, not
  approved.
- A universal-realization theorem: compatible realized subcarriers
  form a limit with a universal property, dynamics and witnesses
  descend when compatible, and full native identification remains
  obstructed by cardinality/dimension. Biological identification is
  separated as an observation-map injectivity condition.
- Native-interface checks for RAF pruning outside the realized
  support, IFS mean semiconjugacy and branch channels, unitary
  swap/conservation, and the BA derivative bound.
- A global Lyapunov/synchronization theorem for the existing
  synthetic kinetic network. This strengthens the synthetic example
  only; it does not supply biological kinetics or all-times threshold
  viability.
- An observation-map identifiability criterion and an F0--F6 evidence
  hierarchy that separates mathematical realization from biological
  identification and validation.

The five new biological citations were checked against PubMed or
publisher records (titles, authors, journal, year, and DOI).

## Verification

The v52 checker verifies that:

- v51 remains unchanged and passes its own release checker;
- v52 preserves the v51/v50 abstract and every inherited input;
- the only new main-source inputs are the guide and red-flag file;
- version identifiers, bibliography, and synchronized exports are
  consistent;
- the v52 manifest covers the source, supplement, plan, and checker.
- the higher-categorical claims are labelled as conjectures, with the
  proved Set-level/cartesian results retained and the abstract
  updated accordingly.

Verification dependencies are pinned in
`companion_v52_work/requirements-verify.txt` (`sympy==1.14.0`).
`verify_release_v52.sh`, or a direct
`python3 companion_v52_work/verify_release_v52.py`, creates/reuses the
project `.venv` and re-executes inside it; no manual `PYTHONPATH` is
required. The verifier was run with that environment and passed.

The main manuscript and supplement were built with pdfLaTeX/BibTeX
in this workspace. The main build has 200 pages and the supplement
has 5 pages; no undefined references or citations remain. PDFs and
LaTeX build artifacts are not included in the manifest.

## Scope limits

No new biological experiments were performed. The biological examples
are cited illustrations with explicit boundaries, not independent
validation of the manuscript's framework. The all-times result remains
conditional on the pinned selector class, exact leaf cover, accepted
v49 displacement bounds, and constrained-tracking hypotheses.
