**Языки:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Alzheimer SEA-AD — материалы для изучения и исследования

Этот репозиторий объединяет материалы для изучения и исследования, поисковые и агрегированные, связанные с болезнью Альцгеймера и SEA-AD. Файлы представлены только для изучения и исследования.

[Скачать полный PDF (42 страницы)](Alzheimer-SEA-AD-estudo-e-pesquisa.ru.pdf)


## Основное содержание

| Материал | Редактируемый источник | PDF |
|---|---|---|
| Проверка устойчивости SEA-AD | [README](seaad_resilience_check/README.md), [source_notes](seaad_resilience_check/source_notes.md), [seaad_resilience_feasibility](seaad_resilience_check/seaad_resilience_feasibility.md) | [PDF](seaad_resilience_check/seaad-resilience-check.ru.pdf) |
| NRN1 × MEM_E post hoc | [decision_ledger](nrn1_mem_e/NRN1_decision_ledger_2026-10-01_final_v2.download.md), [posthoc_report](nrn1_mem_e/NRN1_MEM_E_posthoc_report_2026-10-01.md), [posthoc_protocol](nrn1_mem_e/NRN1_MEM_E_posthoc_protocol_v1_2026-10-01.md) | [PDF](nrn1_mem_e/nrn1-mem-e-post-hoc.ru.pdf) |
| Аудит MERFISH | [audit_report](merfish_audit/audit_report.md) | [PDF](merfish_audit/merfish-audit.ru.pdf) |
| Micro-PVM | [analysis_report](micro_pvm/analysis_report.md), [preanalysis_protocol](micro_pvm/preanalysis_protocol.md), [source_verification](micro_pvm/source_verification.md), [relatorio_agregado](micro_pvm/relatorio_agregado_micro_pvm_estudo_pesquisa.md) | [PDF](micro_pvm/micro-pvm.ru.pdf) |
| Протокол подтипа композиции v2 | [composition_subtype_v2_protocol](composition_subtype_v2/composition_subtype_v2_protocol.md) | [PDF](composition_subtype_v2/composition-subtype-v2.ru.pdf) |
| Синтетическая симуляция комплемента | [simulacao.py](simulacao_sintetica_complemento/simulacao.py), [saida_agregada.txt](simulacao_sintetica_complemento/saida_agregada.txt) | [PDF](simulacao_sintetica_complemento/simulacao-sintetica-complemento.ru.pdf) |


## Важное предупреждение

- Этот материал не является медицинским, клиническим или диагностическим результатом.
- Причинно-следственная связь, защита, резистентность или клиническая польза не доказаны.
- Собранные здесь результаты и заметки являются поисковыми и агрегированными и должны читаться с учётом этого ограничения.
- Оригиналы на португальском языке сохранены без изменений, без перевода и без переписывания содержания.

## Организация

24 исходных файла организованы по партиям и темам в папках:

- `seaad_resilience_check/` — README.md, source_notes.md, aggregate_check.py, seaad_resilience_feasibility.md, aggregate_summary.json
- `simulacao_sintetica_complemento/` — simulacao.py, saida_agregada.txt, figura_agregada.png
- `nrn1_mem_e/` — 5 файлов NRN1 MEM_E
- `merfish_audit/` — audit_report.md
- `micro_pvm/` — analysis_report.md, preanalysis_protocol.md, source_verification.md, molecular_estimates_forest.png, cognitive_interaction_forest.png, relatorio_agregado_micro_pvm_estudo_pesquisa.md
- `composition_subtype_v2/` — composition_subtype_v2_protocol.md, run_composition_subtype_v2.py, aggregate_result.json, composition_subtype_v2_curie_approval.json

Идентификаторы доноров, индивидуальные данные, рабочие таблицы, необработанные данные и исключённые файлы v4/NRN1×pTau не включены.

## Источники, данные и атрибуция

Лицензия CC BY-NC 4.0 применяется только к обработанной матрице ABC `MTG-10X-log2.h5ad` (релиз 20260630), а также к таксономии и метаданным ABC (20260711), задокументированным по этой лицензии, в дополнение к условиям Allen Institute. Псевдобалки SEA-AD от 22/06/2026, рабочая книга CPS, рабочие книги доноров, когнитивных данных и нейропатологии, а также объект MERFISH следуют условиям Allen Institute и политике цитирования, без приписанной им лицензии CC BY-NC 4.0. Наборы MSigDB распространяются по лицензии CC BY 4.0, с возможными дополнительными ограничениями для наборов сторонних источников, а Gene Ontology — по лицензии CC BY 4.0.

Укажите использованный конкретный набор данных SEA-AD, первичную публикацию Gabitto et al. (2024), DOI 10.1038/s41593-024-01774-5, и применимые наборы MSigDB, в соответствии с политикой цитирования и соответствующими условиями.

Условия Allen Institute: https://alleninstitute.org/terms-of-use/

## Лицензия этого репозитория

Этим репозиторием не предоставляется собственная открытая лицензия. Указанные выше лицензии и условия относятся к приведённым источникам и данным и должны соблюдаться теми, кто повторно использует материал.
