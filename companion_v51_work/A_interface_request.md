# A interface request for B-abstract (v51)

**Status:** contract proposal. Domain-derived choices are decision
records and require explicit approval. B-abstract is conditional on
this contract; it is not a semantic identification.

## 1. Purpose and scope

B needs a typed contract, not a completed semantic implementation.
This document specifies the minimum A artifacts that make a
conditional B development possible. Start with one arc (`O6`, WCIG)
and one composition (`O6` followed by `O7`); the other six signatures
are fixed as interfaces, with domain choices deferred to decision
records.

Deliverables are split:

- **B-abstract:** definitions, mocks/fixtures, conditional proofs, and
  acceptance tests over the contract below.
- **B-concrete:** the same statements instantiated with approved
  domain maps. It remains blocked until the artifacts in
  `B_concrete/MISSING_A_ARTIFACTS.md` pass the acceptance tests.

## 2. Common typing convention

Work over `Set` with the strict-feedback representative shape of
`rem:optic-strict`. An arc `i` consists of

```
(M_i, C_i) --(R_i, f_i, g_i)--> (M_{i+1}, C_{i+1})
f_i : M_i x R_i -> M_{i+1}
g_i : R_i x C_{i+1} -> C_i
```

Composition uses `R_{12}=R_1 x R_2`,
`f_12=f_2(f_1 x id)`, `g_12=g_1(id x g_2)`. A compatibility
identification is an explicit isomorphism `A_i = M_{i+1}`, not a
shared label.

## 3. Minimal residual schema

For each arc the contract must provide:

1. concrete sets `M_i`, `C_i`, `R_i`;
2. total functions `f_i`, `g_i` with the displayed domains/codomains;
3. a residual-use law: which parts of `R_i` the forward map reads and
   which parts the backward map reads;
4. a synchronization law, if any, between the forward state and the
   residual (for example `q_0=q`);
5. error semantics for every partiality or compatibility side
   condition;
6. unit and composition checks.

## 4. Seven typed interface signatures (contract targets)

The sets below are names for required artifacts, not assertions that
the named domain maps exist. Decision records DR-01--DR-07 choose
them.

| Arc | Forward carrier `M_i` | Backward carrier `C_i` | Residual `R_i` | Required maps |
|---|---|---|---|---|
| O1 RAF | `RAFState` | `RAFCode` | `RAFResidual` | `f1`: catalytic closure; `g1`: decoder |
| O2 RPSI | `DensityStates` | `QuantumEffects` | `PredictionEnsembles` | `f2`: CPTP predictive update; `g2`: posterior decoder |
| O3 IFS | `CompactMetricStates` | `BranchCodes` | `BranchData` | `f3`: contraction; `g3`: branch decoder |
| O4 Noether | `ConstraintStates` | `ConservedQuantities` | `SymmetryData` | `f4`: symmetry action; `g4`: conserved-quantity decoder |
| O5 perturbation/BA | `BA Priors Q` | `Effects` | `Costs x Perturbations` | `f5`: sector-preserving BA update; `g5`: posterior/history decoder |
| O6 WCIG | `Q_p^circ` | `StochasticKernels` (candidate) | `Q_p^circ x Scores` | `f6`: `Phi_W(q,ell)`; `g6`: decoder of §5 |
| O7 Fisher--Rao | `T Q_p^circ` | `T^* Q_p^circ` | `PathData` | `f7`: parallel transport; `g7`: dual pullback |

The compatibility identifications `A_i = M_{i+1}` are separate
obligations. In particular, the WCIG output prior and the Fisher--
Rao tangent base must be identified by an explicit map before O6 and
O7 can be composed semantically.

## 5. WCIG backward-decoder contract

Use the candidate forward update of `wcig_candidate_bridge.tex`:

```
Phi_W(q, ell) = argmin_{r in W} { KL(r||q) - sum_y r_y ell_y }.
```

The analytic existence result uses a compact worldview in the **closed**
fixed-sector simplex and continuously extends KL by `0 log 0 = 0`. A
semantic O6 carrier declared as the positive manifold `Q_p^circ` needs
an explicit output-positivity condition for the selected worldview and
inputs (satisfied by the full Gibbs update); otherwise the carrier must
be extended to the closed simplex. This typing decision is still open.

A decoder fixture must supply a finite source law `p_x`, a channel
`K(y|x)`, and a residual `(q0, ell)`. The required decoder is

