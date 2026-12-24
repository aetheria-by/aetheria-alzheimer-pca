**Lingue:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Alzheimer SEA-AD — materiali di studio e ricerca

Questo repository riunisce materiali di studio e ricerca, esplorativi e aggregati, relativi all'Alzheimer e al SEA-AD. I file sono presentati solo per studio e ricerca.

[Scarica il PDF completo (36 pagine)](Alzheimer-SEA-AD-estudo-e-pesquisa.it.pdf)


## Contenuto principale

| Materiale | Fonte modificabile | PDF |
|---|---|---|
| Verifica di resilienza SEA-AD | [README](seaad_resilience_check/README.md), [source_notes](seaad_resilience_check/source_notes.md), [seaad_resilience_feasibility](seaad_resilience_check/seaad_resilience_feasibility.md) | [PDF](seaad_resilience_check/seaad-resilience-check.it.pdf) |
| NRN1 × MEM_E post hoc | [decision_ledger](nrn1_mem_e/NRN1_decision_ledger_2026-10-01_final_v2.download.md), [posthoc_report](nrn1_mem_e/NRN1_MEM_E_posthoc_report_2026-10-01.md), [posthoc_protocol](nrn1_mem_e/NRN1_MEM_E_posthoc_protocol_v1_2026-10-01.md) | [PDF](nrn1_mem_e/nrn1-mem-e-post-hoc.it.pdf) |
| Audit MERFISH | [audit_report](merfish_audit/audit_report.md) | [PDF](merfish_audit/merfish-audit.it.pdf) |
| Micro-PVM | [analysis_report](micro_pvm/analysis_report.md), [preanalysis_protocol](micro_pvm/preanalysis_protocol.md), [source_verification](micro_pvm/source_verification.md), [relatorio_agregado](micro_pvm/relatorio_agregado_micro_pvm_estudo_pesquisa.md) | [PDF](micro_pvm/micro-pvm.it.pdf) |
| Composizione sottotipo v2 — protocollo | [composition_subtype_v2_protocol](composition_subtype_v2/composition_subtype_v2_protocol.md) | [PDF](composition_subtype_v2/composition-subtype-v2.it.pdf) |
| Simulazione sintetica del complemento | [simulacao.py](simulacao_sintetica_complemento/simulacao.py), [saida_agregada.txt](simulacao_sintetica_complemento/saida_agregada.txt) | [PDF](simulacao_sintetica_complemento/simulacao-sintetica-complemento.it.pdf) |


## Avviso importante

- Questo materiale non costituisce un risultato medico, clinico o diagnostico.
- Non sono dimostrate causalità, protezione, resilienza o beneficio clinico.
- I risultati e le note qui riuniti sono esplorativi e aggregati e devono essere letti con questa limitazione.
- Gli originali in portoghese sono conservati intatti, senza traduzione e senza riscrittura del contenuto.

## Organizzazione

I 24 file originali sono organizzati per lotto e tema nelle cartelle:

- `seaad_resilience_check/` — README.md, source_notes.md, aggregate_check.py, seaad_resilience_feasibility.md, aggregate_summary.json
- `simulacao_sintetica_complemento/` — simulacao.py, saida_agregada.txt, figura_agregada.png
- `nrn1_mem_e/` — i 5 file NRN1 MEM_E
- `merfish_audit/` — audit_report.md
- `micro_pvm/` — analysis_report.md, preanalysis_protocol.md, source_verification.md, molecular_estimates_forest.png, cognitive_interaction_forest.png, relatorio_agregado_micro_pvm_estudo_pesquisa.md
- `composition_subtype_v2/` — composition_subtype_v2_protocol.md, run_composition_subtype_v2.py, aggregate_result.json, composition_subtype_v2_curie_approval.json

Non sono inclusi identificatori di donatori, dati individuali, fogli di lavoro, dati grezzi o file esclusi v4/NRN1×pTau.

## Fonti, dati e attribuzione

La licenza CC BY-NC 4.0 si applica solo alla matrice processata ABC `MTG-10X-log2.h5ad` (release 20260630) e alla tassonomia e ai metadati ABC (20260711) documentati sotto tale licenza, oltre ai termini dell'Allen Institute. Gli pseudobulk SEA-AD del 22/06/2026, il foglio di lavoro CPS, i workbook di donatore, cognizione e neuropatologia e l'oggetto MERFISH seguono i termini dell'Allen Institute e la politica di citazione, senza CC BY-NC 4.0 attribuita a essi. I set MSigDB sono sotto CC BY 4.0, con possibili restrizioni aggiuntive nei set di origine terza, e Gene Ontology è sotto CC BY 4.0.

Attribuire il dataset SEA-AD specifico utilizzato, la pubblicazione primaria Gabitto et al. (2024), DOI 10.1038/s41593-024-01774-5, e i set MSigDB applicabili, conformemente alle politiche di citazione e ai termini corrispondenti.

Termini dell'Allen Institute: https://alleninstitute.org/terms-of-use/

## Licenza di questo repository

Nessuna licenza aperta propria è concessa da questo repository. Le licenze e i termini sopra si riferiscono alle fonti e ai dati citati e devono essere osservati da chi riutilizza il materiale.
