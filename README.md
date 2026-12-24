**Idiomas:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Alzheimer SEA-AD — materiais de estudo e pesquisa

Este repositório reúne materiais de estudo e pesquisa, exploratórios e agregados, relacionados ao Alzheimer e ao SEA-AD. Os arquivos são apresentados apenas para estudo e pesquisa.

[Baixar o PDF completo (19 páginas)](Alzheimer-SEA-AD-estudo-e-pesquisa.pdf)


## Conteúdo principal

| Material | Fonte editável | PDF |
|---|---|---|
| Verificação de resiliência SEA-AD | [README](seaad_resilience_check/README.md), [source_notes](seaad_resilience_check/source_notes.md), [seaad_resilience_feasibility](seaad_resilience_check/seaad_resilience_feasibility.md) | [PDF](seaad_resilience_check/seaad-resilience-check.pdf) |
| NRN1 × MEM_E post-hoc | [decision_ledger](nrn1_mem_e/NRN1_decision_ledger_2026-10-01_final_v2.download.md), [posthoc_report](nrn1_mem_e/NRN1_MEM_E_posthoc_report_2026-10-01.md), [posthoc_protocol](nrn1_mem_e/NRN1_MEM_E_posthoc_protocol_v1_2026-10-01.md) | [PDF](nrn1_mem_e/nrn1-mem-e-post-hoc.pdf) |
| Auditoria MERFISH | [audit_report](merfish_audit/audit_report.md) | [PDF](merfish_audit/merfish-audit.pdf) |
| Micro-PVM | [analysis_report](micro_pvm/analysis_report.md), [preanalysis_protocol](micro_pvm/preanalysis_protocol.md), [source_verification](micro_pvm/source_verification.md), [relatorio_agregado](micro_pvm/relatorio_agregado_micro_pvm_estudo_pesquisa.md) | [PDF](micro_pvm/micro-pvm.pdf) |
| Composição subtipo v2 — protocolo | [composition_subtype_v2_protocol](composition_subtype_v2/composition_subtype_v2_protocol.md) | [PDF](composition_subtype_v2/composition-subtype-v2.pdf) |
| Simulação sintética do complemento | [simulacao.py](simulacao_sintetica_complemento/simulacao.py), [saida_agregada.txt](simulacao_sintetica_complemento/saida_agregada.txt) | [PDF](simulacao_sintetica_complemento/simulacao-sintetica-complemento.pdf) |


## Aviso importante

- Este material não constitui resultado médico, clínico ou diagnóstico.
- Não é demonstrada causalidade, proteção, resiliência ou benefício clínico.
- Os resultados e notas aqui reunidos são exploratórios e agregados, e devem ser lidos com essa limitação.
- Os originais em português são preservados intactos, sem tradução e sem reescrita de conteúdo.

## Organização

Os 24 arquivos originais estão organizados por lote e tema nas pastas:

- `seaad_resilience_check/` — README.md, source_notes.md, aggregate_check.py, seaad_resilience_feasibility.md, aggregate_summary.json
- `simulacao_sintetica_complemento/` — simulacao.py, saida_agregada.txt, figura_agregada.png
- `nrn1_mem_e/` — os 5 arquivos NRN1 MEM_E
- `merfish_audit/` — audit_report.md
- `micro_pvm/` — analysis_report.md, preanalysis_protocol.md, source_verification.md, molecular_estimates_forest.png, cognitive_interaction_forest.png, relatorio_agregado_micro_pvm_estudo_pesquisa.md
- `composition_subtype_v2/` — composition_subtype_v2_protocol.md, run_composition_subtype_v2.py, aggregate_result.json, composition_subtype_v2_curie_approval.json

Não são incluídos identificadores de doadores, dados individuais, planilhas de trabalho, dados brutos ou arquivos excluídos v4/NRN1×pTau.

## Fontes, dados e atribuição

A licença CC BY-NC 4.0 aplica-se somente à matriz processada ABC `MTG-10X-log2.h5ad` (release 20260630) e à taxonomia e aos metadados ABC (20260711) documentados sob essa licença, além dos termos do Allen Institute. Os pseudobulks SEA-AD de 22/06/2026, a planilha CPS, os workbooks de doador, cognição e neuropatologia e o objeto MERFISH seguem os termos do Allen Institute e a política de citação, sem CC BY-NC 4.0 atribuída a eles. Conjuntos MSigDB são sob CC BY 4.0, com possíveis restrições adicionais em conjuntos de origem terceira, e Gene Ontology é sob CC BY 4.0.

Atribua o dataset SEA-AD específico utilizado, a publicação primária Gabitto et al. (2024), DOI 10.1038/s41593-024-01774-5, e os conjuntos MSigDB aplicáveis, conforme as políticas de citação e os termos correspondentes.

Termos do Allen Institute: https://alleninstitute.org/terms-of-use/

## Licença deste repositório

Nenhuma licença aberta própria é concedida por este repositório. As licenças e termos acima referem-se às fontes e aos dados citados, e devem ser observados por quem reutilizar o material.
