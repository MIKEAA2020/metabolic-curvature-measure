# Repository scan and deep-web findings for the v24 revision plan

**Initial scan scope (before the follow-up work below).** I scanned the accessible workspace and the public GitHub repository `MIKEAA2020/metabolic-curvature-measure`; checked the key E24/E25/E27 scripts and deposited outputs, data manifests, M4c artifacts, LP engine and number-audit source; and searched external data records and relevant literature. At that initial stage, I had not edited v24 or independently rerun the reported analyses. Since then, v24 remains unchanged; a separate v25 draft has been created and several locked-score reanalyses, processed-source reconstructions, dependence sensitivities, and targeted math checks have been executed. Their details are below and in `revision_execution_plan.md`.  
**Remote revision inspected:** repository `HEAD` `9085e1c57ce50915765e42c989642e3331471c5c` (Dec. 1, 2026). The v24 draft remains outside that remote tree; the tracked main submission there is still named v22.

## Bottom line: do I need more data?

**No new user-supplied data are needed to continue the adjudication or to do the first high-value reanalyses.** The remote repository already contains the iJO1366/iML1515 models, LP engine, E24/V5/V6 per-gene outputs, GSE64021 processed tables, Schmidt processed protein tables, E25/E27 result artifacts, and M4c event/smoothing outputs. The central next empirical check—rerunning the existing E25 and E27 response comparisons using the *locked `κ^μ` score*, rather than the older `κ_V` predictor—can be done by joining existing per-gene files, then independently regenerated from models/scripts if needed.

There is one reproducibility dependency for a full raw-data rebuild: the 117 MB M3D expression matrix is intentionally not committed. The repo manifest gives its download URL and SHA-256, so this is a repository dependency rather than data the user must supply. If that source download is unavailable, the existing processed outcomes/artifacts can still support a limited reanalysis, but not a clean raw-M3D reproduction.

## Highest-impact discovery: E25/E27 results are not currently results for the v24 `κ^μ` predictor

This is more consequential than the earlier plan captured.

1. **E25 platform/class battery.** `scripts/novelty_v18_e25_platform_class.py` states that it loads the E22 `kappa_V_max` values unchanged. Its outputs include the reported array-switch MAX result (`r≈0.196`, n=433) and the GSE64021 carbon-starvation MAX result (`r≈0.191`, n=241). Those are results for the **older E22 `κ_V` predictor**, not the E24 pathwise `κ^μ` score.
2. **E27 Schmidt protein battery.** `scripts/novelty_v20_e27_schmidt_replication.py` likewise says it takes `kappa_V` from the E22 artifact unchanged. The reported protein result (`r≈−0.083`, n=366) and its row-wise bootstrap interval (`[−0.188, +0.033]`) therefore concern **E22 `κ_V`**, not `κ^μ`.
3. **The high rank agreement does not bridge this gap.** The V5 artifact distinguishes the comparisons: `κ^μ` versus the plain-FBA E22 `κ_V` has Spearman `ρ≈0.932`; `κ^μ` versus the engine-matched *lexicographic squared-displacement* comparator has `ρ≈0.999977`. E25/E27 use the former E22 artifact, not the engine-matched comparator. Thus the v24 wording that effectively attaches the E25/E27 outcomes to `κ^μ` via `ρ≈0.99998` is not supported by those scripts/artifacts.
4. **Decision for the revision plan:** rerun E25 and E27 with the locked `κ^μ` values on the identical gene sets and outcomes—or explicitly relabel those findings as older-metric sensitivity analyses. Until then, do not use the GSE64021 positive cell to claim platform-independence of `κ^μ`, or the Schmidt null to claim a protein-layer null for `κ^μ`.

This is directly checkable in the public source: [E25 script](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/main/scripts/novelty_v18_e25_platform_class.py), [E27 script](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/main/scripts/novelty_v20_e27_schmidt_replication.py), [E24 recalibration artifact](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/main/download/deepseek_bridge/v5_e24_recalibration.json), and [V6 locked-score artifact](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/main/download/deepseek_bridge/v6_layer_decision.json).

