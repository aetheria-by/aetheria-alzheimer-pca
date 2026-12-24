# Public SEA-AD verification record (snapshot observed on 2026-09-30)

## Releases, availability an licence

- The [SEA-AD Data](https://brain-map.org/consortia/sea-ad/our-data) portal reports that several files wir updatit in June 2026; processed snRNA-seq/snATAC-seq wi cell assignments are open on AWS; raw 10x RNA/ATAC/Multiome on the AD Knowledge Portal/Synapse is controlled an wis excludit. The same page offers a public spreadsheet o donor metadata, CPS, quantitative neuropathology an harmonised cognitive scores, an requires follaein Allen Institute Terms of Use an partner terms, as weel as citin the primary publication an dataset.
- The [AWS Open Data Registry SEA-AD](https://registry.opendata.aws/allen-sea-ad-atlas/) marks the public buckets `sea-ad-single-cell-profiling`, `sea-ad-quantitative-neuropathology` an `sea-ad-spatial-transcriptomics` as accessible wioot an AWS accoont (`--no-sign-request`). It points tae the Allen Institute Terms of Use. The [current terms](https://alleninstitute.org/legal/terms-use/) permit copyin/distributin/creatin derivatives for research or ither non-commercial purposes, subject tae citation; thay dinna confer permission for controlled objects.
- The ABC description [SEA-AD Multiregion 10X](https://alleninstitute.github.io/abc_atlas_access/descriptions/SEA-AD-Multiregion-10X.html) declares 8,641,342 nuclei/84 donors, expression matrices version **20260630** (144.2 GB for aw regions) an metadata version **20260711** (2.0 GB). It expressly declares CC BY-NC 4.0 for thae files. The [Multiregion taxonomy](https://alleninstitute.github.io/abc_atlas_access/descriptions/SEA-AD-Multiregion-taxonomy.html) description documents ten regions, 84 donors, ~6 million heich-quality nuclei + ~2.6 million that failed QC, an a taxonomy o 207 cell types, 28 subclasses an 3 classes; metadata CC BY-NC 4.0.
- The primary paper [Nature Neuroscience / SEA-AD](https://www.nature.com/articles/s41593-024-01774-5) describes MTG in 84 donors, CPS an snRNA/snATAC/Multiome/MERFISH profilin. It discusses micro-PVM nomenclature an myeloid lineages; this disna separate a confirmatory signature o isolated microglia in the public 2026 taxonomy.

## Authorised objects an access checks

- Selected processed matrix: `s3://allen-brain-cell-atlas/expression_matrices/SEA-AD-Multiregion-10X/20260630/MTG-10X-log2.h5ad`. Anonymous S3 listin an HEAD: HTTP 200; 15,567,624,303 bytes; Last-Modified 2026-07-07. Release licence as in the ABC description: CC BY-NC 4.0. It is log2-normalised/processed. The sindry file `MTG-10X-raw.h5ad` (15,190,788,656 bytes) wis listed/checked, but willna be doonloadit or uised.
- Cell metadata: `.../metadata/SEA-AD-Multiregion-10X/20260711/cell_metadata.csv`, HEAD 200, 1,642,181,745 bytes; includes cell label, sample, donor, `feature_matrix_label` an dataset. Donor CSV (17,068 bytes) an aw returned 200. `cell_to_cluster_membership.csv` in taxonomy 20260711 (294,684,600 bytes) returned HEAD 200 an Range 206; the sma cluster-terms table wis an aw accessible. The taxonomy version is CC BY-NC 4.0.
- The files abuin wir classified as public/processed an the exact objects wir checked wioot an accoont. Public spreadsheets an thair bytes/checksums are in `provenance/metadata_downloads.json`; nae Synapse/raw/controlled object wis apent.

## Taxonomy an identifiability

The 20260711 taxonomy terms table contains sax supertypes named `Micro-PVM_1`, `Micro-PVM_2`, `Micro-PVM_2_1-SEAAD`, `Micro-PVM_2_3-SEAAD`, `Micro-PVM_3-SEAAD` an `Micro-PVM_4-SEAAD`, aw wi parent `Immune`; `Immune` is a subclass o the non-neuronal group. It an aw contains the class `Neuronal: Glutamatergic`. The taxonomic class/gene-set tharefore allous groupin Micro-PVM as a composite, but no identifyin microglia wioot perivascular macrophages for this test. The group information confirms that the name jynes microglia an perivascular macrophages; the proxy will aye be labelled **Micro-PVM**, never "isolated microglia".

## Longitudinal cognition an terminal pathology

The [SEA-AD Data](https://brain-map.org/consortia/sea-ad/our-data) portal offers public spreadsheets o donor metadata, harmonised cognitive scores an local/global CPS, subject tae Allen terms an partner terms. `MEM_E` is the memory score per visit; `age_vis` an age at death allou juist approximate lag in hale years; the Travaglini 2026 sheet provides `CPS_Local` per region. The public co-calibration method ([Mukherjee et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9898463/)) describes factor scores an standard errors per visit; the portal disna define the `MEM_E_SE` column specifically.

In the snapshot, the cognitive workbook haes 639 rows an 81 donor IDs; 10 rows hae nae `MEM_E`/`MEM_E_SE`. The 639 rows jyne tae age at death an MTG local CPS, wi nae duplicate keys, missin jyne fields or negative lag. The longitudinal analysis uises 629 visits frae 80 donors (aw wi ≥2 complete visits), lags 0–27 years, median 10. The 0–5-year lag sensitivity uises 141 visits frae 72 donors, median 4; `MEM_E_SE` is positive in the 629 visits wi a score. An earlier descriptive single-visit audit (N=37/72 at 0–2/0–5) wis replaced for inference bi the repeated-visits model; the final estimates an diagnostics are in `results/cognitive_longitudinal_summary.json` an `results/cognitive_longitudinal_estimates.csv`.

## Spatial/proteomic

The portal documents MERFISH an Xenium in the public spatial bucket; the anonymous index o the `middle-temporal-gyrus/` prefix returned 30 first-level subfolders (this is a folder/index coont, an shuidna be called N o donors wioot validation bi manifest). It is spatial transcriptomics, no meisurement o protein at the synapse. The portal an the AWS registry describe histopathological quantification wi Aβ/6E10, IBA1, α-synuclein, GFAP, H&E-LFB, NeuN, pTau/AT8 an pTDP43; C1q/C3 dinna appear in the list o stains/quantifications. C1q/C3 deposition at the synapse, protein colocalisation an phagocytosis are tharefore no verifeed bi thir resources.


## Gene sets — MSigDB (legal/versioned check afore the analysis)

The official [MSigDB](https://www.gsea-msigdb.org/gsea/msigdb) page indicatit the current human collection **v2026.1.Hs**, updatit in January 2026. The official terms o recent versions ([MSigDB license terms](https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp)) apply CC BY 4.0 tae v2022.1 an later; the individual set pages an aw declare CC BY 4.0. The [REACTOME_COMPLEMENT_CASCADE](https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/REACTOME_COMPLEMENT_CASCADE.html) page declares version 2026.1.Hs, Reactome 95 update an 115 genes. The [GOBP_SYNAPTIC_SIGNALING](https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/GOBP_SYNAPTIC_SIGNALING.html) page describes GO:0099536 ("cell-cell signaling to, from or within a synapse"), 850 genes an a definition update in the history at MSigDB 2025.1.Hs / GO Release 2025-03-16. The current official GMT doonloadit at `download_geneset.jsp` haes exactly the same 850 members as the 2025.1 file already obtained; that comparison wis made afore apenin the matrix. The frozen current GMT haes SHA-256 `25db673b4c117fd43c736df48fe701d0f343b32c7ec005187cb4f8f5d3cdb559`.


## Object structure efter doonload (30/09/2026; wioot readin expression)

The matrix `MTG-10X-log2.h5ad` apent in AnnData `backed='r'` mode: **1,178,694 observations × 36,601 features**, unique observation IDs; `obs` contains barcode, sample/library/alignment label an `var` contains gene symbol, feature type an genome. The public metadata haed 1,861,334 MTG-10X `cell_label`. Aw 1,178,694 matrix IDs jyne tae the metadata (100.0% matrix→metadata); 1,178,694/1,861,334 = 63.3252% o the labels in the metadata are in the matrix. The extra metadata labels lie ootside the selected expression unit, arena imputed; that jyne direction wis correctit in the script afore aggregation.

The same direct check wis made for the current GMT [REACTOME_COMPLEMENT_CASCADE](https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/REACTOME_COMPLEMENT_CASCADE.html): HTTP 200, 891 bytes, 115 members an exact identity wi the copy previously obtained. SHA-256 o the current GMT: `09896e576661cb1e4cff37c83c5f6cbc0c9c1f068000783f3239102e8163ad24`. The URL abuin is the individual MSigDB doonload page; its CC BY 4.0 licence is linked on the set page an in the general terms citit abuin.

In the public CPS workbook, MTG `CPS_Local` is continuous, no an ordinal stage category tae dichotomise: N=84, nae missin, minimum 0.020016, median 0.522918, maximum 0.808893. The top 5 bi rank is juist a roster-retention check an no a subgroup analysis.


## Cognitive score uncertainty (30/09/2026)

The official [SEA-AD Data](https://brain-map.org/consortia/sea-ad/our-data) portal lists the public harmonised cognitive scores spreadsheet (`20241213`) an reports that memory, executive function, language an visuospatial function wir co-calibratit athort ACT, ADNI, ROS, MAP an PITT. The open co-calibration methods paper ([Mukherjee et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9898463/)) describes extractin, at ilka visit, individual factor scores an thair correspondin standard errors. The observed spreadsheet haes 639 rows; `MEM_E_SE` is finite/positive in aw 629 rows wi observed `MEM_E` (minimum 0.134; median 0.427; maximum 0.606), an absent in the same 10 rows wioot a score. The portal page cairries nae specific dictionary for the individual column; for that reason, its square will be uised juist as kent meisurement variance in a sensitivity, added tae an estimatit residual variance, an compared wi the primary unweighted model. Nae controlled/Synapse file wis accessed.


## Audit o public protein fields (30/09/2026)

Forby the official list o stains on the portal, a name/string scan wis made o the public workbooks `MTG_Luminex_amyloid_tau.xlsx` (1 sheet) an `quantitative_neuropathology_20260630.xlsx` (13 sheets). Nae fields/strings named `C1q`, `C3` or `complement` wir fand; nae individual meisurement wis uised in a model. This isna evidence o biological absence, but confirms that thir public objects dinna provide a compatible C1q/C3 protein ootcome for triangulation. The public MERFISH/Xenium data are transcriptomic; nae spatial file wis doonloadit/analysit.


## Taxonomic reconciliation an MERFISH unit (2026-09-30)

In the public `cluster_annotation_term.csv` table o taxonomy 20260711, the subclass term `CS20260630_SCLA_010` is `L2/3 IT`, wi parent `Neuronal: Glutamatergic`. 11 supertype terms wir identifeed whase `parent_term_name` is exactly `L2/3 IT`; the new script selects thae terms literally an exclusively. Sae, the exact subclass is identifiable in this taxonomy, altho the immune signature bides composite Micro-PVM.

Correction o the MTG MERFISH object coont: **1,887,729 cellular observations** in the inspectit AnnData; `Number of spots` is the transcript coont per cell. That cell nummer isna inferential N an the spatial metadata dinna yet provide a completit validation o the L2/3 IT contrast.
