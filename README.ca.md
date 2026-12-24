**Idiomes:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Alzheimer SEA-AD — materials d'estudi i recerca

Aquest repositori reuneix materials d'estudi i recerca, exploratoris i agregats, relacionats amb l'Alzheimer i el SEA-AD. Els arxius es presenten només per a estudi i recerca.

[Baixar el PDF complet (38 pàgines)](Alzheimer-SEA-AD-estudo-e-pesquisa.ca.pdf)


## Contingut principal

| Material | Font editable | PDF |
|---|---|---|
| Verificació de resiliència SEA-AD | [README](seaad_resilience_check/README.md), [source_notes](seaad_resilience_check/source_notes.md), [seaad_resilience_feasibility](seaad_resilience_check/seaad_resilience_feasibility.md) | [PDF](seaad_resilience_check/seaad-resilience-check.ca.pdf) |
| NRN1 × MEM_E post hoc | [decision_ledger](nrn1_mem_e/NRN1_decision_ledger_2026-10-01_final_v2.download.md), [posthoc_report](nrn1_mem_e/NRN1_MEM_E_posthoc_report_2026-10-01.md), [posthoc_protocol](nrn1_mem_e/NRN1_MEM_E_posthoc_protocol_v1_2026-10-01.md) | [PDF](nrn1_mem_e/nrn1-mem-e-post-hoc.ca.pdf) |
| Auditoria MERFISH | [audit_report](merfish_audit/audit_report.md) | [PDF](merfish_audit/merfish-audit.ca.pdf) |
| Micro-PVM | [analysis_report](micro_pvm/analysis_report.md), [preanalysis_protocol](micro_pvm/preanalysis_protocol.md), [source_verification](micro_pvm/source_verification.md), [relatorio_agregado](micro_pvm/relatorio_agregado_micro_pvm_estudo_pesquisa.md) | [PDF](micro_pvm/micro-pvm.ca.pdf) |
| Composició subtipus v2 — protocol | [composition_subtype_v2_protocol](composition_subtype_v2/composition_subtype_v2_protocol.md) | [PDF](composition_subtype_v2/composition-subtype-v2.ca.pdf) |
| Simulació sintètica del complement | [simulacao.py](simulacao_sintetica_complemento/simulacao.py), [saida_agregada.txt](simulacao_sintetica_complemento/saida_agregada.txt) | [PDF](simulacao_sintetica_complemento/simulacao-sintetica-complemento.ca.pdf) |


## Avís important

- Aquest material no constitueix resultat mèdic, clínic o diagnòstic.
- No es demostra causalitat, protecció, resiliència o benefici clínic.
- Els resultats i notes aquí reunits són exploratoris i agregats, i s'han de llegir amb aquesta limitació.
- Els originals en portuguès es conserven intactes, sense traducció i sense reescriptura de contingut.

## Organització

Els 24 arxius originals estan organitzats per lot i tema a les carpetes:

- `seaad_resilience_check/` — README.md, source_notes.md, aggregate_check.py, seaad_resilience_feasibility.md, aggregate_summary.json
- `simulacao_sintetica_complemento/` — simulacao.py, saida_agregada.txt, figura_agregada.png
- `nrn1_mem_e/` — els 5 arxius NRN1 MEM_E
- `merfish_audit/` — audit_report.md
- `micro_pvm/` — analysis_report.md, preanalysis_protocol.md, source_verification.md, molecular_estimates_forest.png, cognitive_interaction_forest.png, relatorio_agregado_micro_pvm_estudo_pesquisa.md
- `composition_subtype_v2/` — composition_subtype_v2_protocol.md, run_composition_subtype_v2.py, aggregate_result.json, composition_subtype_v2_curie_approval.json

No s'hi inclouen identificadors de donants, dades individuals, fulls de càlcul de treball, dades brutes o arxius exclosos v4/NRN1×pTau.

## Fonts, dades i atribució

La llicència CC BY-NC 4.0 s'aplica només a la matriu processada ABC `MTG-10X-log2.h5ad` (release 20260630) i a la taxonomia i les metadades ABC (20260711) documentades sota aquesta llicència, a més dels termes de l'Allen Institute. Els pseudobulks SEA-AD de 22/06/2026, el workbook CPS, els workbooks de donant, cognició i neuropatologia i l'objecte MERFISH segueixen els termes de l'Allen Institute i la política de citació, sense CC BY-NC 4.0 atribuïda. Els conjunts MSigDB són sota CC BY 4.0, amb possibles restriccions addicionals en conjunts de tercers, i Gene Ontology és sota CC BY 4.0.

Atribuïu el dataset SEA-AD específic utilitzat, la publicació primària Gabitto et al. (2024), DOI 10.1038/s41593-024-01774-5, i els conjunts MSigDB aplicables, conforme a les polítiques de citació i els termes corresponents.

Termes de l'Allen Institute: https://alleninstitute.org/terms-of-use/

## Llicència d'aquest repositori

Aquest repositori no concedeix cap llicència oberta pròpia. Les llicències i termes anteriors es refereixen a les fonts i a les dades citades, i els ha d'observar qui reutilitzi el material.
