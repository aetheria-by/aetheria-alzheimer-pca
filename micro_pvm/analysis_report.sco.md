In the processed MTG matrix o release 20260630, the per-donor association wis estimable for the taxonomic proxy **Micro-PVM**, but no for isolated microglia: the 20260711 taxonomy groups Micro-PVM supertypes unner `Immune` an disna separate microglia frae perivascular macrophages. The result is tharefore no a confirmatory test o microglia or o synaptic pruning.

The [SEA-AD Data](https://brain-map.org/consortia/sea-ad/our-data) portal an the [AWS Open Data Registry](https://registry.opendata.aws/allen-sea-ad-atlas/) identify the processed data as public. The exact matrix `MTG-10X-log2.h5ad` returned HTTP 200 an is 15,567,624,303 bytes; the version an licence are stated in the [release ABC documentation](https://alleninstitute.github.io/abc_atlas_access/descriptions/SEA-AD-Multiregion-10X.html), whilk declares CC BY-NC 4.0, thegither wi the [Allen Institute terms](https://alleninstitute.org/legal/terms-use/). This permits non-commercial uise subject tae attribution; it disna authorise commercial uise. The sindry raw object wisna doonloadit, an nae controlled Synapse/AD Knowledge Portal file wis accessed.

## Per-donor transcriptomic association in the MTG

The registered prediction wis a negative association atween the complement score an the neuronal synaptic module. Complement wis defined afore the analysis bi `REACTOME_COMPLEMENT_CASCADE` (115 genes; MSigDB v2026.1.Hs, Reactome 95); the ootcome, bi `GOBP_SYNAPTIC_SIGNALING` (850 genes; GO definition registered in 2025.1). The [complement](https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/REACTOME_COMPLEMENT_CASCADE.html) an [synaptic signallin](https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/GOBP_SYNAPTIC_SIGNALING.html) pages an the [MSigDB terms](https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp) record CC BY 4.0. Ilka score is the mean o the z-scores o the genes present an variable in **donor** pseudobulks, calculatit frae log2 expression; nae nucleus/cell wis treatit as a replicate.

| Model | Standardised β | 95% CI HC3 | p | BH q | N donors |
|---|---:|---:|---:|---:|---:|
| Total Micro-PVM–synaptic association | 0.005 | −0.153 tae 0.163 | 0.950 | 0.970 | 84 |
| Sensitivity adjustit for age at death, sex an PMI | 0.003 | −0.177 tae 0.184 | 0.970 | 0.970 | 84 |
| Micro-PVM×MTG local CPS interaction | 0.192 | 0.033 tae 0.352 | 0.019 | 0.056 | 84 |

![Molecular betas an confidence intervals](molecular_estimates_forest.png)

The total association wis practically zero, wi nae support for the predictit inverse direction; the CI still allous smawer effects. The interaction wi continuous CPS wis positive, contrary tae the secondary prediction, an didna pass the BH threshold o 0.05. Its descriptive slopes wir −0.075 (95% CI −0.208 tae 0.059) at CPS −1 SD, 0.118 (−0.062 tae 0.297) at the mean an 0.310 (−0.002 tae 0.622) at +1 SD. The approximate MDE for 80% power wis r≈0.302 for the total correlation an β≈0.293 for the interaction; an imprecise effect shuidna be interpretit as universal proof o absence.

Aw 84/84 donors in the roster passed the threshold o 20 nuclei in ilka pseudobulk, wi nae exclusions an nae missingness in MTG CPS, age, sex or PMI. The per-donor mask retains the five heichest CPS. The pseudobulk contains 35,907 Micro-PVM nuclei (median 376/donor; range 63–1,034) an 647,339 glutamatergic neurons (median 7,834; range 202–16,250). Coverage wis 114/115 complement genes, wi 64 variable, an 828/850 synaptic genes present an variable. Aw matrix IDs linked tae the cell metadata; additional records frae the metadata spreadsheet, wioot expression in the selected H5AD, wirna imputed. The positive CA2–4 lead supplied bi the group wisna includit or treatit as a replicate: its per-donor mask wisna supplied for independent audit. This delivery assesses MTG juist.

## Memory trajectory an terminal CPS in the same donor

The cognitive airm wis separated frae the molecular ane. In the public spreadsheet o [harmonised scores](https://brain-map.org/consortia/sea-ad/our-data), thare are 639 visits an 81 IDs; ten visits hae neither `MEM_E` nor `MEM_E_SE`. The 639 rows jyne tae age at death an MTG local CPS, wi nae duplicate keys, jyne failures or negative lag. The model uises 629 visits frae 80 donors, aw wi at least three complete visits; visits arena independent. The approximate lag ranges frae 0 tae 27 years, median 10. Centrin at 3 years wis keepit as defined bi the group; hence, the CPS effect ablow is anchored at 3 years an no at the median o aw visits. The 0–5-year sensitivity brings thegither 141 visits frae 72 donors, wi median lag o 4 years.

The primary model wis REML wi a donor random intercept, `MEM_E ~ lag_c3 + CPS_Local_z + lag_c3×CPS_Local_z`, whaur `lag_c3 = years to death − 3`. Sae, `β(CPS)` is the difference in MEM_E per 1 SD o MTG local CPS at a lag o 3 years; `β(CPS×lag)` is the chynge in that slope per year an SD o CPS. The CIs ablow are percentiles frae 500 **per-donor** bootstraps. The weighted sensitivity treats `MEM_E_SE²` as kent meisurement variance, forby the estimatit residual variance; that assumption is explicit acause the portal disna define the `MEM_E_SE` column individually. The open co-calibration paper ([Mukherjee et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9898463/)) describes standard errors per visit.

| Specification | Donors / visits | β(CPS) at lag=3 (95% bootstrap CI) | β(CPS×lag), per year/SD (95% bootstrap CI) | Valid resamples |
|---|---:|---:|---:|---:|
| Aw visits, unweighted | 80 / 629 | −0.394 (−0.537 tae −0.266) | 0.0233 (0.0149 tae 0.0331) | 499 / 500 |
| Aw, weighted bi `MEM_E_SE` | 80 / 629 | −0.449 (−0.595 tae −0.318) | 0.0292 (0.0188 tae 0.0406) | 500 / 500 |
| 0–5-year window, unweighted | 72 / 141 | −0.432 (−0.589 tae −0.279) | 0.0363 (−0.0279 tae 0.0988) | 498 / 500 |

![Interaction atween lag an terminal CPS in the three specifications](cognitive_interaction_forest.png)

In the hale set, heicher terminal CPS wis associatit wi lawer MEM_E aroond 3 years afore death; the positive interaction is compatible wi a steeper decline as death approaches. The weighted sensitivity keepit the direction. In the 0–5-year window, houiver, the interaction CI crosses zero, sae that trajectory modification isna precise in the period closest tae death. The three random-intercept models converged; the fixed design haed rank 4/4, the primary ICC wis 0.507, an the primary conditional residuals haed skewness −0.54 an excess kurtosis 0.95. The random-slope model converged, but receivit a boundary warnin an estimatit slope variance 0.00127; it wisna promotit.

This is an exploratory association atween pre-death visits an terminal pathology, no causality, proven "resilience", or evidence that RNA expression causes cognitive chynge. The audit o the public Luminex an neuropathology workbooks fand nae fields named C1q, C3 or complement; MERFISH/Xenium are transcriptomic an dinna demonstrate protein localised at synapses. C1q/C3 deposition/colocalisation, pruning an phagocytosis bide untestit.

The complete table o soorces, versions, access, terms, sizes an SHA-256 is in `provenance/provenance_table.csv`; reproducible details an logs accompany the scripts in the same directory.
