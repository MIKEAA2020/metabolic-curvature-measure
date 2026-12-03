# Seven-stage integration audit — pass 49

## Executive decision

The seven-domain loop is **not constructed**. The recent results do support a mathematically composable, selected forward subchain from the existing projected channel through a sector repair, measurement and a finite block rate–distortion update. They do not establish the intended domain semantics, a coherent backward feedback loop, or a closed seven-stage endo-optic. This pass makes that distinction explicit in the main manuscript and reconciles a previously implicit incompatibility between two of the selected models.

## Source check and scope

I inspected the current main manuscript, illustrative supplement, the reports and constructions from passes 34–48, and the retained earlier companion versions. I also checked the historical GitHub `download/companion_categorical_v10.tex`: it lists WCIG as a named update with decoder and Fisher metric, and Fisher transport as a named arc, but does not supply their typed maps there. The same passage says carrier compatibility holds by construction; the actual named interface maps are not specified in that construction. The old claim that self-reference requires a quantum lift is not justified by self-reference alone, and the current manuscript already corrects it.

The connected Dropbox was searched for `WCIG`, `worldview`, `RPSI` and `companion categorical`, plus filename searches for `companion`, `metabolic` and `fisher`; those targeted searches returned no matches. This is not an exhaustive search of every file or archive, and it does not establish that no relevant source exists there. No unrelated Dropbox content was used in the argument.

## Dependency ledger

| Stage / transition | What is established | What remains necessary |
|---|---|---|
| RAF | Finite pruning D, fixed labels and an exact basis-event quantum interface; the interface encodes reaction-subset labels. | A domain-derived state/decoder interface and physical meaning; the selected pruning convention is not automatically every RAF closure implementation. |
| RAF → predictor | Exact classical/quantum event compatibility is classified. | Identify an actual predictive quantum operation and prove that it satisfies the relevant event condition. The projected depolarizing channel can fail it. |
| Predictor → IFS | For the **specified** projected depolarizing model, any finite POVM gives a commuting state/effect square and a one-map affine IFS. | A predictive ensemble, POVM, posterior and, for a multi-branch IFS, a branch mechanism. The one-map attractor is a singleton. |
| IFS → Noether | Strict contraction and nonconstant continuous exact conservation conflict under an explicit intertwiner. Selected sectorwise contracting models preserve a charge. | A map from these selected state spaces to the manuscript's mechanical tangent bundle, and an identification of its quantum charge with the actual Noether momentum. |
| Noether → perturbation / BA | A sector-preserving CPTP repair, refined measurement and finite block BA model can be linked by selected data. | Physical costs, source, sector rule and a proved dynamical comparison to the mechanical flow. The projected and sector-preserving channels do not generally coincide. |
| BA backward feedback | A one-step state-carrying effect adapter is typed, retaining the prior used for its stochastic pullback. | An explicit rule aligning that stored prior with the independently updated forward prior over repeated composition, plus the claimed posterior decoder. |
| WCIG | The construction gives the intended name and labels only. | An actual state space, worldview constraints, information-gain objective/update, and forward/backward maps. |
| Fisher–Rao transport | Conditional Fisher geometry, connection and transport results exist independently. | A typed map from the WCIG output to a specific geometric state and loop, with its decoder and a closing map to the RAF interface. |

The categorical coend and higher-feedback results supply a framework in which suitably typed data can compose; they do not manufacture the missing data.

## Cross-interface incompatibility: exact and sharp

For sector projections Π_i of ranks k_i in a supported k-dimensional space, put `r_i=k_i/k`. The projected depolarizing channel changes sector weights from p to `mu p+(1−mu)r`. A charge-sector-preserving channel instead returns p unchanged.

The manuscript now proves that the **best possible worst-case trace-distance approximation** to that projected channel by any CPTP channel preserving all sector probabilities is exactly

`(1−mu)(1−min_i r_i)`.

The earlier sector-reset construction, using `q=mu` and maximally mixed reset states within sectors, attains the lower bound pointwise: its distance from the projected channel on an input of sector law p is `(1−mu) TV(p,r)`. The two channels agree on the fixed sector-weight fiber p=r, but not on all states when there are multiple sectors. This sharp comparison establishes what must be changed or restricted rather than quietly identifying the two repairs.

## What actually composes

With a nonzero sector-refined POVM, maximally mixed sector reset states and chosen finite costs, the following selected maps are well defined in sequence:

`rho → projected channel → sector-preserving reset → measurement p → BA seed (p,p) → BA iterates`.

The projected channel first changes the sector law to `mu p_input+(1−mu)r`; the subsequent sector repair and BA iteration preserve that **post-projection** law. Positivity of the relevant measurement probabilities is proved, and the BA source remains fixed while its reproduction prior evolves. This is a genuine forward composition under selected assumptions, not a demonstration that every intended arc occurs in it. In particular, it does not derive a mechanical Noether flow or the proposed WCIG and Fisher stages.

## Manuscript consolidation

The main text now includes a compact dependency map near the seven-stage proposal and the sharp comparison above. Passes 46–48's selected quantum/IFS/sector/BA results were regrouped into adjacent interface subsections **after** the projected model and its time-scaling/feedback analysis, restoring the earlier model's local continuity. General theorems remain in the main text; the explicitly chosen Cantor-IFS illustration remains in the supplement. No earlier mathematical claims or historical anchors were deleted merely to reduce length.

## Verification

`checks/seven_interface_integration_pass49.py` checks the exact pointwise discrepancy on 100 density matrices, sharp attainment in the smallest sector, the chosen forward chain, and an example in which the BA backward effect changes when its prior changes. The sixteen checks from passes 34–49 were rerun successfully (`integrated_regression_pass49.txt`). A trailing Git source-inspection command was initially run from a non-Git directory and failed; it was then run successfully from the repository and did not affect the completed checks.

The main PDF rebuilt at 123 pages and the unchanged supplement is 15 pages. Searched logs contain no undefined references/citations, duplicate labels, overfull boxes or oversized floats. The structural audit retains all 37 historical anchors and referenced figures. These checks do not establish biological, predictive or geometric semantics.

## Immediate priority

Do not add a nominal WCIG or Fisher stage merely to complete a chain. Obtain or define the actual worldview constraint and update, and the actual geometric state/loop interface; then test a typed composition and backward alignment. If those sources cannot be supplied, leave the ambitious full claim as an explicit research program and finish the manuscript around the established conditional results.
