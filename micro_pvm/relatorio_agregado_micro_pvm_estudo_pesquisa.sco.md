# SEA-AD MTG: exploratory association atween Micro-PVM an synaptic signallin

**Purpose: study an research.** This is an exploratory report o a cross-sectional analysis; it isna a medical, clinical or diagnostic result. The previous version wis sent tae Margaret on 5 December 2026 an, on 6 December, she reportit that she haed applied it tae the public repository. This v3 corrects the licence/provenance an the distribution status, tae replace that copy; it haesna yet been sent or published. The results an the analysis bide unchynged.

## Quaisten an scope

The analysis explorit the association atween the complement-activation gene-expression score in the myeloid group labelled **Micro-PVM** an a neuronal synaptic signallin score in the middle temporal gyrus (MTG) o the SEA-AD cohort. This is a donor-aggregatit expression analysis, wi the donor as the inferential unit. The analytical sample wis **83 donors**.

The Micro-PVM label disna separate microglia frae perivascular macrophages (PVM). The result tharefore concerns juist this combined cellular proxy an canna be presentit as specific tae microglia.

## Aggregate results

| Model | N | Standardised β (95% CI) | twa-sided p | q (BH; twa planned tests) |
|---|---:|---:|---:|---:|
| Total association, unadjusted | 83 | 0.357 (0.155 tae 0.559) | 0.000707 | 0.001414 |
| Adjustit for MTG local CPS, age at death, sex, PMI an mean fraction o the 10Xv3.1 method | 83 | 0.192 (−0.017 tae 0.402) | 0.0715 | 0.0715 |

β represents the difference, in standard deviations, in the neuronal synaptic score associatit wi ae standard deviation in the Micro-PVM complement score. The total association observed wis positive. In the adjustit model, the estimate decreased an the confidence interval includit zero; the adjustit result wis tharefore no statistically significant at the conventional level o 0.05.

Thir cross-sectional associations dinna demonstrate causality, synaptic pruning, an intervention effect, protection or a clinical recommendation. The test is exploratory an disna support a conclusion anent isolated microglia.

## Data, provenance an licences

The analysis uised the public processed H5ADs frae the SEA-AD MTG final-nuclei release o **22 June 2026**, ae object per donor, an the public regional CPS spreadsheet `sea-ad_global_and_local_cps_050126.xlsx` (release o **1 May 2026**). The [SEA-AD Data and Downloads](https://brain-map.org/consortia/sea-ad/our-data) page states that uise o the files is subject tae the [Allen Institute Terms of Use](https://alleninstitute.org/terms-of-use/) an tae external partner terms, wi citation o the specific dataset an o the primary publication. In the official soorces consultit, **nae specific CC BY-NC 4.0 declaration wis fand for the SEA-AD pseudobulks o 22/06/2026 or for the CPS spreadsheet**; tharefore, dinna attribute that licence tae thaim. The uise described here is non-commercial research an requires the attribution provided for in the applicable terms. The cellular data an the soorce workbook dinna accompany this copy an maunna be redistributed.

The gene sets wir defined frae Gene Ontology: **GO:0006956** (complement activation) an **GO:0099536** (synaptic signaling), wi descendants an human annotations as in the documentit protocol. The ontology an annotations uised wir obtained on 30 September 2026; Gene Ontology states a **CC BY 4.0** licence an citation guidance in its [citation policy](https://geneontology.org/docs/go-citation-policy/).

Attribution o the SEA-AD atlas maun include the main paper bi Gabitto et al. (2024), *Integrated multimodal cell atlas of Alzheimer’s disease*, [DOI 10.1038/s41593-024-01774-5](https://doi.org/10.1038/s41593-024-01774-5), as weel as the dataset-specific citation, as in the [Allen Institute citation policy](https://alleninstitute.org/citation-policy/).

## Method an dependencies

Accordin tae the documentation o the pre-existin run, UMI coonts wir aggregatit per donor, region an cell type; module scores wir standardised athort donors an the twa neuronal groups wir combined wioot weightin. The primary model estimates total association; the secondary ane includes MTG local CPS an available demographic/technical covariates. Benjamini–Hochberg correction wis applied tae the twa planned tests.

The declared dependencies for the run are Python 3.12.3, NumPy 2.5.3, pandas 3.0.6, h5py 3.16.0, SciPy 1.18.1, statsmodels 0.15.0, openpyxl 3.1.5 an matplotlib 3.11.2. Scripts, per-donor tables, images an input data arena includit in this copy.

## Status an audit

The original run is recordit as performed on **30 September 2026**. The documentation reports independent aggregate recalculation o the twa models, wi agreement o the reportit statistics tae a tolerance o 1×10⁻¹⁰. **This disna amount tae a Curie audit. Nae Curie PASS linked tae the exact hashes o the artefacts wis fand; tharefore, this material maunna be called auditit.** Margaret reportit on 6 December 2026 that she haed applied the previous version tae the public repository. This v3 corrects the licence/provenance description an the distribution status; it haesna yet been sent or published an disna re-run scripts, models or analyses.

## Leemitations

The design is cross-sectional an observational; residual confoundin is possible. The Micro-PVM proxy mixes microglia an perivascular macrophages, an the available taxonomy disna allou thaim tae be separated. The positive total result attenuates efter adjustment, whase confidence interval includes zero. Interpretation maun bide restrictit tae an exploratory association in the SEA-AD MTG set described, wioot causal, clinical or microglia-specific extrapolation.
