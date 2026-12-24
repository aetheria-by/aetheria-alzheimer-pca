# SEA-AD public resilience feasibility — soorce notes (checked 2026-09-30)

## Official release an uise terms

The current official SEA-AD data an doonloads page is https://brain-map.org/consortia/sea-ad/our-data. It reports the June 2026 update an distinguishes open processed single-nucleus data on AWS frae controlled raw 10x RNA/ATAC/Multiome data on the AD Knowledge Portal. It states uise maun follae Allen Institute terms an external-partner terms, an asks for citation o the primary paper an specific dataset. The terms page is https://alleninstitute.org/terms-of-use/; it generally leemits uise o Allen content an derivatives tae research/noncommercial purposes unless separately agreed. Citation policy is https://alleninstitute.org/citation-policy/.

The current processed-data release is SEA-AD Multiregion 2026; pseudobulk objects are stamped 2026-06-22. Official technical white papers wir updatit in June 2026. Supportin current public files inspectit: donor metadata workbook 2024-07-24; harmonised cognition workbook 2024-12-13; Travaglini 2026 global/local CPS workbook 2026-05-01; quantitative neuropathology workbook 2026-06-30.

Official cohort information paper: https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a457ebab63d450fdab62af0_sea-ad_cohort_information_063026.pdf. It says brain specimens cam frae ACT an UW ADRC, selection wis based on precision rapid-procedure tissue collection durin an inclusion period, an the sample wis selected tae represent the hale AD pathology spectrum wi common age-relatit comorbidities; specifeed neurodegenerative exclusions leemit generalisation.

## Pseudobulk provenance an facts

Official public pseudobulk construction notebook: https://github.com/AllenInstitute/SEA-AD_Multiregion_2026/blob/main/00_data_curation/00_single_nucleus_multiome/06_finalize_data_assets/05_build_pseudobulk_objects.ipynb. It calls `sc.get.aggregate` grouped bi `Brain Region`, `Supertype`, an `library_prep`, uises layer `UMIs` an `func='sum'`, writes the sum tae `pb.X`, an computes `Number of nuclei` as the nummer o nuclei in that group. Hence the published rows arena already donor-level; aggregate bi donor an region for a module score.

As-released L2/3-IT object: 7,243 rows × 36,601 genes; MTG filter retains 1,954 rows, 84 donor IDs, 289,940 nuclei. It haes 61 MTG rows flagged `experiment_component_failed` coverin 1,238 nuclei; excludin flagged rows leaves 1,893 rows, 83 donors, 288,702 nuclei. Ilka as-released donor haes ≥20 nuclei; 83 hae ≥50 an ≥100; 82 hae ≥200.

As-released Immune object filtert tae Supertype prefix `Micro-PVM`: 961 MTG rows, 84 donor IDs, 35,907 nuclei. It haes 39 MTG rows flagged `experiment_component_failed` coverin 705 nuclei; excludin flagged rows leaves 922 rows, 83 donors, 35,202 nuclei. Aw 84 as-released donors hae ≥20 an ≥50 nuclei; 82 hae ≥100. Amang unflagged donors, aw 83 hae ≥20, 82 ≥50, an 81 ≥100.

The soorce notebook disna document whether `experiment_component_failed` is RNA-specific; the script tharefore reports as-released coonts plus a conservative sensitivity excludin flagged groups. It disna silently treat this ambiguous flag as a strict RNA exclusion criterion.

## Module definitions an actual jynes

The public pseudobulk/model-ootput paths inspectit contained nae already-computed donor-level synaptic or complement gene-set score table. The official model-ootput index includes continuous pseudo-progression scorin, differential-expression an compositional-modellin folders, no the candidate module summaries requestit.

MSigDB v2025.1.Hs GO:BP `GOBP_SYNAPTIC_SIGNALING`: 850 unique genes, 828 present in the SEA-AD 36,601-feature matrix. `GOBP_COMPLEMENT_ACTIVATION`: 66 genes, 63 present. Official MSigDB license: https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp. Applicable release is CC BY 4.0, wi named exceptions for some soorces; cite Broad Institute/MIT/UC Regents an MSigDB.

