# SEA-AD aggregate feasibility check

This folder contains an aggregate-only reproducibility check for the June 2026 public SEA-AD multiregion pseudobulk release. The program joins public processed MTG neuronal and Micro-PVM pseudobulk inputs to public harmonized cognition, CPS, and quantitative neuropathology workbooks. It computes candidate gene-set scores in memory using mean `log2(CPM + 1)` and writes only aggregate donor counts, score-availability counts, and missingness summaries. It never writes donor identifiers, row-level data, or individual module scores, and it performs no association test.

## Run

Requirements: Python 3.10+, `numpy`, `pandas`, `h5py`, and `openpyxl`.

```bash
python3 -m pip install numpy pandas h5py openpyxl
python3 /workspace/seaad_resilience_check/aggregate_check.py \
  --data-dir /workspace/seaad_analysis/data \
  --module-dir /workspace/seaad_resilience_check/module_gene_sets \
  --out /workspace/seaad_resilience_check/aggregate_summary.json
```

If the public workbook or processed pseudobulk inputs are not already downloaded, add `--download`; the script fetches only the official public processed URLs embedded in the source. The pseudobulk files are approximately 337 MB (L2/3 IT) and 124 MB (Immune). To use another input directory, change `--data-dir`; to write the aggregate JSON elsewhere, change `--out`.

The main count includes the official pseudobulk rows as released, with at least 20 nuclei per donor in each population. The script also reports a sensitivity that excludes rows carrying `experiment_component_failed`; its RNA-specific meaning is not established in the public pseudobulk notebook, so both counts are retained. Scores are derived by summing raw UMI pseudobulk rows to donor × MTG population, normalizing by total library size, and averaging `log2(CPM + 1)` over mapped genes. The score formula is a transparent exploratory choice, not a SEA-AD-validated module.

## Inputs, data use, and attribution

All SEA-AD inputs are fetched from official public AWS/CDN URLs listed inside `aggregate_check.py`; no controlled raw data is accessed. Use and cite SEA-AD resources in accordance with the [Allen Institute Terms of Use](https://alleninstitute.org/terms-of-use/), the [Citation Policy](https://alleninstitute.org/citation-policy/), and the official [SEA-AD data page](https://brain-map.org/consortia/sea-ad/our-data). The public data page requires both the primary publication and the specific dataset to be cited. These terms generally limit use of Allen Institute content to research or other noncommercial purposes unless otherwise agreed.

The two GMT files in `module_gene_sets/` are the `GOBP_SYNAPTIC_SIGNALING` and `GOBP_COMPLEMENT_ACTIVATION` GO biological-process sets from MSigDB v2025.1.Hs. Use them under the [MSigDB license terms](https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp) (CC BY 4.0 for the applicable release; the license notes further restrictions for some named source sets). The gene sets are external public definitions, not SEA-AD-generated scores; cite Broad Institute, MIT, Regents of the University of California, and MSigDB as required.


For the required primary-publication citation, pair the specific dataset/release citation with the [2024 SEA-AD atlas paper](https://www.nature.com/articles/s41593-024-01774-5), as instructed on the official data page.