### What the existing `κ^μ` PRECISE result actually says

The separate `precise_arm_kappamu` output does use the locked pathwise score. It reports a near-zero ten-condition PRECISE maximum aggregate (`r=−0.044`, n=424; row-bootstrap CI `[−0.134,+0.049]`), while individual PRECISE carbon contrasts vary (some positive, galactose negative/near-zero). M3D carbon-switch MAX is positive (`r≈+0.206`). This supports **heterogeneity/context sensitivity in these chosen response summaries**, not a clean platform-only contrast and not an independent matched replication. The correct next step is a consistent arm table, not choosing whichever older/newer metric gives the preferred conclusion.

The M3D matrix also reports a useful row-bootstrap interval for the primary V5 association (`r=0.3954`, interval `[0.3199,0.4677]`), but that bootstrap resamples genes as independent rows. It is not dependence-aware inference and should be labeled accordingly.

## Repository contents and what they can support

### Available in the remote repository

- `scripts/lp_engine.py`, `scripts/e24_measure_kappa.py`, `scripts/precise_arm_kappamu.py`, `scripts/m4c_regime_dial.py`, E25/E27 analysis scripts, data manifests, and the numeric-audit scripts.
- Both BiGG model files (iJO1366 and iML1515); GSE64021 processed expression/proteomics tables and a README; Schmidt supplementary tables S6/S7/S8 mappings/results; V5/V6 and E25/E27 per-gene artifacts; M4c event census and scale-dial artifacts.
- The M4c record itself says the measured smoothing crossover is computed from the **exact convolution of the finite measured event measure**. Its fixed-node Gauss–Hermite approximation cannot resolve below its translated-kink spacing, and the artifact documents this limitation. This is a numerical regularization result, not evidence that living-cell population noise implements the Gaussian mollifier.

### Not available as a direct clean rebuild from the checked-out repo

- The full M3D normalized expression matrix (117 MB) is deliberately omitted; the README gives a retrieval URL and checksum.
- The v24 draft and its new path-event decomposition are in the shared workspace but absent from remote `HEAD`.
- Some scripts use the author’s absolute `/home/z/my-project` paths, so they are not immediately portable from a fresh clone. A fresh-run gate should make the root configurable and record environment/package versions.

### Do not count these as resolving the FBA baseline concern

The repository contains `novelty_kappa_v_baselines*` experiments, including a “real Network K” battery. That is a separate dynamical/synthetic-network viability-margin exercise using `κ_V` and its own outcome, not a comparison of the v24 E. coli FBA pathwise score against graph centrality, active flux, flux-change burden, GPR complexity, growth response, or regulon membership. It may be relevant to the separate geometry project, but it does not satisfy the v24 predictor-incrementality test.

## Deep-web findings relevant to the plan

### GSE64021 and its linked protein data