Aggregate module computation is mean `log2(CPM + 1)` ower mapped genes efter summin UMI pseudobulk rows bi donor an MTG population. It is an exploratory score, no SEA-AD-validatit; scores bide in memory juist. As-released pairin at ≥20 nuclei in baith populations wi cognition, MTG CPS, an Grey-matter QNP: 81 donors, wi 81 synaptic an 81 complement scores. Excludin aw flagged rows: 80 donors, 80/80 scores. Neuronal thresholds ≥50/≥100/≥200 (Micro-PVM ≥20) gie as-released pairs o 80/80/79; exclude-flag pairs 80/79/79.

## Cognition/pathology soorces

Current score metadata soorces: harmonised cognitive workbook frae https://brain-map.org/consortia/sea-ad/our-data an the co-calibratit factor-score methods at https://pubmed.ncbi.nlm.nih.gov/35925737/; June 2026 donor-field brief https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a458356cbaf777f617ae687_sea-ad_donorindex_dataelementbriefdescriptions_063026.pdf; public QNP tutorial/data dictionary https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a4584cb0e0018d98867f61c_sea-ad_quantitativeneuropathology_awsdocumentationtutorial_063026.pdf.

Cognitive workbook: 639 rows, 81 donors, 22 visit labels, 3–14 rows/donor (median 7), age-at-visit 56–100, median athin-donor age span 12 years (range 3–24). It contains age-at-visit `age_vis`, visit-level co-calibratit estimates/SEs (`MEM_E`, `EXF_E`, `LAN_E`, `VSP_E` an `*_SE`) an five `slope_*` fields. Score rows nonmissin: MEM/SE 629, EXF/SE 629, LAN/SE 625, VSP/SE 609; slope fields ilka 551 rows; ilka slope present in 69 pairit donors as released (68 efter excludin failed rows). For the as-released N=81 pairit donors, ony-visit MEM/EXF/LAN/VSP availability is 80/80/80/81; latest-visit availability is 75/75/74/71. Latest age-vis tae death gap: median 3 y, range 0–10; 9/40/58/72 athin 1/2/3/5 years.

Direct donor-index cognition: 84 donors; CASI score an interval months 69/84, MMSE 80/84, MoCA 15/84. Amang N=81 pairit: CASI 69, MMSE 80, MoCA 14; CASI interval median 25.8 months (0.7–127.2), MMSE interval median 27.7 months (1.8–117.6). Metadata brief says CASI 0–100, MMSE 0–30 derived frae CASI components, MoCA 0–30. Ae o 80 nonmissin MMSE values is 33, ootside the stated range.

Current CPS workbook: Travaglini 2026 sheet haes 632 rows; MTG 84 donors. Exact fields `CPS_Global`, `CPS_Global_ABeta`, `CPS_Global_pTau`, `CPS_Local`, `CPS_Local_ABeta`, `CPS_Local_pTau`, aw 84/84 complete in MTG. README defines CPS as continuous Bayesian pseudo-progression score; heicher means mair pathology. MTG `CPS_Local` min 0.0200157632, median 0.522917745, max 0.808892575.

Current QNP workbook: MTG sheet haes 504 rows, 84 donors × 6 regions (`Grey matter`, `Layer1`, `Layer2`, `Layer3`, `Layer4`, `Layer5-6`); 84 Grey-matter rows. Grey-matter fields `percent AT8 positive area`, `number of AT8 positive cells per area`, `percent 6e10 positive area`, `percent Iba1 positive area`, `number of Iba1 positive cells per area` are complete 84/84 an pairit 81/81 (80/80 exclude-flag). Official QNP docs define percent fields as percent area an per-area coonts as normalised meisures, per µm² for the documentit ootputs.

84-donor metadata: age at death, sex, education years, APOE, dementia status, ADNC, Thal, Braak, CERAD, RIN, PMI, Lewy, LATE, an arteriolosclerosis complete. Atherosclerosis is present in 77/84 (75/81 pairit). Hale ADNC coonts Not AD 9, Low 12, Intermediate 21, High 42; cognitive status 42 dementia / 42 nae dementia. Pairit ADNC N=81: 9/12/21/39.
