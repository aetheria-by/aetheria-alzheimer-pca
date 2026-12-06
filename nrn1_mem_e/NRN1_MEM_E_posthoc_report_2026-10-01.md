Esta é uma **análise pós-hoc exploratória**, não confirmatória e **não uma réplica de NRN1 proteico**. No único teste primário congelado, a interação entre NRN1 doador-padronizado e lag até o óbito foi β = **−0,01007 MEM_E/ano por 1 DP de NRN1** (IC95% percentil bootstrap por doador: **−0,02008 a −0,00117**; p bilateral nominal = **0,032**). O modelo incluiu **80 doadores e 629 visitas**.

### Gate e amostra

O gate agregado passou sem alterar a população da v15. No objeto público processado `MTG-10X-log2` (release 2026-06-30), o símbolo NRN1 estava presente em uma única coluna; a taxonomia literal `Neuronal: Glutamatergic` mapeou **647.339 células/núcleos** em **84 doadores**, e os 84 cumpriram a regra já existente de pelo menos 20 núcleos. NRN1 teve valor diferente de zero em **84/84** doadores elegíveis e em **373.804** células; zeros foram mantidos como valores, não tratados como missing. A expressão foi a média de `X` log2 em todas as células-alvo por doador, incluindo zeros, seguida de z-score amostral entre os 80 doadores da análise, sem ponderação por visitas.

A planilha cognitiva harmonizada (release 2024-12-13) tinha **639 visitas e 81 doadores**. Não faltavam ID, visita ou idade da visita; havia **10/639 MEM_E ausentes** e **10/639 MEM_E_SE ausentes**. Não houve chaves inválidas ou duplicadas; as **639/639** linhas juntaram-se à idade ao óbito e à CPS terminal MTG, sem lag negativo. Pela máscara completa não ponderada da v15, restaram **629 visitas em 80 doadores**; cada doador contribuiu de 3 a 14 visitas (mediana 7). A junção à expressão reteve **80/80 doadores e 629/629 visitas** — nenhuma visita ou doador foi perdido.

O lag `Age at Death − age_vis` variou de **0 a 27 anos**, com mediana **10 anos**; o centro de **3 anos** foi mantido por especificação, não é a mediana observada. O desenho fixo estendido tinha posto **6/6** e número de condição **19,72**. Fontes/release: [dados públicos SEA-AD](https://brain-map.org/consortia/sea-ad/our-data), metadados/taxonomia celular 2026-07-11, CPS terminal MTG 2026-05-01.

### Modelo e estimativa

Foi ajustado somente o modelo Gaussiano REML de intercepto aleatório por doador da v15, estendido pelos termos de NRN1; CPS terminal e CPS×lag foram mantidos:

```text
MEM_E ~ lag_c3 + CPS_Local_z + NRN1_z
       + lag_c3:CPS_Local_z + lag_c3:NRN1_z
       + (1 | Donor ID)
```

`lag_c3 = lag − 3`; CPS e NRN1 foram padronizados uma vez por doador completo, sem ponderação pela quantidade de visitas. Como na v15, idade à visita entra somente no cálculo do lag; não foram acrescentados termos separados de idade, sexo ou PMI. A única inferência primária é `lag_c3:NRN1_z`: para cada 1 DP maior de NRN1 médio por doador, a associação de MEM_E com o lag (anos antes do óbito) foi **0,01007 unidade/ano mais negativa**, condicionada à CPS terminal e sua interação com lag. Isso descreve associação, não mudança causal.

O modelo convergiu pelo REML perfilado com L-BFGS-B. O bootstrap previsto foi por doador, com 500 réplicas e semente 20260930; **499/500** convergiram. O IC95% é percentil. O p = 0,032 usa exatamente a regra bilateral de sinais do bootstrap documentada na v15, portanto é **nominal e exploratório**, não um teste confirmatório calibrado sob a hipótese nula. Não houve varredura nem correção por múltiplos testes: foi executado somente o coeficiente previamente designado como primário.

### Limitações

O resultado é pós-hoc, de uma única coorte e de dados processados públicos; não confirma hipótese nem replica evidência de NRN1 proteico. NRN1 e CPS são medidas terminais, enquanto MEM_E é acompanhado em visitas anteriores; essa diferença temporal e o desenho observacional não sustentam causalidade, resiliência individual comprovada ou benefício clínico. As 10 visitas sem MEM_E foram excluídas pela máscara completa já definida; o mecanismo de ausência não foi avaliado e não se presume MAR. MEM_E_SE não foi usado, pois a análise primária v15 não é ponderada.

A especificação não ajusta separadamente idade, sexo, PMI ou coorte, conforme v15; confundimento residual, heterogeneidade da coorte, composição celular e seleção da amostra limitam interpretação e transporte. O modelo mantém intercepto aleatório (sem promover uma estrutura alternativa de efeitos aleatórios). O p é nominal e baseado na regra bootstrap de sinais herdada da v15; a evidência deve ser lida como um achado exploratório, não como validação independente.

### Arquivos

- Protocolo congelado: `/workspace/seaad_nr_nrn1_gate/NRN1_MEM_E_posthoc_protocol_v1_2026-10-01.md`
- SHA-256 registrado: `/workspace/seaad_nr_nrn1_gate/NRN1_MEM_E_posthoc_protocol_v1_2026-10-01.sha256`
- Código do gate agregado: `/workspace/seaad_nr_nrn1_gate/run_nrn1_mem_e_gate.py`
- Saída agregada do gate: `/workspace/seaad_nr_nrn1_gate/nrn1_mem_e_gate_summary.json`
- Código do único modelo primário: `/workspace/seaad_nr_nrn1_gate/run_nrn1_mem_e_primary.py`
- Resultado agregado do modelo: `/workspace/seaad_nr_nrn1_gate/nrn1_mem_e_primary_summary.json`
- Tabela agregada do coeficiente primário: `/workspace/seaad_nr_nrn1_gate/nrn1_mem_e_primary_estimate.csv`

Hash SHA-256 do protocolo: `24031b56ccd50b65ede07d76a86737571d260d98d6b027d83bf6d1fdb96abab0`.