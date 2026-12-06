# Public SEA-AD verification record (snapshot observed on 2026-09-30)

## Releases, availability and licence

- The [SEA-AD Data](https://brain-map.org/consortia/sea-ad/our-data) portal reports that several files were updated in June 2026; processed snRNA-seq/snATAC-seq with cell assignments are open on AWS; raw 10x RNA/ATAC/Multiome on the AD Knowledge Portal/Synapse is controlled and was excluded. The same page offers a public spreadsheet of donor metadata, CPS, quantitative neuropathology and harmonised cognitive scores, and requires following Allen Institute Terms of Use and partner terms, as well as citing the primary publication and dataset.
- The [AWS Open Data Registry SEA-AD](https://registry.opendata.aws/allen-sea-ad-atlas/) marks the public buckets `sea-ad-single-cell-profiling`, `sea-ad-quantitative-neuropathology` and `sea-ad-spatial-transcriptomics` as accessible without an AWS account (`--no-sign-request`). It points to the Allen Institute Terms of Use. The [current terms](https://alleninstitute.org/legal/terms-use/) permit copying/distributing/creating derivatives for research or other non-commercial purposes, subject to citation; they do not confer permission for controlled objects.
- The ABC description [SEA-AD Multiregion 10X](https://alleninstitute.github.io/abc_atlas_access/descriptions/SEA-AD-Multiregion-10X.html) declares 8,641,342 nuclei/84 donors, expression matrices version **20260630** (144.2 GB for all regions) and metadata version **20260711** (2.0 GB). It expressly declares CC BY-NC 4.0 for those files. The [Multiregion taxonomy](https://alleninstitute.github.io/abc_atlas_access/descriptions/SEA-AD-Multiregion-taxonomy.html) description documents ten regions, 84 donors, ~6 million high-quality nuclei + ~2.6 million that failed QC, and a taxonomy of 207 cell types, 28 subclasses and 3 classes; metadata CC BY-NC 4.0.
- The primary paper [Nature Neuroscience / SEA-AD](https://www.nature.com/articles/s41593-024-01774-5) describes MTG in 84 donors, CPS and snRNA/snATAC/Multiome/MERFISH profiling. It discusses micro-PVM nomenclature and myeloid lineages; this does not separate a confirmatory signature of isolated microglia in the public 2026 taxonomy.

## Authorised objects and access checks

- Selected processed matrix: `s3://allen-brain-cell-atlas/expression_matrices/SEA-AD-Multiregion-10X/20260630/MTG-10X-log2.h5ad`. Anonymous S3 listing and HEAD: HTTP 200; 15,567,624,303 bytes; Last-Modified 2026-07-07. Release licence as in the ABC description: CC BY-NC 4.0. It is log2-normalised/processed. The separate file `MTG-10X-raw.h5ad` (15,190,788,656 bytes) was listed/checked, but will not be downloaded or used.
- Cell metadata: `.../metadata/SEA-AD-Multiregion-10X/20260711/cell_metadata.csv`, HEAD 200, 1,642,181,745 bytes; includes cell label, sample, donor, `feature_matrix_label` and dataset. Donor CSV (17,068 bytes) also returned 200. `cell_to_cluster_membership.csv` in taxonomy 20260711 (294,684,600 bytes) returned HEAD 200 and Range 206; the small cluster-terms table was also accessible. The taxonomy version is CC BY-NC 4.0.
- The files above were classified as public/processed and the exact objects were checked without an account. Public spreadsheets and their bytes/checksums are in `provenance/metadata_downloads.json`; no Synapse/raw/controlled object was opened.

## Taxonomy and identifiability

The 20260711 taxonomy terms table contains six supertypes named `Micro-PVM_1`, `Micro-PVM_2`, `Micro-PVM_2_1-SEAAD`, `Micro-PVM_2_3-SEAAD`, `Micro-PVM_3-SEAAD` and `Micro-PVM_4-SEAAD`, all with parent `Immune`; `Immune` is a subclass of the non-neuronal group. It also contains the class `Neuronal: Glutamatergic`. The taxonomic class/gene-set therefore allows grouping Micro-PVM as a composite, but not identifying microglia without perivascular macrophages for this test. The group information confirms that the name joins microglia and perivascular macrophages; the proxy will always be labelled **Micro-PVM**, never "isolated microglia".

## Longitudinal cognition and terminal pathology

The [SEA-AD Data](https://brain-map.org/consortia/sea-ad/our-data) portal offers public spreadsheets of donor metadata, harmonised cognitive scores and local/global CPS, subject to Allen terms and partner terms. `MEM_E` is the memory score per visit; `age_vis` and age at death allow only approximate lag in whole years; the Travaglini 2026 sheet provides `CPS_Local` per region. The public co-calibration method ([Mukherjee et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9898463/)) describes factor scores and standard errors per visit; the portal does not define the `MEM_E_SE` column specifically.

In the snapshot, the cognitive workbook has 639 rows and 81 donor IDs; 10 rows have no `MEM_E`/`MEM_E_SE`. The 639 rows join to age at death and MTG local CPS, with no duplicate keys, missing join fields or negative lag. The longitudinal analysis uses 629 visits from 80 donors (all with ≥2 complete visits), lags 0–27 years, median 10. The 0–5-year lag sensitivity uses 141 visits from 72 donors, median 4; `MEM_E_SE` is positive in the 629 visits with a score. An earlier descriptive single-visit audit (N=37/72 at 0–2/0–5) was replaced for inference by the repeated-visits model; the final estimates and diagnostics are in `results/cognitive_longitudinal_summary.json` and `results/cognitive_longitudinal_estimates.csv`.

## Spatial/proteomic

The portal documents MERFISH and Xenium in the public spatial bucket; the anonymous index of the `middle-temporal-gyrus/` prefix returned 30 first-level subfolders (this is a folder/index count, and should not be called N of donors without validation by manifest). It is spatial transcriptomics, not measurement of protein at the synapse. The portal and the AWS registry describe histopathological quantification with Aβ/6E10, IBA1, α-synuclein, GFAP, H&E-LFB, NeuN, pTau/AT8 and pTDP43; C1q/C3 do not appear in the list of stains/quantifications. C1q/C3 deposition at the synapse, protein colocalisation and phagocytosis are therefore not verified by these resources.


## Gene sets — MSigDB (legal/versioned check before the analysis)

The official [MSigDB](https://www.gsea-msigdb.org/gsea/msigdb) page indicated the current human collection **v2026.1.Hs**, updated in January 2026. The official terms of recent versions ([MSigDB license terms](https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp)) apply CC BY 4.0 to v2022.1 and later; the individual set pages also declare CC BY 4.0. The [REACTOME_COMPLEMENT_CASCADE](https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/REACTOME_COMPLEMENT_CASCADE.html) page declares version 2026.1.Hs, Reactome 95 update and 115 genes. The [GOBP_SYNAPTIC_SIGNALING](https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/GOBP_SYNAPTIC_SIGNALING.html) page describes GO:0099536 ("cell-cell signaling to, from or within a synapse"), 850 genes and a definition update in the history at MSigDB 2025.1.Hs / GO Release 2025-03-16. The current official GMT downloaded at `download_geneset.jsp` has exactly the same 850 members as the 2025.1 file already obtained; that comparison was made before opening the matrix. The frozen current GMT has SHA-256 `25db673b4c117fd43c736df48fe701d0f343b32c7ec005187cb4f8f5d3cdb559`.


## Object structure after download (30/09/2026; without reading expression)

The matrix `MTG-10X-log2.h5ad` opened in AnnData `backed='r'` mode: **1,178,694 observations × 36,601 features**, unique observation IDs; `obs` contains barcode, sample/library/alignment label and `var` contains gene symbol, feature type and genome. The public metadata had 1,861,334 MTG-10X `cell_label`. All 1,178,694 matrix IDs join to the metadata (100.0% matrix→metadata); 1,178,694/1,861,334 = 63.3252% of the labels in the metadata are in the matrix. The extra metadata labels lie outside the selected expression unit, are not imputed; that join direction was corrected in the script before aggregation.

The same direct check was made for the current GMT [REACTOME_COMPLEMENT_CASCADE](https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/REACTOME_COMPLEMENT_CASCADE.html): HTTP 200, 891 bytes, 115 members and exact identity with the copy previously obtained. SHA-256 of the current GMT: `09896e576661cb1e4cff37c83c5f6cbc0c9c1f068000783f3239102e8163ad24`. The URL above is the individual MSigDB download page; its CC BY 4.0 licence is linked on the set page and in the general terms cited above.

In the public CPS workbook, MTG `CPS_Local` is continuous, not an ordinal stage category to dichotomise: N=84, no missing, minimum 0.020016, median 0.522918, maximum 0.808893. The top 5 by rank is only a roster-retention check and not a subgroup analysis.


## Cognitive score uncertainty (30/09/2026)

The official [SEA-AD Data](https://brain-map.org/consortia/sea-ad/our-data) portal lists the public harmonised cognitive scores spreadsheet (`20241213`) and reports that memory, executive function, language and visuospatial function were co-calibrated across ACT, ADNI, ROS, MAP and PITT. The open co-calibration methods paper ([Mukherjee et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9898463/)) describes extracting, at each visit, individual factor scores and their corresponding standard errors. The observed spreadsheet has 639 rows; `MEM_E_SE` is finite/positive in all 629 rows with observed `MEM_E` (minimum 0.134; median 0.427; maximum 0.606), and absent in the same 10 rows without a score. The portal page carries no specific dictionary for the individual column; for that reason, its square will be used only as known measurement variance in a sensitivity, added to an estimated residual variance, and compared with the primary unweighted model. No controlled/Synapse file was accessed.


## Audit of public protein fields (30/09/2026)

In addition to the official list of stains on the portal, a name/string scan was made of the public workbooks `MTG_Luminex_amyloid_tau.xlsx` (1 sheet) and `quantitative_neuropathology_20260630.xlsx` (13 sheets). No fields/strings named `C1q`, `C3` or `complement` were found; no individual measurement was used in a model. This is not evidence of biological absence, but confirms that these public objects do not provide a compatible C1q/C3 protein outcome for triangulation. The public MERFISH/Xenium data are transcriptomic; no spatial file was downloaded/analysed.


## Taxonomic reconciliation and MERFISH unit (2026-09-30)

In the public `cluster_annotation_term.csv` table of taxonomy 20260711, the subclass term `CS20260630_SCLA_010` is `L2/3 IT`, with parent `Neuronal: Glutamatergic`. 11 supertype terms were identified whose `parent_term_name` is exactly `L2/3 IT`; the new script selects those terms literally and exclusively. Thus, the exact subclass is identifiable in this taxonomy, although the immune signature remains composite Micro-PVM.

Correction of the MTG MERFISH object count: **1,887,729 cellular observations** in the inspected AnnData; `Number of spots` is the transcript count per cell. That cell number is not inferential N and the spatial metadata do not yet provide a completed validation of the L2/3 IT contrast.
