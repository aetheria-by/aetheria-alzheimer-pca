# Aetheria

## Alzheimer SEA-AD

### Studie an resairch materials: aggregate feasibility check, exploratorie analyses an audits

Public repository: aetheria-by/aetheria-alzheimer-pca  
https://www.github.com/aetheria-by/aetheria-alzheimer-pca  
Repository publication date: 5 December 2026  
Leid: Scots (owerzet frae the Portuguese originals; the Portuguese originals ar hauden hale)

> **Important notice.** This document brings thegither exploratorie, aggregate studie an resairch materials anent Alzheimer's an SEA-AD. It disnae mak up a medical, clinical or diagnostic result. Nae causality, protection, resilience or clinical benefit is shawn at ony pynt in this document. The results gaithered here ar exploratorie an aggregate an shuid be read wi that limitation.

This PDF reproduces an organises the content o the repository, wi the calculations, records, checks, analyses, assumptions an appendices o the original material. The Portuguese originals ar hauden hale: the passages quotit ar literal transcriptions an hae no been rewritten. Nae open licence o its ain is grantit bi this repository; the licences an terms citit refer tae the soorces an the data, an maun be observed bi onybody re-uising the material.

## Contents

| Section | Page |
|---|---:|
| Contents | 2 |
| Repository root README | 3 |
| Alzheimer SEA-AD — Studie an Resairch Materials | 3 |
| Scope, notice an general limitations | 4 |
| 2.1. Whit this material is | 4 |
| 2.2. Whit this material isnae | 4 |
| 2.3. Cross-cuttin limitations | 4 |
| Inventory o the 24 files | 5 |
| SEA-AD aggregate feasibility check | 5 |
| SEA-AD resilience feasibility — current public release | 6 |
| SEA-AD aggregate feasibility check | 10 |
| Soorce an provenance notes | 11 |
| SEA-AD public resilience feasibility — soorce notes (checkit 2026-09-30) | 11 |
| Synthetic mathematical demonstration (complement) | 13 |
| NRN1 × longitudinal MEM_E trajectory | 14 |
| Decision ledger — NRN1 | 14 |
| Protocol v1.0 — NRN1 an longitudinal MEM_E trajectory in SEA-AD | 17 |
| MERFISH structural audit | 18 |
| Micro-PVM, synaptic signallin an cognitive trajectory | 20 |
| SEA-AD methodological record — unverified pre-specification chronology | 23 |
| Public SEA-AD verification record (snapshot observed on 2026-09-30) | 25 |
| SEA-AD MTG: exploratorie association atween Micro-PVM an synaptic signallin | 28 |
| Supertype count-based selection an NRN1 × pTau association (v2) | 30 |
| Protocol v2 — count-anely selection o L2/3 IT/MTG supertype an exploratorie NRN1 × local pTau association | 30 |
| Calculations an formulae | 34 |
| Assumptions | 34 |
| Complete aggregate records | 35 |
| A.1. aggregate_summary.json — main counts (feasibility check) | 35 |
| A.2. aggregate_result.json — NRN1 × pTau association (v2) | 35 |
| A.3. NRN1 × MEM_E summaries (gate an primary result) | 36 |
| Scripts: content an verification | 36 |
| References, attribution an terms | 36 |
| Whit wis left oot | 37 |

## Repository root README

The follaein section reproduces literally the repository root README, public repository aetheria-by/aetheria-alzheimer-pca, main branch, as published on 5 December 2026.

### Alzheimer SEA-AD — Studie an Resairch Materials

This repository brings thegither exploratorie, aggregate studie an resairch materials anent Alzheimer's an SEA-AD. The files ar presentit fur studie an resairch anely.

#### Important notice

This material disnae mak up a medical, clinical or diagnostic result.

Nae causality, protection, resilience or clinical benefit is shawn.

The results an notes gaithered here ar exploratorie an aggregate, an shuid be read wi that limitation in mind.

The Portuguese originals ar hauden hale, athoot translation an athoot rewritin o content.

#### Organisation

The 24 original files ar organised bi batch an theme in the folders:

- `seaad_resilience_check/` — README.md, source_notes.md, aggregate_check.py, seaad_resilience_feasibility.md, aggregate_summary.json
- `simulacao_sintetica_complemento/` — simulacao.py, saida_agregada.txt, figura_agregada.png
- `nrn1_mem_e/` — the 5 NRN1 MEM_E files
- `merfish_audit/` — audit_report.md
- `micro_pvm/` — analysis_report.md, preanalysis_protocol.md, source_verification.md, molecular_estimates_forest.png, cognitive_interaction_forest.png, relatorio_agregado_micro_pvm_estudo_pesquisa.md
- `composition_subtype_v2/` — composition_subtype_v2_protocol.md, run_composition_subtype_v2.py, aggregate_result.json, composition_subtype_v2_curie_approval.json

Nae donor identifiers, individual data, wirkin spreadsheets, raw data or excludit v4/NRN1×pTau files ar includit.

#### Soorces, data an attribution

The CC BY-NC 4.0 licence applies anely tae the processed ABC matrix MTG-10X-log2.h5ad (release 20260630) an tae the ABC taxonomy an metadata (20260711) documentit unner that licence, in addition tae the Allen Institute terms. The SEA-AD pseudobulks o 22/06/2026, the CPS workbook, the donor, cognition an neuropathology workbooks an the MERFISH object follae the Allen Institute terms an citation policy, wi nae CC BY-NC 4.0 attributit tae thaim. MSigDB sets ar unner CC BY 4.0, wi possible additional restrictions on third-party soorce sets, an Gene Ontology is unner CC BY 4.0.

Cite the specific SEA-AD dataset uised, the primary publication Gabitto et al. (2024), DOI 10.1038/s41593-024-01774-5, an the applicable MSigDB sets, in accordance wi the citation policies an the correspondin terms.

Allen Institute Terms: https://alleninstitute.org/terms-of-use/

#### Licence fur this repository

Nae open licence o its ain is grantit bi this repository. The licences an terms abuin refer tae the soorces an data citit, an maun be observed bi onybody re-uising the material.

## Scope, notice an general limitations

### 2.1. Whit this material is

Studie an resairch material, exploratorie an aggregate, on Alzheimer's an SEA-AD (Seattle Alzheimer’s Disease Brain Cell Atlas), in the middle temporal gyrus (MTG).

The files war selectit bi partial, read-anely screenin, an sent in fower batches (20:52, 20:54, 20:59 an 21:03) an ae additional report (21:08) on 5 December 2026. The screenin disnae amoont tae approval fur publication or tae complete certification o the collection.

The Portuguese originals ar hauden hale. This translation wis prepared frae the Portuguese originals.

### 2.2. Whit this material isnae

It isnae a medical, clinical or diagnostic result. – It disnae demonstrate causality, protection, resilience, synaptic pruning, clinical benefit or therapeutic effect. – Nae analysis here is confirmatory: the analyses ar post-hoc an exploratorie, wi nominal p values, athoot correction fur multiplicity (unless Benjamini–Hochberg correction is expressly indicatit fur the tests in question).

The inferential unit is the donor. Cell or nucleus counts ar niver independent units. – The Micro-PVM label disnae separate microglia frae perivascular macrophages; nae result may be presentit as specific tae microglia alane.

### 2.3. Cross-cuttin limitations

Cross-sectional an observational design: cognition an clinical follae-up happen afore daith, whauras RNA an pathology ar measurit in terminal tissue. Association disnae establish temporality or causality.

Selectit cohort (ACT an UW ADRC), bi tissue-collection timin an exclusions, tae span the Alzheimer pathology spectrum — it isnae a random sample o the population; generalisation is limitit.

Residual confoundin, cohort heterogeneity, cell composition, RNA quality an sample selection limit interpretation an transportability o the results.

Nae individual data, donor identifier, per-participant row, workbook, matrix, pseudobulk, checkpoint or controlled data accompanies this material.

The NRN1×pTau v4 set (protocol_v4.md, run_candidate_v4.py an results/aggregate_result.json) wis left oot acause o a documentary inconsistency atween protocol an execution in the workspace, tae be reconciled afore ony disclosure. The Phase 0 output JSON haed nae proven independent audit in this screenin.

Three optional screenin context notes (literature syntheses) war no includit, sae as no tae replace new computational wirk wi a review o articles.

## Inventory o the 24 files

Aw files ablow ar in the public repository, wi original names an contents preserved. Sizes as received.

| File (repository path) | Size |
|---|---:|
| seaad_resilience_check/README.md | 3,860 bytes |
| seaad_resilience_check/source_notes.md | 8,656 bytes |
| seaad_resilience_check/seaad_resilience_feasibility.md | 17,319 bytes |
| seaad_resilience_check/aggregate_check.py | 23,139 bytes |
| seaad_resilience_check/aggregate_summary.json | 13,277 bytes |
| nrn1_mem_e/NRN1_decision_ledger_2026-10-01_final_v2.download.md | 4,390 bytes |
| nrn1_mem_e/NRN1_MEM_E_posthoc_report_2026-10-01.md | 5,370 bytes |
| nrn1_mem_e/NRN1_MEM_E_posthoc_protocol_v1_2026-10-01.md | 4,214 bytes |
| nrn1_mem_e/nrn1_mem_e_gate_summary.json | 5,206 bytes |
| nrn1_mem_e/nrn1_mem_e_primary_summary.json | 3,127 bytes |
| merfish_audit/audit_report.md | 6,890 bytes |
| micro_pvm/analysis_report.md | 9,072 bytes |
| micro_pvm/preanalysis_protocol.md | 6,931 bytes |
| micro_pvm/source_verification.md | 11,499 bytes |
| micro_pvm/relatorio_agregado_micro_pvm_estudo_pesquisa.md | 5,968 bytes |
| micro_pvm/molecular_estimates_forest.png | 74,828 bytes |
| micro_pvm/cognitive_interaction_forest.png | 84,798 bytes |
| composition_subtype_v2/composition_subtype_v2_protocol.md | 15,023 bytes |
| composition_subtype_v2/run_composition_subtype_v2.py | 41,618 bytes |
| composition_subtype_v2/aggregate_result.json | 3,569 bytes |
| composition_subtype_v2/composition_subtype_v2_curie_approval.json | 384 bytes |
| simulacao_sintetica_complemento/simulacao.py | 7,891 bytes |
| simulacao_sintetica_complemento/saida_agregada.txt | 1,129 bytes |
| simulacao_sintetica_complemento/figura_agregada.png | 201,920 bytes |

*Table 1. Complete inventory: 24 files in 6 folders.*

## SEA-AD aggregate feasibility check

Soorce: seaad_resilience_check/ (README.md, seaad_resilience_feasibility.md, source_notes.md, aggregate_check.py, aggregate_summary.json).

### SEA-AD resilience feasibility — current public release

The public processed SEA-AD data support an exploratorie donor-level analysis o cognition conditional on Alzheimer pathology, but no a causal or confirmatory claim o “resilience.” Uisin the June 2026 L2/3-IT neuronal an Micro-PVM immune pseudobulk inputs, a permissive minimum o 20 nuclei in ilka MTG population, an the posted cognitive/pathology files, the as-released join hauds 81 donors wi computable synaptic an complement candidate scores. A conservative sensitivity that draps aw pseudobulk groups merkit experiment_component_failed hauds 80 donors. I derived scores anely tae verify feasibility an aggregate coverage; nae association model, hypothesis test, or participant-level result wis produced.

#### Release, soorce, an terms

