#!/usr/bin/env python3
"""Reproduce a descriptive, matched-condition PRECISE perturbation audit.

This is a retrospective omics analysis, not a test of biological
maintenance, rescue, or autopoiesis. It uses the checked-in PRECISE
iModulon activity matrix and sample metadata; no reads are reprocessed and
no data-dependent model is refit here.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import statistics
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "precise" / "data"
DEFAULT_OUT = ROOT / "companion_v51_work" / "biological_evidence_v51"
ACTIVITY = DATA / "A.csv"
METADATA = DATA / "metadata.csv"
ANNOTATIONS = DATA / "curated_enrichments.csv"
E27_GENE_LEVEL = ROOT / "download" / "novelty_v20_e27_schmidt_replication.csv"
E27_SAVED_RESULTS = ROOT / "download" / "novelty_v20_e27_schmidt_replication_results.json"

# This exploratory contrast registry was fixed in the replay script after
# the metadata inventory; it was not preregistered. Every pair is within one
# source study and is required to match the reported medium metadata exactly.
# The module list is fixed from the pre-existing curated regulator annotation;
# SoxS is explicitly treated as a downstream response module for delta-soxR.
# A tempting cross-study delta-cra/glucose contrast is deliberately excluded:
# its control and knockout samples report different trace-element mixtures.
# The Nac/NtrC deletion groups are also excluded: the WT controls are MG1655,
# whereas the deletion samples are BW25113, despite the shared study label.
CONTRASTS = [
    dict(id="fur_dpd", target="fur", control_study="Fur", control_condition="wt_dpd",
         perturbed_study="Fur", perturbed_condition="delfur_dpd", geo="GSE54900"),
    dict(id="fur_fe", target="fur", control_study="Fur", control_condition="wt_fe",
         perturbed_study="Fur", perturbed_condition="delfur_fe2", geo="GSE54900"),
    dict(id="oxyR_paraquat", target="oxyR", control_study="Oxidative", control_condition="wt_pq",
         perturbed_study="Oxidative", perturbed_condition="deloxyr_pq", geo="GSE65711"),
    dict(id="soxR_paraquat", target="soxR", control_study="Oxidative", control_condition="wt_pq",
         perturbed_study="Oxidative", perturbed_condition="delsoxr_pq", geo="GSE65711"),
    dict(id="soxS_paraquat", target="soxS", control_study="Oxidative", control_condition="wt_pq",
         perturbed_study="Oxidative", perturbed_condition="delsoxs_pq", geo="GSE65711"),
    dict(id="cra_acetate", target="cra", control_study="Cra/Crp", control_condition="wt_ac",
         perturbed_study="Cra/Crp", perturbed_condition="delcra_ac", geo="GSE65643"),
    dict(id="cra_fructose", target="cra", control_study="Cra/Crp", control_condition="wt_fru",
         perturbed_study="Cra/Crp", perturbed_condition="delcra_fru", geo="GSE65643"),
    dict(id="crp_glycerol", target="crp", control_study="Crp ARs", control_condition="wt_glyc",
         perturbed_study="Crp ARs", perturbed_condition="delcrp_glyc", geo="GSE64849"),
    dict(id="ompR_salt", target="ompR", control_study="OmpR", control_condition="wt_nacl",
         perturbed_study="OmpR", perturbed_condition="bw_delompr_nacl", geo="GSE88980"),
    dict(id="yafC_glucose", target="yafC", control_study="yTF", control_condition="wt_glc",
         perturbed_study="yTF", perturbed_condition="delyafC", geo="GSE111094"),
    dict(id="yeiE_glucose", target="yeiE", control_study="yTF", control_condition="wt_glc",
         perturbed_study="yTF", perturbed_condition="delyeiE", geo="GSE111094"),
    dict(id="yiaJ_glucose", target="yiaJ", control_study="yTF", control_condition="wt_glc",
         perturbed_study="yTF", perturbed_condition="delyiaJ", geo="GSE111094"),
    dict(id="yieP_glucose", target="yieP", control_study="yTF", control_condition="wt_glc",
         perturbed_study="yTF", perturbed_condition="delyieP", geo="GSE111094"),
    dict(id="ydcI_pH5", target="ydcI", control_study="yTF", control_condition="wt_ph5",
         perturbed_study="yTF", perturbed_condition="delydcI_ph5", geo="GSE111094"),
    dict(id="ydcI_pH8", target="ydcI", control_study="yTF", control_condition="wt_ph8",
         perturbed_study="yTF", perturbed_condition="delydcI_ph8", geo="GSE111094"),
]

# These labels are mapped from curated_enrichments.csv, not chosen by
# ranking the contrast effects. This mapping is exploratory, not a
# preregistered biological hypothesis. The SoxR/SoxS module relation is
# intentionally limited to the named SoxS response module.
TARGET_MODULES = {
    "fur": ("Fur-1", "Fur-2"),
    "oxyR": ("OxyR",),
    "soxR": ("SoxS",),
    "soxS": ("SoxS",),
    "cra": ("Cra",),
    "crp": ("Crp-1", "Crp-2"),
    "nac": ("Nac",),
    "yiaJ": ("YiaJ",),
    "yieP": ("YieP",),
    "ompR": (),
    "yafC": (),
    "yeiE": (),
    "ydcI": (),
}
TARGET_MODULE_RELATION = {
    "soxR": "related downstream SoxS iModulon; not a direct SoxR module",
}
ENVIRONMENT_FIELDS = (
    "Strain",
    "Culture Type",
    "Evolved Sample",
    "Base Media",
    "Carbon Source (g/L)",
    "Nitrogen Source (g/L)",
    "Electron Acceptor",
    "Trace Element Mixture",
    "Supplement",
    "Temperature (C)",
    "pH",
)
CSV_FIELDS = (
    "contrast_id", "target_gene", "source_study", "geo", "condition_context",
    "control_study", "control_condition", "perturbed_study", "perturbed_condition",
    "n_control", "n_perturbed", "control_sample_sd", "perturbed_sample_sd",
    "control_growth_rate_1_per_hr", "perturbed_growth_rate_1_per_hr",
    "growth_rate_delta_perturbed_minus_control", "growth_rate_ratio_perturbed_over_control",
    "environment_metadata_match", "module", "annotation_category", "annotated_regulator",
    "curated_enrichment_pvalue", "genomic_alteration_annotation", "target_linked_module",
    "target_module_relation", "control_mean_activity", "perturbed_mean_activity",
    "delta_activity_perturbed_minus_control", "all_compendium_population_sd",
    "delta_in_all_compendium_sd", "pairwise_same_direction", "pairwise_total",
    "pairwise_direction_fraction", "biological_module_rank_by_abs_delta",
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def read_activities(path: Path) -> tuple[list[str], dict[str, list[float]]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream)
        header = next(reader)
        if len(header) < 2:
            raise ValueError("A.csv must have a module column and sample columns")
        samples = header[1:]
        matrix: dict[str, list[float]] = {}
        for row in reader:
            if not row:
                continue
            if row[0] in matrix:
                raise ValueError(f"duplicate iModulon row: {row[0]}")
            if len(row) != len(header):
                raise ValueError(f"ragged A.csv row: {row[0]}")
            matrix[row[0]] = [float(value) for value in row[1:]]
    return samples, matrix


def mean_or_none(values: list[float]) -> float | None:
    if not values:
        return None
    return statistics.mean(values)


def sample_sd_or_none(values: list[float]) -> float | None:
    if len(values) < 2:
        return None
    return statistics.stdev(values)


def unique_recorded_rate(rows: list[dict[str, str]]) -> float | None:
    values = {row["Growth Rate (1/hr)"].strip() for row in rows
              if row["Growth Rate (1/hr)"].strip()}
    if len(values) != 1:
        return None
    return float(next(iter(values)))


def fmt(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, float):
        if not math.isfinite(value):
            return ""
        return f"{value:.9g}"
    return str(value)


def rounded(value: float | None, digits: int = 9) -> float | None:
    if value is None or not math.isfinite(value):
        return None
    return round(float(value), digits)


def pearson_correlation(x_values: list[float], y_values: list[float]) -> float:
    if len(x_values) != len(y_values) or len(x_values) < 2:
        raise ValueError("Pearson calculation needs equal vectors of length >= 2")
    x_mean = statistics.mean(x_values)
    y_mean = statistics.mean(y_values)
    x_centered = [value - x_mean for value in x_values]
    y_centered = [value - y_mean for value in y_values]
    numerator = sum(x * y for x, y in zip(x_centered, y_centered))
    denominator = math.sqrt(sum(x * x for x in x_centered) *
                            sum(y * y for y in y_centered))
    if denominator == 0:
        raise ValueError("Pearson correlation is undefined for a constant vector")
    return numerator / denominator


def recheck_e27_gene_level_summary() -> dict[str, Any]:
    """Recompute key correlations from the archived gene-level E27 CSV.

    This checks the derived table against its archived summary; it does not
    reprocess raw mass-spectrometry data or replace the original E27 pipeline.
    """
    rows = read_csv(E27_GENE_LEVEL)
    saved = json.loads(E27_SAVED_RESULTS.read_text(encoding="utf-8"))
    protein_col = "schmidt_prot_exh_maxfc"
    contrasts = {
        "schmidt_triplicate_protein_exhaustion":
            (protein_col, "schmidt-protfc-exhaustion"),
        "m3d_transcript_same_protein_subset":
            ("e24_m3d_exh_maxfc", "e24-transfc-on-schmidt-subset"),
        "gse64021_transcript_same_protein_subset":
            ("e25_gse_trans_maxfc", "e25-transfc-on-schmidt-subset"),
        "gse64021_single_shot_protein_same_subset":
            ("gse_protein_maxfc", "e26-gse-protfc-on-schmidt-subset"),
    }
    replay: dict[str, Any] = {}
    for label, (response_col, saved_key) in contrasts.items():
        xs: list[float] = []
        ys: list[float] = []
        for row in rows:
            try:
                kappa = float(row["kappa_V_max"])
                protein = float(row[protein_col])
                response = float(row[response_col])
            except (KeyError, TypeError, ValueError):
                continue
            if (not math.isfinite(kappa) or kappa <= 0
                    or not math.isfinite(protein) or not math.isfinite(response)):
                continue
            xs.append(math.log10(kappa))
            ys.append(response)
        correlation = pearson_correlation(xs, ys)
        reference = saved["arms"][saved_key]
        if len(xs) != reference["n"] or abs(correlation - reference["pearson_r"]) > 1e-10:
            raise ValueError(
                f"E27 saved summary mismatch for {label}: n={len(xs)}, r={correlation}")
        replay[label] = {
            "n": len(xs),
            "pearson_r_replayed_from_archived_gene_csv": rounded(correlation, 12),
            "saved_summary_pearson_r": reference["pearson_r"],
            "saved_summary_pvalue": reference["pearson_p"],
            "saved_summary_bootstrap_ci95": reference["boot_ci95"],
            "replay_scope": "derived-CSV summary check; not raw-data reprocessing",
        }
    return replay


def build_outputs() -> tuple[str, str]:
    metadata_rows = read_csv(METADATA)
    samples, activity = read_activities(ACTIVITY)
    annotations = {row["name"]: row for row in read_csv(ANNOTATIONS)}
    sample_to_index = {sample: index for index, sample in enumerate(samples)}
    if len(sample_to_index) != len(samples):
        raise ValueError("duplicate sample IDs in A.csv header")
    metadata_by_sample: dict[str, dict[str, str]] = {}
    for row in metadata_rows:
        sample_id = row["Sample ID"]
        if sample_id in metadata_by_sample:
            raise ValueError(f"duplicate metadata sample ID: {sample_id}")
        metadata_by_sample[sample_id] = row
    if set(samples) != set(metadata_by_sample):
        missing_metadata = sorted(set(samples) - set(metadata_by_sample))
        missing_activity = sorted(set(metadata_by_sample) - set(samples))
        raise ValueError(f"A/metadata sample mismatch: no_metadata={missing_metadata[:5]}, "
                         f"no_activity={missing_activity[:5]}")
    if len(CONTRASTS) != 15:
        raise AssertionError("the fixed exploratory contrast registry changed")
    if len(samples) != 278 or len(activity) != 92:
        raise ValueError(f"unexpected PRECISE dimensions: {len(samples)} samples, "
                         f"{len(activity)} iModulons")

    population_sd: dict[str, float] = {}
    for module, values in activity.items():
        value = statistics.pstdev(values)
        population_sd[module] = value

    contrast_metadata: list[dict[str, Any]] = []
    raw_records: list[dict[str, Any]] = []
    for contrast in CONTRASTS:
        geo = contrast["geo"]
        control_rows = [
            row for row in metadata_rows
            if row["Study"] == contrast["control_study"]
            and row["Condition ID"] == contrast["control_condition"]
            and (not geo or row["GEO"] == geo)
        ]
        perturbed_rows = [
            row for row in metadata_rows
            if row["Study"] == contrast["perturbed_study"]
            and row["Condition ID"] == contrast["perturbed_condition"]
            and (not geo or row["GEO"] == geo)
        ]
        if len(control_rows) < 2 or len(perturbed_rows) < 2:
            raise ValueError(f"contrast {contrast['id']} lacks at least two samples per arm")
        if any(row["Biological Replicates"].strip() in {"", "0"}
               for row in control_rows + perturbed_rows):
            raise ValueError(f"contrast {contrast['id']} has missing replicate metadata")
        mismatched = {
            field: sorted({row[field].strip() for row in control_rows + perturbed_rows})
            for field in ENVIRONMENT_FIELDS
            if len({row[field].strip() for row in control_rows + perturbed_rows}) > 1
        }
        if mismatched:
            raise ValueError(f"unmatched environmental metadata in {contrast['id']}: {mismatched}")
        control_samples = [row["Sample ID"] for row in control_rows]
        perturbed_samples = [row["Sample ID"] for row in perturbed_rows]
        if set(control_samples) & set(perturbed_samples):
            raise ValueError(f"sample reused across arms in {contrast['id']}")
        control_rates = sorted({row["Growth Rate (1/hr)"].strip() for row in control_rows
                                if row["Growth Rate (1/hr)"].strip()})
        perturbed_rates = sorted({row["Growth Rate (1/hr)"].strip() for row in perturbed_rows
                                  if row["Growth Rate (1/hr)"].strip()})
        rate_control = unique_recorded_rate(control_rows)
        rate_perturbed = unique_recorded_rate(perturbed_rows)
        rate_delta = (rate_perturbed - rate_control
                      if rate_control is not None and rate_perturbed is not None else None)
        rate_ratio = (rate_perturbed / rate_control
                      if rate_control not in (None, 0.0) and rate_perturbed is not None else None)
        env = {field: control_rows[0][field].strip() for field in ENVIRONMENT_FIELDS}
        source_dois = sorted({row["DOI"].strip() for row in control_rows + perturbed_rows
                              if row["DOI"].strip()})
        source_geos = sorted({row["GEO"].strip() for row in control_rows + perturbed_rows
                              if row["GEO"].strip()})
        target_modules = TARGET_MODULES.get(contrast["target"], ())
        relation = TARGET_MODULE_RELATION.get(
            contrast["target"], "curated regulator/name match" if target_modules else
            "no pre-existing named target module; do not infer target activity")
        module_rows: list[dict[str, Any]] = []
        for module, values in activity.items():
            control_values = [values[sample_to_index[sample]] for sample in control_samples]
            perturbed_values = [values[sample_to_index[sample]] for sample in perturbed_samples]
            control_mean = statistics.mean(control_values)
            perturbed_mean = statistics.mean(perturbed_values)
            delta = perturbed_mean - control_mean
            scale = population_sd[module]
            delta_sd = delta / scale if scale > 0 else None
            signs = [
                1 if p - c > 1e-12 else -1 if p - c < -1e-12 else 0
                for p in perturbed_values for c in control_values
            ]
            if delta > 1e-12:
                agreement = sum(sign > 0 for sign in signs)
            elif delta < -1e-12:
                agreement = sum(sign < 0 for sign in signs)
            else:
                agreement = sum(sign == 0 for sign in signs)
            annotation = annotations.get(module, {})
            category = annotation.get("Category", "")
            module_rows.append({
                "contrast_id": contrast["id"],
                "target_gene": contrast["target"],
                "source_study": "; ".join(sorted({row["Study"] for row in control_rows + perturbed_rows})),
                "geo": "; ".join(source_geos),
                "condition_context": "; ".join(f"{key}={value}" for key, value in env.items()),
                "control_study": contrast["control_study"],
                "control_condition": contrast["control_condition"],
                "perturbed_study": contrast["perturbed_study"],
                "perturbed_condition": contrast["perturbed_condition"],
                "n_control": len(control_rows),
                "n_perturbed": len(perturbed_rows),
                "control_sample_sd": sample_sd_or_none(control_values),
                "perturbed_sample_sd": sample_sd_or_none(perturbed_values),
                "control_growth_rate_1_per_hr": rate_control,
                "perturbed_growth_rate_1_per_hr": rate_perturbed,
                "growth_rate_delta_perturbed_minus_control": rate_delta,
                "growth_rate_ratio_perturbed_over_control": rate_ratio,
                "environment_metadata_match": True,
                "module": module,
                "annotation_category": category,
                "annotated_regulator": annotation.get("regulator", ""),
                "curated_enrichment_pvalue": annotation.get("pvalue", ""),
                "genomic_alteration_annotation": category == "Genomic Alterations",
                "target_linked_module": module in target_modules,
                "target_module_relation": relation if module in target_modules else "",
                "control_mean_activity": control_mean,
                "perturbed_mean_activity": perturbed_mean,
                "delta_activity_perturbed_minus_control": delta,
                "all_compendium_population_sd": scale,
                "delta_in_all_compendium_sd": delta_sd,
                "pairwise_same_direction": agreement,
                "pairwise_total": len(signs),
                "pairwise_direction_fraction": agreement / len(signs) if signs else None,
                "biological_module_rank_by_abs_delta": None,
            })
        biological = sorted(
            (row for row in module_rows
             if not row["genomic_alteration_annotation"]),
            key=lambda row: (-abs(row["delta_in_all_compendium_sd"] or 0.0), row["module"]),
        )
        for rank, row in enumerate(biological, 1):
            row["biological_module_rank_by_abs_delta"] = rank
        module_rows.sort(key=lambda row: row["module"])
        raw_records.extend(module_rows)
        contrast_metadata.append({
            "contrast_id": contrast["id"],
            "target_gene": contrast["target"],
            "geo_accession": source_geos,
            "source_dois_from_metadata": source_dois,
            "antibiotic_metadata": {
                "control_arm": sorted({row.get("Antibiotic", "").strip()
                                        for row in control_rows}),
                "perturbed_arm": sorted({row.get("Antibiotic", "").strip()
                                          for row in perturbed_rows}),
                "note": "metadata annotation only; culture exposure is not established",
            },
            "control_group": {"study": contrast["control_study"],
                              "condition": contrast["control_condition"],
                              "sample_ids": control_samples, "n": len(control_rows),
                              "growth_rates_recorded": control_rates},
            "perturbed_group": {"study": contrast["perturbed_study"],
                                "condition": contrast["perturbed_condition"],
                                "sample_ids": perturbed_samples, "n": len(perturbed_rows),
                                "growth_rates_recorded": perturbed_rates},
            "matched_environment_metadata": env,
            "environment_fields_checked": list(ENVIRONMENT_FIELDS),
            "environment_match": True,
            "target_linked_modules_fixed_from_annotation": list(target_modules),
            "target_module_relation": relation,
            "growth_rate_delta_perturbed_minus_control_1_per_hr": rounded(rate_delta),
            "growth_rate_ratio_perturbed_over_control": rounded(rate_ratio),
            "top_five_non_genomic_alteration_modules": [
                {"name": row["module"], "annotation_category": row["annotation_category"],
                 "delta_in_all_compendium_sd": rounded(row["delta_in_all_compendium_sd"]),
                 "pairwise_direction_fraction": rounded(row["pairwise_direction_fraction"])}
                for row in biological[:5]
            ],
        })

    target_module_effects: list[dict[str, Any]] = []
    for meta_row in contrast_metadata:
        contrast_id = meta_row["contrast_id"]
        for module in meta_row["target_linked_modules_fixed_from_annotation"]:
            match = next(row for row in raw_records
                         if row["contrast_id"] == contrast_id and row["module"] == module)
            target_module_effects.append({
                "contrast_id": contrast_id,
                "target_gene": meta_row["target_gene"],
                "module": module,
                "relation": meta_row["target_module_relation"],
                "delta_in_all_compendium_sd": rounded(match["delta_in_all_compendium_sd"]),
                "pairwise_same_direction": match["pairwise_same_direction"],
                "pairwise_total": match["pairwise_total"],
                "pairwise_direction_fraction": rounded(match["pairwise_direction_fraction"]),
            })

    # Compact exploratory summaries for recurring curated regulator modules.
    repeated_target_module_summary = []
    for target, module in (("cra", "Cra"), ("nac", "Nac")):
        entries = [row for row in target_module_effects
                   if row["target_gene"] == target and row["module"] == module]
        if entries:
            changes = [row["delta_in_all_compendium_sd"] for row in entries]
            repeated_target_module_summary.append({
                "target_gene": target,
                "module": module,
                "n_matched_contexts": len(entries),
                "direction": "positive" if all(value > 0 for value in changes) else
                             "negative" if all(value < 0 for value in changes) else "mixed",
                "delta_in_all_compendium_sd_by_contrast": {
                    row["contrast_id"]: row["delta_in_all_compendium_sd"] for row in entries
                },
                "all_contexts_have_replicate_pairwise_direction_fraction_1": all(
                    row["pairwise_direction_fraction"] == 1.0 for row in entries
                ),
            })

    rows_for_csv = []
    for row in raw_records:
        rows_for_csv.append({key: fmt(row.get(key)) for key in CSV_FIELDS})
    from io import StringIO
    csv_buffer = StringIO(newline="")
    writer = csv.DictWriter(csv_buffer, fieldnames=CSV_FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows_for_csv)
    csv_text = csv_buffer.getvalue()

    json_obj = {
        "title": "PRECISE condition-matched deletion transcriptome audit",
        "version": "v51 descriptive replay 1",
        "data_source": {
            "repository_readme": "data/precise/README.md",
            "dataset_description": "PRECISE E. coli RNA-seq compendium; checked-in iModulon activities and metadata",
            "activity_matrix": "data/precise/data/A.csv",
            "sample_metadata": "data/precise/data/metadata.csv",
            "module_annotations": "data/precise/data/curated_enrichments.csv",
            "activity_matrix_dimensions": {"iModulons": len(activity), "samples": len(samples)},
            "metadata_sample_rows": len(metadata_rows),
            "analysis_input_sha256": {
                "data/precise/data/A.csv": sha256(ACTIVITY),
                "data/precise/data/metadata.csv": sha256(METADATA),
                "data/precise/data/curated_enrichments.csv": sha256(ANNOTATIONS),
                "download/novelty_v20_e27_schmidt_replication.csv": sha256(E27_GENE_LEVEL),
                "download/novelty_v20_e27_schmidt_replication_results.json": sha256(E27_SAVED_RESULTS),
            },
        },
        "design": {
            "fixed_exploratory_matched_contrasts": len(CONTRASTS),
            "preregistered": False,
            "unique_target_genes": sorted({contrast["target"] for contrast in CONTRASTS}),
            "replicate_range_per_arm": [
                min(min(row["control_group"]["n"], row["perturbed_group"]["n"])
                    for row in contrast_metadata),
                max(max(row["control_group"]["n"], row["perturbed_group"]["n"])
                    for row in contrast_metadata),
            ],
            "environment_fields_required_to_match": list(ENVIRONMENT_FIELDS),
            "activity_effect_size": "mean(perturbed)-mean(control), divided by the population SD of that iModulon across all 278 PRECISE samples",
            "replicate_direction_check": "fraction of all perturbed-versus-control sample pairs with the same sign as the group-mean contrast; descriptive only",
            "genomic_alteration_modules": "retained in the full CSV and explicitly excluded from top biological-module rankings",
            "inferential_tests_or_pvalues_for_contrasts": "none computed",
        },
        "scope_and_limitations": [
            "A.csv contains iModulon activities, not raw RNA-seq counts or gene-level fold changes.",
            "The iModulon decomposition and annotations are precomputed from the same compendium; this is not an independent or held-out validation.",
            "Most matched arms have only two samples; the response summaries are descriptive and do not establish a population effect.",
            "The metadata supplies no time-resolved knockout trajectories, sham-versus-continued-knockout comparison, target restoration arm, or trajectory-level viability bounds.",
            "These experiments document transcriptional responses to specified genotypes and conditions; they do not test the manuscript's paired maintenance/rescue estimand or establish biological autopoiesis.",
            "The deletion strains carry selection-antibiotic annotations that are not matched in the wild-type records; the checked-in metadata does not establish whether the antibiotic was present during RNA-seq culture, so it cannot be adjusted away here.",
            "Recorded growth-rate values are copied condition metadata, often duplicated across replicate rows; they are not treated as replicate-level growth estimates or uncertainty intervals.",
            "Candidate contrasts are excluded when the recorded strain background, trace-element mixture, or minimum replicate count does not match; see the explicit exclusions below.",
        ],
        "excluded_candidate_contrasts": [
            {
                "candidate": "delta-cra on glucose",
                "reason": "the same GEO series lists the WT and delta-cra arms with different trace-element mixtures (Sauer versus Aebersold); the condition was excluded rather than treating the metadata as matched",
            },
            {
                "candidate": "delta-nac on CSN, cytidine, or glutamine",
                "reason": "the WT records identify strain MG1655, whereas the delta-nac records identify BW25113; same-study labels do not repair this background mismatch",
            },
            {
                "candidate": "delta-crp on fructose",
                "reason": "the available matched WT group has one sample, below the analysis minimum of two samples per arm",
            },
        ],
        "contrasts": contrast_metadata,
        "curated_target_module_effects": target_module_effects,
        "repeated_target_module_summary": repeated_target_module_summary,
        "growth_rate_case_study": {
            "cra_acetate": {
                "control_growth_rate_1_per_hr": rounded(next(row["control_growth_rate_1_per_hr"] for row in raw_records if row["contrast_id"] == "cra_acetate")),
                "perturbed_growth_rate_1_per_hr": rounded(next(row["perturbed_growth_rate_1_per_hr"] for row in raw_records if row["contrast_id"] == "cra_acetate")),
                "delta_1_per_hr": rounded(next(row["growth_rate_delta_perturbed_minus_control"] for row in raw_records if row["contrast_id"] == "cra_acetate")),
            },
            "cra_fructose": {
                "control_growth_rate_1_per_hr": rounded(next(row["control_growth_rate_1_per_hr"] for row in raw_records if row["contrast_id"] == "cra_fructose")),
                "perturbed_growth_rate_1_per_hr": rounded(next(row["perturbed_growth_rate_1_per_hr"] for row in raw_records if row["contrast_id"] == "cra_fructose")),
                "delta_1_per_hr": rounded(next(row["growth_rate_delta_perturbed_minus_control"] for row in raw_records if row["contrast_id"] == "cra_fructose")),
            },
            "interpretation": "The source metadata records lower delta-cra growth on acetate but higher delta-cra growth on fructose; this is condition-dependent phenotype context, not a rescue contrast.",
        },
        "archived_schmidt_proteome_summary_recheck": recheck_e27_gene_level_summary(),
        "output_csv_rows": len(raw_records),
    }
    json_text = json.dumps(json_obj, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    return csv_text, json_text


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--check", action="store_true",
                        help="recompute and compare with saved outputs; write nothing")
    args = parser.parse_args()
    csv_text, json_text = build_outputs()
    paths = {
        args.output_dir / "precise_matched_perturbations_v51.csv": csv_text,
        args.output_dir / "precise_matched_perturbations_v51.json": json_text,
    }
    if args.check:
        for path, expected in paths.items():
            if not path.is_file():
                raise SystemExit(f"FAIL missing saved output: {path.relative_to(ROOT)}")
            actual = path.read_text(encoding="utf-8")
            if actual != expected:
                raise SystemExit(f"FAIL replay differs: {path.relative_to(ROOT)}")
        print("PASS PRECISE perturbation audit replay (CSV and JSON byte-identical)")
        return 0
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for path, text in paths.items():
        path.write_text(text, encoding="utf-8", newline="")
        print(f"WROTE {path.relative_to(ROOT)} ({path.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
