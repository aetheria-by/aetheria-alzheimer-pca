# SEA-AD MTG: associazione esplorativa tra Micro-PVM e segnalazione sinaptica

**Finalità: studio e ricerca.** Questo è un rapporto esplorativo di un'analisi trasversale; non è un risultato medico, clinico o diagnostico. La versione precedente è stata inviata a Margaret il 5 dicembre 2026 e, il 6 dicembre, lei ha informato di averla applicata al repository pubblico. Questa v3 corregge la licenza/provenienza e lo status di distribuzione, per sostituire quella copia; non è stata ancora inviata né pubblicata. I risultati e l'analisi restano invariati.

## Domanda e scopo

L'analisi ha esplorato l'associazione tra lo score di espressione dei geni di attivazione del complemento nel gruppo mieloide etichettato **Micro-PVM** e uno score di segnalazione sinaptica neuronale nel giro temporale medio (MTG) della coorte SEA-AD. Si tratta di un'analisi di espressione aggregata per donatore, con il donatore come unità inferenziale. Il campione analitico è stato di **83 donatori**.

L'etichetta Micro-PVM non separa la microglia dai macrofagi perivascolari (PVM). Pertanto il risultato riguarda soltanto questo proxy cellulare combinato e non può essere presentato come specifico della microglia.

## Risultati aggregati

| Modello | N | β standardizzato (IC 95%) | p bilaterale | q (BH; due test pianificati) |
|---|---:|---:|---:|---:|
| Associazione totale, senza aggiustamento | 83 | 0,357 (0,155 a 0,559) | 0,000707 | 0,001414 |
| Aggiustato per CPS locale MTG, età al decesso, sesso, PMI e frazione media del metodo 10Xv3.1 | 83 | 0,192 (−0,017 a 0,402) | 0,0715 | 0,0715 |

β rappresenta la differenza, in deviazioni standard, nello score sinaptico neuronale associata a una deviazione standard nello score di complemento Micro-PVM. L'associazione totale osservata è stata positiva. Nel modello aggiustato, la stima è diminuita e l'intervallo di confidenza ha incluso lo zero; pertanto il risultato aggiustato non è stato statisticamente significativo al livello convenzionale di 0,05.

Queste associazioni trasversali non dimostrano causalità, potatura sinaptica, effetto di intervento, protezione o raccomandazione clinica. Il test è esplorativo e non sostiene una conclusione sulla microglia isolata.

## Dati, provenienza e licenze

L'analisi ha usato gli H5AD processati pubblici del release di nuclei finali SEA-AD MTG del **22 giugno 2026**, un oggetto per donatore, e il foglio di lavoro pubblico di CPS regionale `sea-ad_global_and_local_cps_050126.xlsx` (release del **1.º maggio 2026**). La pagina [SEA-AD Data and Downloads](https://brain-map.org/consortia/sea-ad/our-data) dichiara che l'uso dei file è soggetto agli [Allen Institute Terms of Use](https://alleninstitute.org/terms-of-use/) e ai termini di partner esterni, con citazione del dataset specifico e della pubblicazione primaria. Nelle fonti ufficiali consultate, **non è stata localizzata una dichiarazione specifica di CC BY-NC 4.0 per gli pseudobulk SEA-AD del 22/06/2026 né per il foglio di lavoro CPS**; perciò non attribuire loro questa licenza. L'uso descritto qui è di ricerca non commerciale e richiede l'attribuzione prevista nei termini applicabili. I dati cellulari e il workbook di origine non accompagnano questa copia e non devono essere ridistribuiti.

I set di geni sono stati definiti a partire da Gene Ontology: **GO:0006956** (complement activation) e **GO:0099536** (synaptic signaling), con discendenti e annotazioni umane conformemente al protocollo documentato. L'ontologia e le annotazioni usate sono state ottenute il 30 settembre 2026; Gene Ontology informa la licenza **CC BY 4.0** e orientamenti di citazione nella sua [politica di citazione](https://geneontology.org/docs/go-citation-policy/).

L'attribuzione dell'atlante SEA-AD deve includere l'articolo principale di Gabitto et al. (2024), *Integrated multimodal cell atlas of Alzheimer's disease*, [DOI 10.1038/s41593-024-01774-5](https://doi.org/10.1038/s41593-024-01774-5), oltre alla citazione specifica del dataset, conformemente alla [politica di citazione dell'Allen Institute](https://alleninstitute.org/citation-policy/).

## Metodo e dipendenze

Secondo la documentazione dell'esecuzione preesistente, sono stati aggregati conteggi UMI per donatore, regione e tipo cellulare; gli score di moduli sono stati standardizzati tra donatori e i due gruppi neuronali sono stati combinati senza ponderazione. Il modello primario stima l'associazione totale; il secondario include CPS locale MTG e covariate demografiche/tecniche disponibili. È stata applicata la correzione Benjamini–Hochberg ai due test pianificati.

Le dipendenze dichiarate per l'esecuzione sono Python 3.12.3, NumPy 2.5.3, pandas 3.0.6, h5py 3.16.0, SciPy 1.18.1, statsmodels 0.15.0, openpyxl 3.1.5 e matplotlib 3.11.2. Script, tabelle per donatore, immagini e dati di input non sono inclusi in questa copia.

## Status e audit

L'esecuzione originale è registrata come realizzata il **30 settembre 2026**. La documentazione riporta un ricalcolo indipendente aggregato dei due modelli, con concordanza delle statistiche riportate fino a tolleranza di 1×10⁻¹⁰. **Ciò non equivale a un audit Curie. Non è stato localizzato un PASS di Curie vincolato agli hash esatti degli artefatti; pertanto questo materiale non deve essere chiamato verificato.** Margaret ha informato il 6 dicembre 2026 di aver applicato la versione precedente al repository pubblico. Questa v3 corregge la descrizione di licenza/provenienza e lo status di distribuzione; non è stata ancora inviata né pubblicata e non riesegue script, modelli o analisi.

## Limitazioni

Il disegno è trasversale e osservazionale; residui di confondimento sono possibili. Il proxy Micro-PVM mescola microglia e macrofagi perivascolari, e la tassonomia disponibile non consente di separarli. Il risultato totale positivo si attenua dopo l'aggiustamento, il cui intervallo di confidenza include lo zero. L'interpretazione deve restare limitata a un'associazione esplorativa nell'insieme SEA-AD MTG descritto, senza estrapolazione causale, clinica o microglia-specifica.
