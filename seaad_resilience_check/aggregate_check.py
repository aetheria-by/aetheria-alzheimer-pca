#!/usr/bin/env python3
"""Aggregate-only feasibility check for the June 2026 public SEA-AD release.

Uses only official public processed pseudobulk AnnData objects and public
metadata/workbooks. Donor IDs are used only in memory for joins; this program
never writes them, donor-level module scores, or row-level observations.

The main results are feasibility counts and missingness summaries. It does not
fit an association model or perform a hypothesis test.
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from pathlib import Path

import h5py
import numpy as np
import pandas as pd

PUBLIC_FILES = {
    "l23it": (
        "L23-IT_pseudobulk_2026-06-22.h5ad",
        "https://sea-ad-single-cell-profiling.s3.amazonaws.com/Multiregion_2026/pseudobulk_objects/SEAAD_L23-IT_HIP_MEC_LEC_ITG_MTG_FI_STG_DFC_AnG_V1C_RNAseq_final-nuclei_pseudobulked.2026-06-22.h5ad",
    ),
    "immune": (
        "Immune_pseudobulk_2026-06-22.h5ad",
        "https://sea-ad-single-cell-profiling.s3.amazonaws.com/Multiregion_2026/pseudobulk_objects/SEAAD_Immune_HIP_MEC_LEC_ITG_MTG_FI_STG_DFC_AnG_V1C_RNAseq_final-nuclei_pseudobulked.2026-06-22.h5ad",
    ),
    "metadata": (
        "donor_metadata_2024-07-24.xlsx",
        "https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/68debdfdd1b8e9f8fd64dab0_sea-ad_cohort_donor_metadata_072524.xlsx",
    ),
    "cognition": (
        "harmonized_cognitive_scores_2024-12-13.xlsx",
        "https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/68debdfd4748b7546943a7b4_sea-ad_cohort_harmonized_cognitive_scores_20241213.xlsx",
    ),
    "cps": (
        "global_local_cps_2026-05-01.xlsx",
        "https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a457afa3e9ab7e81cabccb1_sea-ad_global_and_local_cps_050126.xlsx",
    ),
    "qnp": (
        "neuropathology_summary_all_regions_2026-06-30.xlsx",
        "https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a4579d1d67150b0e69ad044_sea-ad-quantitative-neuropathology-063026.xlsx",
    ),
}
MODULES = {
    "synaptic": ("GOBP_SYNAPTIC_SIGNALING.2025.1.Hs.gmt", "GOBP_SYNAPTIC_SIGNALING"),
    "complement": ("GOBP_COMPLEMENT_ACTIVATION.2025.1.Hs.gmt", "GOBP_COMPLEMENT_ACTIVATION"),
}


def decode(value) -> str:
    return value.decode("utf-8", errors="replace") if isinstance(value, bytes) else str(value)


def fetch_missing(data_dir: Path) -> None:
    for _, (name, url) in PUBLIC_FILES.items():
        dst = data_dir / name
        if dst.exists() and dst.stat().st_size:
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        tmp = dst.with_suffix(dst.suffix + ".part")
        print(f"Downloading public processed file: {name}", file=sys.stderr)
        with urllib.request.urlopen(url, timeout=180) as response, tmp.open("wb") as out:
            while True:
                block = response.read(8 * 1024 * 1024)
                if not block:
                    break
                out.write(block)
        tmp.replace(dst)


def read_gmt(path: Path, expected_name: str) -> set[str]:
    for line in path.read_text(encoding="utf-8").splitlines():
        fields = line.rstrip("\n").split("\t")
        if fields and fields[0] == expected_name:
            return set(fields[2:])
    raise ValueError(f"Gene set {expected_name} not found in {path}")


def categorical(obs: h5py.Group, field: str) -> tuple[list[str], np.ndarray]:
    node = obs[field]
    if not isinstance(node, h5py.Group) or "categories" not in node or "codes" not in node:
        raise ValueError(f"Expected categorical AnnData field: {field}")
    categories = [decode(v) for v in node["categories"][...]]
    return categories, node["codes"][...].astype(np.int64, copy=False)


def score_module(counts_by_donor: np.ndarray, library_sizes: np.ndarray) -> np.ndarray:
    """Mean log2(CPM + 1) over mapped set genes, with no donor values persisted."""
    scores = np.full(counts_by_donor.shape[0], np.nan, dtype=float)
    valid = library_sizes > 0
    if np.any(valid):
        cpm = counts_by_donor[valid] / library_sizes[valid, None] * 1_000_000.0
        scores[valid] = np.log2(1.0 + cpm).mean(axis=1)
    return scores


def summarize_population(path: Path, population: str, gene_set: set[str], batch_rows: int = 16) -> dict:
    """Aggregate MTG pseudobulk rows to donor in memory; return counts/scores only."""
    with h5py.File(path, "r") as h:
        if not isinstance(h["X"], h5py.Dataset):
            raise ValueError(f"Expected dense pseudobulk X in {path}")
        x = h["X"]
        regions, region_codes = categorical(h["obs"], "Brain Region")
        donors, donor_codes = categorical(h["obs"], "Donor ID")
        supertypes, supertype_codes = categorical(h["obs"], "Supertype")
        if "MTG" not in regions:
            raise ValueError("MTG missing from pseudobulk Brain Region categories")
        valid_region = np.zeros(len(region_codes), dtype=bool)
        ok = region_codes >= 0
        valid_region[ok] = np.asarray(regions, dtype=object)[region_codes[ok]] == "MTG"
        base = valid_region
        if population == "Micro-PVM":
            valid_supertype = np.zeros(len(supertype_codes), dtype=bool)
            ok = supertype_codes >= 0
            labels = np.asarray(supertypes, dtype=object)[supertype_codes[ok]]
            valid_supertype[ok] = np.char.startswith(labels.astype(str), "Micro-PVM")
            base = base & valid_supertype
        elif population != "L2/3 IT":
            raise ValueError(f"Unknown population {population}")

        if "Number of nuclei" not in h["obs"]:
            raise ValueError("Public pseudobulk object lacks Number of nuclei")
        nuclei = h["obs"]["Number of nuclei"][...].astype(float)
        failed = (
            h["obs"]["experiment_component_failed"][...].astype(bool)
            if "experiment_component_failed" in h["obs"]
            else np.zeros(len(region_codes), dtype=bool)
        )
        gene_names = [decode(v) for v in h["var"]["index"][...]]
        gene_index = {name: i for i, name in enumerate(gene_names)}
        selected_gene_idx = np.array(sorted(gene_index[g] for g in gene_set if g in gene_index), dtype=np.int64)
        if len(selected_gene_idx) == 0:
            raise ValueError("No gene-set members overlap the public feature matrix")

        n_donors = len(donors)
        variants = {}
        for label, keep in (("as_released", base), ("exclude_failed_flag", base & ~failed)):
            rows = np.flatnonzero(keep & (donor_codes >= 0))
            donor_nuclei = np.bincount(
                donor_codes[rows], weights=nuclei[rows], minlength=n_donors
            ).astype(float)
            gene_sums = np.zeros((n_donors, len(selected_gene_idx)), dtype=np.float64)
            library_sizes = np.zeros(n_donors, dtype=np.float64)
            for start in range(0, len(rows), batch_rows):
                row_ids = rows[start : start + batch_rows]
                matrix = np.asarray(x[row_ids, :], dtype=np.float64)
                codes = donor_codes[row_ids]
                np.add.at(gene_sums, codes, matrix[:, selected_gene_idx])
                np.add.at(library_sizes, codes, matrix.sum(axis=1))
            scores = score_module(gene_sums, library_sizes)
            nuclei_by_id = {
                donors[i]: int(round(donor_nuclei[i]))
                for i in range(n_donors)
                if donor_nuclei[i] > 0
            }
            scores_by_id = {
                donors[i]: float(scores[i])
                for i in range(n_donors)
                if np.isfinite(scores[i])
            }
            passing_rows = int(len(rows))
            failed_selected = int(np.sum(base & failed))
            failed_nuclei = int(round(nuclei[base & failed].sum()))
            variants[label] = {
                "mtg_pseudobulk_rows": passing_rows,
                "donors_with_rows": len(nuclei_by_id),
                "mtg_nuclei": int(round(donor_nuclei.sum())),
                "donors_ge_20_nuclei": int(np.sum(donor_nuclei >= 20)),
                "donors_ge_50_nuclei": int(np.sum(donor_nuclei >= 50)),
                "donors_ge_100_nuclei": int(np.sum(donor_nuclei >= 100)),
                "nuclei_median_among_donors": float(np.median(donor_nuclei[donor_nuclei > 0])) if np.any(donor_nuclei > 0) else None,
                "failed_flag_rows_in_as_released_mtg_subset": failed_selected,
                "failed_flag_nuclei_in_as_released_mtg_subset": failed_nuclei,
                "module_scores_available": len(scores_by_id),
                "gene_set_size": len(gene_set),
                "genes_mapped_to_matrix": int(len(selected_gene_idx)),
                "_nuclei_by_id": nuclei_by_id,
                "_scores_by_id": scores_by_id,
            }
        return variants


def quantile_summary(values: pd.Series) -> dict:
    v = pd.to_numeric(values, errors="coerce").dropna()
    if v.empty:
        return {"n": 0, "min": None, "median": None, "max": None}
    return {
        "n": int(len(v)),
        "min": float(v.min()),
        "median": float(v.median()),
        "max": float(v.max()),
    }


def summarize_join(ids: set[str], neuron_variant: dict, micro_variant: dict, metadata: pd.DataFrame,
                   cognition: pd.DataFrame, cps: pd.DataFrame, qnp_grey: pd.DataFrame) -> dict:
    neuron_n = neuron_variant["_nuclei_by_id"]
    micro_n = micro_variant["_nuclei_by_id"]
    neuron_scores = neuron_variant["_scores_by_id"]
    micro_scores = micro_variant["_scores_by_id"]
    cohort = {
        donor for donor in ids
        if donor in neuron_n and donor in micro_n
        and neuron_n[donor] >= 20 and micro_n[donor] >= 20
        and donor in neuron_scores and donor in micro_scores
    }
    c = cognition[cognition["Donor ID"].astype(str).isin(cohort)].copy()
    c["Donor ID"] = c["Donor ID"].astype(str)
    by = c.groupby("Donor ID", sort=False)
    latest = c.sort_values("age_vis").groupby("Donor ID", sort=False).tail(1).set_index("Donor ID")
    meta = metadata.copy()
    meta.index = meta.index.astype(str)
    for field in ["Last CASI Score", "Interval from last CASI in months", "Last MMSE Score",
                  "Interval from last MMSE in months", "Last MOCA Score", "Interval from last MOCA in months"]:
        if field in meta:
            pass
    m = meta.loc[list(cohort)]
    ages_last = by["age_vis"].max()
    gap = m["Age at Death"].subtract(ages_last, fill_value=np.nan).dropna()
    visit_counts = by.size()
    age_span = by["age_vis"].max() - by["age_vis"].min()
    direct_fields = ["Last CASI Score", "Interval from last CASI in months", "Last MMSE Score",
                     "Interval from last MMSE in months", "Last MOCA Score", "Interval from last MOCA in months"]
    clinical_fields = ["Age at Death", "Sex", "Years of education", "APOE Genotype", "Cognitive Status",
                       "Overall AD neuropathological Change", "Thal", "Braak", "CERAD score", "RIN", "PMI",
                       "Highest Lewy Body Disease", "LATE", "Atherosclerosis", "Arteriolosclerosis"]
    out = {
        "paired_donors_ge20_each_population": int(len(cohort)),
        "neuron_module_scores_available_in_pair": int(sum(d in neuron_scores for d in cohort)),
        "complement_module_scores_available_in_pair": int(sum(d in micro_scores for d in cohort)),
        "cognitive_rows_in_paired_donors": int(len(c)),
        "cognitive_visits_per_donor_min_median_max": {
            "min": int(visit_counts.min()) if len(visit_counts) else None,
            "median": float(visit_counts.median()) if len(visit_counts) else None,
            "max": int(visit_counts.max()) if len(visit_counts) else None,
        },
        "age_at_visit_years_span_min_median_max": {
            "min": float(age_span.min()) if len(age_span) else None,
            "median": float(age_span.median()) if len(age_span) else None,
            "max": float(age_span.max()) if len(age_span) else None,
        },
        "age_at_last_assessment_to_death_years": {
            "n": int(len(gap)), "min": float(gap.min()) if len(gap) else None,
            "median": float(gap.median()) if len(gap) else None, "max": float(gap.max()) if len(gap) else None,
            "within_1_year": int((gap <= 1).sum()), "within_2_years": int((gap <= 2).sum()),
            "within_3_years": int((gap <= 3).sum()), "within_5_years": int((gap <= 5).sum()),
        },
        "harmonized_domain_any_visit_donors": {
            f: int(by[f].apply(lambda x: x.notna().any()).sum()) for f in ["MEM_E", "EXF_E", "LAN_E", "VSP_E"]
        },
        "harmonized_domain_latest_visit_donors": {
            f: int(latest[f].notna().sum()) if f in latest else 0 for f in ["MEM_E", "EXF_E", "LAN_E", "VSP_E"]
        },
        "harmonized_slope_donors_with_any_value": {
            f: int(by[f].apply(lambda x: x.notna().any()).sum()) for f in
            ["slope_zmem0", "slope_zexf0", "slope_zlan0", "slope_zvsp0", "slope_zcasi_irt0"]
        },
        "direct_cognitive_and_timing_nonmissing_in_pair": {
            f: int(m[f].notna().sum()) for f in direct_fields if f in m
        },
        "direct_cognitive_interval_months": {
            f: quantile_summary(m.loc[m[f].notna(), f]) for f in
            ["Interval from last CASI in months", "Interval from last MMSE in months"] if f in m
        },
        "core_metadata_nonmissing_in_pair": {
            f: int(m[f].notna().sum()) for f in clinical_fields if f in m
        },
        "ADNC_categories_in_pair": {
            str(k): int(v) for k, v in m["Overall AD neuropathological Change"].value_counts(dropna=False).items()
        } if "Overall AD neuropathological Change" in m else {},
        "CPS_local_nonmissing_in_pair": int(cps.reindex(list(cohort))["CPS_Local"].notna().sum()),
        "QNP_grey_matter_nonmissing_in_pair": {
            f: int(qnp_grey.reindex(list(cohort))[f].notna().sum()) for f in
            ["percent AT8 positive area", "number of AT8 positive cells per area",
             "percent 6e10 positive area", "percent Iba1 positive area",
             "number of Iba1 positive cells per area"] if f in qnp_grey
        },
        "_donors": cohort,
    }
    return out


def clean_internal(obj):
    """Remove all in-memory-only identifiers/scores before JSON serialization."""
    if isinstance(obj, dict):
        return {k: clean_internal(v) for k, v in obj.items() if not k.startswith("_")}
    if isinstance(obj, list):
        return [clean_internal(v) for v in obj]
    return obj


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path("/workspace/seaad_analysis/data"))
    parser.add_argument("--module-dir", type=Path, default=Path(__file__).resolve().parent / "module_gene_sets")
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parent / "aggregate_summary.json")
    parser.add_argument("--download", action="store_true", help="download missing official public processed inputs")
    args = parser.parse_args()
    data_dir = args.data_dir
    if args.download:
        fetch_missing(data_dir)
    missing = [name for name, _ in PUBLIC_FILES.values() if not (data_dir / name).exists()]
    if missing:
        raise SystemExit("Missing public input(s): " + ", ".join(missing) + ". Run with --download or set --data-dir.")

    module_sets = {k: read_gmt(args.module_dir / fn, term) for k, (fn, term) in MODULES.items()}
    neuron_variants = summarize_population(data_dir / PUBLIC_FILES["l23it"][0], "L2/3 IT", module_sets["synaptic"])
    micro_variants = summarize_population(data_dir / PUBLIC_FILES["immune"][0], "Micro-PVM", module_sets["complement"])

    metadata = pd.read_excel(data_dir / PUBLIC_FILES["metadata"][0], sheet_name="SEA-AD_Cohort_Metadata")
    metadata = metadata.set_index("Donor ID")
    cognition = pd.read_excel(data_dir / PUBLIC_FILES["cognition"][0], sheet_name="in")
    cognition["Donor ID"] = cognition["Donor ID"].astype(str)
    cps_all = pd.read_excel(data_dir / PUBLIC_FILES["cps"][0], sheet_name="Travaglini 2026")
    cps_mtg = cps_all[cps_all["Brain Region"].astype(str).eq("MTG")].set_index("Donor ID")
    qnp = pd.read_excel(data_dir / PUBLIC_FILES["qnp"][0], sheet_name="MTG")
    qnp_grey = qnp[qnp["analysis region"].astype(str).eq("Grey matter")].set_index("Donor ID")

    cohort_ids = set(metadata.index.astype(str)) & set(cognition["Donor ID"]) & set(cps_mtg.index.astype(str)) & set(qnp_grey.index.astype(str))
    # IDs in source sheets are never emitted or stored in the result.
    def variant_summary(name: str) -> dict:
        nv = neuron_variants[name]
        mv = micro_variants[name]
        eligible = {
            donor for donor in cohort_ids
            if donor in nv["_nuclei_by_id"] and donor in mv["_nuclei_by_id"]
            and nv["_nuclei_by_id"][donor] >= 20 and mv["_nuclei_by_id"][donor] >= 20
            and donor in nv["_scores_by_id"] and donor in mv["_scores_by_id"]
        }
        join = summarize_join(eligible, nv, mv, metadata, cognition, cps_mtg, qnp_grey)
        threshold_counts = {}
        for threshold in [20, 50, 100, 200]:
            pair = {
                donor for donor in cohort_ids
                if donor in nv["_nuclei_by_id"] and donor in mv["_nuclei_by_id"]
                and nv["_nuclei_by_id"][donor] >= threshold and mv["_nuclei_by_id"][donor] >= 20
                and donor in nv["_scores_by_id"] and donor in mv["_scores_by_id"]
            }
            threshold_counts[f"L2_3_IT_ge_{threshold}_and_Micro_PVM_ge_20"] = int(len(pair))
        return {
            "neuronal_population": nv,
            "microglia_candidate_population": mv,
            "paired_join": join,
            "paired_donors_by_neuronal_nuclei_threshold": threshold_counts,
        }

    # `as_released` retains the official processed object's rows. A second
    # sensitivity excludes any pseudobulk group with the not-fully-documented
    # experiment_component_failed flag; both are reported transparently.
    results = {
        "release_and_scope": {
            "processed_pseudobulk_release_date": "2026-06-22",
            "current_official_files_checked": "2026-09-30",
            "public_processed_inputs_only": True,
            "controlled_raw_data_accessed": False,
            "participant_level_output_written": False,
            "hypothesis_test_or_association_model_run": False,
            "module_score_formula": "mean(log2(CPM + 1)) across mapped genes after summing raw UMI pseudobulk rows by donor and MTG population",
            "primary_minimum_nuclei_per_population": 20,
            "failure_flag_handling": "as-released primary plus sensitivity excluding experiment_component_failed rows; source notebook does not establish whether this flag is RNA-specific",
        },
        "inputs": {k: {"file": name, "url": url} for k, (name, url) in PUBLIC_FILES.items()},
        "populations": {
            "neuronal": "L2/3 IT (L2/3 intratelencephalic glutamatergic subclass)",
            "microglia_candidate": "Micro-PVM supertype family in the official Immune pseudobulk object",
        },
        "gene_sets": {
            "synaptic": {"name": MODULES["synaptic"][1], "source_version": "MSigDB v2025.1.Hs", "genes_in_set": len(module_sets["synaptic"])},
            "complement": {"name": MODULES["complement"][1], "source_version": "MSigDB v2025.1.Hs", "genes_in_set": len(module_sets["complement"])},
        },
        "as_released": variant_summary("as_released"),
        "exclude_failed_flag_sensitivity": variant_summary("exclude_failed_flag"),
        "public_cognition_cohort": {
            "rows": int(len(cognition)), "donors": int(cognition["Donor ID"].nunique()),
            "visits": int(cognition["visit"].nunique()), "age_at_visit_range_years": [int(cognition["age_vis"].min()), int(cognition["age_vis"].max())],
            "donor_visits_min_median_max": [int(cognition.groupby("Donor ID").size().min()), float(cognition.groupby("Donor ID").size().median()), int(cognition.groupby("Donor ID").size().max())],
            "age_span_years_min_median_max": [int((cognition.groupby("Donor ID")["age_vis"].max()-cognition.groupby("Donor ID")["age_vis"].min()).min()), float((cognition.groupby("Donor ID")["age_vis"].max()-cognition.groupby("Donor ID")["age_vis"].min()).median()), int((cognition.groupby("Donor ID")["age_vis"].max()-cognition.groupby("Donor ID")["age_vis"].min()).max())],
            "row_nonmissing_counts": {f: int(cognition[f].notna().sum()) for f in ["MEM_E", "MEM_E_SE", "EXF_E", "EXF_E_SE", "LAN_E", "LAN_E_SE", "VSP_E", "VSP_E_SE", "slope_zmem0", "slope_zexf0", "slope_zlan0", "slope_zvsp0", "slope_zcasi_irt0"]},
        },
        "public_pathology_cohort": {
            "metadata_donors": int(metadata.index.nunique()),
            "cps_mtg_donors": int(cps_mtg.index.nunique()),
            "cps_mtg_rows": int(len(cps_mtg)),
            "cps_local_nonmissing": int(cps_mtg["CPS_Local"].notna().sum()),
            "cps_local_range_median": quantile_summary(cps_mtg["CPS_Local"]),
            "qnp_mtg_rows": int(len(qnp)), "qnp_mtg_donors": int(qnp["Donor ID"].nunique()),
            "qnp_grey_matter_donors": int(qnp_grey.index.nunique()),
            "qnp_grey_matter_nonmissing": {f: int(qnp_grey[f].notna().sum()) for f in ["percent AT8 positive area", "number of AT8 positive cells per area", "percent 6e10 positive area", "percent Iba1 positive area", "number of Iba1 positive cells per area"] if f in qnp_grey},
            "metadata_selected_nonmissing": {f: int(metadata[f].notna().sum()) for f in ["Age at Death", "Sex", "Years of education", "APOE Genotype", "Cognitive Status", "Last CASI Score", "Interval from last CASI in months", "Last MMSE Score", "Interval from last MMSE in months", "Last MOCA Score", "Interval from last MOCA in months", "Overall AD neuropathological Change", "Thal", "Braak", "CERAD score", "RIN", "PMI", "Highest Lewy Body Disease", "LATE", "Atherosclerosis", "Arteriolosclerosis"] if f in metadata},
            "adnc_categories": {str(k): int(v) for k, v in metadata["Overall AD neuropathological Change"].value_counts(dropna=False).items()},
            "clinical_cognitive_status_categories": {str(k): int(v) for k, v in metadata["Cognitive Status"].value_counts(dropna=False).items()},
        },
        "terms_and_attribution": {
            "sea_ad_data_page": "https://brain-map.org/consortia/sea-ad/our-data",
            "allen_terms": "https://alleninstitute.org/terms-of-use/",
            "allen_citation_policy": "https://alleninstitute.org/citation-policy/",
            "mSigDB_license": "https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp",
        },
    }
    result = clean_internal(results)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    print(f"AGGREGATE_OUTPUT={args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