- The GEO series is titled “Antisense transcription and its roles in response to environmental changes in *E. coli* K12.” Its carbon-starvation arm compares MOPS without glucose with MOPS glucose controls over 1, 2, 4, and 6 hours. The study’s description says replicate cultures were pooled at sampling; this is not the same as having three independent measurements per gene/time point. The GEO page currently has no linked citation; the associated 2023 preprint reports the GEO records and its mass-spectrometry accession [GSE64021 study/preprint](https://www.biorxiv.org/content/10.1101/2023.03.23.533988v1) and [GEO series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE64021).
- Proteomics is deposited as **PXD001640**, DOI **10.6019/PXD001640**, according to the study record [source](https://www.biorxiv.org/content/10.1101/2023.03.23.533988v1). Use that accession and a study-specific citation rather than citing the general GEO database-update paper as if it were the experiment paper. The PRIDE record is [PXD001640](https://www.ebi.ac.uk/pride/archive/projects/PXD001640).
- The repository’s own GSE README documents that the samples include M-C/MOPS starvation/control time points, that paired-end MC files are resequencing of existing 1h/2h libraries, and that the processing files contain gene-level RNA and peptide fields. Treat paired-end resequencing as a sensitivity/data-processing detail, not another biological replicate.

### Schmidt et al. protein data

The Schmidt condition-dependent *E. coli* proteome is a real independent proteomics resource: the article is *Nature Biotechnology* 34 (2016), DOI **10.1038/nbt.3418**, and the PRIDE dataset is **PXD000498**, DOI **10.6019/PXD000498** [ProteomeXchange record](https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD000498), [article record](https://research.rug.nl/en/publications/the-quantitative-and-condition-dependent-escherichia-coli-proteom/). The repository uses processed supplementary Table S8 (BW25113, biological triplicates) and includes the mapping table. Its existing cross-gene interval is useful descriptively but is not an equivalence test or a cluster-aware interval—and, as above, it was computed for old `κ_V`, so rerun against `κ^μ` before assigning it to v24.

### Potential matched mechanistic follow-up—not a substitute for validation

Lempp et al. 2019 used a glucose growth → carbon starvation → glucose refeeding time course with transcriptomics and 123 metabolites; it generated and experimentally checked some metabolite–TF hypotheses. This is potentially useful for a predeclared metabolite/TF follow-up, but it is not automatically an independent gene-level replication of the v24 predictor, and its experimental design must be checked before calling it an independent cohort [Nature Communications article, DOI 10.1038/s41467-019-12474-1](https://www.nature.com/articles/s41467-019-12474-1).

### Related graph curvature and centrality

There is prior work applying Forman/graph curvature to metabolic networks and comparing it with betweenness/degree; this supports the audit’s recommendation to distinguish the objects explicitly, not to identify them. For example, the Leishmania metabolic-network study reports Forman/Ricci-type graph measures and centrality comparisons [DOI 10.3389/fbioe.2019.00336](https://www.frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2019.00336/full). The proper v24 comparison is predictive incrementality on the E. coli gene panel, not a claim that the distributional Hessian is a graph curvature.

## Revised data/revision sequence implied by the scan

1. **Correct metric provenance first:** produce one locked gene-level `κ^μ` table, with the same ID mapping, panel, and outcome for E24/E25/E27. Keep old E22 `κ_V` arms explicitly labeled as historical comparator results.
2. **Recompute transfer and protein checks:** first use existing E25 and Schmidt outputs/outcome tables; then rerun the source scripts with current paths and versions. Report full per-condition arms, not only a max-selected aggregate. For the protein correlation, preserve the old row-bootstrap CI as historical only; calculate the `κ^μ` estimate and an appropriately qualified interval.
3. **Separate response-pool limits:** GSE64021’s pooled replicate design and the max-over-times response construction limit replicate-level inference. Use it as a cross-gene transfer/sensitivity arm, not as three independent biological replicates.
4. **Run the event-decomposition test:** use the new v24 event decomposition on the actual E24 trajectory; report map-only, path-corner-only and total reaction scores, then gene aggregation, and test whether the primary association survives removing the path-corner term.
5. **Only then make platform/class and protein-layer statements.** If results change, update the claims; if they hold, the manuscript’s central empirical argument is materially strengthened.
6. **Make the build reproducible:** obtain M3D from the documented URL and checksum; make paths configurable; compile v24; run the numeric suite; and record which results were independently regenerated versus inherited from deposited JSON/CSV.

## Fetches that failed

These fetch attempts returned a fetch error, although equivalent material was available through the sparse GitHub clone or HTML page:

1. Raw GitHub README: `https://raw.githubusercontent.com/MIKEAA2020/metabolic-curvature-measure/main/README.md` — no DOI (repository file).
2. Root-level E24 script guess: `https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/main/e24_measure_kappa.py` — no DOI; the actual tracked path is `scripts/e24_measure_kappa.py`, which was retrieved by the sparse clone.

The direct GitHub page for the repository and the actual script/tree pages did load. The initial M4c summary read failed only because `download/m4` had not yet been added to the sparse checkout; after adding that path, the artifact was available. In the later follow-up, the M3D archive fetch succeeded and its SHA-256 was verified; no external dataset fetch failed.
