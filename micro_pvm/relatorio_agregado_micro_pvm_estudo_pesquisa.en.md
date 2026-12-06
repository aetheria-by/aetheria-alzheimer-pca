# SEA-AD MTG: exploratory association between Micro-PVM and synaptic signalling

**Purpose: study and research.** This is an exploratory report of a cross-sectional analysis; it is not a medical, clinical or diagnostic result. The previous version was sent to Margaret on 5 December 2026 and, on 6 December, she reported that she had applied it to the public repository. This v3 corrects the licence/provenance and the distribution status, to replace that copy; it has not yet been sent or published. The results and the analysis remain unchanged.

## Question and scope

The analysis explored the association between the complement-activation gene-expression score in the myeloid group labelled **Micro-PVM** and a neuronal synaptic signalling score in the middle temporal gyrus (MTG) of the SEA-AD cohort. This is a donor-aggregated expression analysis, with the donor as the inferential unit. The analytical sample was **83 donors**.

The Micro-PVM label does not separate microglia from perivascular macrophages (PVM). The result therefore concerns only this combined cellular proxy and cannot be presented as specific to microglia.

## Aggregate results

| Model | N | Standardised β (95% CI) | two-sided p | q (BH; two planned tests) |
|---|---:|---:|---:|---:|
| Total association, unadjusted | 83 | 0.357 (0.155 to 0.559) | 0.000707 | 0.001414 |
| Adjusted for MTG local CPS, age at death, sex, PMI and mean fraction of the 10Xv3.1 method | 83 | 0.192 (−0.017 to 0.402) | 0.0715 | 0.0715 |

β represents the difference, in standard deviations, in the neuronal synaptic score associated with one standard deviation in the Micro-PVM complement score. The total association observed was positive. In the adjusted model, the estimate decreased and the confidence interval included zero; the adjusted result was therefore not statistically significant at the conventional level of 0.05.

These cross-sectional associations do not demonstrate causality, synaptic pruning, an intervention effect, protection or a clinical recommendation. The test is exploratory and does not support a conclusion about isolated microglia.

## Data, provenance and licences

The analysis used the public processed H5ADs from the SEA-AD MTG final-nuclei release of **22 June 2026**, one object per donor, and the public regional CPS spreadsheet `sea-ad_global_and_local_cps_050126.xlsx` (release of **1 May 2026**). The [SEA-AD Data and Downloads](https://brain-map.org/consortia/sea-ad/our-data) page states that use of the files is subject to the [Allen Institute Terms of Use](https://alleninstitute.org/terms-of-use/) and to external partner terms, with citation of the specific dataset and of the primary publication. In the official sources consulted, **no specific CC BY-NC 4.0 declaration was found for the SEA-AD pseudobulks of 22/06/2026 or for the CPS spreadsheet**; therefore, do not attribute that licence to them. The use described here is non-commercial research and requires the attribution provided for in the applicable terms. The cellular data and the source workbook do not accompany this copy and must not be redistributed.

The gene sets were defined from Gene Ontology: **GO:0006956** (complement activation) and **GO:0099536** (synaptic signaling), with descendants and human annotations as in the documented protocol. The ontology and annotations used were obtained on 30 September 2026; Gene Ontology states a **CC BY 4.0** licence and citation guidance in its [citation policy](https://geneontology.org/docs/go-citation-policy/).

Attribution of the SEA-AD atlas must include the main paper by Gabitto et al. (2024), *Integrated multimodal cell atlas of Alzheimer’s disease*, [DOI 10.1038/s41593-024-01774-5](https://doi.org/10.1038/s41593-024-01774-5), as well as the dataset-specific citation, as in the [Allen Institute citation policy](https://alleninstitute.org/citation-policy/).

## Method and dependencies

According to the documentation of the pre-existing run, UMI counts were aggregated per donor, region and cell type; module scores were standardised across donors and the two neuronal groups were combined without weighting. The primary model estimates total association; the secondary one includes MTG local CPS and available demographic/technical covariates. Benjamini–Hochberg correction was applied to the two planned tests.

The declared dependencies for the run are Python 3.12.3, NumPy 2.5.3, pandas 3.0.6, h5py 3.16.0, SciPy 1.18.1, statsmodels 0.15.0, openpyxl 3.1.5 and matplotlib 3.11.2. Scripts, per-donor tables, images and input data are not included in this copy.

## Status and audit

The original run is recorded as performed on **30 September 2026**. The documentation reports independent aggregate recalculation of the two models, with agreement of the reported statistics to a tolerance of 1×10⁻¹⁰. **This does not amount to a Curie audit. No Curie PASS linked to the exact hashes of the artefacts was found; therefore, this material must not be called audited.** Margaret reported on 6 December 2026 that she had applied the previous version to the public repository. This v3 corrects the licence/provenance description and the distribution status; it has not yet been sent or published and does not re-run scripts, models or analyses.

## Limitations

The design is cross-sectional and observational; residual confounding is possible. The Micro-PVM proxy mixes microglia and perivascular macrophages, and the available taxonomy does not allow them to be separated. The positive total result attenuates after adjustment, whose confidence interval includes zero. Interpretation must remain restricted to an exploratory association in the SEA-AD MTG set described, without causal, clinical or microglia-specific extrapolation.
