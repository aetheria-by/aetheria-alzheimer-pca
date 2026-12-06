# SEA-AD MTG: associação exploratória entre Micro-PVM e sinalização sináptica

**Finalidade: estudo e pesquisa.** Este é um relatório exploratório de uma análise transversal; não é resultado médico, clínico ou diagnóstico. A versão anterior foi enviada à Margaret em 5 de dezembro de 2026 e, em 6 de dezembro, ela informou que a aplicou ao repositório público. Esta v3 corrige a licença/proveniência e o status de distribuição, para substituir aquela cópia; ainda não foi enviada nem publicada. Os resultados e a análise permanecem inalterados.

## Pergunta e escopo

A análise explorou a associação entre o escore de expressão de genes de ativação do complemento no grupo mieloide rotulado **Micro-PVM** e um escore de sinalização sináptica neuronal no giro temporal médio (MTG) da coorte SEA-AD. Trata-se de uma análise de expressão agregada por doador, com o doador como unidade inferencial. A amostra analítica foi de **83 doadores**.

O rótulo Micro-PVM não separa microglia de macrófagos perivasculares (PVM). Portanto, o resultado diz respeito somente a esse proxy celular combinado e não pode ser apresentado como específico de microglia.

## Resultados agregados

| Modelo | N | β padronizado (IC 95%) | p bilateral | q (BH; dois testes planejados) |
|---|---:|---:|---:|---:|
| Associação total, sem ajuste | 83 | 0,357 (0,155 a 0,559) | 0,000707 | 0,001414 |
| Ajustado por CPS local MTG, idade ao óbito, sexo, PMI e fração média do método 10Xv3.1 | 83 | 0,192 (−0,017 a 0,402) | 0,0715 | 0,0715 |

β representa a diferença, em desvios-padrão, no escore sináptico neuronal associada a um desvio-padrão no escore de complemento Micro-PVM. A associação total observada foi positiva. No modelo ajustado, a estimativa diminuiu e o intervalo de confiança incluiu zero; portanto, o resultado ajustado não foi estatisticamente significativo ao nível convencional de 0,05.

Essas associações transversais não demonstram causalidade, poda sináptica, efeito de intervenção, proteção ou recomendação clínica. O teste é exploratório e não sustenta uma conclusão sobre microglia isolada.

## Dados, proveniência e licenças

A análise usou os H5ADs processados públicos do release de núcleos finais SEA-AD MTG de **22 de junho de 2026**, um objeto por doador, e a planilha pública de CPS regional `sea-ad_global_and_local_cps_050126.xlsx` (release de **1.º de maio de 2026**). A página [SEA-AD Data and Downloads](https://brain-map.org/consortia/sea-ad/our-data) declara que o uso dos arquivos está sujeito aos [Allen Institute Terms of Use](https://alleninstitute.org/terms-of-use/) e aos termos de parceiros externos, com citação do dataset específico e da publicação primária. Nas fontes oficiais consultadas, **não foi localizada uma declaração específica de CC BY-NC 4.0 para os pseudobulks SEA-AD de 22/06/2026 nem para a planilha CPS**; por isso, não lhes atribua essa licença. O uso descrito aqui é de pesquisa não comercial e requer a atribuição prevista nos termos aplicáveis. Os dados celulares e o workbook de origem não acompanham esta cópia e não devem ser redistribuídos.

Os conjuntos de genes foram definidos a partir de Gene Ontology: **GO:0006956** (complement activation) e **GO:0099536** (synaptic signaling), com descendentes e anotações humanas conforme o protocolo documentado. A ontologia e anotações usadas foram obtidas em 30 de setembro de 2026; a Gene Ontology informa licença **CC BY 4.0** e orientações de citação em sua [política de citação](https://geneontology.org/docs/go-citation-policy/).

A atribuição do atlas SEA-AD deve incluir o artigo principal de Gabitto et al. (2024), *Integrated multimodal cell atlas of Alzheimer’s disease*, [DOI 10.1038/s41593-024-01774-5](https://doi.org/10.1038/s41593-024-01774-5), além da citação específica do dataset, conforme a [política de citação do Allen Institute](https://alleninstitute.org/citation-policy/).

## Método e dependências

Segundo a documentação da execução preexistente, foram agregadas contagens UMI por doador, região e tipo celular; os escores de módulos foram padronizados entre doadores e os dois grupos neuronais foram combinados sem ponderação. O modelo primário estima associação total; o secundário inclui CPS local MTG e covariáveis demográficas/técnicas disponíveis. Foi aplicada correção Benjamini–Hochberg aos dois testes planejados.

As dependências declaradas para a execução são Python 3.12.3, NumPy 2.5.3, pandas 3.0.6, h5py 3.16.0, SciPy 1.18.1, statsmodels 0.15.0, openpyxl 3.1.5 e matplotlib 3.11.2. Scripts, tabelas por doador, imagens e dados de entrada não estão incluídos nesta cópia.

## Status e auditoria

A execução original está registrada como realizada em **30 de setembro de 2026**. A documentação relata recálculo independente agregado dos dois modelos, com concordância das estatísticas reportadas até tolerância de 1×10⁻¹⁰. **Isso não equivale a uma auditoria Curie. Não foi localizado um PASS de Curie vinculado aos hashes exatos dos artefatos; portanto, este material não deve ser chamado de auditado.** Margaret informou em 6 de dezembro de 2026 que aplicou a versão anterior ao repositório público. Esta v3 corrige a descrição de licença/proveniência e o status de distribuição; ainda não foi enviada nem publicada e não reexecuta scripts, modelos ou análises.

## Limitações

O desenho é transversal e observacional; resíduos de confundimento são possíveis. O proxy Micro-PVM mistura microglia e macrófagos perivasculares, e a taxonomia disponível não permite separá-los. O resultado total positivo atenua após o ajuste, cujo intervalo de confiança inclui zero. A interpretação deve permanecer restrita a uma associação exploratória no conjunto SEA-AD MTG descrito, sem extrapolação causal, clínica ou microglia-específica.
