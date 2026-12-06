**The analysis must stop at the feasibility gate.** The two fixed panels total 16 genes; none appears in the gene list of the processed object or in Supplementary Table 3 of the MERFISH panel. For that reason, there is no expression observation from which to calculate the fixed complement and synaptic scores, and no association, effect, confidence interval or *p* value was calculated. As the association is not feasible, no inferential protocol was frozen.

| Gate | Audited evidence | Result |
|---|---|---|
| Public source and terms | Processed object from the official SEA-AD spatial bucket; use under the Allen Institute Terms of Use | **Passes** for non-commercial research audit, with mandatory attribution/citation |
| Fixed genes | Published panel of 140 genes; object with 180 features; 0/9 complement genes and 0/7 synaptic genes present | **Fails — mandatory stop** |
| Region and neighbourhood | MTG object identified by the official path; no explicit `region` column and no `neighborhood` label/crosswalk in `obs` | **Insufficient for the required crosswalk** |
| Cell labels and donor | `Microglia-PVM` and `L2/3 IT` classes in `Subclass`; `Donor ID`, section and clinical-pathological data available | **Passes partially** |
| Spatial pairing of the classes | The two subclasses coexist in 27/27 donors and in 69/69 sections | **Passes for coverage, does not make up for the missing genes/neighbourhood** |

## Provenance and terms

The source used was the public processed file `SEAAD_MTG_MERFISH.2024-12-11.h5ad` in `middle-temporal-gyrus/combined_anndata_object/`, within the [public SEA-AD spatial bucket](https://sea-ad-spatial-transcriptomics.s3.amazonaws.com/), listed by the official [SEA-AD Data and Downloads](https://brain-map.org/consortia/sea-ad/our-data) page. No controlled raw data or other sets or lines of analysis were accessed.

There is an important difference between the name and the version of the object: the file name contains `2024-12-11`, while the audited S3 object reports last modification on **2026-06-30 16:16:56 UTC**. To fix exactly the object inspected, version ID `fWAwM_2t_DJJN_Vqi7pl1CS2MzCVT_0W`, ETag `0b36ab1f3524510e20e6352129da1f6d-60` and SHA-256 `3e3dac22446a8ce66afd07c209cd74df260b2f3d7c4085ffe4732390d2054a24` (497,737,587 bytes) were recorded. The official page reports file updates in June 2026; therefore, the date in the name should not be treated as the date of the copy currently served.

The AWS record points to the [Allen Institute Terms of Use](https://alleninstitute.org/legal/terms-use/), not to a Creative Commons licence or public domain. The terms authorise use for research or other non-commercial purposes, prohibit commercial redistribution without written authorisation and require attribution in accordance with the [citation policy](https://alleninstitute.org/legal/citation-policy/). If the data are cited in a scientific publication, the policy asks for citation of both the specific dataset and the primary publication, [Gabitto et al., *Nature Neuroscience* (2024)](https://doi.org/10.1038/s41593-024-01774-5).

## Gene, label and pairing gates

[Supplementary Table 3](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41593-024-01774-5/MediaObjects/41593_2024_1774_MOESM3_ESM.xlsx) of the paper lists the 140-gene cortical MERFISH panel. The AnnData object contains 1,887,729 observations and 180 features, but **0/16** fixed targets coincide with its features or with the 140 genes in the table: C1QA, C1QB, C1QC, C3, C4A, C4B, ITGAM, ITGAX, C3AR1, SNAP25, SYP, DLG4, GRIN1, GRIA1, CAMK2A and VAMP2. Thus, cell coverage for each fixed target is zero in the object; this is not a case of low detection or low power, but of genes not measured/available.

The structure supports a descriptive pairing check, not the test requested: there are 27 donors and 69 MTG sections; 195,620 observations labelled `Microglia-PVM` and 171,215 `L2/3 IT`; both subclasses are present in every donor and in every section. The metadata `Age at Death`, `Sex`, `Cognitive Status`, `Overall AD neuropathological Change`, `Continuous Pseudo-progression Score`, `APOE4 Status`, `Braak`, `CERAD score` and `Thal` have information for all 27 donors. The table of counts per donor is in the delivered CSV.

The crosswalk is not complete at the level requested: the file is from MTG, but it carries no `region` column per cell; above all, it has no explicit label or crosswalk of neighbourhood. There are spatial coordinates and `Layer annotation`, but the latter has non-empty annotation in only 341,595 of 1,887,729 cells (18.1%) and is not equivalent to a neighbourhood. We did not replace it with a constructed neighbourhood. `Class`, `Subclass`, `Supertype`, `Donor ID` and `Section` are present. The AnnData observation index is unique; the raw `Cell ID` column alone is not unique, so it should not be used alone as a cell key.

## Result and limitations

The decision is **infeasibility for the prespecified analysis** for the concrete reasons above: fixed panel entirely absent and explicit neighbourhood crosswalk absent. The fact that Microglia-PVM and L2/3 IT are paired by donor/section does not remedy these defects. There was no substitution of genes, regions, crosswalk or data; nor was controlled data sought. The matrix records normalisation `ln(Spots per 10K +1)`, but its values were not even read for associations in this audit.

Consequently, there is no primary metric or appropriate CI to report. If a different test were proposed later, it would be a new scope decision; this audit does not suggest alternative genes or create a neighbourhood. No inference about protein colocalisation, synaptic pruning, external replication or causality is supported by these gates; nor is successful RNA triangulation asserted, since the targets were not measured in this object.

## Audit files

The script below reads only metadata and the feature list; it avoids reading the values of `X` and ends before any association. The JSON records provenance, counts, gates and decision; the CSV carries the `Microglia-PVM`/`L2/3 IT` counts per donor.

- Code: `/workspace/seaad_merfish_audit/audit_seaad_merfish.py`
- Metrics and gates: `/workspace/seaad_merfish_audit/audit_metrics.json`
- Paired counts per donor: `/workspace/seaad_merfish_audit/paired_counts_by_donor.csv`
- This report: `/workspace/seaad_merfish_audit/audit_report.md`
- Audited processed object: `/workspace/seaad_merfish_audit/SEAAD_MTG_MERFISH.2024-12-11.h5ad`
- Supplement used to check the panel: `/workspace/seaad_merfish_audit/SEAAD_2024_supplementary_tables.xlsx`
