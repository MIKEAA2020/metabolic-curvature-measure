# B-concrete: exact missing A artifacts and acceptance tests

B-concrete is blocked until every artifact below exists, is approved
where a decision record applies, and passes its acceptance test.
B-abstract does not satisfy any of these requirements.

## Artifact checklist

| ID | Required A artifact | Acceptance test |
|---|---|---|
| A-01 | `RAFState`, `RAFCode`, `RAFResidual` sets and total maps `f1`, `g1` | AT1 typing; AT2 composition; AT5 compatibility `A1=M2` |
| A-02 | `DensityStates`, `QuantumEffects`, `PredictionEnsembles`; CPTP `f2` and posterior `g2` | AT1; complete positivity/trace preservation; AT2; decoder laws |
| A-03 | `CompactMetricStates`, metric/contraction data, `BranchCodes`, `BranchData`, `f3`, `g3` | AT1; contraction constant `<1`; branch decoder normalization; AT2 |
| A-04 | `ConstraintStates`, `ConservedQuantities`, `SymmetryData`, `f4`, `g4` | AT1; symmetry-action and conservation laws; AT2 |
| A-05 | BA source law, costs, sector partition, perturbation semantics, `f5`, `g5` | AT1; sector preservation; posterior/history identities; AT7 regression |
| A-06 | WCIG worldview `W`, score meaning, channel, source law, synchronization mode, residual maps | AT1--AT4, including D1--D5 and the Gibbs/error fixtures |
| A-07 | Fisher--Rao path data, transport and dual pullback, policy-connection identification | AT1; isometry/dual laws; AT5 `A6=M7`; AT2 |
| A-08 | Composite O6--O7 fixture with explicit compatibility isomorphism and synchronized residual | AT2, AT5, AT8; composite decoder normalization |
| A-09 | Fixed-point hypotheses: complete metric/contraction or finite ranking, plus semantic identification proof | AT6; independent proof review |

## Decision records

DR-01--DR-07 in `A_interface_request.md` must be marked **approved**
with the chosen sets/maps, not merely have the table filled in. Any
change to a decision record invalidates the affected B-concrete
proofs until they are rerun.

## Acceptance-test commands

- B-abstract regression (must remain passing):
  `python3 companion_v51_work/B_abstract/contract_mocks.py`
- Each A artifact must ship a corresponding machine-checkable test
  (or exact-rational certificate) named in its row above. A document
  that only names a set or map is not an implementation.
- The O6--O7 composite must pass AT2/AT5/AT8 with the actual approved
  maps, not the finite mock.

## Definition of done for B-concrete

1. All A-01--A-09 artifacts are present and approved.
2. The WCIG decoder passes normalization, Bayes, support, and error
   tests on approved fixtures.
3. Adjacent compatibility isomorphisms and their inverses are explicit
   and compose.
4. The composite fixed-point statement is proved under its actual
   hypotheses, and the semantic identification is separately proved.
5. Independent proof review finds no unsupported semantic or
   biological claim.
