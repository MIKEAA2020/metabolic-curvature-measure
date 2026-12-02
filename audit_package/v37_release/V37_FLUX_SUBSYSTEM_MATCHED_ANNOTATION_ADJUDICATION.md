# Adjudication: matched regulon/iModulon annotations

## Decision

**Do not elevate individual regulon or iModulon contrasts to a finding or an adjusted-enrichment claim.** Retain the generated membership tables and counts as descriptive diagnostics only. The selected 19 pairs represent just 19/110 top-quartile genes; the comparison is post hoc, depends on coarse flux-bin choices, uses a modal-subsystem simplification, and does not control overlapping regulon/iModulon membership. No tests or confidence intervals were computed. This audit therefore does not resolve the original score-join/provenance gap or demonstrate annotation-specific effects independent of score, flux, subsystem, or shared gene regulation.

## What the 19-pair table says, descriptively

Among matched genes, regulon membership counts (top-quartile vs lower-score, both out of 19) include FNR 5 vs 2, Fur 3 vs 0, CRP 4 vs 2, and H-NS 2 vs 0. The iModulon counts include Leu/Ile 2 vs 8, CysB 0 vs 2, and ArcA-1 0 vs 1; the other five tested iModulons have zero members on both sides. These sparse and directionally mixed counts are not evidence of a stable enrichment pattern. They illustrate why selective interpretation would be misleading.

## Implementation

The manuscript only uses the CRP count as a numerical example attached to the common-support limitation and explicitly disclaims inference. Do not add claims about FNR, Fur, H-NS, Leu/Ile, or other individual sets unless a future analysis resolves the sample-size, common-support, dependence, and score-join provenance problems with a prespecified estimand and suitable uncertainty method. The CSV outputs and JSON audit preserve all 31 regulon and 8 iModulon comparisons.
