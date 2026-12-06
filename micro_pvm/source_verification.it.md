# Registro di verifica pubblica SEA-AD (snapshot osservato il 2026-09-30)

## Release, disponibilità e licenza

- Il portale [SEA-AD Data](https://brain-map.org/consortia/sea-ad/our-data) informa che vari file sono stati aggiornati nel giugno 2026; processati snRNA-seq/snATAC-seq con attribuzioni cellulari sono aperti in AWS; raw 10x RNA/ATAC/Multiome nell'AD Knowledge Portal/Synapse è controllato ed è stato escluso. La stessa pagina offre un foglio di lavoro pubblico di metadati di donatore, CPS, neuropatologia quantitativa e score cognitivi armonizzati, ed esige di seguire gli Allen Institute Terms of Use e i termini di partner, oltre a citare la pubblicazione primaria e il dataset.
- L'[AWS Open Data Registry SEA-AD](https://registry.opendata.aws/allen-sea-ad-atlas/) marca i bucket pubblici `sea-ad-single-cell-profiling`, `sea-ad-quantitative-neuropathology` e `sea-ad-spatial-transcriptomics` come accessibili senza account AWS (`--no-sign-request`). Esso rimanda agli Allen Institute Terms of Use. I [termini attuali](https://alleninstitute.org/legal/terms-use/) consentono di copiare/distribuire/creare derivati per ricerca o altri fini non commerciali, soggetti alla citazione; non conferiscono permesso per oggetti controllati.
- La descrizione ABC [SEA-AD Multiregion 10X](https://alleninstitute.github.io/abc_atlas_access/descriptions/SEA-AD-Multiregion-10X.html) dichiara 8.641.342 nuclei/84 donatori, expression matrices versione **20260630** (144,2 GB per tutte le regioni) e metadati versione **20260711** (2,0 GB). Dichiara espressamente CC BY-NC 4.0 per questi file. La descrizione [Multiregion taxonomy](https://alleninstitute.github.io/abc_atlas_access/descriptions/SEA-AD-Multiregion-taxonomy.html) documenta dieci regioni, 84 donatori, ~6 milioni di nuclei high-quality + ~2,6 milioni respinti in QC, e tassonomia di 207 cell types, 28 sottoclassi e 3 classi; metadati CC BY-NC 4.0.
- L'articolo primario [Nature Neuroscience / SEA-AD](https://www.nature.com/articles/s41593-024-01774-5) descrive MTG in 84 donatori, CPS e profilazione snRNA/snATAC/Multiome/MERFISH. Discute la nomenclatura micro-PVM e le myeloid lineages; ciò non separa una firma confermativa di microglia isolata nella tassonomia pubblica del 2026.

## Oggetti autorizzati e verifiche di accesso

- Matrice processata selezionata: `s3://allen-brain-cell-atlas/expression_matrices/SEA-AD-Multiregion-10X/20260630/MTG-10X-log2.h5ad`. Elenco S3 e HEAD anonimi: HTTP 200; 15.567.624.303 byte; Last-Modified 2026-07-07. Licenza della release conformemente alla descrizione ABC: CC BY-NC 4.0. È log2-normalizzata/processata. Il file separato `MTG-10X-raw.h5ad` (15.190.788.656 byte) è stato elencato/verificato, ma non sarà scaricato né usato.
- Metadati di cellule: `.../metadata/SEA-AD-Multiregion-10X/20260711/cell_metadata.csv`, HEAD 200, 1.642.181.745 byte; include cell label, campione, donatore, `feature_matrix_label` e dataset. Donor CSV (17.068 byte) ha risposto anch'esso 200. `cell_to_cluster_membership.csv` nella tassonomia 20260711 (294.684.600 byte) ha risposto HEAD 200 e Range 206; piccola tabella di termini/cluster anch'essa accessibile. La versione di tassonomia è CC BY-NC 4.0.
- I file sopra sono stati classificati come pubblici/processati e gli oggetti esatti sono stati verificati senza account. Fogli di lavoro pubblici e i loro byte/checksum sono in `provenance/metadata_downloads.json`; nessun oggetto Synapse/raw/controllato è stato aperto.

## Tassonomia e identificabilità

La tabella dei termini della tassonomia 20260711 contiene sei supertype denominati `Micro-PVM_1`, `Micro-PVM_2`, `Micro-PVM_2_1-SEAAD`, `Micro-PVM_2_3-SEAAD`, `Micro-PVM_3-SEAAD` e `Micro-PVM_4-SEAAD`, tutti con genitore `Immune`; `Immune` è sottoclasse del gruppo non neuronale. Essa contiene anche la classe `Neuronal: Glutamatergic`. La classe/gene-set tassonomica, pertanto, consente di raggruppare Micro-PVM come composto, ma non di identificare la microglia senza macrofagi perivascolari per questo test. L'informazione del gruppo conferma che la denominazione unisce microglia e macrofagi perivascolari; il proxy sarà sempre etichettato **Micro-PVM**, mai «microglia isolata».

## Cognizione longitudinale e patologia terminale

Il portale [SEA-AD Data](https://brain-map.org/consortia/sea-ad/our-data) offre fogli di lavoro pubblici di donor metadata, score cognitivi armonizzati e CPS locale/globale, soggetti ai termini Allen e dei partner. `MEM_E` è lo score di memoria per visita; `age_vis` e l'età al decesso consentono soltanto un lag approssimato in anni interi; il foglio Travaglini 2026 fornisce `CPS_Local` per regione. Il metodo pubblico di cocalibrazione ([Mukherjee et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9898463/)) descrive fattore-score ed errori standard per visita; il portale non definisce specificamente la colonna `MEM_E_SE`.

Nel snapshot, il workbook cognitivo ha 639 righe e 81 ID di donatore; 10 righe non hanno `MEM_E`/`MEM_E_SE`. Le 639 righe uniscono l'età al decesso e il CPS locale MTG, senza chiavi duplicate, campi di join assenti o lag negativo. L'analisi longitudinale usa 629 visite di 80 donatori (tutti con ≥2 visite complete), lag 0–27 anni, mediana 10. La sensibilità di lag 0–5 usa 141 visite di 72 donatori, mediana 4; `MEM_E_SE` è positivo nelle 629 visite con score. Un audit descrittivo precedente di visita unica (N=37/72 in 0–2/0–5) è stato sostituito per inferenza dal modello di visite ripetute; le stime e le diagnosi finali sono in `results/cognitive_longitudinal_summary.json` e `results/cognitive_longitudinal_estimates.csv`.

## Spatial/proteomica

Il portale documenta MERFISH e Xenium nel bucket pubblico spatial; l'indice anonimo del prefisso `middle-temporal-gyrus/` ha restituito 30 sottocartelle di primo livello (questo è un conteggio di cartelle/indice, non deve essere chiamato N di donatori senza convalida per manifesto). È trascrittomica spaziale, non misurazione di proteina nella sinapsi. Il portale e il registro AWS descrivono quantificazione istopatologica con Aβ/6E10, IBA1, α-synuclein, GFAP, H&E-LFB, NeuN, pTau/AT8 e pTDP43; C1q/C3 non compaiono nella lista di stain/quantificazioni. Pertanto deposizione di C1q/C3 nella sinapsi, colocalizzazione proteica e fagocitosi non sono verificate da queste risorse.


## Insiemi di geni — MSigDB (verifica legale/versionata prima dell'analisi)

La pagina ufficiale di [MSigDB](https://www.gsea-msigdb.org/gsea/msigdb) indicava la collezione umana corrente **v2026.1.Hs**, aggiornata nel gennaio 2026. I termini ufficiali di versioni recenti ([MSigDB license terms](https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp)) applicano CC BY 4.0 a v2022.1 e successive; le pagine individuali degli insiemi dichiarano anch'esse CC BY 4.0. La pagina [REACTOME_COMPLEMENT_CASCADE](https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/REACTOME_COMPLEMENT_CASCADE.html) dichiara versione 2026.1.Hs, aggiornamento Reactome 95 e 115 geni. La pagina [GOBP_SYNAPTIC_SIGNALING](https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/GOBP_SYNAPTIC_SIGNALING.html) descrive GO:0099536 («cell-cell signaling to, from or within a synapse»), 850 geni e aggiornamento della definizione nella storia in MSigDB 2025.1.Hs / GO Release 2025-03-16. Il GMT ufficiale attuale scaricato in `download_geneset.jsp` ha esattamente gli stessi 850 membri del file 2025.1 già ottenuto; questo confronto è stato fatto prima di aprire la matrice. Il GMT congelato attuale ha SHA-256 `25db673b4c117fd43c736df48fe701d0f343b32c7ec005187cb4f8f5d3cdb559`.


## Struttura dell'oggetto dopo il download (30/09/2026; senza leggere l'espressione)

La matrice `MTG-10X-log2.h5ad` si è aperta in modalità AnnData `backed='r'`: **1.178.694 osservazioni × 36.601 feature**, ID di osservazione unici; `obs` contiene barcode, etichetta di campione/biblioteca/allineamento e `var` contiene gene symbol, feature type e genome. I metadati pubblici hanno avuto 1.861.334 `cell_label` MTG-10X. Tutti i 1.178.694 ID della matrice si uniscono ai metadati (100,0% matrice→metadati); 1.178.694/1.861.334 = 63,3252% dei label nei metadati sono nella matrice. I label extra dei metadati restano fuori dall'unità di espressione selezionata, non sono imputati; questa direzione di join è stata corretta nello script prima dell'aggregazione.

La stessa verifica diretta è stata fatta per il GMT corrente [REACTOME_COMPLEMENT_CASCADE](https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/REACTOME_COMPLEMENT_CASCADE.html): HTTP 200, 891 byte, 115 membri e identità esatta alla copia ottenuta in precedenza. SHA-256 del GMT corrente: `09896e576661cb1e4cff37c83c5f6cbc0c9c1f068000783f3239102e8163ad24`. L'URL sopra è la pagina di download individuale di MSigDB; la sua licenza CC BY 4.0 è collegata nella pagina dell'insieme e nei termini generali citati sopra.

Nel workbook CPS pubblico, `CPS_Local` MTG è continuo, non una categoria ordinale di stadio da dicotomizzare: N=84, senza missing, minimo 0,020016, mediana 0,522918, massimo 0,808893. Il top 5 per rank è soltanto una verifica di ritenzione nel roster e non un'analisi di sottogruppo.


## Incertezza dello score cognitivo (30/09/2026)

Il portale ufficiale [SEA-AD Data](https://brain-map.org/consortia/sea-ad/our-data) elenca il foglio di lavoro pubblico di score cognitivi armonizzati (`20241213`) e informa che memoria, funzione esecutiva, linguaggio e visuospaziale sono stati cocalibrati tra ACT, ADNI, ROS, MAP e PITT. L'articolo aperto di metodo di cocalibrazione ([Mukherjee et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9898463/)) descrive di estrarre, in ogni visita, fattore-score individuali e i loro errori standard corrispondenti. Il foglio di lavoro osservato ha 639 righe; `MEM_E_SE` è finito/positivo in tutte le 629 righe con `MEM_E` osservato (minimo 0,134; mediana 0,427; massimo 0,606), e assente nelle stesse 10 righe senza score. La pagina del portale non reca un dizionario specifico per la colonna individuale; perciò il suo quadrato sarà usato soltanto come varianza di misurazione nota in una sensibilità, sommata a una varianza residua stimata, e confrontato al modello primario non ponderato. Nessun file controllato/Synapse è stato consultato.


## Audit di campi proteici pubblici (30/09/2026)

Oltre alla lista ufficiale di stain nel portale, è stata fatta una scansione di nomi/stringhe nei workbook pubblici `MTG_Luminex_amyloid_tau.xlsx` (1 scheda) e `quantitative_neuropathology_20260630.xlsx` (13 schede). Non sono stati trovati campi/stringhe denominati `C1q`, `C3` o `complement`; nessuna misurazione individuale è stata usata in modello. Ciò non è evidenza di assenza biologica, ma conferma che questi oggetti pubblici non forniscono un esito proteico C1q/C3 compatibile per triangolazione. I dati MERFISH/Xenium pubblici sono trascrittomici; nessun file spaziale è stato scaricato/analizzato.


## Riconciliazione tassonomica e unità MERFISH (2026-09-30)

Nella tabella pubblica `cluster_annotation_term.csv` della tassonomia 20260711, il termine di sottoclasse `CS20260630_SCLA_010` è `L2/3 IT`, con genitore `Neuronal: Glutamatergic`. Sono stati identificati 11 termini di supertipo il cui `parent_term_name` è esattamente `L2/3 IT`; lo script nuovo seleziona questi termini letteralmente ed esclusivamente. Così la sottoclasse esatta è identificabile in questa tassonomia, sebbene la firma immune resti composta Micro-PVM.

Correzione di conteggio dell'oggetto MERFISH MTG: **1.887.729 osservazioni cellulari** nell'AnnData ispezionato; `Number of spots` è il conteggio di trascritti per cellula. Questo numero di cellule non è N inferenziale e i metadati spaziali non forniscono ancora una convalida conclusa del contrasto L2/3 IT.
