# Protocollo v1.0 — NRN1 e traiettoria longitudinale di MEM_E nel SEA-AD

**Congelato in UTC:** 2026-10-01T00:36:26Z  
**Classificazione:** post-hoc esplorativa; non confermativa; non è replica di NRN1 proteico.  
**Decisione di scopo:** messaggio di Sofia, id `4b3b76ce8371bbab8d5a3748`, 2026-10-01; trascrizione letterale fornita in questa sessione.  
**Specificazione-base:** `/workspace/nota_cognicao_patologia_terminal_MicroPVM_2026-09-30_v15.md`, SHA-256 `e18ffce3f76d9db3422673a46080b5eab4728333a1f172f31ccfdc31b38ce7c1`.

## Scopo e fonti

Un unico target cellulare letterale: MTG `Neuronal: Glutamatergic`; un gene, `NRN1`; un esito longitudinale, `MEM_E`. Usare soltanto gli oggetti SEA-AD pubblici/processati già esistenti: `MTG-10X-log2` (release 2026-06-30), metadati/tassonomia cellulare 2026-07-11, workbook cognitivo armonizzato 2024-12-13, metadati di donatori 2024-07-24 e CPS terminale MTG (Travaglini 2026, workbook 2026-05-01). Non accedere né scaricare dati raw/controllati; non usare strumenti a pagamento; non esporre righe o identificatori individuali.

## Costruzione e maschera

Applicare la regola già esistente di copertura cellulare, ≥20 nuclei per donatore nella classe-target, senza filtro aggiuntivo per rilevazione di NRN1. Aggregare l'espressione processata di NRN1 con la media di `X` log2 in tutte le cellule/nuclei glutamatergici del donatore elegibile, includendo gli zeri memorizzati implicitamente come zero; zero è valore, non dato mancante. Standardizzare questa media tra donatori elegibili del campione analitico, con media e deviazione standard campionarie (ddof=1), senza ponderazione per il numero di visite.

Mantenere esattamente la maschera di visite complete non ponderate della v15: chiave donatore×visita valida e unica (i duplicati sarebbero consolidati soltanto dalla regola preesistente se compatibili in età), `MEM_E`, età al decesso/visita e CPS_Local MTG osservati, e lag non negativo. `lag = Age at Death − age_vis`, in anni; mantenere tutte le visite elegibili, senza finestra temporale o selezione post-hoc. `MEM_E_SE` non entra nel modello primario v15 non ponderato. CPS_Local è standardizzato tra donatori unici completi, senza ponderare per il conteggio di visite. Non aggiungere covariate: nella v15, l'età alla visita definisce soltanto il lag; non entrano termini separati di età, sesso o PMI.

## Modello e inferenza

La v15 usa REML Gaussiano con intercetta casuale per donatore e `lag_c3 = lag − 3`. Stimare un'unica estensione, senza altri modelli o analisi di sensibilità:

```text
MEM_E ~ lag_c3 + CPS_Local_z + NRN1_z
       + lag_c3:CPS_Local_z + lag_c3:NRN1_z
       + (1 | Donor ID)
```

Mantenere il termine CPS×lag della v15. L'unico coefficiente primario è `lag_c3:NRN1_z`, in unità di MEM_E per anno e per 1 DS di NRN1. Esigere nel gate almeno 50 donatori completi (soglia della v15), varianza non nulla di NRN1_z e rango completo della matrice fissa estesa; il fallimento in qualsiasi criterio termina senza aggiustamento/inferenza, senza cambiare popolazione o specificazione.

Per l'unico coefficiente primario, usare il bootstrap percentile per donatore della v15: 500 repliche, seme 20260930, ricampionare donatori con reimmissione e mantenere insieme tutte le visite di ogni sorteggio; non ricampionare mai visite isolate. Riportare IC95% percentile (2,5–97,5%) e il p bilaterale con la regola bootstrap dei segni implementata in v15; riportare soltanto se ≥200 repliche e ≥80% convergono. Senza correzione per test multipli, poiché vi è un unico test primario; il p è nominale ed esplorativo.

## Gate e interpretazione

Prima dell'aggiustamento, verificare in modo aggregato la presenza dello score NRN1, i conteggi cellulari sotto la regola già esistente, il join donatore×espressione×visite complete MEM_E×CPS, la missingness, il numero finale di donatori/visite, la temporalità del lag, la varianza e il rango del disegno. Riportare ogni denominatore; non rimuovere casi per criterio inventato dopo aver osservato i risultati. Se l'estensione non è supportata o il modello non converge secondo la regola fissata, fermarsi e riportare il blocco. Anche se stimabile, l'analisi è post-hoc esplorativa, non replica NRN1 proteico e non è confermativa; non consente affermazione causale, prova di resilienza o beneficio clinico.
