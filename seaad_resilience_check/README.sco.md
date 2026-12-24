# SEA-AD aggregate feasibility check

This folder hauds an aggregate-juist reproducibility check for the June 2026 public SEA-AD multiregion pseudobulk release. The program jynes public processed MTG neuronal an Micro-PVM pseudobulk inputs tae public harmonised cognition, CPS, an quantitative neuropathology workbooks. It computes candidate gene-set scores in memory uisin mean `log2(CPM + 1)` an writes juist aggregate donor coonts, score-availability coonts, an missingness summaries. It never writes donor identifiers, row-level data, or individual module scores, an it performs nae association test.

## Run

Requirements: Python 3.10+, `numpy`, `pandas`, `h5py`, an `openpyxl`.

```bash
python3 -m pip install numpy pandas h5py openpyxl
python3 /workspace/seaad_resilience_check/aggregate_check.py \
  --data-dir /workspace/seaad_analysis/data \
  --module-dir /workspace/seaad_resilience_check/module_gene_sets \
  --out /workspace/seaad_resilience_check/aggregate_summary.json
```

Gin the public workbook or processed pseudobulk inputs arena already doonloadit, add `--download`; the script fetches juist the official public processed URLs embedded in the soorce. The pseudobulk files are approximately 337 MB (L2/3 IT) an 124 MB (Immune). Tae uise anither input directory, chynge `--data-dir`; tae write the aggregate JSON elsewhere, chynge `--out`.

The main coont includes the official pseudobulk rows as released, wi at least 20 nuclei per donor in ilka population. The script an aw reports a sensitivity that excludes rows cairryin `experiment_component_failed`; its RNA-specific meanin isna established in the public pseudobulk notebook, sae baith coonts are keepit. Scores are derived bi summin raw UMI pseudobulk rows tae donor × MTG population, normalisin bi total library size, an averagin `log2(CPM + 1)` ower mapped genes. The score formula is a transparent exploratory choice, no a SEA-AD-validatit module.

## Inputs, data uise, an attribution

Aw SEA-AD inputs are fetched frae official public AWS/CDN URLs listed athin `aggregate_check.py`; nae controlled raw data is accessed. Uise an cite SEA-AD resources in accordance wi the [Allen Institute Terms of Use](https://alleninstitute.org/terms-of-use/), the [Citation Policy](https://alleninstitute.org/citation-policy/), an the official [SEA-AD data page](https://brain-map.org/consortia/sea-ad/our-data). The public data page requires baith the primary publication an the specific dataset tae be citit. Thir terms generally leemit uise o Allen Institute content tae research or ither noncommercial purposes unless itherwise agreed.

The twa GMT files in `module_gene_sets/` are the `GOBP_SYNAPTIC_SIGNALING` an `GOBP_COMPLEMENT_ACTIVATION` GO biological-process sets frae MSigDB v2025.1.Hs. Uise thaim unner the [MSigDB license terms](https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp) (CC BY 4.0 for the applicable release; the license notes further restrictions for some named soorce sets). The gene sets are external public definitions, no SEA-AD-generatit scores; cite Broad Institute, MIT, Regents of the University of California, an MSigDB as required.


For the required primary-publication citation, pair the specific dataset/release citation wi the [2024 SEA-AD atlas paper](https://www.nature.com/articles/s41593-024-01774-5), as instructit on the official data page.
