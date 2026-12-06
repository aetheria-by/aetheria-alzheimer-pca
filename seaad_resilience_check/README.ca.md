# Comprovació de viabilitat agregada SEA-AD

Aquesta carpeta conté una comprovació de reproduïbilitat només agregada per al release públic de pseudobulk multiregió SEA-AD de juny de 2026. El programa uneix inputs públics processats de pseudobulk neuronal MTG i Micro-PVM amb workbooks públics de cognició harmonitzada, CPS i neuropatologia quantitativa. Calcula puntuacions candidates de gene-set en memòria utilitzant la mitjana de `log2(CPM + 1)` i només escriu recomptes agregats de donants, recomptes de disponibilitat de puntuacions i resums de missingness. Mai escriu identificadors de donants, dades a nivell de fila ni puntuacions de mòdul individuals, i no realitza cap test d'associació.

## Execució

Requisits: Python 3.10+, `numpy`, `pandas`, `h5py` i `openpyxl`.

```bash
python3 -m pip install numpy pandas h5py openpyxl
python3 /workspace/seaad_resilience_check/aggregate_check.py \
  --data-dir /workspace/seaad_analysis/data \
  --module-dir /workspace/seaad_resilience_check/module_gene_sets \
  --out /workspace/seaad_resilience_check/aggregate_summary.json
```

Si el workbook públic o els inputs de pseudobulk processats encara no s'han baixat, afegiu `--download`; l'script només obté les URLs públiques processades oficials incrustades a la font. Els arxius de pseudobulk són d'aproximadament 337 MB (L2/3 IT) i 124 MB (Immune). Per utilitzar un altre directori d'entrada, canvieu `--data-dir`; per escriure el JSON agregat en un altre lloc, canvieu `--out`.

El recompte principal inclou les files oficials de pseudobulk tal com es van publicar, amb almenys 20 nuclis per donant en cada població. L'script també reporta una sensibilitat que exclou files que porten `experiment_component_failed`; el seu significat específic per a RNA no està establert al notebook públic de pseudobulk, per això es conserven tots dos recomptes. Les puntuacions es deriven sumant files UMI de pseudobulk brutes a donant × població MTG, normalitzant per la mida total de la llibreria i fent la mitjana de `log2(CPM + 1)` sobre els gens mapats. La fórmula de puntuació és una elecció exploratòria transparent, no un mòdul validat per SEA-AD.

## Inputs, ús de dades i atribució

Tots els inputs SEA-AD s'obtenen des de URLs oficials públiques AWS/CDN llistades dins de `aggregate_check.py`; no s'accedeix a cap dada bruta controlada. Utilitzeu i citeu els recursos SEA-AD d'acord amb els [Allen Institute Terms of Use](https://alleninstitute.org/terms-of-use/), la [Citation Policy](https://alleninstitute.org/citation-policy/) i la [pàgina oficial de dades SEA-AD](https://brain-map.org/consortia/sea-ad/our-data). La pàgina pública de dades requereix que es citin tant la publicació primària com el dataset específic. Aquests termes generalment limiten l'ús del contingut de l'Allen Institute a recerca o altres fins no comercials, llevat que s'acordi el contrari.

Els dos arxius GMT a `module_gene_sets/` són els conjunts GO de procés biològic `GOBP_SYNAPTIC_SIGNALING` i `GOBP_COMPLEMENT_ACTIVATION` de MSigDB v2025.1.Hs. Utilitzeu-los sota els [termes de llicència MSigDB](https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp) (CC BY 4.0 per al release aplicable; la llicència assenyala restriccions addicionals per a alguns conjunts font anomenats). Els gene sets són definicions públiques externes, no puntuacions generades per SEA-AD; citeu Broad Institute, MIT, Regents of the University of California i MSigDB segons calgui.


Per a la citació requerida de la publicació primària, aparelleu la citació específica del dataset/release amb l'[article de l'atles SEA-AD de 2024](https://www.nature.com/articles/s41593-024-01774-5), tal com s'indica a la pàgina oficial de dades.
