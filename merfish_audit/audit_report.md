**A análise deve parar no gate de viabilidade.** Os dois painéis fixos somam 16 genes; nenhum aparece na lista de genes do objeto processado nem na Tabela Suplementar 3 do painel MERFISH. Por isso, não há observação de expressão para calcular os escores fixos de complemento e sináptico, e não foi calculada associação, efeito, intervalo de confiança ou valor de *p*. Como a associação não é viável, nenhum protocolo inferencial foi congelado.

| Gate | Evidência auditada | Resultado |
|---|---|---|
| Fonte pública e termos | Objeto processado do bucket espacial oficial SEA-AD; uso sob os Termos de Uso do Allen Institute | **Passa** para auditoria de pesquisa não comercial, com atribuição/citação obrigatórias |
| Genes fixos | Painel publicado com 140 genes; objeto com 180 features; 0/9 genes de complemento e 0/7 sinápticos presentes | **Falha — interrupção obrigatória** |
| Região e neighborhood | Objeto de MTG identificado pelo caminho oficial; não há coluna explícita `region` nem rótulo/crosswalk `neighborhood` no `obs` | **Insuficiente para o crosswalk exigido** |
| Rótulos celulares e doador | Classes `Microglia-PVM` e `L2/3 IT` em `Subclass`; `Donor ID`, seção e dados clínico-patológicos disponíveis | **Passa parcialmente** |
| Pareamento espacial das classes | As duas subclasses coexistem nos 27/27 doadores e nas 69/69 seções | **Passa para cobertura, não supre os genes/neighborhood ausentes** |

## Proveniência e termos

A fonte usada foi o arquivo processado público `SEAAD_MTG_MERFISH.2024-12-11.h5ad` em `middle-temporal-gyrus/combined_anndata_object/`, dentro do [bucket espacial público SEA-AD](https://sea-ad-spatial-transcriptomics.s3.amazonaws.com/), listado pela página oficial [SEA-AD Data and Downloads](https://brain-map.org/consortia/sea-ad/our-data). Não foram acessados dados brutos controlados nem outros conjuntos ou frentes de análise.

Há uma diferença importante entre o nome e a versão do objeto: o nome do arquivo contém `2024-12-11`, enquanto o objeto S3 auditado informa última modificação em **2026-06-30 16:16:56 UTC**. Para fixar exatamente o objeto inspecionado, foram registrados o version ID `fWAwM_2t_DJJN_Vqi7pl1CS2MzCVT_0W`, ETag `0b36ab1f3524510e20e6352129da1f6d-60` e SHA-256 `3e3dac22446a8ce66afd07c209cd74df260b2f3d7c4085ffe4732390d2054a24` (497,737,587 bytes). A página oficial informa atualizações de arquivos em junho de 2026; portanto, a data do nome não deve ser tratada como a data da cópia atualmente servida.

O registro AWS remete aos [Termos de Uso do Allen Institute](https://alleninstitute.org/legal/terms-use/), não a uma licença Creative Commons ou domínio público. Os termos autorizam uso para pesquisa ou outros fins não comerciais, proíbem redistribuição comercial sem autorização escrita e exigem atribuição conforme a [política de citação](https://alleninstitute.org/legal/citation-policy/). Se os dados forem citados em publicação científica, a política pede a citação tanto do dataset específico quanto da publicação primária, [Gabitto et al., *Nature Neuroscience* (2024)](https://doi.org/10.1038/s41593-024-01774-5).

## Gates de genes, rótulos e pareamento

A [Tabela Suplementar 3](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41593-024-01774-5/MediaObjects/41593_2024_1774_MOESM3_ESM.xlsx) do artigo lista o painel cortical MERFISH de 140 genes. O objeto AnnData contém 1.887.729 observações e 180 features, mas **0/16** alvos fixos coincidem com suas features ou com os 140 genes da tabela: C1QA, C1QB, C1QC, C3, C4A, C4B, ITGAM, ITGAX, C3AR1, SNAP25, SYP, DLG4, GRIN1, GRIA1, CAMK2A e VAMP2. Assim, a cobertura de células para cada alvo fixo é zero no objeto; não é um caso de baixa detecção ou baixa potência, e sim de genes não medidos/disponíveis.

A estrutura suporta uma verificação descritiva de pareamento, não o teste solicitado: há 27 doadores e 69 seções de MTG; 195.620 observações rotuladas `Microglia-PVM` e 171.215 `L2/3 IT`; ambas as subclasses estão presentes em cada doador e em cada seção. Os metadados `Age at Death`, `Sex`, `Cognitive Status`, `Overall AD neuropathological Change`, `Continuous Pseudo-progression Score`, `APOE4 Status`, `Braak`, `CERAD score` e `Thal` têm informação em todos os 27 doadores. A tabela de contagens por doador está no CSV entregue.

O crosswalk não é completo no nível pedido: o arquivo é de MTG, mas não traz uma coluna `region` por célula; principalmente, não tem rótulo explícito nem crosswalk de neighborhood/vizinhança. Há coordenadas espaciais e `Layer annotation`, mas esta última tem anotação não vazia em apenas 341.595 de 1.887.729 células (18,1%) e não é equivalente a um neighborhood. Não a substituímos por uma vizinhança construída. `Class`, `Subclass`, `Supertype`, `Donor ID` e `Section` estão presentes. O índice de observação do AnnData é único; a coluna bruta `Cell ID` isoladamente não é única, por isso não deve ser usada sozinha como chave de célula.

## Resultado e limitações

A decisão é **inviabilidade para a análise prespecificada** pelos motivos concretos acima: painel fixo inteiramente ausente e crosswalk explícito de neighborhood ausente. O fato de Microglia-PVM e L2/3 IT estarem pareadas por doador/seção não corrige esses defeitos. Não houve substituição de genes, regiões, crosswalk ou dados; também não se buscou dado controlado. A matriz registra normalização `ln(Spots per 10K +1)`, mas seus valores nem foram lidos para associações nesta auditoria.

Consequentemente, não há métrica primária nem IC apropriado a reportar. Se um teste diferente fosse proposto depois, seria uma nova decisão de escopo; esta auditoria não sugere genes alternativos nem cria neighborhood. Nenhuma inferência sobre colocalização proteica, poda sináptica, replicação externa ou causalidade é sustentada por estes gates; tampouco se afirma triangulação de RNA bem-sucedida, pois os alvos não foram medidos neste objeto.

## Arquivos de auditoria

O script abaixo só lê metadados e a lista de features; evita ler os valores de `X` e encerra antes de qualquer associação. O JSON registra proveniência, contagens, gates e decisão; o CSV traz as contagens `Microglia-PVM`/`L2/3 IT` por doador.

- Código: `/workspace/seaad_merfish_audit/audit_seaad_merfish.py`
- Métricas e gates: `/workspace/seaad_merfish_audit/audit_metrics.json`
- Contagens pareadas por doador: `/workspace/seaad_merfish_audit/paired_counts_by_donor.csv`
- Este relatório: `/workspace/seaad_merfish_audit/audit_report.md`
- Objeto processado auditado: `/workspace/seaad_merfish_audit/SEAAD_MTG_MERFISH.2024-12-11.h5ad`
- Suplemento usado para conferir o painel: `/workspace/seaad_merfish_audit/SEAAD_2024_supplementary_tables.xlsx`
