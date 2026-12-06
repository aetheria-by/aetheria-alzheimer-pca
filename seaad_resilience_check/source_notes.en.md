# SEA-AD public resilience feasibility — source notes (checked 2026-09-30)

## Official release and use terms

The current official SEA-AD data and downloads page is https://brain-map.org/consortia/sea-ad/our-data. It reports the June 2026 update and distinguishes open processed single-nucleus data on AWS from controlled raw 10x RNA/ATAC/Multiome data on the AD Knowledge Portal. It states use must follow Allen Institute terms and external-partner terms, and asks for citation of the primary paper and specific dataset. The terms page is https://alleninstitute.org/terms-of-use/; it generally limits use of Allen content and derivatives to research/noncommercial purposes unless separately agreed. Citation policy is https://alleninstitute.org/citation-policy/.

The current processed-data release is SEA-AD Multiregion 2026; pseudobulk objects are stamped 2026-06-22. Official technical white papers were updated in June 2026. Supporting current public files inspected: donor metadata workbook 2024-07-24; harmonised cognition workbook 2024-12-13; Travaglini 2026 global/local CPS workbook 2026-05-01; quantitative neuropathology workbook 2026-06-30.

Official cohort information paper: https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a457ebab63d450fdab62af0_sea-ad_cohort_information_063026.pdf. It says brain specimens came from ACT and UW ADRC, selection was based on precision rapid-procedure tissue collection during an inclusion period, and the sample was selected to represent the full AD pathology spectrum with common age-related comorbidities; specified neurodegenerative exclusions limit generalisation.

## Pseudobulk provenance and facts

Official public pseudobulk construction notebook: https://github.com/AllenInstitute/SEA-AD_Multiregion_2026/blob/main/00_data_curation/00_single_nucleus_multiome/06_finalize_data_assets/05_build_pseudobulk_objects.ipynb. It calls `sc.get.aggregate` grouped by `Brain Region`, `Supertype`, and `library_prep`, uses layer `UMIs` and `func='sum'`, writes the sum to `pb.X`, and computes `Number of nuclei` as the number of nuclei in that group. Hence the published rows are not already donor-level; aggregate by donor and region for a module score.

As-released L2/3-IT object: 7,243 rows × 36,601 genes; MTG filter retains 1,954 rows, 84 donor IDs, 289,940 nuclei. It has 61 MTG rows flagged `experiment_component_failed` covering 1,238 nuclei; excluding flagged rows leaves 1,893 rows, 83 donors, 288,702 nuclei. Every as-released donor has ≥20 nuclei; 83 have ≥50 and ≥100; 82 have ≥200.

As-released Immune object filtered to Supertype prefix `Micro-PVM`: 961 MTG rows, 84 donor IDs, 35,907 nuclei. It has 39 MTG rows flagged `experiment_component_failed` covering 705 nuclei; excluding flagged rows leaves 922 rows, 83 donors, 35,202 nuclei. All 84 as-released donors have ≥20 and ≥50 nuclei; 82 have ≥100. Among unflagged donors, all 83 have ≥20, 82 ≥50, and 81 ≥100.

The source notebook does not document whether `experiment_component_failed` is RNA-specific; the script therefore reports as-released counts plus a conservative sensitivity excluding flagged groups. It does not silently treat this ambiguous flag as a strict RNA exclusion criterion.

## Module definitions and actual joins

The public pseudobulk/model-output paths inspected contained no already-computed donor-level synaptic or complement gene-set score table. The official model-output index includes continuous pseudo-progression scoring, differential-expression and compositional-modelling folders, not the candidate module summaries requested.

MSigDB v2025.1.Hs GO:BP `GOBP_SYNAPTIC_SIGNALING`: 850 unique genes, 828 present in the SEA-AD 36,601-feature matrix. `GOBP_COMPLEMENT_ACTIVATION`: 66 genes, 63 present. Official MSigDB license: https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp. Applicable release is CC BY 4.0, with named exceptions for some sources; cite Broad Institute/MIT/UC Regents and MSigDB.

