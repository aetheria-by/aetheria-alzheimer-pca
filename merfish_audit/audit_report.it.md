**L'analisi deve fermarsi al gate di viabilità.** I due pannelli fissi sommano 16 geni; nessuno compare nella lista dei geni dell'oggetto processato né nella Tabella Supplementare 3 del pannello MERFISH. Perciò non vi è osservazione di espressione per calcolare gli score fissi di complemento e sinaptico, e non sono stati calcolati associazione, effetto, intervallo di confidenza o valore di *p*. Poiché l'associazione non è fattibile, nessun protocollo inferenziale è stato congelato.

| Gate | Evidenza verificata | Risultato |
|---|---|---|
| Fonte pubblica e termini | Oggetto processato del bucket spaziale ufficiale SEA-AD; uso sotto i Termini d'Uso dell'Allen Institute | **Passa** per audit di ricerca non commerciale, con attribuzione/citazione obbligatorie |
| Geni fissi | Pannello pubblicato con 140 geni; oggetto con 180 feature; 0/9 geni di complemento e 0/7 sinaptici presenti | **Fallisce — interruzione obbligatoria** |
| Regione e neighborhood | Oggetto di MTG identificato dal percorso ufficiale; non vi è colonna esplicita `region` né etichetta/crosswalk `neighborhood` nell'`obs` | **Insufficiente per il crosswalk richiesto** |
| Etichette cellulari e donatore | Classi `Microglia-PVM` e `L2/3 IT` in `Subclass`; `Donor ID`, sezione e dati clinico-patologici disponibili | **Passa parzialmente** |
| Appaiamento spaziale delle classi | Le due sottoclassi coesistono nei 27/27 donatori e nelle 69/69 sezioni | **Passa per copertura, non supplisce i geni/neighborhood assenti** |

## Provenienza e termini

La fonte usata è stato il file processato pubblico `SEAAD_MTG_MERFISH.2024-12-11.h5ad` in `middle-temporal-gyrus/combined_anndata_object/`, all'interno del [bucket spaziale pubblico SEA-AD](https://sea-ad-spatial-transcriptomics.s3.amazonaws.com/), elencato dalla pagina ufficiale [SEA-AD Data and Downloads](https://brain-map.org/consortia/sea-ad/our-data). Non sono stati consultati dati grezzi controllati né altri insiemi o fronti di analisi.

Vi è una differenza importante tra il nome e la versione dell'oggetto: il nome del file contiene `2024-12-11`, mentre l'oggetto S3 verificato informa ultima modifica il **2026-06-30 16:16:56 UTC**. Per fissare esattamente l'oggetto ispezionato, sono stati registrati il version ID `fWAwM_2t_DJJN_Vqi7pl1CS2MzCVT_0W`, l'ETag `0b36ab1f3524510e20e6352129da1f6d-60` e lo SHA-256 `3e3dac22446a8ce66afd07c209cd74df260b2f3d7c4085ffe4732390d2054a24` (497,737,587 byte). La pagina ufficiale informa aggiornamenti di file nel giugno 2026; pertanto la data del nome non deve essere trattata come la data della copia attualmente servita.

