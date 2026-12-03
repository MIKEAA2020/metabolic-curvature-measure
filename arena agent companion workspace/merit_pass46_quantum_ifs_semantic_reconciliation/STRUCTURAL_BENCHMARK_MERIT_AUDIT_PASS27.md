# Structural benchmark source audit — pass 27

## Verdict

The historical E14 table's counts are reproducible, but the previous manuscript language went beyond what the implementation establishes. The source's second arm is a restricted membership proxy, not a demonstrated largest chemical organization with a meaningful active self-maintenance certificate. This is a substantive correction, not merely a difference in interpretation.

## Evidence and adjudication

1. **Zero-flux witness.** The source tests `S v >= 0`, `v >= 0` with a zero objective and no requirement for nonzero flux or production. Whenever the selected reaction list is nonempty, `v=0` is feasible for any stoichiometric matrix. A one-reaction depletion example in the check confirms that this LP succeeds at zero. Thus the solver's success does not establish nonzero production or an active self-maintaining flux. This observation does not decide which formal self-maintenance definition is appropriate for every version of chemical organization theory.
2. **Restricted domain counted as negative.** All 50 deposited rows were matched against the 28 distinct identifiers declared in the source. The COT-proxy membership column agrees exactly with list membership. Of 40 records outside that list, 19 carry historical positive dynamical flags and 21 negative flags. Calling the 19 positive cases misses by a structural method confuses an outside-domain status with an evaluated negative result. For the ten in-list rows, the proxy is positive for all: nine dynamic-positive and one dynamic-negative.
3. **The table counts are correct under its coding.** The network-expansion proxy is negative for all 50; agreement with the historical dynamical labels is 22/50 = 0.440. The COT-proxy cross-tab is 9 both positive, 19 dynamic-only positive, 1 proxy-only positive, 21 both negative, yielding 30/50 = 0.600 only with the outside-domain-as-negative convention. Neither agreement measures causal classification accuracy without a valid reference.
4. **Direction handling.** The archived expansion iterates in the stoichiometry's written direction, without inspecting individual bounds or adding reverse directions. Its reported 18-to-45 expansion is an output of that implementation, not automatically a bound-aware reversible-network scope.

The manuscript now presents the table as a historical proxy comparison, explains these limitations at the benchmark and propagates the correction to its interpretation. It does not claim all structural methods fail or that the reported dynamical flags are wrong. A faithful comparison requires a specified common domain, justified reaction directionality, an appropriate nontriviality condition when needed, and independently validated labels.

## Reproducibility and limits

`checks/structural_benchmark_pass27.py` uses copied repository artifacts in `evidence/structural_pass27/` (source last changed at commit `e24d0e43e8d5249650f559aab95fcacb7f08306a`). SHA-256: source `6640e23e9e03b109fe8f5ebe2a9b7360d87c4196e9cac952968c905e1d6bae78`; CSV `12fc4458a1e3348809536ee9e67267d234353ecc690f106c451afa5bb894f03d`. This is a source-and-derived-table audit, not a fresh iJO1366 simulation or an independent causal validation.

The main manuscript rebuilt in two LaTeX passes (99 pages; unchanged supplement 15). Searched final logs show no unresolved references/citations, duplicate labels, overfull boxes, or oversized floats. The structural audit retains all 37 historical anchors and no missing referenced figures. Whole-manuscript and full empirical audits remain unfinished.
