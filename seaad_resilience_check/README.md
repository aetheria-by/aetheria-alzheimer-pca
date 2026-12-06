# Verificação agregada de viabilidade SEA-AD

Esta pasta contém uma verificação de reprodutibilidade apenas agregada do lançamento público de junho de 2026 do pseudobulk multirregional SEA-AD. O programa junta entradas públicas processadas de pseudobulk neuronal MTG e Micro-PVM a pastas de trabalho públicas de cognição harmonizada, CPS e neuropatologia quantitativa. Ele calcula escores candidatos de conjuntos de genes em memória usando a média de `log2(CPM + 1)` e escreve apenas contagens agregadas de doadores, contagens de disponibilidade de escores e resumos de dados faltantes. Nunca escreve identificadores de doadores, dados por linha ou escores individuais de módulos, e não executa nenhum teste de associação.

## Execução

Requisitos: Python 3.10+, `numpy`, `pandas`, `h5py` e `openpyxl`.

```bash
python3 -m pip install numpy pandas h5py openpyxl
python3 /workspace/seaad_resilience_check/aggregate_check.py \
  --data-dir /workspace/seaad_analysis/data \
  --module-dir /workspace/seaad_resilience_check/module_gene_sets \
  --out /workspace/seaad_resilience_check/aggregate_summary.json
```

Se a pasta de trabalho pública ou as entradas processadas de pseudobulk ainda não foram baixadas, acrescente `--download`; o script busca apenas as URLs públicas oficiais processadas embutidas no código-fonte. Os arquivos de pseudobulk têm aproximadamente 337 MB (L2/3 IT) e 124 MB (Immune). Para usar outro diretório de entrada, altere `--data-dir`; para escrever o JSON agregado em outro lugar, altere `--out`.

A contagem principal inclui as linhas oficiais de pseudobulk como publicadas, com pelo menos 20 núcleos por doador em cada população. O script também relata uma análise de sensibilidade que exclui as linhas com a marca `experiment_component_failed`; seu significado específico para RNA não está estabelecido no caderno público de pseudobulk, por isso ambas as contagens são mantidas. Os escores são derivados somando as linhas brutas de pseudobulk UMI por doador × população MTG, normalizando pelo tamanho total da biblioteca e calculando a média de `log2(CPM + 1)` sobre os genes mapeados. A fórmula do escore é uma escolha exploratória transparente, não um módulo validado pela SEA-AD.

## Entradas, uso dos dados e atribuição

Todas as entradas SEA-AD são obtidas de URLs oficiais públicas AWS/CDN listadas dentro de `aggregate_check.py`; nenhum dado bruto controlado é acessado. Use e cite os recursos SEA-AD conforme os [Termos de Uso do Allen Institute](https://alleninstitute.org/terms-of-use/), a [Política de Citação](https://alleninstitute.org/citation-policy/) e a [página oficial de dados SEA-AD](https://brain-map.org/consortia/sea-ad/our-data). A página pública de dados exige que tanto a publicação primária quanto o conjunto de dados específico sejam citados. Esses termos geralmente limitam o uso do conteúdo do Allen Institute a pesquisa ou outros fins não comerciais, salvo acordo em contrário.

Os dois arquivos GMT em `module_gene_sets/` são os conjuntos de processos biológicos GO `GOBP_SYNAPTIC_SIGNALING` e `GOBP_COMPLEMENT_ACTIVATION` do MSigDB v2025.1.Hs. Use-os conforme os [termos de licença do MSigDB](https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp) (CC BY 4.0 para o lançamento aplicável; a licença observa restrições adicionais para alguns conjuntos de origem nomeados). Os conjuntos de genes são definições públicas externas, não escores gerados pela SEA-AD; cite Broad Institute, MIT, Regents of the University of California e MSigDB conforme exigido.


Para a citação obrigatória da publicação primária, combine a citação do conjunto de dados/lançamento específico com o [artigo do atlas SEA-AD de 2024](https://www.nature.com/articles/s41593-024-01774-5), conforme instruído na página oficial de dados.