Il registro AWS rimanda ai [Termini d'Uso dell'Allen Institute](https://alleninstitute.org/legal/terms-use/), non a una licenza Creative Commons o al dominio pubblico. I termini autorizzano l'uso per ricerca o altri fini non commerciali, vietano la ridistribuzione commerciale senza autorizzazione scritta ed esigono l'attribuzione conformemente alla [politica di citazione](https://alleninstitute.org/legal/citation-policy/). Se i dati sono citati in una pubblicazione scientifica, la politica chiede la citazione sia del dataset specifico sia della pubblicazione primaria, [Gabitto et al., *Nature Neuroscience* (2024)](https://doi.org/10.1038/s41593-024-01774-5).

## Gate di geni, etichette e appaiamento

La [Tabella Supplementare 3](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41593-024-01774-5/MediaObjects/41593_2024_1774_MOESM3_ESM.xlsx) dell'articolo elenca il pannello corticale MERFISH di 140 geni. L'oggetto AnnData contiene 1.887.729 osservazioni e 180 feature, ma **0/16** target fissi coincidono con le sue feature o con i 140 geni della tabella: C1QA, C1QB, C1QC, C3, C4A, C4B, ITGAM, ITGAX, C3AR1, SNAP25, SYP, DLG4, GRIN1, GRIA1, CAMK2A e VAMP2. Così, la copertura di cellule per ogni target fisso è zero nell'oggetto; non è un caso di bassa rilevazione o bassa potenza, bensì di geni non misurati/disponibili.

La struttura supporta una verifica descrittiva di appaiamento, non il test richiesto: vi sono 27 donatori e 69 sezioni di MTG; 195.620 osservazioni etichettate `Microglia-PVM` e 171.215 `L2/3 IT`; entrambe le sottoclassi sono presenti in ogni donatore e in ogni sezione. I metadati `Age at Death`, `Sex`, `Cognitive Status`, `Overall AD neuropathological Change`, `Continuous Pseudo-progression Score`, `APOE4 Status`, `Braak`, `CERAD score` e `Thal` hanno informazione in tutti i 27 donatori. La tabella dei conteggi per donatore è nel CSV consegnato.

Il crosswalk non è completo al livello richiesto: il file è di MTG, ma non reca una colonna `region` per cellula; soprattutto, non ha etichetta esplicita né crosswalk di neighborhood/vicinanza. Vi sono coordinate spaziali e `Layer annotation`, ma quest'ultima ha annotazione non vuota in sole 341.595 di 1.887.729 cellule (18,1%) e non è equivalente a un neighborhood. Non l'abbiamo sostituita con una vicinanza costruita. `Class`, `Subclass`, `Supertype`, `Donor ID` e `Section` sono presenti. L'indice di osservazione dell'AnnData è unico; la colonna grezza `Cell ID` isolatamente non è unica, perciò non deve essere usata da sola come chiave di cellula.

## Risultato e limitazioni

La decisione è **infattibilità per l'analisi prespecificata** per i motivi concreti sopra: pannello fisso interamente assente e crosswalk esplicito di neighborhood assente. Il fatto che Microglia-PVM e L2/3 IT siano appaiate per donatore/sezione non corregge questi difetti. Non vi è stata sostituzione di geni, regioni, crosswalk o dati; inoltre non si è cercato dato controllato. La matrice registra normalizzazione `ln(Spots per 10K +1)`, ma i suoi valori non sono stati nemmeno letti per associazioni in questo audit.

Di conseguenza, non vi è metrica primaria né IC appropriato da riportare. Se un test diverso fosse proposto dopo, sarebbe una nuova decisione di scopo; questo audit non suggerisce geni alternativi né crea neighborhood. Nessuna inferenza su colocalizzazione proteica, potatura sinaptica, replicazione esterna o causalità è sostenuta da questi gate; e nemmeno si afferma triangolazione di RNA riuscita, poiché i target non sono stati misurati in questo oggetto.

## File di audit

Lo script sotto legge soltanto metadati e la lista delle feature; evita di leggere i valori di `X` e termina prima di qualsiasi associazione. Il JSON registra provenienza, conteggi, gate e decisione; il CSV reca i conteggi `Microglia-PVM`/`L2/3 IT` per donatore.

- Codice: `/workspace/seaad_merfish_audit/audit_seaad_merfish.py`
- Metriche e gate: `/workspace/seaad_merfish_audit/audit_metrics.json`
- Conteggi appaiati per donatore: `/workspace/seaad_merfish_audit/paired_counts_by_donor.csv`
- Questo rapporto: `/workspace/seaad_merfish_audit/audit_report.md`
- Oggetto processato verificato: `/workspace/seaad_merfish_audit/SEAAD_MTG_MERFISH.2024-12-11.h5ad`
- Supplemento usato per verificare il pannello: `/workspace/seaad_merfish_audit/SEAAD_2024_supplementary_tables.xlsx`