```
b(x|y) = p_x K(y|x) / q^+_y,    q^+ = Phi_W(q0, ell).
```

**Laws.**

- **D1 (normalization):** `b(x|y) >= 0` and `sum_x b(x|y) = 1`.
- **D2 (Bayes identity):** `q^+_y b(x|y) = p_x K(y|x)`.
- **D3 (support):** `K(y|x)=0` implies `b(x|y)=0`.
- **D4 (output-law compatibility):**
  `q^+_y = sum_x p_x K(y|x)` for every `y`.
- **D5 (synchronization, selected mode):** the forward residual prior
  equals the forward state, `q0=q`; the unsynchronized mode must be
  explicitly selected if allowed.

**Error semantics.**

- D4 fails: return `ERROR_NORMALIZATION`; no decoder is defined.
- D5 is required and fails: return `ERROR_DESYNC`; no semantic
  feedback step is defined.
- A zero denominator with nonzero numerator: return
  `ERROR_ZERO_OUTPUT`; do not renormalize silently.
- Any other type mismatch: return `ERROR_TYPE`.

Errors are values of the contract, not exceptions that can be
ignored. B-abstract must propagate them through composition.

## 6. Compatibility laws and proof obligations

For each adjacent pair the contract must prove:

- **C1:** the identification `A_i = M_{i+1}` is an explicit
  isomorphism with inverse;
- **C2:** the composite residual action is the product action, with no
  hidden state;
- **C3:** backward composition uses the same residual element as the
  forward pass (the synchronization law);
- **C4:** sector/support restrictions are preserved;
- **C5:** error values are stable under composition (an error in a
  stage yields an error of the composite, not a fallback).

## 7. Semantic fixed-point equations

For a selected residual policy `r_i(state)` and the composite forward
map `F`, the semantic fixed-point equation is

```
x* = F(x*),     r_i* = r_i(x*) for every i,
```

with the backward orbit required to satisfy the decoder contract at
every step. B-abstract may prove conditional existence/uniqueness
(for example finite termination or a contraction on a complete metric
space). It may not identify `x*` with a biological or semantic state
without B-concrete.

## 8. Mocks and fixtures required by B

1. **Finite composition mock:** small sets and total maps for O1--O7
   with explicit compatibility isomorphisms, including a nontrivial
   residual product.
2. **WCIG Gibbs fixture:** two outcomes, one sector, uniform prior,
   identity channel, zero score: decoder is the identity posterior.
3. **Noisy-channel fixture:** two outcomes, `K = [[0.9,0.1],[0.1,0.9]]`,
   uniform source and prior, zero score: decoder equals `K` and
   satisfies D1--D4.
4. **Normalization-error fixture:** the same channel with a nonuniform
   Gibbs score chosen so D4 fails; the result must be
   `ERROR_NORMALIZATION`.
5. **Desynchronization fixture:** residual prior different from the
   forward state in synchronized mode; result must be `ERROR_DESYNC`.
6. **Fixed-point mock:** a finite contractive map on `{0,1,2,3}` with
   unique fixed point `0`, used only to test the conditional
   fixed-point theorem.

## 9. Acceptance tests

- **AT1:** all maps have the declared domains/codomains.
- **AT2:** strict-feedback composition and unit laws hold on the
  finite mock.
- **AT3:** WCIG Gibbs normalization and the Bayes identity hold.
- **AT4:** D4/D5 error values are returned exactly as specified.
- **AT5:** compatibility isomorphisms and their inverses are explicit
  and compose.
- **AT6:** the finite fixed-point mock has the expected unique fixed
  point; the general theorem is proved only under its stated
  hypotheses.
- **AT7:** the BA/Gibbs special case is a regression fixture.
- **AT8:** every B-abstract document states that semantic
  identification and B-concrete remain unproved.

## 10. Decision records requiring approval

| ID | Choice requiring approval |
|---|---|
| DR-01 | RAF state/code/residual sets and closure/decoder maps |
| DR-02 | Quantum predictive channel, effects, and posterior decoder |
| DR-03 | IFS state metric, branch codes, and contraction data |
| DR-04 | Noether symmetry action and conserved-quantity decoder |
| DR-05 | BA source law, costs, sectors, and perturbation semantics |
| DR-06 | WCIG worldview `W`, score meaning, channel, source law, and synchronization mode |
| DR-07 | Fisher--Rao path data and the policy-connection identification |

Until a decision record is approved, B-abstract uses only the finite
mocks above and labels all domain-derived choices as assumptions.
