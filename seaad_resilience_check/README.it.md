# Verifica aggregata di viabilità SEA-AD

Questa cartella contiene una verifica di riproducibilità soltanto aggregata del lancio pubblico di giugno 2026 dello pseudobulk multiregionale SEA-AD. Il programma unisce input pubblici processati di pseudobulk neuronale MTG e Micro-PVM a cartelle di lavoro pubbliche di cognizione armonizzata, CPS e neuropatologia quantitativa. Esso calcola score candidati di insiemi di geni in memoria usando la media di `log2(CPM + 1)` e scrive soltanto conteggi aggregati di donatori, conteggi di disponibilità di score e riassunti di dati mancanti. Non scrive mai identificatori di donatori, dati per riga o score individuali di moduli, e non esegue nessun test di associazione.

## Esecuzione

Requisiti: Python 3.10+, `numpy`, `pandas`, `h5py` e `openpyxl`.

```bash
python3 -m pip install numpy pandas h5py openpyxl
python3 /workspace/seaad_resilience_check/aggregate_check.py \
  --data-dir /workspace/seaad_analysis/data \
  --module-dir /workspace/seaad_resilience_check/module_gene_sets \
  --out /workspace/seaad_resilience_check/aggregate_summary.json
```

Se la cartella di lavoro pubblica o gli input processati di pseudobulk non sono stati ancora scaricati, aggiungere `--download`; lo script cerca soltanto gli URL pubblici ufficiali processati incorporati nel codice sorgente. I file di pseudobulk hanno circa 337 MB (L2/3 IT) e 124 MB (Immune). Per usare un'altra directory di input, modificare `--data-dir`; per scrivere il JSON aggregato altrove, modificare `--out`.

Il conteggio principale include le righe ufficiali di pseudobulk come pubblicate, con almeno 20 nuclei per donatore in ogni popolazione. Lo script riporta anche un'analisi di sensibilità che esclude le righe con il marchio `experiment_component_failed`; il suo significato specifico per RNA non è stabilito nel quaderno pubblico di pseudobulk, perciò entrambi i conteggi sono mantenuti. Gli score sono derivati sommando le righe grezze di pseudobulk UMI per donatore × popolazione MTG, normalizzando per la dimensione totale della libreria e calcolando la media di `log2(CPM + 1)` sui geni mappati. La formula dello score è una scelta esplorativa trasparente, non un modulo convalidato dalla SEA-AD.

## Input, uso dei dati e attribuzione

Tutti gli input SEA-AD sono ottenuti da URL ufficiali pubblici AWS/CDN elencati dentro `aggregate_check.py`; nessun dato grezzo controllato è consultato. Usare e citare le risorse SEA-AD conformemente ai [Termini d'Uso dell'Allen Institute](https://alleninstitute.org/terms-of-use/), alla [Politica di Citazione](https://alleninstitute.org/citation-policy/) e alla [pagina ufficiale di dati SEA-AD](https://brain-map.org/consortia/sea-ad/our-data). La pagina pubblica di dati esige che siano citati sia la pubblicazione primaria sia l'insieme di dati specifico. Questi termini generalmente limitano l'uso del contenuto dell'Allen Institute a ricerca o altri fini non commerciali, salvo accordo contrario.

I due file GMT in `module_gene_sets/` sono gli insiemi di processi biologici GO `GOBP_SYNAPTIC_SIGNALING` e `GOBP_COMPLEMENT_ACTIVATION` di MSigDB v2025.1.Hs. Usarli conformemente ai [termini di licenza di MSigDB](https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp) (CC BY 4.0 per il lancio applicabile; la licenza osserva restrizioni aggiuntive per alcuni insiemi di origine nominati). Gli insiemi di geni sono definizioni pubbliche esterne, non score generati dalla SEA-AD; citare Broad Institute, MIT, Regents of the University of California e MSigDB come richiesto.


Per la citazione obbligatoria della pubblicazione primaria, combinare la citazione dell'insieme di dati/lancio specifico con l'[articolo dell'atlante SEA-AD del 2024](https://www.nature.com/articles/s41593-024-01774-5), come istruito nella pagina ufficiale di dati.
