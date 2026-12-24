**The analysis maun stop at the feasibility gate.** The twa fixed panels total 16 genes; nane appears in the gene list o the processed object or in Supplementary Table 3 o the MERFISH panel. For that reason, thare is nae expression observation frae whilk tae calculate the fixed complement an synaptic scores, an nae association, effect, confidence interval or *p* value wis calculatit. As the association isna feasible, nae inferential protocol wis frozen.

| Gate | Auditit evidence | Result |
|---|---|---|
| Public soorce an terms | Processed object frae the official SEA-AD spatial bucket; uise unner the Allen Institute Terms of Use | **Passes** for non-commercial research audit, wi mandatory attribution/citation |
| Fixed genes | Published panel o 140 genes; object wi 180 features; 0/9 complement genes an 0/7 synaptic genes present | **Fails — mandatory stop** |
| Region an neebourheid | MTG object identifeed bi the official path; nae explicit `region` column an nae `neighborhood` label/crosswalk in `obs` | **Insufficient for the required crosswalk** |
| Cell labels an donor | `Microglia-PVM` an `L2/3 IT` classes in `Subclass`; `Donor ID`, section an clinical-pathological data available | **Passes pairtially** |
| Spatial pairin o the classes | The twa subclasses coexist in 27/27 donors an in 69/69 sections | **Passes for coverage, disna mak up for the missin genes/neebourheid** |

## Provenance an terms

The soorce uised wis the public processed file `SEAAD_MTG_MERFISH.2024-12-11.h5ad` in `middle-temporal-gyrus/combined_anndata_object/`, athin the [public SEA-AD spatial bucket](https://sea-ad-spatial-transcriptomics.s3.amazonaws.com/), listed bi the official [SEA-AD Data and Downloads](https://brain-map.org/consortia/sea-ad/our-data) page. Nae controlled raw data or ither sets or lines o analysis wir accessed.

Thare is an important difference atween the name an the version o the object: the file name contains `2024-12-11`, while the auditit S3 object reports last modification on **2026-06-30 16:16:56 UTC**. Tae fix exactly the object inspectit, version ID `fWAwM_2t_DJJN_Vqi7pl1CS2MzCVT_0W`, ETag `0b36ab1f3524510e20e6352129da1f6d-60` an SHA-256 `3e3dac22446a8ce66afd07c209cd74df260b2f3d7c4085ffe4732390d2054a24` (497,737,587 bytes) wir recordit. The official page reports file updates in June 2026; tharefore, the date in the name shuidna be treatit as the date o the copy currently served.

The AWS record points tae the [Allen Institute Terms of Use](https://alleninstitute.org/legal/terms-use/), no tae a Creative Commons licence or public domain. The terms authorise uise for research or ither non-commercial purposes, prohibit commercial redistribution wioot written authorisation an require attribution in accordance wi the [citation policy](https://alleninstitute.org/legal/citation-policy/). Gin the data are citit in a scientific publication, the policy asks for citation o baith the specific dataset an the primary publication, [Gabitto et al., *Nature Neuroscience* (2024)](https://doi.org/10.1038/s41593-024-01774-5).

## Gene, label an pairin gates

[Supplementary Table 3](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41593-024-01774-5/MediaObjects/41593_2024_1774_MOESM3_ESM.xlsx) o the paper lists the 140-gene cortical MERFISH panel. The AnnData object contains 1,887,729 observations an 180 features, but **0/16** fixed targets coincide wi its features or wi the 140 genes in the table: C1QA, C1QB, C1QC, C3, C4A, C4B, ITGAM, ITGAX, C3AR1, SNAP25, SYP, DLG4, GRIN1, GRIA1, CAMK2A an VAMP2. Sae, cell coverage for ilka fixed target is zero in the object; this isna a case o law detection or law power, but o genes no meisured/available.

The structure supports a descriptive pairin check, no the test requestit: thare are 27 donors an 69 MTG sections; 195,620 observations labelled `Microglia-PVM` an 171,215 `L2/3 IT`; baith subclasses are present in ilka donor an in ilka section. The metadata `Age at Death`, `Sex`, `Cognitive Status`, `Overall AD neuropathological Change`, `Continuous Pseudo-progression Score`, `APOE4 Status`, `Braak`, `CERAD score` an `Thal` hae information for aw 27 donors. The table o coonts per donor is in the delivered CSV.

The crosswalk isna complete at the level requestit: the file is frae MTG, but it cairries nae `region` column per cell; abuin aw, it haes nae explicit label or crosswalk o neebourheid. Thare are spatial coordinates an `Layer annotation`, but the latter haes non-empty annotation in juist 341,595 o 1,887,729 cells (18.1%) an isna equivalent tae a neebourheid. We didna replace it wi a constructit neebourheid. `Class`, `Subclass`, `Supertype`, `Donor ID` an `Section` are present. The AnnData observation index is unique; the raw `Cell ID` column alane isna unique, sae it shuidna be uised alane as a cell key.

## Result an leemitations

The decesion is **infeasibility for the prespecifeed analysis** for the concrete reasons abuin: fixed panel entirely absent an explicit neebourheid crosswalk absent. The fact that Microglia-PVM an L2/3 IT are pairit bi donor/section disna remedy thir defects. Thare wis nae substitution o genes, regions, crosswalk or data; nor wis controlled data socht. The matrix records normalisation `ln(Spots per 10K +1)`, but its values wirna e'en read for associations in this audit.

Consequently, thare is nae primary metric or appropriate CI tae report. Gin a different test wir proposed later, it wad be a new scope decesion; this audit disna suggest alternative genes or create a neebourheid. Nae inference anent protein colocalisation, synaptic pruning, external replication or causality is supported bi thir gates; nor is successful RNA triangulation assertit, acause the targets wirna meisured in this object.

## Audit files

The script ablow reads juist metadata an the feature list; it avoids readin the values o `X` an ends afore ony association. The JSON records provenance, coonts, gates an decesion; the CSV cairries the `Microglia-PVM`/`L2/3 IT` coonts per donor.

- Code: `/workspace/seaad_merfish_audit/audit_seaad_merfish.py`
- Metrics an gates: `/workspace/seaad_merfish_audit/audit_metrics.json`
- Pairit coonts per donor: `/workspace/seaad_merfish_audit/paired_counts_by_donor.csv`
- This report: `/workspace/seaad_merfish_audit/audit_report.md`
- Auditit processed object: `/workspace/seaad_merfish_audit/SEAAD_MTG_MERFISH.2024-12-11.h5ad`
- Supplement uised tae check the panel: `/workspace/seaad_merfish_audit/SEAAD_2024_supplementary_tables.xlsx`
