# v50 retrospective biological-evidence reanalysis

**Status:** completed from data already in the repository; no new wet-lab work.
This is a sidecar evidence audit, not a new claim in the v50 manuscript.
It is deliberately narrower than the manuscript's model-relative causal
contrast.

## Bottom line

Existing *E. coli* data do strengthen the biological context in a qualified
way: condition-matched gene-deletion datasets show transcriptomic network
responses, and recorded growth phenotypes show that a regulator deletion can
have different effects on different carbon sources. Independent transcriptome
comparisons also show a reproducible association between the archived
curvature-derived score and transcript-level response magnitude. But the
same-gene quantitative-proteome comparison is null, and none of these datasets
contains the common-input, time-resolved sham / continued-knockout /
restoration arms required by the v50 paired causal estimand. The evidence
supports **context-dependent perturbation response and retrospective
model--phenotype/omics association**, not biological autopoiesis, a
restoration-specific rescue, or an organism-level causal mechanism.

No new experiment is proposed or required for this scoped elevation. The
higher causal claim remains unmade because the existing data do not identify
it, not because new wet-lab work is a prerequisite for the present audit.

## Data and reproducible procedure

### PRECISE matched perturbation panel

The reanalysis uses the repository's 92-by-278 PRECISE iModulon activity
matrix (`data/precise/data/A.csv`), 278-sample condition/genotype metadata,
and the pre-existing regulator annotations in
`data/precise/data/curated_enrichments.csv`. It does **not** reprocess raw
RNA-seq reads, refit the decomposition, or treat an iModulon activity as a
gene-level fold change.

The exploratory analysis script retains 15 within-study
deletion-versus-control contrasts across 12 target genes. This registry was
not preregistered; it was fixed in the reproducible script after reviewing
the metadata. Every retained pair has two or three samples per arm and exact
agreement in recorded strain background, culture type,
evolution status, base medium, carbon and nitrogen source, electron acceptor,
trace-element mixture, supplement, temperature, and pH. The analysis reports
the difference of arm means divided by that module's population standard
deviation over all 278 PRECISE samples. It also reports the fraction of all
perturbed-versus-control sample pairs whose sign agrees with the arm-mean
difference. These are descriptive summaries; no contrast p-values, multiple-
testing claims, or population-effect estimates are computed.

The exploratory target-to-module mapping follows regulator/name fields
already present in `curated_enrichments.csv`; it is not a preregistered
mechanistic hypothesis. The SoxS module is reported for the `soxR` deletion
only as a related downstream module, not as a direct SoxR activity
measurement. Modules annotated `Genomic Alterations` remain in the complete
CSV but are excluded from the ranked biological-module summaries to avoid
interpreting genotype-marker signatures as pathway mechanisms.

Reproduce and byte-check the outputs from the repository root with:

```sh
python3 companion_v50/reanalyze_precise_omics_v50.py
python3 companion_v50/reanalyze_precise_omics_v50.py --check
```

Outputs:

- `companion_v50/biological_evidence_v50/precise_matched_perturbations_v50.csv` — 1,380 rows (15 contrasts × 92 modules), with per-arm means, standardized differences, replicate-pair direction counts, curated annotations, and metadata checks.
- `companion_v50/biological_evidence_v50/precise_matched_perturbations_v50.json` — design, source hashes, exclusions, limitations, compact results, and the cross-omics summary replay below.
- `companion_v50/reanalyze_precise_omics_v50.py` — deterministic standard-library-only replay/checker.

### Archived triplicate-proteome cross-check

The v20/E27 analysis already compares the same model-score gene panel with
M3D and GSE64021 transcript summaries and with the Schmidt et al. 2016
condition-dependent proteome. To avoid presenting the saved headline numbers
without a fresh arithmetic check, the new script recalculates four Pearson
correlations from the archived per-gene E27 CSV and confirms the sample counts
and correlations against its saved JSON. This is a check of the derived
per-gene table; it is **not** a rerun from raw mass-spectrometry files or an
independent reprocessing of the original studies.

| Readout on the archived E27 gene panel | n | Pearson r with log10 curvature score | Archived 95% bootstrap CI | Archived p |
|---|---:|---:|---:|---:|
| M3D transcript response, Schmidt-covered subset | 365 | +0.4186 | [+0.3388, +0.4928] | 6.4e-17 |
| GSE64021 transcript response, same-subset rule | 207 | +0.2372 | [+0.1049, +0.3646] | 5.8e-4 |
| Schmidt triplicate quantitative-proteome response | 366 | -0.0825 | [-0.1878, +0.0332] | 0.115 |
| GSE64021 single-shot protein-count response | 164 | +0.0251 | [-0.1130, +0.1558] | 0.750 |

The transcript/protein rows are cross-dataset gene-level associations, not
paired measurements on the same samples and not perturbation-specific causal
effects. The triplicate quantitative-proteome result does **not** support a
general claim that a larger curvature score predicts a larger protein
fold-change under carbon exhaustion. The earlier negative/near-zero protein
result is retained as a substantive boundary on interpretation, not hidden
behind the positive transcript results.

## Results worth using, with scope

### 1. Matched deletions show condition-specific transcriptional responses

The table below lists **all 13** target-linked module rows emitted by the
exploratory annotation mapping. Values are module-activity shifts, not
fold-changes or effect estimates for target protein abundance.

