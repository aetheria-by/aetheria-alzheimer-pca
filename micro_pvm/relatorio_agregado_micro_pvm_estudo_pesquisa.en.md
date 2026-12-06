# SEA-AD MTG: exploratory association between Micro-PVM and synaptic signalling

**Purpose: study and research.** This is an exploratory report of a cross-sectional analysis; it is not a medical, clinical or diagnostic result. Candidate copy for a future private batch. It was not sent or published.

## Question and scope

The analysis explored the association between the expression score of complement-activation genes in the myeloid group labelled **Micro-PVM** and a neuronal synaptic signalling score in the middle temporal gyrus (MTG) of the SEA-AD cohort. This is an analysis of expression aggregated per donor, with the donor as the inferential unit. The analytical sample was **83 donors**.

The Micro-PVM label does not separate microglia from perivascular macrophages (PVM). The result therefore concerns only that combined cell proxy and cannot be presented as microglia-specific.

## Aggregate results

| Model | N | Standardised β (95% CI) | Two-sided p | q (BH; two planned tests) |
|---|---:|---:|---:|---:|
| Total association, unadjusted | 83 | 0.357 (0.155 to 0.559) | 0.000707 | 0.001414 |
| Adjusted for MTG local CPS, age at death, sex, PMI and mean 10Xv3.1 method fraction | 83 | 0.192 (−0.017 to 0.402) | 0.0715 | 0.0715 |

β represents the difference, in standard deviations, in the neuronal synaptic score associated with one standard deviation in the Micro-PVM complement score. The total association observed was positive. In the adjusted model, the estimate fell and the confidence interval included zero; the adjusted result was therefore not statistically significant at the conventional 0.05 level.

These cross-sectional associations do not demonstrate causality, synaptic pruning, an intervention effect, protection or a clinical recommendation. The test is exploratory and does not support a conclusion about isolated microglia.

## Data, provenance and licences

The analysis documentation identifies as its source the public processed SEA-AD data, final MTG nuclei release of **22 June 2026**, and the public SEA-AD regional CPS spreadsheet. The description of and access to the SEA-AD data are on the [SEA-AD Data and Downloads](https://brain-map.org/consortia/sea-ad/our-data) page. Use is subject to the [Allen Institute Terms of Use](https://alleninstitute.org/terms-of-use/) and attribution requirements; the licence indicated for the processed data is **CC BY-NC 4.0**. The use described is for non-commercial research. The source cell data and workbooks do not accompany this copy and must not be redistributed.

The gene sets were defined from Gene Ontology: **GO:0006956** (complement activation) and **GO:0099536** (synaptic signaling), with descendants and human annotations as in the documented protocol. Gene Ontology states licence **CC BY 4.0** and citation guidance in its [citation policy](https://geneontology.org/docs/go-citation-policy/).

Attribution of the SEA-AD atlas must include the primary paper by Gabitto et al. (2024), *Integrated multimodal cell atlas of Alzheimer's disease*, [DOI 10.1038/s41593-024-01774-5](https://doi.org/10.1038/s41593-024-01774-5), in addition to the specific dataset citation, in accordance with the [Allen Institute citation policy](https://alleninstitute.org/citation-policy/).

## Method and dependencies

According to the documentation of the pre-existing run, UMI counts were aggregated per donor, region and cell type; module scores were standardised across donors and the two neuronal groups were combined without weighting. The primary model estimates total association; the secondary model includes MTG local CPS and available demographic/technical covariates. Benjamini–Hochberg correction was applied to the two planned tests.

The declared dependencies for the run are Python 3.12.3, NumPy 2.5.3, pandas 3.0.6, h5py 3.16.0, SciPy 1.18.1, statsmodels 0.15.0, openpyxl 3.1.5 and matplotlib 3.11.2. Scripts, per-donor tables, images and input data are not included in this copy.

## Status and audit

The original run is recorded as carried out on **30 September 2026**. The documentation reports independent aggregate recalculation of the two models, with agreement of the reported statistics to a tolerance of 1×10⁻¹⁰. **This is not equivalent to a Curie audit. No Curie PASS linked to the exact hashes of the artefacts was located; this material must therefore not be called audited.** This report was prepared as a sanitised copy, without re-running scripts, models or analyses.

## Limitations

The design is cross-sectional and observational; residual confounding is possible. The Micro-PVM proxy mixes microglia and perivascular macrophages, and the available taxonomy does not allow them to be separated. The positive total result attenuates after adjustment, whose confidence interval includes zero. Interpretation must remain restricted to an exploratory association in the SEA-AD MTG set described, without causal, clinical or microglia-specific extrapolation.