Aggregate module computation is mean `log2(CPM + 1)` over mapped genes after summing UMI pseudobulk rows by donor and MTG population. It is an exploratory score, not SEA-AD-validated; scores remain in memory only. As-released pairing at ≥20 nuclei in both populations with cognition, MTG CPS, and Grey-matter QNP: 81 donors, with 81 synaptic and 81 complement scores. Excluding all flagged rows: 80 donors, 80/80 scores. Neuronal thresholds ≥50/≥100/≥200 (Micro-PVM ≥20) give as-released pairs of 80/80/79; exclude-flag pairs 80/79/79.

## Cognition/pathology sources

Current score metadata sources: harmonised cognitive workbook from https://brain-map.org/consortia/sea-ad/our-data and the co-calibrated factor-score methods at https://pubmed.ncbi.nlm.nih.gov/35925737/; June 2026 donor-field brief https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a458356cbaf777f617ae687_sea-ad_donorindex_dataelementbriefdescriptions_063026.pdf; public QNP tutorial/data dictionary https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a4584cb0e0018d98867f61c_sea-ad_quantitativeneuropathology_awsdocumentationtutorial_063026.pdf.

Cognitive workbook: 639 rows, 81 donors, 22 visit labels, 3–14 rows/donor (median 7), age-at-visit 56–100, median within-donor age span 12 years (range 3–24). It contains age-at-visit `age_vis`, visit-level co-calibrated estimates/SEs (`MEM_E`, `EXF_E`, `LAN_E`, `VSP_E` and `*_SE`) and five `slope_*` fields. Score rows nonmissing: MEM/SE 629, EXF/SE 629, LAN/SE 625, VSP/SE 609; slope fields each 551 rows; each slope present in 69 paired donors as released (68 after excluding failed rows). For the as-released N=81 paired donors, any-visit MEM/EXF/LAN/VSP availability is 80/80/80/81; latest-visit availability is 75/75/74/71. Latest age-vis to death gap: median 3 y, range 0–10; 9/40/58/72 within 1/2/3/5 years.

Direct donor-index cognition: 84 donors; CASI score and interval months 69/84, MMSE 80/84, MoCA 15/84. Among N=81 paired: CASI 69, MMSE 80, MoCA 14; CASI interval median 25.8 months (0.7–127.2), MMSE interval median 27.7 months (1.8–117.6). Metadata brief says CASI 0–100, MMSE 0–30 derived from CASI components, MoCA 0–30. One of 80 nonmissing MMSE values is 33, outside the stated range.

Current CPS workbook: Travaglini 2026 sheet has 632 rows; MTG 84 donors. Exact fields `CPS_Global`, `CPS_Global_ABeta`, `CPS_Global_pTau`, `CPS_Local`, `CPS_Local_ABeta`, `CPS_Local_pTau`, all 84/84 complete in MTG. README defines CPS as continuous Bayesian pseudo-progression score; higher means more pathology. MTG `CPS_Local` min 0.0200157632, median 0.522917745, max 0.808892575.

Current QNP workbook: MTG sheet has 504 rows, 84 donors × 6 regions (`Grey matter`, `Layer1`, `Layer2`, `Layer3`, `Layer4`, `Layer5-6`); 84 Grey-matter rows. Grey-matter fields `percent AT8 positive area`, `number of AT8 positive cells per area`, `percent 6e10 positive area`, `percent Iba1 positive area`, `number of Iba1 positive cells per area` are complete 84/84 and paired 81/81 (80/80 exclude-flag). Official QNP docs define percent fields as percent area and per-area counts as normalised measures, per µm² for the documented outputs.

84-donor metadata: age at death, sex, education years, APOE, dementia status, ADNC, Thal, Braak, CERAD, RIN, PMI, Lewy, LATE, and arteriolosclerosis complete. Atherosclerosis is present in 77/84 (75/81 paired). Full ADNC counts Not AD 9, Low 12, Intermediate 21, High 42; cognitive status 42 dementia / 42 no dementia. Paired ADNC N=81: 9/12/21/39.
