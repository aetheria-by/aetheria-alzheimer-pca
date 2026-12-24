**Languages:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Alzheimer SEA-AD — Study and Research Materials

This repository brings together exploratory, aggregate study and research materials relating to Alzheimer's and SEA-AD. The files are presented for study and research only.

[Download the complete PDF (37 pages)](Alzheimer-SEA-AD-estudo-e-pesquisa.en.pdf)


## Main contents

| Material | Editable source | PDF |
|---|---|---|
| SEA-AD resilience check | [README](seaad_resilience_check/README.md), [source_notes](seaad_resilience_check/source_notes.md), [seaad_resilience_feasibility](seaad_resilience_check/seaad_resilience_feasibility.md) | [PDF](seaad_resilience_check/seaad-resilience-check.en.pdf) |
| NRN1 × MEM_E post hoc | [decision_ledger](nrn1_mem_e/NRN1_decision_ledger_2026-10-01_final_v2.download.md), [posthoc_report](nrn1_mem_e/NRN1_MEM_E_posthoc_report_2026-10-01.md), [posthoc_protocol](nrn1_mem_e/NRN1_MEM_E_posthoc_protocol_v1_2026-10-01.md) | [PDF](nrn1_mem_e/nrn1-mem-e-post-hoc.en.pdf) |
| MERFISH audit | [audit_report](merfish_audit/audit_report.md) | [PDF](merfish_audit/merfish-audit.en.pdf) |
| Micro-PVM | [analysis_report](micro_pvm/analysis_report.md), [preanalysis_protocol](micro_pvm/preanalysis_protocol.md), [source_verification](micro_pvm/source_verification.md), [relatorio_agregado](micro_pvm/relatorio_agregado_micro_pvm_estudo_pesquisa.md) | [PDF](micro_pvm/micro-pvm.en.pdf) |
| Composition subtype v2 — protocol | [composition_subtype_v2_protocol](composition_subtype_v2/composition_subtype_v2_protocol.md) | [PDF](composition_subtype_v2/composition-subtype-v2.en.pdf) |
| Synthetic complement simulation | [simulacao.py](simulacao_sintetica_complemento/simulacao.py), [saida_agregada.txt](simulacao_sintetica_complemento/saida_agregada.txt) | [PDF](simulacao_sintetica_complemento/simulacao-sintetica-complemento.en.pdf) |


## Important notice

- This material does not constitute a medical, clinical or diagnostic result.
- No causality, protection, resilience or clinical benefit is demonstrated.
- The results and notes gathered here are exploratory and aggregate, and should be read with that limitation in mind.
- The Portuguese originals are preserved intact, without translation and without rewriting of content.

## Organisation

The 24 original files are organised by batch and theme in the folders:

- `seaad_resilience_check/` — README.md, source_notes.md, aggregate_check.py, seaad_resilience_feasibility.md, aggregate_summary.json
- `simulacao_sintetica_complemento/` — simulacao.py, saida_agregada.txt, figura_agregada.png
- `nrn1_mem_e/` — the 5 NRN1 MEM_E files
- `merfish_audit/` — audit_report.md
- `micro_pvm/` — analysis_report.md, preanalysis_protocol.md, source_verification.md, molecular_estimates_forest.png, cognitive_interaction_forest.png, relatorio_agregado_micro_pvm_estudo_pesquisa.md
- `composition_subtype_v2/` — composition_subtype_v2_protocol.md, run_composition_subtype_v2.py, aggregate_result.json, composition_subtype_v2_curie_approval.json

No donor identifiers, individual data, working spreadsheets, raw data or excluded v4/NRN1×pTau files are included.

## Sources, data and attribution

The CC BY-NC 4.0 licence applies only to the processed ABC matrix `MTG-10X-log2.h5ad` (release 20260630) and to the ABC taxonomy and metadata (20260711) documented under that licence, in addition to the Allen Institute terms. The SEA-AD pseudobulks of 22/06/2026, the CPS workbook, the donor, cognition and neuropathology workbooks and the MERFISH object follow the Allen Institute terms and citation policy, with no CC BY-NC 4.0 attributed to them. MSigDB sets are under CC BY 4.0, with possible additional restrictions on third-party source sets, and Gene Ontology is under CC BY 4.0.

Cite the specific SEA-AD dataset used, the primary publication Gabitto et al. (2024), DOI 10.1038/s41593-024-01774-5, and the applicable MSigDB sets, in accordance with the citation policies and the corresponding terms.

Allen Institute Terms: https://alleninstitute.org/terms-of-use/

## Licence for this repository

No open licence of its own is granted by this repository. The licences and terms above refer to the sources and data cited, and must be observed by anyone reusing the material.
