# Proposed decision record: binary semantic realization (v52)

**Status: PROPOSED_FOR_APPROVAL. No approver, timestamp, or
ratification is asserted.**

## Decision requested

Approve the **declared binary construction over the common observable**
`Z = [1/8, 7/8]` as a finite mathematical realization of the selected
semantic-cycle interfaces, with the contract amendments below. Approval
would authorize only that scoped construction and its stated exact
identities. It would not certify the full manuscript for release, extend
the construction to unrestricted native domains, or establish a
biological or experimental realization.

## Scope and non-decisions

- Realization: binary organizational-probability model on
  `Z = [1/8, 7/8]`.
- Unrestricted native-domain equivalence: **not claimed**.
- Biological identification: **not claimed**.
- Experimental validation: **not claimed**.
- Approval: **pending project-owner ratification and independent
  proof review**.
- A passing finite verifier is evidence for the checked fixtures and
  exact identities only; it is not a substitute for proof review or
  approval.

## Proposed choices and design rationale

The rationales below are reconstructed from the v52 source and explain
the scope of the proposed design. They are not a claim that a prior
formal alternatives review occurred.

| ID | Proposed construction | Rationale and explicit scope limit |
|---|---|---|
| DR-01 | Probability laws over two certified RAF closure alternatives | Gives the RAF interface a two-state carrier on `Z`; the identity map is only on the declared certified support. Pruning outside that support is tested separately. It does not identify the full reaction-set lattice with the other native domains. |
| DR-02 | Binary diagonal depolarizing quantum channel | Restricts the quantum component to commuting diagonal states and realizes the declared affine map `T_2(q)=1/4+q/2`. The full density-operator space and unrestricted quantum dynamics are outside scope. |
| DR-03 | Affine binary IFS with branch probabilities `1/3, 2/3` | Uses the mean as the shared observable, producing `T_3(q)=1/3+q/2` and an explicit branch-channel realization. It does not identify full IFS measures with the other carriers. |
| DR-04 | Continuous unitary swap symmetry | Realizes `T_4(q)=1-q` on the binary orbit and preserves the declared commuting observables. It is not a claim of equivalence between full quantum and RAF carriers. |
| DR-05 | Uniform-source binary BA with log-2 Hamming distortion | Supplies the explicit rational update `T_5` and posterior used by the cycle; the claimed derivative bound is checked separately. No general BA identification is asserted. |
| DR-06 | Synchronized channel-compatible WCIG | Synchronizes the incoming prior with the actual channel input so the Gibbs update equals the channel output and the Bayes inverse is well-typed. An independently chosen prior is excluded by the synchronization contract; the construction does not show that WCIG discovers an unknown channel. |
| DR-07 | Binary Fisher–Rao unit-frame section with geodesic transport | Uses the explicit section `sigma(q)=(q,sqrt(q(1-q)))` and transport on that section, not the full tangent bundle. The fixture's squared transport multiplier is `8/7`. |

The alternative of identifying all native domains is not adopted: the
source gives a finite-versus-uncountable carrier obstruction and a
manifold-versus-tangent-bundle dimension obstruction. The decision is
to make a realization on explicit subcarriers, not to claim those
obstructions disappear.

## Contract amendments

- Realized-subcarrier isomorphisms over a common observable replace
  any demand for full native-domain identification.
- Backward posterior witnesses are typed separately from observable
  pullbacks.
- The Fisher carrier is an explicit unit-frame section, not the full
  tangent bundle.
- Error values are tagged and propagated under composition.
- Residual priors are synchronized with the actual incoming law.

## Mathematical targets

- Composite Lipschitz bound: `1/8`.
- Unique fixed point with exact rational enclosure.
- Perturbation amplification bound: `8/7`.
- Exact nonidentity WCIG–Fisher fixture
  `1/4 -> 3/10 -> 2/5` with transport multiplier squared `8/7`.

## Verification traceability (not ratification)

The following checks are recorded as passing in the repository artifacts;
they establish only the listed finite checks.

| Scope | Check/artifact | What it checks | Limit |
|---|---|---|---|
| Cross-cutting package | `companion_v52_work/verify_release_v52.py` and `SHA256SUMS_v52.txt` | Synchronized exports, source/input identity, manifest paths and hashes, v51 preservation, and the included verification scripts | Does not certify the mathematical arguments or approve the record. |
| DR-01 | `semantic_realization/verify_native_interfaces.py` (`raf_checks`) | Empty fixed point, the declared closure, and pruning outside the realized support | Checks the supplied finite RAF fixture, not all RAF systems. |
| DR-02 | `verify_semantic_cycle.py`; `verify_semantic_cycle_checks.py` | Binary channel identities and exact Kraus completeness | Does not identify unrestricted quantum states. |
| DR-03 | `verify_native_interfaces.py` (`ifs_checks`) | Mean semiconjugacy and branch-channel identities at the listed rational test points | The theorem and complete contract still require proof review; finite samples alone are not a proof. |
| DR-04 | `verify_native_interfaces.py` (`noether_checks`) | The binary swap and the declared conserved observables | Applies to the stated two-dimensional fixture. |
| DR-05 | `verify_native_interfaces.py` (`ba_derivative_checks`) | The displayed derivative and endpoint bound | Applies to the declared binary BA update. |
| DR-06 | `verify_semantic_cycle.py` | Synchronized WCIG output, posterior identities, and error cases | Does not establish data-driven channel discovery. |
| DR-07 | `verify_semantic_cycle.py` and `verify_semantic_cycle_checks.py` | Fisher transport identities, fixture, fixed-point enclosure, and perturbation bound | Does not identify a full statistical tangent bundle. |
| Synthetic kinetic example | `C_kinetic_realization/verify_global_stability.py` | Symbolic Lyapunov and cyclic identities for the stated synthetic system | Separate from biological kinetics, experimental validation, and all-times viability. |

The release verifier passed on 2026-12-07 when run with
`PYTHONPATH=/tmp/v51deps`, which supplied SymPy 1.14.0 in this workspace.
A plain invocation under the default Python 3.11.2 environment fails
because `sympy` is not installed. The temporary dependency directory is
not a repository artifact; a pinned verification dependency declaration
and clean-environment run remain release tasks. The repository's
`V52_INTEGRATION_AUDIT.md` records an earlier PDFLaTeX/BibTeX build;
no TeX engine was available for a fresh build in the present review.

## Residual risks and release gates

- Independent proof review is pending; exact scripts check finite
  identities and fixtures, not every theorem hypothesis or inference.
- Project-owner approval is pending. Approval must be explicit and
  recorded against a frozen v52 source and manifest.
- No biological observation map, biological identification, or
  experimental validation is supplied by this realization.
- Unrestricted native-domain equivalence remains excluded by design.
- The clean-checkout verification environment is not yet declared
  reproducibly; specify and pin the dependencies, then rerun the release
  verifier from that environment.
- Before release, bind approval to the frozen source commit and
  `SHA256SUMS_v52.txt`; record the approver, UTC timestamp, review
  artifact/path, verifier command and environment, and any conditions.
  Regenerate the manifest after any decision-record edit. Record the
  manifest digest in release metadata external to the manifest itself,
  avoiding a self-referential hash.

## Required before any release claim

- Execution of all acceptance tests from a declared, reproducible
  environment and inspection of their outputs.
- Independent proof review.
- Project-owner ratification of the decision records.
- An immutable artifact manifest bound to the released source.
- A separate biological observation-map proposal before any
  biological identification claim.