| Perturbation and condition | Curated module | Mean shift / all-compendium SD | Pairwise direction agreement |
|---|---|---:|---:|
| `delta-fur`, DPD | Fur-1 | +0.104 | 3/4 |
| `delta-fur`, DPD | Fur-2 | +0.004 | 2/4 |
| `delta-fur`, FeCl2 | Fur-1 | +2.810 | 4/4 |
| `delta-fur`, FeCl2 | Fur-2 | +0.746 | 4/4 |
| `delta-oxyR`, paraquat | OxyR | -4.594 | 4/4 |
| `delta-soxR`, paraquat | SoxS (downstream module) | -5.744 | 4/4 |
| `delta-soxS`, paraquat | SoxS | -7.120 | 4/4 |
| `delta-cra`, acetate | Cra | +4.470 | 4/4 |
| `delta-cra`, fructose | Cra | +1.240 | 4/4 |
| `delta-crp`, glycerol | Crp-1 | -2.858 | 6/6 |
| `delta-crp`, glycerol | Crp-2 | -3.767 | 6/6 |
| `delta-yiaJ`, glucose | YiaJ | +8.871 | 4/4 |
| `delta-yieP`, glucose | YieP | +8.768 | 4/4 |

The opposing Fur-context magnitudes and the different Cra shifts on acetate
and fructose underline that the response is conditional. The `delta-cra`
acetate and fructose contrasts also have source-metadata growth rates: wild
type 0.25 versus deletion 0.08 h^-1 on acetate (difference -0.17 h^-1), and
wild type 0.53 versus deletion 0.69 h^-1 on fructose (difference +0.16 h^-1).
These values are condition-level metadata copied onto replicate records; they
are not independent replicate measurements and have no uncertainty interval
in the checked-in files. They are useful evidence of context dependence, not
a rescue experiment.

The iModulon decomposition and annotations were built from the same
compendium being summarized. In particular, even perfectly aligned replicate
signs are descriptive agreement within those records, not an independent
validation of a biological mechanism. The modest replicate counts
(usually two) and unmatched selection-antibiotic annotations further limit
inference.

### 2. Existing direct phenotype evidence is useful but retrospective

The v50 manuscript already reports the direct Keio essentiality comparison.
Under its corrected glucose-only protocol, the raw-score AUC is 0.737 and the
within-panel held-out classifier AUC is 0.763 (MCC 0.283). This is a
retrospective association between a post-hoc FBA flux-rerouting descriptor and
experimental essentiality labels. The held-out genes are a split of the same
benchmark, not an independent deployment cohort; the predictor also depends
on a simulated knockout solution. The reported historical-medium and
cross-rebuild sensitivity analyses make the dependence on model and medium
part of the result rather than a universal biological law.

### 3. Some seemingly matched PRECISE comparisons must be excluded

Metadata auditing excluded three tempting candidates rather than relaxing the
matching rules:

- `delta-cra` on glucose: although the WT and knockout are both listed under
  GSE65643, the control row reports a Sauer trace-element mixture and the
  knockout rows report an Aebersold mixture.
- `delta-nac` on CSN, cytidine, and glutamine: the WT rows identify MG1655,
  while the deletion rows identify BW25113.
- `delta-crp` on fructose: only one matched WT sample is available, below the
  two-per-arm minimum.

This is why the glucose Cra contrast and the Nac comparisons are not included
in the 15-contrast results. The full exclusion reasons are stored in the JSON.

## Evidence ladder and biological interpretation

| Evidence source | What it can support | What it does not establish |
|---|---|---|
| Exact LP/tracking certificates and mathematical witnesses | Claims about the pinned models, selection class, and explicit counterexamples | Any biological mechanism or identification of a biological system with the model |
| Keio essentiality labels versus simulated rerouting | Retrospective model-relative association with a measured deletion phenotype in the tested protocol | A causal rescue, a dynamic maintenance loop, universal essentiality, or prospective prediction |
| PRECISE matched deletion iModulon contrasts | Recorded transcriptomic responses to specific deletions in recorded conditions | Independent validation, raw-gene differential expression, sustained viability, or restoration-specific rescue |
| M3D/GSE64021 transcript versus Schmidt proteome | A level-specific association pattern: positive transcript association, near-zero protein-fold-change association | A protein-level curvature biomarker, a shared-sample transcript-to-protein mediation claim, or intervention causality |

A defensible elevated biological interpretation is therefore: **in the tested
*E. coli* datasets, model-derived rerouting/curvature descriptors co-occur
with some condition-dependent transcriptomic and knockout-phenotype patterns,
while the available quantitative-proteome comparison does not show the same
positive response-magnitude association.** This is a retrospective,
model-relative interpretation. The results do not demonstrate that the
organism passes the v50 paired target-specific maintenance/rescue test, nor
that the abstract network witnesses describe *E. coli* physiology.

## Limits and next integration step

The current evidence is enough to add a carefully hedged, source-cited
biological-context paragraph after independent review; it does not justify
changing the abstract or elevating the model's causal/autopoiesis verdict.
The v50 TeX source has **not** been changed for this exploratory reanalysis,
and the checked-in PDFs were not rebuilt. The manuscript's existing claim
boundaries remain intact.

The next no-new-wet-lab step is to independently review the metadata
matching/exclusions and check whether the original study-level data and
covariates can be reprocessed from their archived read/count sources. If
those sources or required covariates are unavailable, retain this as a
transparent sidecar and use only the more modest supported wording above.
A claim of restoration-specific biological causality is outside what these
existing records identify; this report does not ask for new experiments to
complete the present release.
