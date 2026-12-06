# Ledger di decisione — NRN1

Aggiornato il 2026-10-01, 07:22 UTC. Registro aggregato; nessun identificatore o valore per partecipante.

## Modello cognitivo focale già eseguito

**Status:** concluso e verificato; analisi post-hoc esplorativa. Unità: donatore per NRN1 media, modello con intercetta casuale e bootstrap; N=80 donatori/629 visite. Stima di NRN1×lag = −0,01007 MEM_E/anno per DS di NRN1; IC95% percentile bootstrap per donatore [−0,02008; −0,00117]; p bilaterale nominale dei segni = 0,032; 499/500 repliche convergenti.

`lag = età al decesso − età della visita`; un lag maggiore corrisponde a una visita più antica. Assumendo che MEM_E maggiore rappresenti una prestazione migliore, β<0 indica una pendenza di MEM_E rispetto al lag più negativa per NRN1 maggiore, condizionata a CPS e CPS×lag; non è un effetto diretto di NRN1. Esprimendo l'asse in tempo cronologico, l'orientamento della pendenza cambia; senza contrasti previsti in questa scala, il segno isolato non conferma né confuta protezione o danno, né descrive la traiettoria individuale. Il p non è calibrato sotto H0 né corregge la selezione post-hoc di NRN1 dopo risultati precedenti. Dieci di 639 visite avevano MEM_E assente; meccanismo non valutato. L'aggiustamento non include pendenza casuale. I metadati pubblici per donatore includono campi di CAA, microinfarti, aterosclerosi/arteriolosclerosi e categorie di LATE/Lewy; sono informazioni di caratterizzazione, non score regionali continui o diagnosi cliniche, e nessun campo è entrato nell'aggiustamento focale. Pertanto non si deve allegare un controllo onnicomprensivo di copatologie.

## LOO per donatore del modello cognitivo

**Status:** esecuzione FAIL e sospesa. L'audit ha identificato che non vi è protocollo/codice proprio verificabile per il LOO; nessun risultato è stato prodotto. La copertura di file del modello-base non autorizza questa estensione. Se riaperto, deve essere descritto come influenza/stabilità interna per donatore, non convalida esterna.

## OLS molecolare NRN1–GO Synaptic Signaling

**Copertura documentale:** PASS, condizionato all'esclusione di NRN1 dallo score fisso, poiché NRN1 appartiene a GOBP_SYNAPTIC_SIGNALING. La lista originale contiene 850 geni; dopo aver ritirato NRN1, 828 sono presenti/variabili nel gruppo glutamatergico MTG, per un totale di 827 geni misurabili nello score senza NRN1. Lo score ampio precedente non può essere riutilizzato. Input confermati: MTG-10X-log2 release 2026-06-30; tassonomia 2026-07-11; età/sesso/PMI in metadati di donatore 2024-07-24; CPS workbook 2026-05-01. Vi sono 84 donatori elegibili prima di qualsiasi join finale.

**Esecuzione:** FAIL e sospesa. Non vi è implementazione fissa verificabile per ricalcolare lo score di 827 geni e applicare le covariate; nessun modello è stato eseguito, non vi sono coefficienti e l'N finale non è stato stabilito. È uno stimando molecolare trasversale distinto dal cognitivo; GO Synaptic Signaling non entra in NRN1×MEM_E né spiega la sua interazione. La categoria GO è ampia, non esclusiva di proteine strutturali sinaptiche. Non aprire nuovi test finché non vi siano protocollo/implementazione verificabili; se riaperto, riportare unità donatore, score senza NRN1, covariate, N finale, coefficiente/IC/p e limiti di selezione/molteplicità.

## Riproduzione indipendente

**Status:** ROSMAP resta NO-GO sotto lo scopo attuale di dati pubblici; l'accesso individuale/controllato esige IDU/DUA e approvazione istituzionale, e la sovrapposizione di campioni non è stata verificata. Nessuna convalida indipendente è stata eseguita.

## Regola di aggiornamento

Aggiornare soltanto quando vi è output aggregato e gate verificabile. Preservare v18 e lo storico; mantenere LOO e OLS come analisi distinte. Non aprire nuove varianti, geni o sottotipi. Non rieseguire modelli in questo ruolo di revisione.

## Storico di decisione

Alle 07:19 UTC, la copertura documentale dell'OLS molecolare è stata classificata PASS sotto la condizione di escludere NRN1 dallo score; in questa fase l'esecuzione e l'N finale non erano ancora confermati. Alle 07:22 UTC, la revisione di implementazione ha cambiato lo stato in esecuzione FAIL/sospesa: LOO senza protocollo/codice proprio verificabile e OLS senza implementazione fissa verificabile per score/covariate. Nexo ha confermato che nessun modello è stato eseguito in questa tornata; nessun output o dato individuale è stato prodotto. Questo storico non altera il modello cognitivo focale già eseguito/verificato.
