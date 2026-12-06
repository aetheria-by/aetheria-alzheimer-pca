# Registro de verificação pública SEA-AD (snapshot observado em 2026-09-30)

## Releases, disponibilidade e licença

- O portal [SEA-AD Data](https://brain-map.org/consortia/sea-ad/our-data) informa que vários arquivos foram atualizados em junho de 2026; processados snRNA-seq/snATAC-seq com atribuições celulares são abertos no AWS; raw 10x RNA/ATAC/Multiome no AD Knowledge Portal/Synapse é controlado e foi excluído. A mesma página oferece planilha pública de metadados de doador, CPS, neuropatologia quantitativa e escores cognitivos harmonizados, e exige seguir Allen Institute Terms of Use e termos de parceiros, além de citar publicação primária e dataset.
- O [AWS Open Data Registry SEA-AD](https://registry.opendata.aws/allen-sea-ad-atlas/) marca os buckets públicos `sea-ad-single-cell-profiling`, `sea-ad-quantitative-neuropathology` e `sea-ad-spatial-transcriptomics` como acessíveis sem conta AWS (`--no-sign-request`). Ele aponta para os Allen Institute Terms of Use. Os [termos atuais](https://alleninstitute.org/legal/terms-use/) permitem copiar/distribuir/criar derivados para pesquisa ou outros fins não comerciais, sujeito à citação; não conferem permissão para objetos controlados.
- A descrição ABC [SEA-AD Multiregion 10X](https://alleninstitute.github.io/abc_atlas_access/descriptions/SEA-AD-Multiregion-10X.html) declara 8.641.342 núcleos/84 doadores, expression matrices versão **20260630** (144,2 GB para todas as regiões) e metadados versão **20260711** (2,0 GB). Declara expressamente CC BY-NC 4.0 para esses arquivos. A descrição [Multiregion taxonomy](https://alleninstitute.github.io/abc_atlas_access/descriptions/SEA-AD-Multiregion-taxonomy.html) documenta dez regiões, 84 doadores, ~6 milhões de núcleos high-quality + ~2,6 milhões reprovados em QC, e taxonomia de 207 cell types, 28 subclasses e 3 classes; metadados CC BY-NC 4.0.
- O artigo primário [Nature Neuroscience / SEA-AD](https://www.nature.com/articles/s41593-024-01774-5) descreve MTG em 84 doadores, CPS e perfilamento snRNA/snATAC/Multiome/MERFISH. Discute nomenclatura micro-PVM e myeloid lineages; isso não separa uma assinatura confirmatória de microglia isolada na taxonomia pública de 2026.

## Objetos autorizados e checagens de acesso

- Matriz processada selecionada: `s3://allen-brain-cell-atlas/expression_matrices/SEA-AD-Multiregion-10X/20260630/MTG-10X-log2.h5ad`. Listagem S3 e HEAD anônimos: HTTP 200; 15.567.624.303 bytes; Last-Modified 2026-07-07. Licença do release conforme descrição ABC: CC BY-NC 4.0. É log2-normalizada/processada. O arquivo separado `MTG-10X-raw.h5ad` (15.190.788.656 bytes) foi listado/checado, mas não será baixado nem usado.
- Metadados de células: `.../metadata/SEA-AD-Multiregion-10X/20260711/cell_metadata.csv`, HEAD 200, 1.642.181.745 bytes; inclui cell label, amostra, doador, `feature_matrix_label` e dataset. Doador CSV (17.068 bytes) também respondeu 200. `cell_to_cluster_membership.csv` na taxonomia 20260711 (294.684.600 bytes) respondeu HEAD 200 e Range 206; pequena tabela de termos/cluster também acessível. A versão de taxonomia é CC BY-NC 4.0.
- Os arquivos acima foram classificados como públicos/processados e os objetos exatos foram checados sem conta. Planilhas públicas e seus bytes/checksums estão em `provenance/metadata_downloads.json`; nenhum objeto Synapse/raw/controlado foi aberto.

## Taxonomia e identificabilidade

A tabela de termos da taxonomia 20260711 contém seis supertypes denominados `Micro-PVM_1`, `Micro-PVM_2`, `Micro-PVM_2_1-SEAAD`, `Micro-PVM_2_3-SEAAD`, `Micro-PVM_3-SEAAD` e `Micro-PVM_4-SEAAD`, todos com pai `Immune`; `Immune` é subclasse do grupo não neuronal. Ela também contém a classe `Neuronal: Glutamatergic`. A classe/gene-set taxonômica, portanto, permite agrupar Micro-PVM como composto, mas não identificar microglia sem macrófagos perivasculares para este teste. A informação do grupo confirma que a denominação junta microglia e macrófagos perivasculares; o proxy será sempre rotulado **Micro-PVM**, nunca “microglia isolada”.

## Cognição longitudinal e patologia terminal

O portal [SEA-AD Data](https://brain-map.org/consortia/sea-ad/our-data) oferece planilhas públicas de donor metadata, escores cognitivos harmonizados e CPS local/global, sujeitas aos termos Allen e dos parceiros. `MEM_E` é o escore de memória por visita; `age_vis` e idade ao óbito permitem somente lag aproximado em anos inteiros; a folha Travaglini 2026 fornece `CPS_Local` por região. O método público de cocalibração ([Mukherjee et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9898463/)) descreve fator-escores e erros-padrão por visita; o portal não define especificamente a coluna `MEM_E_SE`.

No snapshot, o workbook cognitivo tem 639 linhas e 81 IDs de doador; 10 linhas não têm `MEM_E`/`MEM_E_SE`. As 639 linhas juntam a idade ao óbito e CPS local MTG, sem chaves duplicadas, campos de junção ausentes ou lag negativo. A análise longitudinal usa 629 visitas de 80 doadores (todos com ≥2 visitas completas), lags 0–27 anos, mediana 10. A sensibilidade de lag 0–5 usa 141 visitas de 72 doadores, mediana 4; `MEM_E_SE` é positivo nas 629 visitas com escore. Uma auditoria descritiva anterior de visita única (N=37/72 em 0–2/0–5) foi substituída para inferência pelo modelo de visitas repetidas; as estimativas e diagnósticos finais estão em `results/cognitive_longitudinal_summary.json` e `results/cognitive_longitudinal_estimates.csv`.

## Spatial/proteomic

O portal documenta MERFISH e Xenium no bucket público spatial; o índice anônimo do prefixo `middle-temporal-gyrus/` retornou 30 subpastas de primeiro nível (isso é contagem de pastas/índice, não deve ser chamada de N de doadores sem validação por manifesto). É transcritômica espacial, não medição de proteína na sinapse. O portal e o registro AWS descrevem quantificação histopatológica com Aβ/6E10, IBA1, α-synuclein, GFAP, H&E-LFB, NeuN, pTau/AT8 e pTDP43; C1q/C3 não aparecem na lista de stains/quantificações. Portanto, deposição de C1q/C3 na sinapse, colocalização proteica e fagocitose não são verificadas por esses recursos.


## Conjuntos de genes — MSigDB (checagem legal/versionada antes da análise)

A página oficial de [MSigDB](https://www.gsea-msigdb.org/gsea/msigdb) indicava a coleção humana corrente **v2026.1.Hs**, atualizada em janeiro de 2026. Os termos oficiais de versões recentes ([MSigDB license terms](https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp)) aplicam CC BY 4.0 a v2022.1 e posteriores; as páginas individuais dos conjuntos também declaram CC BY 4.0. A página [REACTOME_COMPLEMENT_CASCADE](https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/REACTOME_COMPLEMENT_CASCADE.html) declara versão 2026.1.Hs, atualização Reactome 95 e 115 genes. A página [GOBP_SYNAPTIC_SIGNALING](https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/GOBP_SYNAPTIC_SIGNALING.html) descreve GO:0099536 (“cell-cell signaling to, from or within a synapse”), 850 genes e atualização da definição no histórico em MSigDB 2025.1.Hs / GO Release 2025-03-16. O GMT oficial atual baixado em `download_geneset.jsp` tem exatamente os mesmos 850 membros do arquivo 2025.1 já obtido; essa comparação foi feita antes de abrir a matriz. O GMT congelado atual tem SHA-256 `25db673b4c117fd43c736df48fe701d0f343b32c7ec005187cb4f8f5d3cdb559`.


## Estrutura do objeto após download (30/09/2026; sem ler expressão)

A matriz `MTG-10X-log2.h5ad` abriu em modo AnnData `backed='r'`: **1.178.694 observações × 36.601 features**, IDs de observação únicos; `obs` contém barcode, rótulo de amostra/biblioteca/alignment e `var` contém gene symbol, feature type e genome. O metadata público teve 1.861.334 `cell_label` MTG-10X. Todos os 1.178.694 IDs da matriz se unem ao metadata (100,0% matrix→metadata); 1.178.694/1.861.334 = 63,3252% dos labels no metadata estão na matriz. Os labels extras do metadata ficam fora da unidade de expressão selecionada, não são imputados; essa direção de join foi corrigida no script antes da agregação.

A mesma checagem direta foi feita para o GMT corrente [REACTOME_COMPLEMENT_CASCADE](https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/REACTOME_COMPLEMENT_CASCADE.html): HTTP 200, 891 bytes, 115 membros e identidade exata à cópia previamente obtida. SHA-256 do GMT corrente: `09896e576661cb1e4cff37c83c5f6cbc0c9c1f068000783f3239102e8163ad24`. A URL acima é a página de download individual do MSigDB; sua licença CC BY 4.0 é vinculada na página do conjunto e nos termos gerais citados acima.

No workbook CPS público, `CPS_Local` MTG é contínuo, não uma categoria ordinal de estágio para dicotomizar: N=84, sem missing, mínimo 0,020016, mediana 0,522918, máximo 0,808893. O top 5 por rank é apenas uma verificação de retenção no roster e não uma análise de subgrupo.


## Incerteza do escore cognitivo (30/09/2026)

O portal oficial [SEA-AD Data](https://brain-map.org/consortia/sea-ad/our-data) lista a planilha pública de escores cognitivos harmonizados (`20241213`) e informa que memória, função executiva, linguagem e visuoespacial foram co-calibradas entre ACT, ADNI, ROS, MAP e PITT. O artigo aberto de método de cocalibração ([Mukherjee et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9898463/)) descreve extrair, em cada visita, fator-escores individuais e seus erros-padrão correspondentes. A planilha observada tem 639 linhas; `MEM_E_SE` é finito/positivo em todas as 629 linhas com `MEM_E` observado (mínimo 0,134; mediana 0,427; máximo 0,606), e ausente nas mesmas 10 linhas sem escore. A página do portal não traz dicionário específico para a coluna individual; por isso, seu quadrado será usado apenas como variância de mensuração conhecida numa sensibilidade, somada a uma variância residual estimada, e comparado ao modelo primário não ponderado. Nenhum arquivo controlado/Synapse foi acessado.


## Auditoria de campos proteicos públicos (30/09/2026)

Além da lista oficial de stains no portal, foi feita uma varredura de nomes/strings nos workbooks públicos `MTG_Luminex_amyloid_tau.xlsx` (1 aba) e `quantitative_neuropathology_20260630.xlsx` (13 abas). Não foram encontrados campos/strings nomeados `C1q`, `C3` ou `complement`; nenhuma medição individual foi usada em modelo. Isso não é evidência de ausência biológica, mas confirma que esses objetos públicos não fornecem um desfecho proteico C1q/C3 compatível para triangulação. Os dados MERFISH/Xenium públicos são transcriptômicos; nenhum arquivo espacial foi baixado/analisado.


## Reconciliação taxonômica e unidade MERFISH (2026-09-30)

Na tabela pública `cluster_annotation_term.csv` da taxonomia 20260711, o termo de subclasse `CS20260630_SCLA_010` é `L2/3 IT`, com pai `Neuronal: Glutamatergic`. Foram identificados 11 termos de supertipo cujo `parent_term_name` é exatamente `L2/3 IT`; o script novo seleciona esses termos literal e exclusivamente. Assim, a subclasse exata é identificável nesta taxonomia, embora a assinatura imune continue composta Micro-PVM.

Correção de contagem do objeto MERFISH MTG: **1.887.729 observações celulares** no AnnData inspecionado; `Number of spots` é a contagem de transcritos por célula. Esse número de células não é N inferencial e os metadados espaciais ainda não fornecem uma validação concluída do contraste L2/3 IT.
