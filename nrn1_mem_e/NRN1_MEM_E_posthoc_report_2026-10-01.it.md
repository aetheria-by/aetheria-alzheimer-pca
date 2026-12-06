Questa è un'**analisi post-hoc esplorativa**, non confermativa e **non una replica di NRN1 proteico**. Nell'unico test primario congelato, l'interazione tra NRN1 standardizzato per donatore e lag fino al decesso è stata β = **−0,01007 MEM_E/anno per 1 DS di NRN1** (IC95% percentile bootstrap per donatore: **−0,02008 a −0,00117**; p bilaterale nominale = **0,032**). Il modello ha incluso **80 donatori e 629 visite**.

### Gate e campione

Il gate aggregato è passato senza alterare la popolazione della v15. Nell'oggetto pubblico processato `MTG-10X-log2` (release 2026-06-30), il simbolo NRN1 era presente in un'unica colonna; la tassonomia letterale `Neuronal: Glutamatergic` ha mappato **647.339 cellule/nuclei** in **84 donatori**, e gli 84 hanno soddisfatto la regola già esistente di almeno 20 nuclei. NRN1 ha avuto valore diverso da zero in **84/84** donatori elegibili e in **373.804** cellule; gli zeri sono stati mantenuti come valori, non trattati come missing. L'espressione è stata la media di `X` log2 in tutte le cellule-target per donatore, inclusi gli zeri, seguita da z-score campionario tra gli 80 donatori dell'analisi, senza ponderazione per visite.

Il foglio di lavoro cognitivo armonizzato (release 2024-12-13) aveva **639 visite e 81 donatori**. Non mancavano ID, visita o età della visita; vi erano **10/639 MEM_E assenti** e **10/639 MEM_E_SE assenti**. Non vi sono state chiavi non valide o duplicate; le **639/639** righe si sono unite all'età al decesso e alla CPS terminale MTG, senza lag negativo. Con la maschera completa non ponderata della v15, sono restate **629 visite in 80 donatori**; ogni donatore ha contribuito da 3 a 14 visite (mediana 7). Il join all'espressione ha trattenuto **80/80 donatori e 629/629 visite** — nessuna visita o donatore è stato perso.

Il lag `Age at Death − age_vis` è variato da **0 a 27 anni**, con mediana **10 anni**; il centro di **3 anni** è stato mantenuto per specificazione, non è la mediana osservata. Il disegno fisso esteso aveva rango **6/6** e numero di condizione **19,72**. Fonti/release: [dati pubblici SEA-AD](https://brain-map.org/consortia/sea-ad/our-data), metadati/tassonomia cellulare 2026-07-11, CPS terminale MTG 2026-05-01.

### Modello e stima

È stato aggiustato soltanto il modello Gaussiano REML a intercetta casuale per donatore della v15, esteso con i termini di NRN1; CPS terminale e CPS×lag sono stati mantenuti:

```text
MEM_E ~ lag_c3 + CPS_Local_z + NRN1_z
       + lag_c3:CPS_Local_z + lag_c3:NRN1_z
       + (1 | Donor ID)
```

`lag_c3 = lag − 3`; CPS e NRN1 sono stati standardizzati una volta per donatore completo, senza ponderazione per la quantità di visite. Come nella v15, l'età alla visita entra soltanto nel calcolo del lag; non sono stati aggiunti termini separati di età, sesso o PMI. L'unica inferenza primaria è `lag_c3:NRN1_z`: per ogni 1 DS maggiore di NRN1 medio per donatore, l'associazione di MEM_E con il lag (anni prima del decesso) è stata **0,01007 unità/anno più negativa**, condizionata alla CPS terminale e alla sua interazione con il lag. Ciò descrive associazione, non cambiamento causale.

Il modello è convergente con REML profilato con L-BFGS-B. Il bootstrap previsto è stato per donatore, con 500 repliche e seme 20260930; **499/500** sono convergenti. L'IC95% è percentile. Il p = 0,032 usa esattamente la regola bilaterale dei segni del bootstrap documentata nella v15, pertanto è **nominale ed esplorativo**, non un test confermativo calibrato sotto l'ipotesi nulla. Non vi è stata scansione né correzione per test multipli: è stato eseguito soltanto il coefficiente designato in precedenza come primario.

### Limitazioni

Il risultato è post-hoc, di un'unica coorte e di dati processati pubblici; non conferma ipotesi né replica evidenza di NRN1 proteico. NRN1 e CPS sono misure terminali, mentre MEM_E è accompagnato in visite precedenti; questa differenza temporale e il disegno osservazionale non sostengono causalità, resilienza individuale comprovata o beneficio clinico. Le 10 visite senza MEM_E sono state escluse dalla maschera completa già definita; il meccanismo di assenza non è stato valutato e non si presume MAR. MEM_E_SE non è stato usato, poiché l'analisi primaria v15 non è ponderata.

La specificazione non aggiusta separatamente età, sesso, PMI o coorte, conformemente a v15; confondimento residuo, eterogeneità della coorte, composizione cellulare e selezione del campione limitano interpretazione e trasporto. Il modello mantiene l'intercetta casuale (senza promuovere una struttura alternativa di effetti casuali). Il p è nominale e basato sulla regola bootstrap dei segni ereditata dalla v15; l'evidenza deve essere letta come un risultato esplorativo, non come convalida indipendente.

### File

- Protocollo congelato: `/workspace/seaad_nr_nrn1_gate/NRN1_MEM_E_posthoc_protocol_v1_2026-10-01.md`
- SHA-256 registrato: `/workspace/seaad_nr_nrn1_gate/NRN1_MEM_E_posthoc_protocol_v1_2026-10-01.sha256`
- Codice del gate aggregato: `/workspace/seaad_nr_nrn1_gate/run_nrn1_mem_e_gate.py`
- Output aggregato del gate: `/workspace/seaad_nr_nrn1_gate/nrn1_mem_e_gate_summary.json`
- Codice dell'unico modello primario: `/workspace/seaad_nr_nrn1_gate/run_nrn1_mem_e_primary.py`
- Risultato aggregato del modello: `/workspace/seaad_nr_nrn1_gate/nrn1_mem_e_primary_summary.json`
- Tabella aggregata del coefficiente primario: `/workspace/seaad_nr_nrn1_gate/nrn1_mem_e_primary_estimate.csv`

Hash SHA-256 del protocollo: `24031b56ccd50b65ede07d76a86737571d260d98d6b027d83bf6d1fdb96abab0`.