The current public dataset reviewed here is the SEA-AD Multiregion 2026 processed release: the twa pseudobulk objects ar stamped 2026-06-22; the official data portal an technical white papers war updated in June 2026. The neuronal input is SEAAD_L23-IT_…_pseudobulked.2026-06-22.h5ad (L2/3 IT); the immune input is SEAAD_Immune_…_pseudobulked.2026-06-22.h5ad. The supportin files uised war the harmonised cognition workbook dated 2024-12-13, donor metadata dated 2024-07-24 (wi a June 2026 field-description brief), the Travaglini multiregion CPS workbook dated 2026-05-01, an the quantitative neuropathology workbook dated 2026-06-30. The official SEA-AD data page (https://brain-map.org/consortia/sea-ad/our-data) distinguishes open processed data frae controlled raw 10x data; this check uised anely the public processed objects an public workbooks, no the controlled Synapse raw-data resource.

The official pseudobulk construction notebook (https://github.com/AllenInstitute/SEA-AD_Multiregion_2026/blob/main/00_data_curation/00_single_nucleus_multiome/06_finalize_data_assets/05_build_pseudobulk_objects.ipynb) documents groupin bi Brain Region, Supertype, an library_prep, summin the UMIs layer, writin the sums tae X, an recordin the group’s cell count in Number of nuclei. The public June 2026 single-cell tutorial (https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a458531b71c8d1b58bf9235_sea-ad_singlecellprofiling-awsdocumentationtutorial_06302026.pdf) describes the separate cell-level object fields an data formats. Sae the public pseudobulk X is an integer raw-UMI sum frae processed nuclei, no a ready-made normalised gene-set score an no controlled raw sequencing data.

SEA-AD requires uise unner the Allen Institute Terms of Use (https://alleninstitute.org/terms-of-use/) an attribution unner its Citation Policy (https://alleninstitute.org/citation-policy/); the data page asks uisers tae cite baith the primary publication an the specific dataset. Thir terms permit research/noncommercial uise, subject tae the stated restrictions. The twa external GO gene sets uised tae mak candidate scores ar frae MSigDB v2025.1.Hs; its license terms (https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp) apply (CC BY 4.0 fur the relevant release, wi additional restrictions fur certain named soorce collections). The bundled gene-set files ar attributit in the reproducibility folder.

#### Public inputs an actual donor overlap

The published pseudobulk groupin is library-prep × region × supertype, sae it maun be summed athort rows within donor an region afore a donor-level module can be joined tae clinical outcomes. The main neuronal choice is L2/3 IT, a glutamatergic cortical subclass wi far better MTG coverage than the exploratorie L5-ET alternative. The Micro-PVM population is retained anely as a candidate complement-bearin immune compartment; the taxonomy label disnae justify treatin it as a pure microglia-anely population.

| MTG input, as released | Pseudobulk groups/rows | Donors wi data | Number o nuclei total | Donors wi >=20 nuclei | Candidate set genes measurit |
|---|---:|---:|---:|---:|---|
| L2/3 IT neuronal subclass | 1,954 | 84 | 289,940 | 84 | Synaptic signaling: 828/850 |
| Micro-PVM subset o Immune object | 961 | 84 | 35,907 | 84 | Complement activation: 63/66 |

Thare is nae precomputed donor-level synaptic or complement module-score file in the public pseudobulk objects inspectit. The minimal processin is tae filter tae MTG an the chosen cell population, sum the public integer UMI pseudobulks bi donor (an chosen subtype), normalise bi donor library size, compute a transparent gene-set summary, an join bi donor tae cognition an pathology. Fur the feasibility check I uised mean log2(CPM + 1) athort mapped genes efter donor-level summation. This is an analyst-defined exploratorie score, no a SEA-AD-validated module; it wis computed in memory an anely aggregate counts war saved. The MSigDB GO:BP synaptic-signaling set (https://www.gsea-msigdb.org/gsea/msigdb) haes 850 genes, 828 present amang SEA-AD’s 36,601 features; the complement-activation set haes 66 genes, 63 present.

| Join rule | As-released pseudobulk | Excludin ilka row flagged experiment_component_failed |
|---|---:|---:|
| Eligible donors in ilka MTG RNA population at >=20 nuclei | 84 neuronal; 84 Micro-PVM | 83 neuronal; 83 Micro-PVM |
| Baith module scores + ony cognitive record + MTG CPS/QNP | 81 donors | 80 donors |
| Paired donors gin neuronal threshold is raised tae >=50 nuclei (Micro-PVM bides >=20) | 80 | 80 |
| Paired donors gin neuronal threshold is raised tae >=100 nuclei | 80 | 79 |
| Paired donors gin neuronal threshold is raised tae >=200 nuclei | 79 | 79 |

The flag’s RNA-specific meanin isnae explained in the public pseudobulk notebook. In the MTG subsets, 61 neuronal rows (1,238 nuclei) an 39 Micro-PVM rows (705 nuclei) cairry the flag. Acause the official object is awready the posted processed pseudobulk an the construction notebook disnae say tae exclude thir rows, 81 is the as-released count; 80 is the conservative sensitivity count. The count isnae driven bi the 20-nucleus threshold—aw includit donors exceed
 it—but bi the overlap wi available cognition an pathology. The earlier L5-ET alternative haed lower coverage (75 donors wi ony MTG nuclei an 46 wi >=20); the final primary choice is L2/3 IT. The muckle larger L2/3-IT cell-level file wisnae needit; anely its ~337 MB public pseudobulk wis uised.

#### Cognitive fields, scale, timin, an missinness

The official harmonised cognition workbook (https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/68debdfd4748b7546943a7b4_sea-ad_cohort_harmonized_cognitive_scores_20241213.xlsx) haes 639 assessment records frae 81 donors, wi 22 visit labels. Ilka donor haes 3–14 records (median 7); age_vis spans ages 56–100 years, wi a median within-donor assessment span o 12 years (range 3–24). The uisefu fields ar study, visit, age_vis, the domain estimates MEM_E, EXF_E, LAN_E, VSP_E, thair correspondin *_SE fields, an the slope columns slope_zmem0, slope_zexf0, slope_zlan0, slope_zvsp0, an slope_zcasi_irt0.

The domain fields ar co-calibrated psychometric factor estimates wi standard errors, on a common cross-studie metric raither than raw instrument pynts; thay hae nae physical unit. The unnerlyin harmonisation method estimates factor scores an thair standard errors, as described in the cognitive harmonisation methods paper (https://pubmed.ncbi.nlm.nih.gov/35925737/). age_vis is age in years. The workbook’s column names alane dinnae fully document the unit or fittin windae fur the precomputed slope_* fields, sae a later analysis shuid aither verify thae definitions or re-estimate trajectories frae visit-level *_E, *_SE, an age_vis raither than assumin a slope unit.

Amang the 81 as-released paired donors, at least ae visit haes a nonmissin memory estimate fur 80, executive-function estimate fur 80, language estimate fur 80, an visuospatial estimate fur 81. The latest available visit haes nonmissin MEM_E fur 75, EXF_E fur 75, LAN_E fur 74, an VSP_E fur 71. Ilka ane o the five precomputed slope fields is present fur 69 donors; unner the failed-row sensitivity, this is 68/80. The 81 donors contribute 639 repeated records, no 639 independent fowk, an shuid be modelled wi within-donor dependence.

The donor metadata forby provides Last CASI Score (documentit 0–100), Last MMSE Score (documentit 0–30 an derived frae CASI components), an Last MOCA Score (documentit 0–30), wi Interval from last … in months. In the 81-donor join, CASI an its interval ar present fur 69, MMSE an its interval fur 80, an MoCA an its interval fur 14. The median daith interval is 25.8 months fur CASI (range 0.7–127.2) an 27.7 months fur MMSE (1.8–117.6). Ane o the 80 nonmissin MMSE values exceeds the documentit 0–30 range (observed maximum 33), sae direct MMSE values warrant a wee data-quality check afore modellin.

Uisin the maximum age_vis per donor, the latest harmonised assessment precedes daith bi a median o 3 years (range 0–10): 9/81 ar within 1 year, 40/81 within 2 years, 58/81 within 3 years, an 72/81 within 5 years. This is close eneuch tae support an operational longitudinal trajectory endin near daith fur mony donors, but it isnae contemporaneous fur aw. In particular, the direct-test interval distributions hae lang tails, an missinness/visit timin may be informative.

#### Neuropathology fields an measurement

The current CPS workbook’s Travaglini 2026 sheet haes 84 MTG donor rows an complete values fur CPS_Global, CPS_Global_ABeta, CPS_Global_pTau, CPS_Local, CPS_Local_ABeta, an CPS_Local_pTau. The README defines CPS as a continuous Bayesian pseudo-progression metric frae least tae maist pathological, wi higher values meanin greater burden. Fur a question aboot MTG synaptic RNA, CPS_Local is the region-matched primary pathology axis; it is a model score, no a physical assay unit. Its observed MTG range is 0.020–0.809 (median 0.523), wi nae missin values. The global score is brain-wide; CPS_Local_ABeta an CPS_Local_pTau ar uisefu components but shuidnae aw be entered simultaneously wi CPS_Local in a wee model.

The June 30 quantitative-neuropathology workbook provides an MTG sheet wi 504 rows: 84 donors × six analysis regions (Grey matter, Layer1, Layer2, Layer3, Layer4, Layer5-6). Ilka donor haes a Grey matter row. Uisefu exact fields include percent AT8 positive area (pTau), number o AT8 positive cells per area, percent 6e10 positive area (Aβ), percent Iba1 positive area, an number o Iba1 positive cells per area. The official QNP tutorial/data dictionary (https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a4584cb0e0018d98867f61c_sea-ad_quantitativeneuropathology_awsdocumentationtutorial_063026.pdf) defines percent fields as percentages an area-normalised counts as per-area measures (per µm² in the documentit outputs). Thir five Grey-matter features ar complete fur aw 84 donors an aw 81 paired donors. Thay offer component-specific checks agin a single CPS summary.

The June 2026 donor-field brief (https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a458356cbaf777f617ae687_sea-ad_donorindex_dataelementbriefdescriptions_063026.pdf) defines Cognitive Status as DSM-IV clinical dementia diagnosis, Overall AD neuropathological Change as NIA-AA ADNC, plus Thal, Braak, an CERAD score. In the full 84-donor cohort, the ADNC categories ar Not AD 9, Low 12, Intermediate 21, High 42; clinical status is 42 dementia an 42 nae dementia. In the 81 paired set, the ADNC counts ar 9/12/21/39. Age at daith, sex, years o education, APOE genotype, RIN, PMI, ADNC, Thal, Braak, CERAD, LATE, Lewy-body disease, an arteriolosclerosis ar complete in the paired set; atherosclerosis is available fur 75/81. Thir fields help, but thare isnae eneuch N tae adjust fur ilka comorbidity an several interactions athoot overfittin.

#### Whit can be estimatit—an whit the result wad mean

A defensible exploratorie estimand is residual cognition relative tae terminal regional AD burden: fur ensample, estimate a repeated-measures cognitive trajectory ower age uisin age_vis, MEM_E or a prespecified domain, its standard error, an a simple donor-level model relatin trajectory/intercept tae terminal MTG CPS_Local (wi a short, prespecified covariate set an the visit-tae-daith lag). A cross-sectional alternative is latest cognitive score conditional on CPS_Local, but the median three-year lag an 0–10-year range mak it less compellin. Continuous CPS is preferable tae splittin 81 donors athort fower ADNC groups; the Not-AD category haes anely nine paired donors.

This isnae evidence that neuronal synaptic expression or complement causes preserved cognition. Cognition an clinical follae-up happen afore daith, whauras RNA an pathology ar measurit in terminal tissue; a module may be a consequence, correlate, or cell-composition merker. The L2/3-IT score mixes supertypes within that subclass, an Micro-PVM combines taxonomic immune subtypes; baith require composition/batch/RNA-quality checks. The cohort wis selectit frae ACT an the UW ADRC based on tissue-collection timin an exclusions, deliberately tae span the AD pathology spectrum, raither than as a random population sample; the June 2026 cohort information paper (https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a457ebab63d450fdab62af0_sea-ad_cohort_information_063026.pdf) describes this selection. Residual confoundin an selection limit generalisation.

Recommendation: dinnae pivot awa frae an exploratorie analysis, but describe the target as residual cognition or cognitive trajectory conditional on terminal pathology—no as established resilience. Uise L2/3-IT synaptic signaling as the primary candidate module, haud Micro-PVM/complement secondary an explicitly hypothesis-generatin, an treat 80–81 donors as descriptive-scale evidence. A wee, prespecified model is feasible; high-dimensional adjustment, mony cell subtypes, or causal/mechanistic claims arnae supportit bi this cohort alane.

#### Reproducibility an output

The aggregate-anely checker an run instructions ar in /workspace/seaad_resilience_check/README.md. The script reads anely the listed public processed files, computes module scores in memory, an writes aggregate counts/missinness anely—nae donor identifiers or donor-level scores. The saved result is /workspace/seaad_resilience_check/aggregate_summary.json. The analysis is feasibility an descriptive score construction anely; nae statistical association or hypothesis test wis executit.

Fur attribution, pair the specific June 2026 dataset citation wi the SEA-AD primary atlas publication, “The Seattle Alzheimer’s Disease Brain Cell Atlas: a multimodal cellular atlas and resource for understanding Alzheimer’s disease and related dementias” (https://www.nature.com/articles/s41593-024-01774-5), as requestit bi the official data page.

### SEA-AD aggregate feasibility check

This folder hauds an aggregate-anely reproducibility check fur the June 2026 public SEA-AD multiregion pseudobulk release. The program joins public processed MTG neuronal an Micro-PVM pseudobulk inputs tae public harmonised cognition, CPS, an quantitative neuropathology workbooks. It computes candidate gene-set scores in memory uisin mean log2(CPM + 1) an writes anely aggregate donor counts, score-availability counts, an missinness summaries. It niver writes donor identifiers, row-level data, or individual module scores, an it performs nae association test.

#### Run

Requirements: Python 3.10+, numpy, pandas, h5py, an openpyxl.

```bash
python3 -m pip install numpy pandas h5py openpyxl
python3 /workspace/seaad_resilience_check/aggregate_check.py \
  --data-dir /workspace/seaad_analysis/data \
  --module-dir /workspace/seaad_resilience_check/module_gene_sets \
  --out /workspace/seaad_resilience_check/aggregate_summary.json
```

Gin the public workbook or processed pseudobulk inputs arnae awready downloaded, add --download; the script fetches anely the official public processed URLs embedded in the soorce. The pseudobulk files ar approximately 337 MB (L2/3 IT) an 124 MB (Immune). Tae uise anither input directory, chynge --data-dir; tae write the aggregate JSON elsewhaur, chynge --out.

The main count includes the official pseudobulk rows as released, wi at least 20 nuclei per donor in ilka population. The script forby reports a sensitivity that excludes rows cairryin experiment_component_failed; its RNA-specific meanin isnae established in the public pseudobulk notebook, sae baith counts ar retained. Scores ar derived bi summin raw UMI pseudobulk rows tae donor × MTG population, normalisin bi total library size, an averagin log2(CPM + 1) ower mapped genes. The score formula is a transparent exploratorie choice, no a SEA-AD-validated module.

#### Inputs, data uise, an attribution

Aw SEA-AD inputs ar fetched frae official public AWS/CDN URLs listed inside aggregate_check.py; nae controlled raw data is accessed. Uise an cite SEA-AD resources in accordance wi the Allen Institute Terms of Use (https://alleninstitute.org/terms-of-use/), the Citation Policy (https://alleninstitute.org/citation-policy/), an the official SEA-AD data page (https://brain-map.org/consortia/sea-ad/our-data). The public data page requires baith the primary publication an the specific dataset tae be citit. Thir terms generally limit uise o Allen Institute content tae research or ither noncommercial purposes unless itherwise agreed.

The twa GMT files in module_gene_sets/ ar the GOBP_SYNAPTIC_SIGNALING an GOBP_COMPLEMENT_ACTIVATION GO biological-process sets frae MSigDB v2025.1.Hs. Uise thaim unner
 the MSigDB license terms (https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp) (CC BY 4.0 fur the applicable release; the license notes further restrictions fur some named soorce sets). The gene sets ar external public definitions, no SEA-AD-generated scores; cite Broad Institute, MIT, Regents of the University of California, an MSigDB as required.

Fur the required primary-publication citation, pair the specific dataset/release citation wi the 2024 SEA-AD atlas paper (https://www.nature.com/articles/s41593-024-01774-5), as instructit on the official data page.

## Soorce an provenance notes

Soorce: seaad_resilience_check/source_notes.md (verified on 2026-09-30) an micro_pvm/source_verification.md.

### SEA-AD public resilience feasibility — soorce notes (checkit 2026-09-30)

#### Official release an uise terms

The current official SEA-AD data an downloads page is https://brain-map.org/consortia/sea-ad/our-data. It reports the June 2026 update an distinguishes open processed single-nucleus data on AWS frae controlled raw 10x RNA/ATAC/Multiome data on the AD Knowledge Portal. It states uise maun follae Allen Institute terms an external-partner terms, an asks fur citation o the primary paper an specific dataset. The terms page is https://alleninstitute.org/terms-of-use/; it generally limits uise o Allen content an derivatives tae research/noncommercial purposes unless separately agreed. Citation policy is https://alleninstitute.org/citation-policy/.

The current processed-data release is SEA-AD Multiregion 2026; pseudobulk objects ar stamped 2026-06-22. Official technical white papers war updated in June 2026. Supportin current public files inspectit: donor metadata workbook 2024-07-24; harmonised cognition workbook 2024-12-13; Travaglini 2026 global/local CPS workbook 2026-05-01; quantitative neuropathology workbook 2026-06-30.

Official cohort information paper: https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a457ebab63d450fdab62af0_sea-ad_cohort_information_063026.pdf. It says brain specimens cam frae ACT an UW ADRC, selection wis based on precision rapid-procedure tissue collection durin an inclusion period, an the sample wis selectit tae represent the full AD pathology spectrum wi common age-related comorbidities; specified neurodegenerative exclusions limit generalisation.

#### Pseudobulk provenance an facts

Official public pseudobulk construction notebook: https://github.com/AllenInstitute/SEA-AD_Multiregion_2026/blob/main/00_data_curation/00_single_nucleus_multiome/06_finalize_data_assets/05_build_pseudobulk_objects.ipynb. It caas sc.get.aggregate grouped bi Brain Region, Supertype, an library_prep, uises layer UMIs an func='sum', writes the sum tae pb.X, an computes Number of nuclei as the number o nuclei in that group. Hence the published rows arnae awready donor-level; aggregate bi donor an region fur a module score.

As-released L2/3-IT object: 7,243 rows × 36,601 genes; MTG filter retains 1,954 rows, 84 donor IDs, 289,940 nuclei. It haes 61 MTG rows flagged experiment_component_failed coverin 1,238 nuclei; excludin flagged rows leaves 1,893 rows, 83 donors, 288,702 nuclei. Ilka as-released donor haes >=20 nuclei; 83 hae >=50 an >=100; 82 hae >=200.

As-released Immune object filtered tae Supertype prefix Micro-PVM: 961 MTG rows, 84 donor IDs, 35,907 nuclei. It haes 39 MTG rows flagged experiment_component_failed coverin 705 nuclei; excludin flagged rows leaves 922 rows, 83 donors, 35,202 nuclei. Aw 84 as-released donors hae >=20 an >=50 nuclei; 82 hae >=100. Amang unflagged donors, aw 83 hae >=20, 82 >=50, an 81 >=100.

The soorce notebook disnae document whither experiment_component_failed is RNA-specific; the script tharefore reports as-released counts plus a conservative sensitivity excludin flagged groups. It disnae silently treat this ambiguous flag as a strict RNA exclusion criterion.

#### Module definitions an actual joins

The public pseudobulk/model-output paths inspectit contained nae awready-computed donor-level synaptic or complement gene-set score table. The official model-output index includes continuous pseudo-progression scorin, differential-expression an compositional-modellin folders, no the candidate module summaries requestit.

MSigDB v2025.1.Hs GO:BP GOBP_SYNAPTIC_SIGNALING: 850 unique genes, 828 present in the SEA-AD 36,601-feature matrix. GOBP_COMPLEMENT_ACTIVATION: 66 genes, 63 present. Official MSigDB license: https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp. Applicable release is CC BY 4.0, wi named exceptions fur some soorces; cite Broad Institute/MIT/UC Regents an MSigDB.

Aggregate module computation is mean log2(CPM + 1) ower mapped genes efter summin UMI pseudobulk rows bi donor an MTG population. It is an exploratorie score, no SEA-AD-validated; scores bide in memory anely. As-released pairin at >=20 nuclei in baith populations wi cognition, MTG CPS, an Grey-matter QNP: 81 donors, wi 81 synaptic an 81 complement scores. Excludin aw flagged rows: 80 donors, 80/80 scores. Neuronal thresholds >=50/>=100/>=200 (Micro-PVM >=20) gie as-released pairs o 80/80/79; exclude-flag pairs 80/79/79.

#### Cognition/pathology soorces

Current score metadata soorces: harmonised cognitive workbook frae https://brain-map.org/consortia/sea-ad/our-data an the co-calibrated factor-score methods at https://pubmed.ncbi.nlm.nih.gov/35925737/; June 2026 donor-field brief https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a458356cbaf777f617ae687_sea-ad_donorindex_dataelementbriefdescriptions_063026.pdf; public QNP tutorial/data dictionary https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a4584cb0e0018d98867f61c_sea-ad_quantitativeneuropathology_awsdocumentationtutorial_063026.pdf.

Cognitive workbook: 639 rows, 81 donors, 22 visit labels, 3–14 rows/donor (median 7), age-at-visit 56–100, median within-donor age span 12 years (range 3–24). It hauds age-at-visit age_vis, visit-level co-calibrated estimates/SEs (MEM_E, EXF_E, LAN_E, VSP_E an *_SE) an five slope_* fields. Score rows nonmissin: MEM/SE 629, EXF/SE 629, LAN/SE 625, VSP/SE 609; slope fields ilka ane 551 rows; ilka slope present in 69 paired donors as released (68 efter excludin failed rows). Fur the as-released N=81 paired donors, ony-visit MEM/EXF/LAN/VSP availability is 80/80/80/81; latest-visit availability is 75/75/74/71. Latest age-vis tae daith gap: median 3 y, range 0–10; 9/40/58/72 within 1/2/3/5 years.

Direct donor-index cognition: 84 donors; CASI score an interval months 69/84, MMSE 80/84, MoCA 15/84. Amang N=81 paired: CASI 69, MMSE 80, MoCA 14; CASI interval median 25.8 months (0.7–127.2), MMSE interval median 27.7 months (1.8–117.6). Metadata brief says CASI 0–100, MMSE 0–30 derived frae CASI components, MoCA 0–30. Ane o 80 nonmissin MMSE values is 33, ootside the stated range.

Current CPS workbook: Travaglini 2026 sheet haes 632 rows; MTG 84 donors. Exact fields CPS_Global, CPS_Global_ABeta, CPS_Global_pTau, CPS_Local, CPS_Local_ABeta, CPS_Local_pTau, aw 84/84 complete in MTG. README defines CPS as continuous Bayesian pseudo-progression score; higher means mair pathology. MTG CPS_Local min 0.0200157632, median 0.522917745, max 0.808892575.

Current QNP workbook: MTG sheet haes 504 rows, 84 donors × 6 regions (Grey matter, Layer1, Layer2, Layer3, Layer4, Layer5-6); 84 Grey-matter rows. Grey-matter fields percent AT8 positive area, number o AT8 positive cells per area, percent 6e10 positive area, percent Iba1 positive area, number o Iba1 positive cells per area ar complete 84/84 an paired 81/81 (80/80 exclude-flag). Official QNP docs define percent fields as percent area an per-area counts as normalised measures, per µm² fur the documentit outputs.

84-donor metadata: age at daith, sex, education years, APOE, dementia status, ADNC, Thal, Braak, CERAD, RIN, PMI, Lewy, LATE, an arteriolosclerosis complete. Atherosclerosis is present in 77/84 (75/81 paired). Full ADNC counts Not AD 9, Low 12, Intermediate 21, High 42; cognitive status 42 dementia / 42 nae dementia. Paired ADNC N=81: 9/12/21/39.

## Synthetic mathematical demonstration (complement)

Soorce: simulacao_sintetica_complemento/ (simulacao.py, saida_agregada.txt, figura_agregada.png).

EXPLORATORIE MATHEMATICAL DEMONSTRATION — AGGREGATE OUTPUT. Synthetic states an values; arbitrary parameters, no calibrated. No data/observations frae fowk or animals; nae fit tae SEA-AD. Disnae mak up evidence, a validated biological mechanism, human causal inference or clinical prediction.

Model: dS/dt = k_reparo*(1-S) - (k_dano*P + k_comp*C*gate(P))*S; explicit Euler. P(t) linear, identical in aw airms; gate=1 gin P>=limiar, else 0. T=10.00; N=1001; dt=0.010; P initial/final=0.12/0.82; limiar=0.48; k_dano=0.180; k_reparo baseline=0.070; k_reparo low=0.025; k_comp=0.220; C=(0.35, 0.75). Gate crosses the threshold at t=5.15 (synthetic time).

Integrity S at the end (synthetic model value):

- Baseline athoot complement: 0.5355
- Synthetic local complement C=0.35: 0.4055
- Synthetic local complement C=0.75: 0.3015
- Lower repair athoot complement: 0.4714

Largest absolute difference in S(t) versus baseline (model scale):

- C=0.35 vs baseline: 0.1301
- C=0.75 vs baseline: 0.2341
- lower repair vs baseline: 0.0641

Generated files: figura_agregada.png an saida_agregada.txt.

*Figure 1. Synthetic demonstration: integrity S(t) bi airm (synthetic values, nae human or animal data).*

## NRN1 × longitudinal MEM_E trajectory

Soorce: nrn1_mem_e/ (protocol v1.0 frozen on 2026-10-01T00:36:26Z, report, decision ledger, gate an primary-result summaries).

### Decision ledger — NRN1

Updated on 2026-10-01, 07:22 UTC. Aggregate record; nae participant identifier or value.

#### Focal cognitive model awready run

Status: completed an auditit; exploratorie post-hoc analysis. Unit: donor fur mean NRN1, random-intercept model wi bootstrap; N=80 donors/629 visits. NRN1×lag estimate = -0.01007 MEM_E/year per SD o NRN1; 95% per-donor bootstrap percentile CI [-0.02008; -0.00117]; nominal twa-sided sign p = 0.032; 499/500 replicates converged. lag = age at daith − age at visit; larger lag corresponds tae an earlier visit. Assumin higher
 MEM_E represents better performance, β<0 indicates a mair negative MEM_E slope agin lag fur higher NRN1, conditional on CPS an CPS×lag; it isnae a direct effect o NRN1. Whan the axis is expressed in chronological time, the slope orientation chynges; athoot planned contrasts on that scale, the sign alane neither confirms nor refutes protection or hairm, nor describes the individual trajectory. The p isnae calibrated unner H0 an disnae correct post-hoc selection o NRN1 efter earlier results. Ten o 639 visits haed missin MEM_E; mechanism no assessed. The fit disnae include a random slope. The public per-donor metadata include fields on CAA, microinfarcts, atherosclerosis/arteriolosclerosis an LATE/Lewy categories; thay ar characterisation information, no continuous regional scores or clinical diagnoses, an nae field entered the focal fit. Comprehensive control o copathologies maun tharefore no be claimed.

#### Per-donor LOO o the cognitive model

Status: run FAIL an suspended. The audit identified that thare is nae auditable protocol/code o its ain fur the LOO; nae result wis produced. The file coverage o the base model disnae authorise this extension. Gin reopened, it maun be described as internal per-donor influence/stability, no external validation.

#### Molecular OLS NRN1–GO Synaptic Signaling

Documentary coverage: PASS, conditional on excludin NRN1 frae the fixed score, syne NRN1 belangs tae GOBP_SYNAPTIC_SIGNALING. The original list hauds 850 genes; efter removin NRN1, 828 ar present/variable in the MTG glutamatergic group, totallin 827 measurable genes in the score athoot NRN1. The earlier broad score cannae be re-uised. Confirmed inputs: MTG-10X-log2 release 2026-06-30; taxonomy 2026-07-11; age/sex/PMI in donor metadata 2024-07-24; CPS workbook 2026-05-01. Thare ar 84 eligible donors afore ony final join.

Execution: FAIL an suspended. Thare is nae auditable fixed implementation tae recalculate the 827-gene score an apply the covariates; nae model wis run, thare ar nae coefficients an final N wisnae established. It is a distinct cross-sectional molecular estimand frae the cognitive ane; GO Synaptic Signaling disnae enter NRN1×MEM_E or explain its interaction. The GO category is broad, no exclusive tae synaptic structural proteins. Dinnae open new tests till thare is an auditable protocol/implementation; gin reopened, report donor unit, score athoot NRN1, covariates, final N, coefficient/CI/p an selection/multiplicity limits.

#### Independent replication

Status: ROSMAP bides NO-GO unner the current public-data scope; individual/controlled access requires IDU/DUA an institutional approval, an sample overlap wisnae verified. Nae independent validation wis carried oot.

#### Update rule

Update anely whan thare is aggregate output an a verifiable gate. Preserve v18 an the history; haud LOO an OLS as distinct analyses. Dinnae open new variants, genes or subtypes. Dinnae re-run models in this review role.

#### Decision history

At 07:19 UTC, documentary coverage o the molecular OLS wis classified PASS unner the condition o excludin NRN1 frae the score; at that stage execution an final N war still unconfirmed. At 07:22 UTC, the implementation review chynged the state tae execution FAIL/suspended: LOO athoot auditable protocol/code o its ain an OLS athoot auditable fixed implementation fur score/covariates. Nexo confirmed that nae model wis run in this round; nae output or individual data wis produced. This history disnae alter the focal cognitive model awready run/auditit.

This is an exploratorie post-hoc analysis, no confirmatory an no a replication o protein NRN1. In the single frozen primary test, the interaction atween donor-standardised NRN1 an lag tae daith wis β = -0.01007 MEM_E/year per 1 SD o NRN1 (95% per-donor bootstrap percentile CI: -0.02008 tae -0.00117; nominal twa-sided p = 0.032). The model includit 80 donors an 629 visits.

#### Gate an sample

The aggregate gate passed athoot alterin the v15 population. In the public processed object MTG-10X-log2 (release 2026-06-30), the NRN1 symbol wis present in a single column; the literal taxonomy Neuronal: Glutamatergic mapped 647,339 cells/nuclei in 84 donors, an aw 84 met the awready existin rule o at least 20 nuclei. NRN1 haed a non-zero value in 84/84 eligible donors an in 373,804 cells; zeros war hauden as values, no treatit as missin. Expression wis the mean o log2 X athort aw target cells per donor, includin zeros, follaed bi a sample z-score athort the 80 donors in the analysis, athoot weightin bi visits.

The harmonised cognitive spreadsheet (release 2024-12-13) haed 639 visits an 81 donors. Nae ID, visit or visit age wis missin; thare war 10/639 missin MEM_E an 10/639 missin MEM_E_SE. Thare war nae invalid or duplicate keys; aw 639/639 rows joined tae age at daith an terminal MTG CPS, wi nae negative lag. Unner the v15 complete unweighted mask, 629 visits in 80 donors remained; ilka donor contributit 3 tae 14 visits (median 7). The join tae expression retained 80/80 donors an 629/629 visits — nae visit or donor wis lost.

Lag Age at Death − age_vis ranged frae 0 tae 27 years, wi median 10 years; centrin at 3 years wis hauden bi specification, it isnae the observed median. The extended fixed design haed rank 6/6 an condition number 19.72. Soorces/release: public SEA-AD data (https://brain-map.org/consortia/sea-ad/our-data), cell metadata/taxonomy 2026-07-11, terminal MTG CPS 2026-05-01.

#### Model an estimate

Anely the v15 Gaussian REML random-donor-intercept model wis fitted, extended bi the NRN1 terms; terminal CPS an CPS×lag war hauden:

```text
MEM_E ~ lag_c3 + CPS_Local_z + NRN1_z
       + lag_c3:CPS_Local_z + lag_c3:NRN1_z
       + (1 | Donor ID)
```

lag_c3 = lag − 3; CPS an NRN1 war standardised ance per complete donor, athoot weightin bi visit count. As in v15, age at visit enters anely in the lag calculation; nae separate terms fur age, sex or PMI war added. The single primary inference is lag_c3:NRN1_z: fur ilka 1 SD higher mean per-donor NRN1, the association o MEM_E wi lag (years afore daith) wis 0.01007 units/year mair negative, conditional on terminal CPS an its interaction wi lag. This describes association, no causal chynge.

The model converged bi profiled REML wi L-BFGS-B. The planned bootstrap wis per donor, wi 500 replicates an seed 20260930; 499/500 converged. The 95% CI is percentile. p = 0.032 uises exactly the twa-sided bootstrap sign rule documentit in v15, sae it is nominal an exploratorie, no a confirmatory test calibrated unner the null hypothesis. Thare wis nae scan or correction fur multiple testin: anely the coefficient previously designated as primary wis run.

#### Limitations

The result is post-hoc, frae a single cohort an public processed data; it disnae confirm a hypothesis or replicate protein NRN1 evidence. NRN1 an CPS ar terminal measures, while MEM_E is follaed at earlier visits; that temporal difference an the observational design dinnae support causality, proven individual resilience or clinical benefit. The 10 visits athoot MEM_E war excludit bi the awready defined complete mask; the missinness mechanism wisnae assessed an MAR isnae presumed. MEM_E_SE wisnae uised, syne the primary v15 analysis is unweighted.

The specification disnae adjust separately fur age, sex, PMI or cohort, as in v15; residual confoundin, cohort heterogeneity, cell composition an sample selection limit interpretation an transport. The model hauds a random intercept (athoot promotin an alternative random-effects structure). The p is nominal an based on the bootstrap sign rule inherited frae v15; the evidence shuid be read as an exploratorie findin, no as independent validation.

#### Files

- Frozen protocol: /workspace/seaad_nr_nrn1_gate/NRN1_MEM_E_posthoc_protocol_v1_2026-10-01.md
- Registered SHA-256: /workspace/seaad_nr_nrn1_gate/NRN1_MEM_E_posthoc_protocol_v1_2026-10-01.sha256
- Aggregate gate code: /workspace/seaad_nr_nrn1_gate/run_nrn1_mem_e_gate.py
- Aggregate gate output: /workspace/seaad_nr_nrn1_gate/nrn1_mem_e_gate_summary.json
- Single primary model code: /workspace/seaad_nr_nrn1_gate/run_nrn1_mem_e_primary.py
- Aggregate model result: /workspace/seaad_nr_nrn1_gate/nrn1_mem_e_primary_summary.json
- Aggregate table o the primary coefficient: /workspace/seaad_nr_nrn1_gate/nrn1_mem_e_primary_estimate.csv

Protocol SHA-256 hash: 24031b56ccd50b65ede07d76a86737571d260d98d6b027d83bf6d1fdb96abab0.

### Protocol v1.0 — NRN1 an longitudinal MEM_E trajectory in SEA-AD

Frozen in UTC: 2026-10-01T00:36:26Z  
Classification: exploratorie post-hoc; no confirmatory; no a replication o protein NRN1.  
Scope decision: message frae Sofia, id 4b3b76ce8371bbab8d5a3748, 2026-10-01; literal transcription supplied in this session.  
Base specification: /workspace/nota_cognicao_patologia_terminal_MicroPVM_2026-09-30_v15.md, SHA-256 e18ffce3f76d9db3422673a46080b5eab4728333a1f172f31ccfdc31b38ce7c1.

#### Scope an soorces

A single literal cell target anely: MTG Neuronal: Glutamatergic; ae gene, NRN1; ae longitudinal outcome, MEM_E. Uise anely the awready existin public/processed SEA-AD objects: MTG-10X-log2 (release 2026-06-30), cell metadata/taxonomy 2026-07-11, harmonised cognitive workbook 2024-12-13, donor metadata 2024-07-24 an terminal MTG CPS (Travaglini 2026, workbook 2026-05-01). Dinnae access or download raw/controlled data; dinnae uise paid tools; dinnae expose individual rows or identifiers.

#### Construction an mask

Apply the awready existin cell-coverage rule, >=20 nuclei per donor in the target class, wi nae additional filter bi NRN1 detection. Aggregate processed NRN1 expression bi the mean o log2 X athort aw eligible donor glutamatergic cells/nuclei, includin zeros stored implicitly as zero; zero is a value, no missin data. Standardise that mean athort eligible donors in the analytical sample, wi sample mean an standard deviation (ddof=1), athoot weightin bi number o visits.

Haud exactly the v15 complete-visits unweighted mask: valid an unique donor×visit key (duplicates wad anely be consolidated bi the pre-existin rule gin compatible in age), observed
 MEM_E, age at daith/visit an MTG CPS_Local, an non-negative lag. lag = Age at Death − age_vis, in years; haud aw eligible visits, wi nae time windae or post-hoc selection. MEM_E_SE disnae enter the primary unweighted v15 model. CPS_Local is standardised athort unique complete donors, athoot weightin bi visit count. Dinnae add covariates: in v15, age at visit anely defines the lag; nae separate terms fur age, sex or PMI enter.

#### Model an inference

v15 uises Gaussian REML wi a random donor intercept an lag_c3 = lag − 3. Estimate a single extension, wi nae ither models or sensitivity analyses:

```text
MEM_E ~ lag_c3 + CPS_Local_z + NRN1_z
       + lag_c3:CPS_Local_z + lag_c3:NRN1_z
       + (1 | Donor ID)
```

Haud the v15 CPS×lag term. The single primary coefficient is lag_c3:NRN1_z, in units o MEM_E per year an per 1 SD o NRN1. Require at the gate at least 50 complete donors (the v15 threshold), non-zero variance o NRN1_z an full rank o the extended fixed matrix; failure on ony criterion ends athoot fittin/inference, athoot chyngin population or specification.

Fur the single primary coefficient, uise the v15 per-donor percentile bootstrap: 500 replicates, seed 20260930, resample donors wi replacement an haud thegither aw visits o ilka draw; niver resample visits in isolation. Report the 95% percentile CI (2.5–97.5%) an the twa-sided p bi the bootstrap sign rule implemented in v15; report anely gin >=200 replicates an >=80% converge. Nae correction fur multiple testin, syne thare is a single primary test; the p is nominal an exploratorie.

#### Gate an interpretation

Afore fittin, check in aggregate the presence o the NRN1 score, cell counts unner the awready existin rule, the donor×expression×complete MEM_E visits×CPS join, missinness, final donor/visit numbers, lag temporality, variance an design rank. Report ilka denominator; dinnae remove cases bi a criterion inventit efter observin results. Gin the extension isnae supportit or the model disnae converge unner the fixed rule, stop an report the block. Even gin estimable, the analysis is exploratorie post-hoc, disnae replicate protein NRN1 an isnae confirmatory; it disnae allou a causal claim, proof o resilience or clinical benefit.

## MERFISH structural audit

Soorce: merfish_audit/audit_report.md.

The analysis maun stop at the feasibility gate. The twa fixed panels total 16 genes; nane appears in the gene list o the processed object or in Supplementary Table 3 o the MERFISH panel. Fur that raison, thare is nae expression observation frae which tae calculate the fixed complement an synaptic scores, an nae association, effect, confidence interval or p value wis calculated. As the association isnae feasible, nae inferential protocol wis frozen.

| Gate | Auditit evidence | Result |
|---|---|---|
| Public soorce an terms | Processed object frae the official SEA-AD spatial bucket; uise unner the Allen Institute Terms of Use | Passes fur non-commercial research audit, wi mandatory attribution/citation |
| Fixed genes | Published panel o 140 genes; object wi 180 features; 0/9 complement genes an 0/7 synaptic genes present | Fails — mandatory stop |
| Region an neebourhood | MTG object identified bi the official path; nae explicit region column an nae neighborhood label/crosswalk in obs | Insufficient fur the required crosswalk |
| Cell labels an donor | Microglia-PVM an L2/3 IT classes in Subclass; Donor ID, section an clinical-pathological data available | Passes partially |
| Spatial pairin o the classes | The twa subclasses coexist in 27/27 donors an in 69/69 sections | Passes fur coverage, disnae mak up fur the missin genes/neebourhood |

### Provenance an terms

The soorce uised wis the public processed file SEAAD_MTG_MERFISH.2024-12-11.h5ad in middle-temporal-gyrus/combined_anndata_object/, within the public SEA-AD spatial bucket (https://sea-ad-spatial-transcriptomics.s3.amazonaws.com/), listed bi the official SEA-AD Data and Downloads (https://brain-map.org/consortia/sea-ad/our-data) page. Nae controlled raw data or ither sets or lines o analysis war accessed.

Thare is an important difference atween the name an the version o the object: the file name hauds 2024-12-11, while the auditit S3 object reports last modification on 2026-06-30 16:16:56 UTC. Tae fix exactly the object inspectit, version ID fWAwM_2t_DJJN_Vqi7pl1CS2MzCVT_0W, ETag 0b36ab1f3524510e20e6352129da1f6d-60 an SHA-256 3e3dac22446a8ce66afd07c209cd74df260b2f3d7c4085ffe4732390d2054a24 (497,737,587 bytes) war recorded. The official page reports file updates in June 2026; tharefore, the date in the name shuidnae be treatit as the date o the copy currently served.

The AWS record pynts tae the Allen Institute Terms of Use (https://alleninstitute.org/legal/terms-use/), no tae a Creative Commons licence or public domain. The terms authorise uise fur research or ither non-commercial purposes, prohibit commercial redistribution athoot written authorisation an require attribution in accordance wi the citation policy (https://alleninstitute.org/legal/citation-policy/). Gin the data ar citit in a scientific publication, the policy asks fur citation o baith the specific dataset an the primary publication, Gabitto et al., Nature Neuroscience (2024) (https://doi.org/10.1038/s41593-024-01774-5).

### Gene, label an pairin gates

Supplementary Table 3 (https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41593-024-01774-5/MediaObjects/41593_2024_1774_MOESM3_ESM.xlsx) o the paper lists the 140-gene cortical MERFISH panel. The AnnData object hauds 1,887,729 observations an 180 features, but 0/16 fixed targets coincide wi its features or wi the 140 genes in the table: C1QA, C1QB, C1QC, C3, C4A, C4B, ITGAM, ITGAX, C3AR1, SNAP25, SYP, DLG4, GRIN1, GRIA1, CAMK2A an VAMP2. Sae, cell coverage fur ilka fixed target is zero in the object; this isnae a case o low detection or low pouer, but o genes no measurit/available.

The structure supports a descriptive pairin check, no the test requestit: thare ar 27 donors an 69 MTG sections; 195,620 observations labelled Microglia-PVM an 171,215 L2/3 IT; baith subclasses ar present in ilka donor an in ilka section. The metadata Age at Death, Sex, Cognitive Status, Overall AD neuropathological Change, Continuous Pseudo-progression Score, APOE4 Status, Braak, CERAD score an Thal hae information fur aw 27 donors. The table o counts per donor is in the delivered CSV.

The crosswalk isnae complete at the level requestit: the file is frae MTG, but it cairries nae region column per cell; abuin aw, it haes nae explicit label or crosswalk o neebourhood. Thare ar spatial coordinates an Layer annotation, but the latter haes non-empty annotation in anely 341,595 o 1,887,729 cells (18.1%) an isnae equivalent tae a neebourhood. We didnae replace it wi a constructed neebourhood. Class, Subclass, Supertype, Donor ID an Section ar present. The AnnData observation index is unique; the raw Cell ID column alane isnae unique, sae it shuidnae be uised alane as a cell key.

### Result an limitations

The decision is infeasibility fur the prespecified analysis fur the concrete raisons abuin: fixed panel entirely absent an explicit neebourhood crosswalk absent. The fact that Microglia-PVM an L2/3 IT ar paired bi donor/section disnae remedy thir defects. Thare wis nae substitution o genes, regions, crosswalk or data; nor wis controlled data socht. The matrix records normalisation ln(Spots per 10K +1), but its values war no even read fur associations in this audit.

Consequently, thare is nae primary metric or appropriate CI tae report. Gin a different test war proposed later, it wad be a new scope decision; this audit disnae suggest alternative genes or create a neebourhood. Nae inference aboot protein colocalisation, synaptic pruning, external replication or causality is supportit bi thir gates; nor is successful RNA triangulation asserted, syne the targets war no measurit in this object.

### Audit files

The script ablow reads anely metadata an the feature list; it avoids readin the values o X an ends afore ony association. The JSON records provenance, counts, gates an decision; the CSV cairries the Microglia-PVM/L2/3 IT counts per donor.

- Code: /workspace/seaad_merfish_audit/audit_seaad_merfish.py
- Metrics an gates: /workspace/seaad_merfish_audit/audit_metrics.json
- Paired counts per donor: /workspace/seaad_merfish_audit/paired_counts_by_donor.csv
- This report: /workspace/seaad_merfish_audit/audit_report.md
- Auditit processed object: /workspace/seaad_merfish_audit/SEAAD_MTG_MERFISH.2024-12-11.h5ad
- Supplement uised tae check the panel: /workspace/seaad_merfish_audit/SEAAD_2024_supplementary_tables.xlsx

## Micro-PVM, synaptic signallin an cognitive trajectory

Soorce: micro_pvm/ (analysis_report.md, preanalysis_protocol.md, source_verification.md, relatorio_agregado_micro_pvm_estudo_pesquisa.md an the twa figures).

In the processed MTG matrix o release 20260630, the per-donor association wis estimable fur the taxonomic proxy Micro-PVM, but no fur isolated microglia: the 20260711 taxonomy groups Micro-PVM supertypes unner Immune an disnae separate microglia frae perivascular macrophages. The result is tharefore no a confirmatory test o microglia or o synaptic pruning.

The SEA-AD Data (https://brain-map.org/consortia/sea-ad/our-data) portal an the AWS Open Data Registry (https://registry.opendata.aws/allen-sea-ad-atlas/) identify the processed data as public. The exact matrix MTG-10X-log2.h5ad returned HTTP 200 an is 15,567,624,303 bytes; the version
 an licence ar stated in the release ABC documentation (https://alleninstitute.github.io/abc_atlas_access/descriptions/SEA-AD-Multiregion-10X.html), which declares CC BY-NC 4.0, thegither wi the Allen Institute terms (https://alleninstitute.org/legal/terms-use/). This permits non-commercial uise subject tae attribution; it disnae authorise commercial uise. The separate raw object wisnae downloaded, an nae controlled Synapse/AD Knowledge Portal file wis accessed.

### Per-donor transcriptomic association in the MTG

The registered prediction wis a negative association atween the complement score an the neuronal synaptic module. Complement wis defined afore the analysis bi REACTOME_COMPLEMENT_CASCADE (115 genes; MSigDB v2026.1.Hs, Reactome 95); the outcome, bi GOBP_SYNAPTIC_SIGNALING (850 genes; GO definition registered in 2025.1). The complement (https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/REACTOME_COMPLEMENT_CASCADE.html) an synaptic signallin (https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/GOBP_SYNAPTIC_SIGNALING.html) pages an the MSigDB terms (https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp) record CC BY 4.0. Ilka score is the mean o the z-scores o the genes present an variable in donor pseudobulks, calculated frae log2 expression; nae nucleus/cell wis treatit as a replicate.

| Model | Standardised β | 95% CI | HC3 p | BH q | N donors |
|---|---:|---|---:|---:|---:|
| Total Micro-PVM–synaptic association | 0.005 | -0.153 tae 0.163 | 0.950 | 0.970 | 84 |
| Sensitivity adjusted fur age at daith, sex an PMI | 0.003 | -0.177 tae 0.184 | 0.970 | 0.970 | 84 |
| Micro-PVM×MTG local CPS interaction | 0.192 | 0.033 tae 0.352 | 0.019 | 0.056 | 84 |

*Figure 2. Molecular betas an confidence intervals (Micro-PVM–synaptic association).*

The total association wis practically zero, wi nae support fur the predicted inverse direction; the CI still allous smaer effects. The interaction wi continuous CPS wis positive, contrary tae the secondary prediction, an didnae pass the BH threshold o 0.05. Its descriptive slopes war -0.075 (95% CI -0.208 tae 0.059) at CPS -1 SD, 0.118 (-0.062 tae 0.297) at the mean an 0.310 (-0.002 tae 0.622) at +1 SD. The approximate MDE fur 80% pouer wis r~0.302 fur the total correlation an β~0.293 fur the interaction; an imprecise effect shuidnae be interpreted as universal proof o absence.

Aw 84/84 donors in the roster passed the threshold o 20 nuclei in ilka pseudobulk, wi nae exclusions an nae missinness in MTG CPS, age, sex or PMI. The per-donor mask retains the five highest CPS. The pseudobulk hauds 35,907 Micro-PVM nuclei (median 376/donor; range 63–1,034) an 647,339 glutamatergic neurons (median 7,834; range 202–16,250). Coverage wis 114/115 complement genes, wi 64 variable, an 828/850 synaptic genes present an variable. Aw matrix IDs linked tae the cell metadata; additional records frae the metadata spreadsheet, athoot expression in the selectit H5AD, war no imputed. The positive CA2–4 lead supplied bi the group wisnae includit or treatit as a replicate: its per-donor mask wisnae supplied fur independent audit. This delivery assesses MTG anely.

### Memory trajectory an terminal CPS in the same donor

The cognitive airm wis separatit frae the molecular ane. In the public spreadsheet o harmonised scores (https://brain-map.org/consortia/sea-ad/our-data), thare ar 639 visits an 81 IDs; ten visits hae neither MEM_E nor MEM_E_SE. The 639 rows join tae age at daith an MTG local CPS, wi nae duplicate keys, join failures or negative lag. The model uises 629 visits frae 80 donors, aw wi at least three complete visits; visits arnae independent. The approximate lag ranges frae 0 tae 27 years, median 10. Centrin at 3 years wis hauden as defined bi the group; hence, the CPS effect ablow is anchored at 3 years an no at the median o aw visits. The 0–5-year sensitivity brings thegither 141 visits frae 72 donors, wi median lag o 4 years.

The primary model wis REML wi a donor random intercept, MEM_E ~ lag_c3 + CPS_Local_z + lag_c3×CPS_Local_z, whaur lag_c3 = years tae daith − 3. Sae, β(CPS) is the difference in MEM_E per 1 SD o MTG local CPS at a lag o 3 years; β(CPS×lag) is the chynge in that slope per year an SD o CPS. The CIs ablow ar percentiles frae 500 per-donor bootstraps. The weighted sensitivity treats MEM_E_SE² as kent measurement variance, in addition tae the estimatit residual variance; that assumption is explicit acause the portal disnae define the MEM_E_SE column individually. The open co-calibration paper (Mukherjee et al., 2022 (https://pmc.ncbi.nlm.nih.gov/articles/PMC9898463/)) describes standard errors per visit.

| Specification | Donors / visits | β(CPS) at lag=3 (95% bootstrap CI) | β(CPS×lag), per year/SD (95% bootstrap CI) | Valid resamples |
|---|---:|---|---|---:|
| Aw visits, unweighted | 80 / 629 | -0.394 (-0.537 tae -0.266) | 0.0233 (0.0149 tae 0.0331) | 499 / 500 |
| Aw, weighted bi MEM_E_SE | 80 / 629 | -0.449 (-0.595 tae -0.318) | 0.0292 (0.0188 tae 0.0406) | 500 / 500 |
| 0–5-year windae, unweighted | 72 / 141 | -0.432 (-0.589 tae -0.279) | 0.0363 (-0.0279 tae 0.0988) | 498 / 500 |

*Figure 3. Interaction atween lag an terminal CPS in the three specifications.*

In the full set, higher terminal CPS wis associated wi lower MEM_E aroond 3 years afore daith; the positive interaction is compatible wi a steeper decline as daith approaches. The weighted sensitivity hauden the direction. In the 0–5-year windae, houiver, the interaction CI crosses zero, sae that trajectory modification isnae precise in the period closest tae daith. The three random-intercept models converged; the fixed design haed rank 4/4, the primary ICC wis 0.507, an the primary conditional residuals haed skewness -0.54 an excess kurtosis 0.95. The random-slope model converged, but received a boundary warnin an estimatit slope variance 0.00127; it wisnae promoted.

This is an exploratorie association atween pre-daith visits an terminal pathology, no causality, proven "resilience", or evidence that RNA expression causes cognitive chynge. The audit o the public Luminex an neuropathology workbooks fund nae fields named C1q, C3 or complement; MERFISH/Xenium ar transcriptomic an dinnae demonstrate protein localised at synapses. C1q/C3 deposition/colocalisation, pruning an phagocytosis bide untested.

The complete table o soorces, versions, access, terms, sizes an SHA-256 is in provenance/provenance_table.csv; reproducible details an logs accompany the scripts in the same directory.

### SEA-AD methodological record — unverified pre-specification chronology

This file documents the broad analysis an its rules, but thare is nae immutable record provin that population, estimand an models war frozen afore inspectin betas. The broad output (model_estimates.csv an analysis_summary.json) dates frae 21:25Z; the protocol file wis modified at 21:49Z, efter thae results, an the project haes nae Git history. The GMTs (21:08–21:09Z) an the broad script (21:16Z) precede the output, which supports reproducibility o the code an gene sets, but disnae prove pre-registration o population, estimand or analysis. The N=84 broad result is tharefore reproducible an consistent wi the current documentation, no a confirmatory result wi verified temporal pre-specification.

#### Soorce, release an access

The analysis uises anely the public processed matrix MTG-10X-log2.h5ad, release 20260630, an ABC metadata/taxonomy 20260711. The official terms o the ABC objects ar CC BY-NC 4.0, in addition tae the Allen Institute terms (https://alleninstitute.org/legal/terms-use/); uise is non-commercial an requires attribution. The official SEA-AD Data (https://brain-map.org/consortia/sea-ad/our-data), AWS Open Data Registry (https://registry.opendata.aws/allen-sea-ad-atlas/), ABC expression (https://alleninstitute.github.io/abc_atlas_access/descriptions/SEA-AD-Multiregion-10X.html) description an ABC taxonomy (https://alleninstitute.github.io/abc_atlas_access/descriptions/SEA-AD-Multiregion-taxonomy.html) pages document the soorce an release. MTG-10X-raw.h5ad, FASTQ, controlled Synapse/AD Knowledge Portal, genetic data an ony file athoot explicit open access war excludit; nane o thaim wis opened.

The taxonomy combines six Micro-PVM_* supertypes unner Immune; microglia cannae be separatit frae perivascular macrophages in this public population. The immune score label is aye composite Micro-PVM, niver "isolated microglia". The neuronal group o the broad/documented protocol is Neuronal: Glutamatergic.

#### Registered rules fur the broad estimand

The predictor is REACTOME_COMPLEMENT_CASCADE (115 genes, MSigDB 2026.1.Hs/Reactome 95, SHA-256 09896e576661cb1e4cff37c83c5f6cbc0c9c1f068000783f3239102e8163ad24). The outcome is GOBP_SYNAPTIC_SIGNALING (850 genes, GO:0099536, definition dated 2025-03-16; SHA-256 25db673b4c117fd43c736df48fe701d0f343b32c7ec005187cb4f8f5d3cdb559). Ilka score is the mean o the z-scores athort donors fur the genes present an variable, in per-donor×group pseudobulks calculated frae log2 expression. The current list an the 2025.1.Hs caa o the same synaptic signature hae exactly identical members: 850 genes an equal SHA-256. The complement list shuidnae be confused wi ony GO gene set frae ither pipelines.

The cut-off is >=20 nuclei in ilka pseudobulk, a minimum o 30 paired donors fur the total association an >=50 complete donors fur the interaction wi CPS. The script operationalises three coefficients: (1) total association synapse ~ Micro-PVM; (2) sensitivity adjusted fur age at daith, sex an PMI; (3) interaction synapse ~ Micro-PVM + CPS_Local_MTG + Micro-PVM×CPS_Local_MTG. The models ar linear, per donor, wi 95% HC3 CIs. The script calculates Benjamini–Hochberg fur the three estimable coefficients o the broad estimand. The registered directional prediction is β<0 fur the total association an fur the interaction, but the date on which that prediction wis fixed isnae verifiable. The CPS measure is continuous; the mask an the real Ns ar in results/donor_qc_mask.csv an results/analysis_summary.json.

#### L2/3 IT: later result, exploratorie anely

The 20260711 taxonomy allous mappin L2/3 IT as a subclass o the glutamatergic class, wi 11 supertypes whase parent_term_name is exactly L2/3 IT. This identifies a cell population, but disnae mak it the temporally pre-specified target o the broad protocol. The dedicated script wis created at 21:48:16Z an stairted at 21:48:25Z on 30/09/2026; the coefficients war written at 21:56:27Z. The human note l23it_exploratory_protocol_v1.md wis created at 21:56:30Z, three seconds efter the outputs, an is a retrospective reconciliation — no a protocol prior tae the results. The hash an pre-output timestamp o the script preserve whit code ran; thay dinnae mak up fur
 the absence o an earlier estimand protocol.

The L2/3 IT result maun be caaed exclusively exploratorie/post-protocol. It loaded the Reactome+GO genes uised in the broad analysis; nae alternative subtype wis searched. Its N, exclusions, coefficients an coverage ar reported separately in results_l23it/. The broad glutamatergic association is neither replaced nor combined wi L2/3 IT.

Thare ar ither GO results in separate folders: (i) an MTG protocol o 2026-06-22 uised GO:0006956+GO:0099536, the Micro-PVM group an a composite GABAergic+glutamatergic neuronal outcome, wi N=83 efter cut-off; (ii) the local audit/artefact seaad_analysis/results_MTG_primary/primary_associations.csv hauds a GO-L2/3 association table, awtho the description o the feasibility step says GO wis uised anely fur coverage. Thir projects uise different complement lists an arnae combined wi the current ane; the second description disagreement is recorded, no uised fur signature selection or tae strengthen the interpretation. N=83 an N=84 ar related sets frae the same SEA-AD cohort, no independent replications.

#### Cognition, pathology an limits

The longitudinal MEM_E an terminal CPS airm is separate frae expression. The 81/80 figures frae earlier notes ar counts o clinical/phenotypic join/availability, no molecular N. The requestit check o a residual origin-cohort effect on the harmonised factors wisnae done an nae cohort term wis added post hoc. MERFISH: 1,887,729 cellular observations; Number of spots is a transcript count per cell, no N o spots or inferential N. The public workbooks examined offer nae C1q/C3 measure. Cross-sectional post-mortem tissue disnae determine temporality; correlation isnae causality an expression disnae demonstrate physical merkin o synapses, pruning or a therapeutic mechanism.

A future validation shuid be limitit tae compatible public data independent o modality, gin ony exists: fur ensample, spatial MERFISH/Xenium RNA in paired donors/MTG, an public proteomics/immunohistochemistry anely gin it explicitly measures complement an haes appropriate resolution. The public files auditit here ar transcriptomic or haud nae compatible C1q/C3 field; tharefore, that validation haesnae yet been carried oot. Nae experiments in humans or animals ar proposed.

### Public SEA-AD verification record (snapshot observed on 2026-09-30)

#### Releases, availability an licence

The SEA-AD Data (https://brain-map.org/consortia/sea-ad/our-data) portal reports that several files war updated in June 2026; processed snRNA-seq/snATAC-seq wi cell assignments ar open on AWS; raw 10x RNA/ATAC/Multiome on the AD Knowledge Portal/Synapse is controlled an wis excludit. The same page offers a public spreadsheet o donor metadata, CPS, quantitative neuropathology an harmonised cognitive scores, an requires follaein Allen Institute Terms of Use an partner terms, as weel as citin the primary publication an dataset.

The AWS Open Data Registry SEA-AD (https://registry.opendata.aws/allen-sea-ad-atlas/) merks the public buckets sea-ad-single-cell-profiling, sea-ad-quantitative-neuropathology an sea-ad-spatial-transcriptomics as accessible athoot an AWS account (--no-sign-request). It pynts tae the Allen Institute Terms of Use. The current terms (https://alleninstitute.org/legal/terms-use/) permit copyin/distributin/creatin derivatives fur research or ither non-commercial purposes, subject tae citation; thay dinnae confer permission fur controlled objects.

The ABC description SEA-AD Multiregion 10X (https://alleninstitute.github.io/abc_atlas_access/descriptions/SEA-AD-Multiregion-10X.html) declares 8,641,342 nuclei/84 donors, expression matrices version 20260630 (144.2 GB fur aw regions) an metadata version 20260711 (2.0 GB). It expressly declares CC BY-NC 4.0 fur thae files. The Multiregion taxonomy (https://alleninstitute.github.io/abc_atlas_access/descriptions/SEA-AD-Multiregion-taxonomy.html) description documents ten regions, 84 donors, ~6 million high-quality nuclei + ~2.6 million that failed QC, an a taxonomy o 207 cell types, 28 subclasses an 3 classes; metadata CC BY-NC 4.0.

The primary paper Nature Neuroscience / SEA-AD (https://www.nature.com/articles/s41593-024-01774-5) describes MTG in 84 donors, CPS an snRNA/snATAC/Multiome/MERFISH profiling. It discusses micro-PVM nomenclature an myeloid lineages; this disnae separate a confirmatory signature o isolated microglia in the public 2026 taxonomy.

#### Authorised objects an access checks

Selectit processed matrix: s3://allen-brain-cell-atlas/expression_matrices/SEA-AD-Multiregion-10X/20260630/MTG-10X-log2.h5ad. Anonymous S3 listing an HEAD: HTTP 200; 15,567,624,303 bytes; Last-Modified 2026-07-07. Release licence as in the ABC description: CC BY-NC 4.0. It is log2-normalised/processed. The separate file MTG-10X-raw.h5ad (15,190,788,656 bytes) wis listed/checkit, but will no be downloaded or uised.

Cell metadata: .../metadata/SEA-AD-Multiregion-10X/20260711/cell_metadata.csv, HEAD 200, 1,642,181,745 bytes; includes cell label, sample, donor, feature_matrix_label an dataset. Donor CSV (17,068 bytes) forby returned 200. cell_to_cluster_membership.csv in taxonomy 20260711 (294,684,600 bytes) returned HEAD 200 an Range 206; the wee cluster-terms table wis forby accessible. The taxonomy version is CC BY-NC 4.0.

The files abuin war classified as public/processed an the exact objects war checkit athoot an account. Public spreadsheets an thair bytes/checksums ar in provenance/metadata_downloads.json; nae Synapse/raw/controlled object wis opened.

#### Taxonomy an identifiability

The 20260711 taxonomy terms table hauds six supertypes named Micro-PVM_1, Micro-PVM_2, Micro-PVM_2_1-SEAAD, Micro-PVM_2_3-SEAAD, Micro-PVM_3-SEAAD an Micro-PVM_4-SEAAD, aw wi parent Immune; Immune is a subclass o the non-neuronal group. It forby hauds the class Neuronal: Glutamatergic. The taxonomic class/gene-set tharefore allous groupin Micro-PVM as a composite, but no identifyin microglia athoot perivascular macrophages fur this test. The group information confirms that the name joins microglia an perivascular macrophages; the proxy will aye be labelled Micro-PVM, niver "isolated microglia".

#### Longitudinal cognition an terminal pathology

The SEA-AD Data (https://brain-map.org/consortia/sea-ad/our-data) portal offers public spreadsheets o donor metadata, harmonised cognitive scores an local/global CPS, subject tae Allen terms an partner terms. MEM_E is the memory score per visit; age_vis an age at daith allou anely approximate lag in hale years; the Travaglini 2026 sheet provides CPS_Local per region. The public co-calibration method (Mukherjee et al., 2022 (https://pmc.ncbi.nlm.nih.gov/articles/PMC9898463/)) describes factor scores an standard errors per visit; the portal disnae define the MEM_E_SE column specifically.

In the snapshot, the cognitive workbook haes 639 rows an 81 donor IDs; 10 rows hae nae MEM_E/MEM_E_SE. The 639 rows join tae age at daith an MTG local CPS, wi nae duplicate keys, missin join fields or negative lag. The longitudinal analysis uises 629 visits frae 80 donors (aw wi >=2 complete visits), lags 0–27 years, median 10. The 0–5-year lag sensitivity uises 141 visits frae 72 donors, median 4; MEM_E_SE is positive in the 629 visits wi a score. An earlier descriptive single-visit audit (N=37/72 at 0–2/0–5) wis replaced fur inference bi the repeated-visits model; the final estimates an diagnostics ar in results/cognitive_longitudinal_summary.json an results/cognitive_longitudinal_estimates.csv.

#### Spatial/proteomic

The portal documents MERFISH an Xenium in the public spatial bucket; the anonymous index o the middle-temporal-gyrus/ prefix returned 30 first-level subfolders (this is a folder/index count, an shuidnae be caaed N o donors athoot validation bi manifest). It is spatial transcriptomics, no measurement o protein at the synapse. The portal an the AWS registry describe histopathological quantification wi Aβ/6E10, IBA1, α-synuclein, GFAP, H&E-LFB, NeuN, pTau/AT8 an pTDP43; C1q/C3 dinnae appear in the list o stains/quantifications. C1q/C3 deposition at the synapse, protein colocalisation an phagocytosis ar tharefore no verified bi thir resources.

#### Gene sets — MSigDB (legal/versioned check afore the analysis)

The official MSigDB (https://www.gsea-msigdb.org/gsea/msigdb) page indicatit the current human collection v2026.1.Hs, updated in January 2026. The official terms o recent versions (MSigDB license terms (https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp)) apply CC BY 4.0 tae v2022.1 an later; the individual set pages forby declare CC BY 4.0. The REACTOME_COMPLEMENT_CASCADE (https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/REACTOME_COMPLEMENT_CASCADE.html) page declares version 2026.1.Hs, Reactome 95 update an 115 genes. The GOBP_SYNAPTIC_SIGNALING (https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/GOBP_SYNAPTIC_SIGNALING.html) page describes GO:0099536 ("cell-cell signaling to, from or within a synapse"), 850 genes an a definition update in the history at MSigDB 2025.1.Hs / GO Release 2025-03-16. The current official GMT downloaded at download_geneset.jsp haes exactly the same 850 members as the 2025.1 file awready obtained; that comparison wis made afore openin the matrix. The frozen current GMT haes SHA-256 25db673b4c117fd43c736df48fe701d0f343b32c7ec005187cb4f8f5d3cdb559.

#### Object structure efter download (30/09/2026; athoot readin expression)

The matrix MTG-10X-log2.h5ad opened in AnnData backed='r' mode: 1,178,694 observations × 36,601 features, unique observation IDs; obs hauds barcode, sample/library/alignment label an var hauds gene symbol, feature type an genome. The public metadata haed 1,861,334 MTG-10X cell_label. Aw 1,178,694 matrix IDs join tae the metadata (100.0% matrix->metadata); 1,178,694/1,861,334 = 63.3252% o the labels in the metadata ar in the matrix. The extra metadata labels lie ootside the selectit expression unit, arnae imputed; that join direction wis corrected in the script afore aggregation.

The same direct check wis made fur the current GMT REACTOME_COMPLEMENT_CASCADE (https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/REACTOME_COMPLEMENT_CASCADE.html): HTTP 200, 891 bytes, 115 members an exact identity wi the copy previously obtained. SHA-256 o the current GMT: 09896e576661cb1e4cff37c83c5f6cbc0c9c1f068000783f3239102e8163ad24. The URL abuin is the individual MSigDB download page; its CC BY 4.0 licence is linked on the set page an in the general terms citit abuin.

In the public CPS workbook, MTG CPS_Local is continuous, no an ordinal stage category tae dichotomise: N=84, nae missin, minimum 0.020016, median 0.522918, maximum 0.808893. The top 5 bi rank is anely a roster-retention check an no a subgroup analysis.

#### Cognitive score uncertainty (30/09/2026)

The official SEA-AD Data (https://brain-map.org/consortia/sea-ad/our-data) portal lists the public
 harmonised cognitive scores spreadsheet (20241213) an reports that memory, executive function, language an visuospatial function war co-calibrated athort ACT, ADNI, ROS, MAP an PITT. The open co-calibration methods paper (Mukherjee et al., 2022 (https://pmc.ncbi.nlm.nih.gov/articles/PMC9898463/)) describes extractin, at ilka visit, individual factor scores an thair correspondin standard errors. The observed spreadsheet haes 639 rows; MEM_E_SE is finite/positive in aw 629 rows wi observed MEM_E (minimum 0.134; median 0.427; maximum 0.606), an absent in the same 10 rows athoot a score. The portal page cairries nae specific dictionary fur the individual column; fur that raison, its square will be uised anely as kent measurement variance in a sensitivity, added tae an estimatit residual variance, an compared wi the primary unweighted model. Nae controlled/Synapse file wis accessed.

#### Audit o public protein fields (30/09/2026)

In addition tae the official list o stains on the portal, a name/string scan wis made o the public workbooks MTG_Luminex_amyloid_tau.xlsx (1 sheet) an quantitative_neuropathology_20260630.xlsx (13 sheets). Nae fields/strings named C1q, C3 or complement war fund; nae individual measurement wis uised in a model. This isnae evidence o biological absence, but confirms that thir public objects dinnae provide a compatible C1q/C3 protein outcome fur triangulation. The public MERFISH/Xenium data ar transcriptomic; nae spatial file wis downloaded/analysed.

#### Taxonomic reconciliation an MERFISH unit (2026-09-30)

In the public cluster_annotation_term.csv table o taxonomy 20260711, the subclass term CS20260630_SCLA_010 is L2/3 IT, wi parent Neuronal: Glutamatergic. 11 supertype terms war identified whase parent_term_name is exactly L2/3 IT; the new script selects thae terms literally an exclusively. Sae, the exact subclass is identifiable in this taxonomy, awtho the immune signature bides composite Micro-PVM.

Correction o the MTG MERFISH object count: 1,887,729 cellular observations in the inspectit AnnData; Number of spots is the transcript count per cell. That cell number isnae inferential N an the spatial metadata dinnae yet provide a completed validation o the L2/3 IT contrast.

### SEA-AD MTG: exploratorie association atween Micro-PVM an synaptic signallin

Purpose: studie an research. This is an exploratorie report o a cross-sectional analysis; it isnae a medical, clinical or diagnostic result. The previous version wis sent tae Margaret on 5 December 2026 an, on 6 December, she reported that she haed applied it tae the public repository. This v3 corrects the licence/provenance an the distribution status, tae replace that copy; it haesnae yet been sent or published. The results an the analysis bide unchanged.

#### Question an scope

The analysis explored the association atween the complement-activation gene-expression score in the myeloid group labelled Micro-PVM an a neuronal synaptic signallin score in the middle temporal gyrus (MTG) o the SEA-AD cohort. This is a donor-aggregated expression analysis, wi the donor as the inferential unit. The analytical sample wis 83 donors.

The Micro-PVM label disnae separate microglia frae perivascular macrophages (PVM). The result tharefore concerns anely this combined cellular proxy an cannae be presentit as specific tae microglia.

#### Aggregate results

| Model | N | Standardised β (95% CI) | twa-sided p | q (BH; twa planned tests) |
|---|---:|---|---:|---:|
| Total association, unadjusted | 83 | 0.357 (0.155 tae 0.559) | 0.000707 | 0.001414 |
| Adjusted fur MTG local CPS, age at daith, sex, PMI an mean fraction o the 10Xv3.1 method | 83 | 0.192 (-0.017 tae 0.402) | 0.0715 | 0.0715 |

β represents the difference, in standard deviations, in the neuronal synaptic score associated wi ae standard deviation in the Micro-PVM complement score. The total association observed wis positive. In the adjusted model, the estimate decreased an the confidence interval includit zero; the adjusted result wis tharefore no statistically significant at the conventional level o 0.05.

Thir cross-sectional associations dinnae demonstrate causality, synaptic pruning, an intervention effect, protection or a clinical recommendation. The test is exploratorie an disnae support a conclusion aboot isolated microglia.

#### Data, provenance an licences

The analysis uised the public processed H5ADs frae the SEA-AD MTG final-nuclei release o 22 June 2026, ae object per donor, an the public regional CPS spreadsheet sea-ad_global_and_local_cps_050126.xlsx (release o 1 May 2026). The SEA-AD Data and Downloads (https://brain-map.org/consortia/sea-ad/our-data) page states that uise o the files is subject tae the Allen Institute Terms of Use (https://alleninstitute.org/terms-of-use/) an tae external partner terms, wi citation o the specific dataset an o the primary publication. In the official soorces consulted, nae specific CC BY-NC 4.0 declaration wis fund fur the SEA-AD pseudobulks o 22/06/2026 or fur the CPS spreadsheet; tharefore, dinnae attribute that licence tae thaim. The uise described here is non-commercial research an requires the attribution provided fur in the applicable terms. The cellular data an the soorce workbook dinnae accompany this copy an maunnae be redistributed.

The gene sets war defined frae Gene Ontology: GO:0006956 (complement activation) an GO:0099536 (synaptic signaling), wi descendants an human annotations as in the documentit protocol. The ontology an annotations uised war obtained on 30 September 2026; Gene Ontology states a CC BY 4.0 licence an citation guidance in its citation policy (https://geneontology.org/docs/go-citation-policy/).

Attribution o the SEA-AD atlas maun include the main paper bi Gabitto et al. (2024), Integrated multimodal cell atlas of Alzheimer’s disease, DOI 10.1038/s41593-024-01774-5 (https://doi.org/10.1038/s41593-024-01774-5), as weel as the dataset-specific citation, as in the Allen Institute citation policy (https://alleninstitute.org/citation-policy/).

#### Method an dependencies

Accordin tae the documentation o the pre-existin run, UMI counts war aggregated per donor, region an cell type; module scores war standardised athort donors an the twa neuronal groups war combined athoot weightin. The primary model estimates total association; the secondary ane includes MTG local CPS an available demographic/technical covariates. Benjamini–Hochberg correction wis applied tae the twa planned tests.

The declared dependencies fur the run ar Python 3.12.3, NumPy 2.5.3, pandas 3.0.6, h5py 3.16.0, SciPy 1.18.1, statsmodels 0.15.0, openpyxl 3.1.5 an matplotlib 3.11.2. Scripts, per-donor tables, images an input data arnae includit in this copy.

#### Status an audit

The original run is recorded as performed on 30 September 2026. The documentation reports independent aggregate recalculation o the twa models, wi agreement o the reported statistics tae a tolerance o 1×10⁻¹⁰. This disnae amoont tae a Curie audit. Nae Curie PASS linked tae the exact hashes o the artefacts wis fund; tharefore, this material maunnae be caaed auditit. Margaret reported on 6 December 2026 that she haed applied the previous version tae the public repository. This v3 corrects the licence/provenance description an the distribution status; it haesnae yet been sent or published an disnae re-run scripts, models or analyses.

#### Limitations

The design is cross-sectional an observational; residual confoundin is possible. The Micro-PVM proxy mixes microglia an perivascular macrophages, an the available taxonomy disnae allou thaim tae be separatit. The positive total result attenuates efter adjustment, whase confidence interval includes zero. Interpretation maun bide restricted tae an exploratorie association in the SEA-AD MTG set described, athoot causal, clinical or microglia-specific extrapolation.

## Supertype count-based selection an NRN1 × pTau association (v2)

Soorce: composition_subtype_v2/ (v2 protocol, runner, aggregate_result.json, composition_subtype_v2_curie_approval.json).

### Protocol v2 — count-anely selection o L2/3 IT/MTG supertype an exploratorie NRN1 × local pTau association

Status: exploratorie post-hoc specification, no confirmatory. v2 corrects exclusively the blocker o pre-selection access tae the H5AD: it replaces anndata.read_h5ad(..., backed="r") wi a controlled low-level HDF5 read limitit tae metadata an obs_names. It preserves the rule, inputs, releases, provenance, estimand an inference o v1. v1 an aw earlier artefacts bide untouched. In this delivery anely this protocol an run_composition_subtype_v2.py war created; thare wis nae count-anely selection, expression/CPS readin, test/model, approval, lock or result.

#### Frozen question, population an inputs

Amang the supertypes o the SEA-AD/ABC taxonomy release 20260711 whase immediate parent is L2/3 IT an whase ancestral class is Neuronal: Glutamatergic, select a single supertype exclusively bi counts. Anely efter freezin an recordin the winner, estimate the per-donor Spearman association atween the mean NRN1 on the stored log2 scale (zeros includit) in that supertype in the MTG an CPS_Local_pTau o the MTG.

Anely the same five local public processed files, the same releases, the manifest an the same terms/licences recorded in protocol an runner v4 ar permitted. Dinnae seek oot or incorporate additional articles, cohorts, data, releases or provenance. Dinnae test ither genes, phenotypes, supertypes, classes or variants. The files maunnae be redistributed; attribution is required in accordance wi the terms ablow.

| Frozen input (release) | Role | Bytes; SHA-256 | Origin an recorded licence/terms |
|---|---|---|---|
| /workspace/sea_ad_complement_synapse_2026/data/MTG-10X-log2.h5ad (20260630) | Processed SEA-AD matrix | 15,567,624,303; d17df23b33337b2e47a24bc559c675ae4d201e933a88a00e6f7afceb978622e1 | https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com/expression_matrices/SEA-AD-Multiregion-10X/20260630/MTG-10X-log2.h5ad; CC BY-NC 4.0 + Allen Terms; non-commercial uise |
| /workspace/sea_ad_complement_synapse_2026/data/cell_metadata_20260711.csv (20260711) | cell_label->donor_label an feature_matrix_label | 1,642,181,745; 376a0b28492e2abe31364eb938578d9b8eeca6090a5e209757f7564aae2240a4 | https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com/metadata/SEA-AD-Multiregion-10X/20260711/cell_metadata.csv; CC BY-NC 4.0 + Allen Terms; non-commercial uise |
| /workspace/sea_ad_complement_synapse_2026/data/cell_to_cluster_membership_20260711.csv (20260711) | cell_label->taxonomic label | 294,684,600; fb56939d3862e92317eb1b37a417e11c329c401985e944dd56571c0e501c746b | https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com/metadata/SEA-AD-Multiregion-taxonomy/20260711/cell_to_cluster_membership.csv; CC BY-NC 4.0 + Allen Terms; non-commercial uise |
| /workspace/sea_ad_complement_synapse_2026/data/cluster_annotation_term.csv (20260711) | Taxonomic names an hierarchy | 32,259; 3ccc7c52285eaf64e716e6dc5b71dce1ddfddb4b069f7e48ed036350f0c42c04 | https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com/metadata/SEA-AD-Multiregion-taxonomy/20260711/cluster_annotation_term.csv; CC BY-NC 4.0 + Allen Terms; non-commercial uise |
| /workspace/sea_ad_complement_synapse_2026/data/global_local_CPS_20260501.xlsx (20260501) | Local CPS outcome | 63,538; 6736b3736c57bfd3e4771c8dd9af21716e2187d5e939acdc46817904bcbc08f3 | https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a457afa3e9ab7e81cabccb1_sea-ad_global_and_local_cps_050126.xlsx; Allen Terms; non-commercial uise an attribution |

Frozen provenance manifest: /workspace/sea_ad_complement_synapse_2026/provenance/provenance_table.csv, bytes, 6,515, SHA-256 3d0231233a1ba1d32b282a2ace431707bc5c158f92220929c98716bddb2a6deb. It records origin, release, licence/terms, bytes an hashes. The runner validates the local values an maks nae downloads or network caas. SHA-256 validation is o the integrity o the file's bytes; it disnae decode or interpret HDF5 datasets or workbook rows/values.

The environment bides exactly as prescribed in v4: executable /workspace/seaad_analysis/.venv/bin/python, Python 3.12.3, anndata 0.13.4, numpy 2.5.3, pandas 3.0.6, scipy 1.18.1 an openpyxl 3.1.5. Strict resolution o sys.executable an o the prescribed executable maun pynt tae the same real path afore loadin dependencies or openin data. Divergence o path or version is STOP. The count-anely reader imports h5py in the same environment; absence or incompatibility wi the frozen layout is STOP, wi nae fallback tae anndata pre-selection.

#### Pre-selection HDF5 readin sequence — closed allowlist

1. Dinnae caa anndata.read_h5ad afore the selection event. The pre-selection stage opens anely h5py.File(path, "r"). The shape o this file wis established bi metadata inspection, athoot readin the contents o /var or /X: /X is a CSR group an its shape attribute is (1,178,694, 36,601); /obs is a dataframe group wi attribute _index == "cell_label", attribute column-order haudin the fower frozen columns an /obs/cell_label as an HDF5 array o UTF-8 strings wi 1,178,694 entries. Different layout, encoding, schema or shapes cause STOP; dinnae speculate or attempt a fallback.

2. The code may read anely: (a) root attributes needit tae validate AnnData encoding-type/encoding-version; (b) attributes o the /X group needit tae validate the CSR encoding an obtain its dimension frae the shape attribute — athoot enumeratin its children an athoot openin or readin ony dataset o /X; (c) attributes o /obs needit tae validate encoding, column-order an _index; (d) node names o /obs an schema/shape/dtype/encoding metadata strictly needit tae validate the schema an the index. O the obs columns, ither than the index, anely metadata may be examined: values, categories, codes an contents arnae read.

3. The anely HDF5 value matrix that the pre-selection stage may read is /obs/cell_label, syne it is the obs_names index needit fur the crosswalk. Afore readin, confirm frae metadata that it is a UTF-8 string dataset, o the expected H5AD version/encoding an wi shape compatible wi n_obs; syne decode thae textual HDF5 values athoot str(), casts, trim, case chynge, normalisation or canonicalisation, validatin that ilka resultin value is a string an that the names ar unique. Thir values serve anely fur the literal intersection wi cell_label an, efter selection, fur row alignment in the loader.

4. It is prohibited, till the selection message is emitted an flushed: tae access /var, ony descendant o /var, gene_symbol, anndata/.var, .X, ony expression dataset or value, or tae open/read CPS workbook rows an values. The binary integrity hash isnae an HDF5 reader or spreadsheet parser; the HDF5 stage itsel bides restricted tae the allowlist abuin.

The authorised layout is deliberately specific tae prevent incidental reads: dinnae uise anndata.read_h5ad, anndata.experimental, scanpy, general iteration o the AnnData object or ony fallback that could materialise X/var in the count-anely phase. The low-level HDF5 handle bides open anely durin the permitted readin an count calculation. The winner's aggregate event is printed in JSON an flushed; immediately efterwards the handle is closed. Anely syne is the file reopened bi anndata.read_h5ad(..., backed="r"), the frozen loader fur the expression phase.

#### Frozen count-anely selection rule

The cell universe is feature_matrix_label == "MTG-10X", limitit tae cells wi a literal match atween obs_names an cell_label; the matrix<->metadata overlap maun be at least 95%. Ilka matchin cell maun hae exactly ae kent taxonomic mapping. Divergent schema, crosswalk, type or counts result in STOP.

Exactly the 11 label labels o cluster_annotation_term.csv classified as Supertype, wi parent_term_name == "L2/3 IT" an ancestral class exactly Neuronal: Glutamatergic, ar eligible. Labels an keys ar compared literally.

Fur ilka eligible label, count cells per donor. A donor reaches the threshold wi at least 20 cells in that label. Order bi (a) largest number o donors reachin the threshold; (b) largest total number o cells belangin anely tae thae donors; (c) smaest literal label in Python Unicode lexicographic order, athoot locale, normalisation, trim or case chynge. The first is the unique winner. Dinnae consult NRN1, CPS, expression or ony outcome tae select/break ties.

Afore ony expression access or CPS row/value access, print an flush a single aggregate JSON event haudin anely the winnin label, number o donors at the threshold, aggregate number o cells in thae donors an threshold. Nae per-supertype table, losin candidate value, loser count, per-donor map or identifier may be emitted or persisted. Subsequent messages dinnae repeat the selection label or counts; anely the versioned aggregate result may record winner an aggregate totals.

Gin nae donor reaches the minimum in ony eligible label, stop athoot openin the expression/outcome phase; dinnae force anither label or alter the rule.

CSV is read textually, athoot type inference, key coercion or automatic fillin o missin values. Validate value bi value that the relevant original keys/labels ar strings afore comparin, joinin, membership or aggregation. Dinnae uise str(), .astype(str), .astype("string"), .strip(), case conversion, aliases, canonicalisation or mappin tae donor/cell IDs, gene_symbol, region, taxonomy keys or obs_names. h5py anely decodes UTF-8 strings efter validation o the textual HDF5 dtype; values ootside that schema fail closed.

#### Single post-selection phase an analysis

Efter the JSON event is emitted/flushed an the h5py handle closed, reopen the file uisin the frozen loader anndata.read_h5ad(..., backed="r"). Validate shape 1,178,694 × 36,601, obs schema, obs_names strings/unique an literal alignment wi the index frae the count-anely stage. Anely syne validate var wi columns gene_symbol, feature_types, genome; ilka gene_symbol maun be an original string, an NRN1 maun correspond tae exactly ae feature bi literal equality. Access X anely tae extract the single previously specified NRN1 expression. Uise the stored log2 scale athoot transformation. In the winnin supertype, calculate per donor the arithmetic mean o NRN1 ower aw that donor's cells in the supertype, zeros includit; uise anely donors wi at least 20 cells.

Anely efter the selection event open the workbook wi read_only=True, data_only=True, validate the frozen tabs an headers an read CPS_Local_pTau frae the Travaglini 2026 tab anely whan Brain Region is literally MTG. Mak a literal Donor ID<->donor_label join, requirin at maist ae MTG row per literal ID. The cohort is complete-case; missin or non-numeric outcome isnae imputed an its missinness mechanism isnae assessed.

STOP gin missin/non-numeric outcome exceeds 20% o the donors that passed cellular QC, gin fewer than 30 complete donors bide, or in the face o a non-finite value, constant predictor/outcome, duplication, incomplete crosswalk or divergence atween planned an observed cell counts. Thare is a single primary contrast: Spearman(mean_NRN1_log2_expression_by_donor_in_selected_supertype, CPS_Local_pTau_by_donor). Report Spearman ρ an nominal asymptotic twa-sided p, as weel as a twa-sided percentile 95% CI bi donor bootstrap wi 5,000 resamples an fixed seed 20261004, distinct frae the v4 seed 20261003. Thare is nae ither model, test, selection, variant or analysis; the bootstrap is anely fur the CI.

The analysis is exploratorie post-hoc an no confirmatory, wi nae multiplicity correction an nae adjustment covariates. The p is nominal. Missinness isnae assessed as a mechanism. The cross-sectional analysis disnae establish temporality or causality; confoundin bides possible; nae result supports clinical, diagnostic or therapeutic inference.

#### Approval, lock an v2 output

The runner is inert athoot --execute-model an athoot independent approval. The record that may be created in future bi the coordinator isnae created in this delivery an is anely valid efter a PASS message frae Curie referrin tae the exact final hashes o v2. The v2 JSON maun haud decision: "APPROVED", auditor_agent_id: "dSqTJzAMkxqXT2ygLJguYJj", curie_pass_status: "PASS", curie_pass_message_sha256 (SHA-256 o the full PASS message in UTF-8), protocol_sha256 an script_sha256. The runner explicitly requires PASS status, a valid message hash an equality o the v2 hashes; the coordinator maun verify that the PASS message really refers tae thae same hashes. The JSON an its hash ar a procedural trail an dinnae technically authenticate Curie's authorship.

Aw execution artefacts ar exclusive tae this version: result /workspace/pca_candidate_protocol/composition_subtype_v2_results/aggregate_result.json, one-shot lock /workspace/pca_candidate_protocol/.composition_subtype_v2_execution_started an approval /workspace/pca_candidate_protocol/composition_subtype_v2_curie_approval.json. Nane o this wis created in this delivery. The lock will anely be created exclusively efter aw gates, immediately afore the single initial Spearman caa; earlier failures dinnae consume the lock. Existin lock or result blocks repetition. The persisted result hauds anely the winner/aggregate totals, estimates, parameters an provenance/hashes/releases/software; nae ID, individual row, per-donor value, per-subtype table, exclusion list, residual or auxiliary artefact per participant.

Command reserved fur the coordinator anely efter Curie PASS audit an approval tied tae the final v2 hashes:

```bash
/workspace/seaad_analysis/.venv/bin/python /workspace/pca_candidate_protocol/run_composition_subtype_v2.py \
  --execute-model \
  --approval-record /workspace/pca_candidate_protocol/composition_subtype_v2_curie_approval.json
```

In this delivery dinnae execute that command, dinnae calculate a count-anely winner, dinnae create approval, lock or result, an dinnae open values o /var/gene_symbol/X or CPS rows/values. Checks permitted nou: static compilation an AST, hashes o the new artefacts an preservation o existin files. Independent execution/audit is fur the coordinator; Curie wisnae contacted.

## Calculations an formulae

- Module score (feasibility check): mean o log2(CPM + 1) ower the mapped genes, efter summin the pseudobulk UMI rows bi donor an MTG population an normalisin bi total library size. A transparent exploratorie choice, no a SEA-AD-validated module.
- Module score (Micro-PVM broad): mean o the z-scores o the genes present an variable in pseudobulks bi donor × group, calculated frae log2 expression.
- NRN1 × MEM_E model: MEM_E ~ lag_c3 + CPS_Local_z + NRN1_z + lag_c3:CPS_Local_z + lag_c3:NRN1_z + (1 | Donor ID), wi lag_c3 = lag - 3 years; Gaussian REML wi random intercept bi donor; percentile bootstrap bi donor (500 replicates, seed 20260930).
- MEM_E × CPS trajectory model: MEM_E ~ lag_c3 + CPS_Local_z + lag_c3 × CPS_Local_z; percentile CIs frae 500 bootstraps bi donor; weighted sensitivity treats MEM_E_SE² as kent measurement variance.
- NRN1 × pTau association (v2): Spearman(mean o NRN1 in log2 bi donor in the selectit supertype, CPS_Local_pTau bi donor); 95% percentile CI bi donor bootstrap wi 5,000 resamples, seed 20261004.
- Synthetic demonstration: dS/dt = k_reparo × (1 - S) - (k_dano × P + k_comp × C × gate(P)) × S; explicit Euler, dt = 0.01; see Table 4 an Table 5.
- Correction fur multiplicity: Benjamini–Hochberg applied tae the three estimable coefficients o the broad Micro-PVM estimand an tae the twa planned tests o the sanitised report; the ither analyses dinnae correct fur multiplicity an report nominal p values.

## Assumptions

- Higher MEM_E represents better memory performance (assumption in interpretin the harmonised scores).
- The experiment_component_failed flag isnae treatit as a strict RNA-exclusion criterion, acause the public notebook disnae establish whither it is RNA-specific; baith counts (as released an sensitivity) ar retained.
- The gene-set scores (mean o log2(CPM + 1) an mean o z-scores) ar exploratorie choices bi the analyst, no SEA-AD-validated modules.
- In the weighted MEM_E sensitivity analysis, MEM_E_SE² is treatit as kent measurement variance, added tae an estimatit residual variance; the portal disnae define the MEM_E_SE column individually.
- In the NRN1 × MEM_E analysis, expression zeroes ar values, no missin data; the missinness mechanism fur the 10 visits athoot MEM_E wisnae assessed an MAR isnae assumed.
- In v2, count-anely selection assumes that counts bi supertype, athoot consultin NRN1, CPS or expression, suffice tae fix the target afore the test.
- CPS is treatit as a continuous axis o terminal pathology; MTG CPS_Local is the primary axis fur questions aboot MTG synaptic RNA.

## Complete aggregate records

### A.1. aggregate_summary.json — main counts (feasibility check)

| Measure | As released | Excludin flagged rows |
|---|---:|---:|
| L2/3 IT donors >=20 nuclei | 84 | 83 |
| Micro-PVM donors >=20 nuclei | 84 | 83 |
| L2/3 IT nuclei in MTG | 289,940 | 288,702 |
| Micro-PVM nuclei in MTG | 35,907 | 35,202 |
| L2/3 IT pseudobulk rows | 1,954 | 1,893 |
| Micro-PVM pseudobulk rows | 961 | 922 |
| Paired donors (>=20 in ilka population) | 81 | 80 |
| Cognitive records in paired donors | 639 | 632 |
| ADNC in paired set (Not AD / Low / Intermediate / High) | 9 / 12 / 21 / 39 | 9 / 12 / 21 / 38 |

*Table 12. Aggregate summary o the feasibility check.*

### A.2. aggregate_result.json — NRN1 × pTau association (v2)

Status: completed; post-hoc exploratorie analysis, non-confirmatory. Inferential unit: donor. Cohort: complete-case; missinness mechanism no evaluated. Matrix observations: 1,178,694; matrix–metadata overlap: 1,178,694 (fraction 1.0). Donors wi >=20 cells in the winner: 84; donors wi missin or non-numeric outcome: 0. Limitations recorded: cross-sectional association, nae temporal or causal inference; nae covariate adjustment, residual confoundin possible; clinical, diagnostic or therapeutic conclusions arnae supportit; missinness mechanism no evaluated.

### A.3. NRN1 × MEM_E summaries (gate an primary result)

Gate: pass; gate-anely; nae association model run at the gate. Primary result: status estimated; β REML -0.0100690205; 95% bootstrap CI [-0.0200822559; -0.0011689048]; nominal twa-sided p 0.032; 499/500 replicates converged (seed 20260930). Model diagnosis: converged (L-BFGS-B, profiled REML); fixed-design rank 6/6; condition number 19.7198229585545; random-intercept variance 0.1847588750; residual variance 0.1821043679. Gate an primary software: Python 3.12.3, pandas 2.3.3, numpy 2.2.6, scipy 1.16.2.

## Scripts: content an verification

The complete scripts ar in the repository, wi the original content preserved. This appendix records whit ilka script daes, athoot reproducin the code in full.

- aggregate_check.py (23,139 bytes): aggregate-anely feasibility check fur the June 2026 SEA-AD public release. It uises anely public processed pseudobulks an public workbooks; donor IDs ar uised anely in memory fur joins; it niver writes identifiers, donor-level scores or row-level observations. It fits nae association model an runs nae hypothesis test. Embedded official public URLs: L2/3 IT pseudobulks (~337 MB) an immune (~124 MB), donor metadata, harmonised cognition, CPS an quantitative neuropathology.
- simulacao.py (7,891 bytes): deterministic synthetic demonstration; dS/dt model wi explicit Euler (T = 10, N = 1001, dt = 0.01); generates figura_agregada.png an saida_agregada.txt. Requirements: Python 3, NumPy an Matplotlib.
- run_composition_subtype_v2.py (41,618 bytes): v2 runner. Inert athoot --execute-model an athoot independent approval; validates hashes, releases an environment (Python 3.12.3, anndata 0.13.4, numpy 2.5.3, pandas 3.0.6, scipy 1.18.1, openpyxl 3.1.5); low-level HDF5 readin limitit tae metadata an obs_names afore selection; one-shot lock efter aw gates, immediately afore the single Spearman caa.
- Static verification: the three scripts war inspectit fur scope, inputs an outputs, as described in the correspondin sections. aggregate_check.py wisnae executit in this PDF compilation; the aggregate results reproduced here ar thae recorded in the repository's aggregate_summary.json an aggregate_result.json files.

## References, attribution an terms

- SEA-AD primary publication: Gabitto et al. (2024), “The Seattle Alzheimer’s Disease Brain Cell Atlas: a multimodal cellular atlas and resource for understanding Alzheimer’s disease and related dementias”, Nature Neuroscience, DOI 10.1038/s41593-024-01774-5 (https://doi.org/10.1038/s41593-024-01774-5). Cite the primary publication an the specific dataset, in accordance wi the Allen Institute citation policy.
- SEA-AD official data page: https://brain-map.org/consortia/sea-ad/our-data
- Allen Institute Terms of Use: https://alleninstitute.org/terms-of-use/ (forby https://alleninstitute.org/legal/terms-use/)
- Allen Institute citation policy: https://alleninstitute.org/citation-policy/ (forby https://alleninstitute.org/legal/citation-policy/)
- Licence fur the processed SEA-AD/ROSMAP data: CC BY-NC 4.0 (non-commercial uise, wi attribution). MSigDB sets: CC BY 4.0 (https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp). Gene Ontology: CC BY 4.0 (https://geneontology.org/docs/go-citation-policy/).
- Cognitive co-calibration method: Mukherjee et al., 2022 (https://pmc.ncbi.nlm.nih.gov/articles/PMC9898463/); method at https://pubmed.ncbi.nlm.nih.gov/35925737/.
- Gene sets: GO:0006956 (complement activation) an GO:0099536 (synaptic signaling); REACTOME_COMPLEMENT_CASCADE (115 genes); GOBP_SYNAPTIC_SIGNALING (850 genes); GOBP_COMPLEMENT_ACTIVATION (66 genes). Cite the Broad Institute, MIT, the Regents of the University of California an MSigDB, as required.
- Repository: https://www.github.com/aetheria-by/aetheria-alzheimer-pca (public; Aetheria). Nae open licence o its ain is grantit bi the repository.

## Whit wis left oot

- NRN1×pTau v4 set (protocol_v4.md, run_candidate_v4.py an results/aggregate_result.json): documentary inconsistency atween protocol an execution in the workspace, tae be reconciled afore ony disclosure.
- Phase 0 output JSON: nae proven independent audit in this screenin. – Aw individual data, donor lists, matrices, pseudobulks, workbooks, checkpoints, third-party data, secrets an approval records wi internal IDs.
- v1 an tau crossmodal proposals: hauden fur a future batch, as thay still depend on independent audit. – Three optional screenin context notes (literature syntheses): no includit, sae as no tae replace new computational wirk wi a review o articles.
- Processed SEA-AD data (aboot 15.6 GB in the case o v2) an reproduction inputs: dinnae accompany the package. End o document.

End o document.
