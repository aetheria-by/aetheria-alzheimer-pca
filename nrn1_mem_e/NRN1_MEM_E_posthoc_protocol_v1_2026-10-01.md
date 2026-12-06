# Protocolo v1.0 — NRN1 e trajetória longitudinal de MEM_E no SEA-AD

**Congelado em UTC:** 2026-10-01T00:36:26Z  
**Classificação:** pós-hoc exploratória; não confirmatória; não é réplica de NRN1 proteico.  
**Decisão de escopo:** mensagem de Sofia, id `4b3b76ce8371bbab8d5a3748`, 2026-10-01; transcrição literal fornecida nesta sessão.  
**Especificação-base:** `/workspace/nota_cognicao_patologia_terminal_MicroPVM_2026-09-30_v15.md`, SHA-256 `e18ffce3f76d9db3422673a46080b5eab4728333a1f172f31ccfdc31b38ce7c1`.

## Escopo e fontes

Um alvo celular literal apenas: MTG `Neuronal: Glutamatergic`; um gene, `NRN1`; um desfecho longitudinal, `MEM_E`. Usar somente os objetos SEA-AD públicos/processados já existentes: `MTG-10X-log2` (release 2026-06-30), metadados/taxonomia celular 2026-07-11, workbook cognitivo harmonizado 2024-12-13, metadados de doadores 2024-07-24 e CPS terminal MTG (Travaglini 2026, workbook 2026-05-01). Não acessar nem baixar dados raw/controlados; não usar ferramentas pagas; não expor linhas ou identificadores individuais.

## Construção e máscara

Aplicar a regra já existente de cobertura celular, ≥20 núcleos por doador na classe-alvo, sem filtro adicional por detecção de NRN1. Agregar a expressão processada de NRN1 pela média de `X` log2 em todas as células/núcleos glutamatérgicos do doador elegível, incluindo zeros armazenados implicitamente como zero; zero é valor, não dado faltante. Padronizar essa média entre doadores elegíveis da amostra analítica, com média e desvio-padrão amostrais (ddof=1), sem ponderação pelo número de visitas.

Manter exatamente a máscara de visitas completas não ponderadas da v15: chave doador×visita válida e única (duplicatas só seriam consolidadas pela regra preexistente se compatíveis em idade), `MEM_E`, idade ao óbito/visita e CPS_Local MTG observados, e lag não negativo. `lag = Age at Death − age_vis`, em anos; manter todas as visitas elegíveis, sem janela temporal ou seleção pós-hoc. `MEM_E_SE` não entra no modelo primário v15 não ponderado. CPS_Local é padronizado entre doadores únicos completos, sem ponderar pela contagem de visitas. Não adicionar covariáveis: na v15, idade à visita só define o lag; não entram termos separados de idade, sexo ou PMI.

## Modelo e inferência

A v15 usa REML Gaussiano com intercepto aleatório por doador e `lag_c3 = lag − 3`. Estimar uma única extensão, sem outros modelos ou análises de sensibilidade:

```text
MEM_E ~ lag_c3 + CPS_Local_z + NRN1_z
       + lag_c3:CPS_Local_z + lag_c3:NRN1_z
       + (1 | Donor ID)
```

Manter o termo CPS×lag da v15. O único coeficiente primário é `lag_c3:NRN1_z`, em unidades de MEM_E por ano e por 1 DP de NRN1. Exigir no gate pelo menos 50 doadores completos (limiar da v15), variância não nula de NRN1_z e posto completo da matriz fixa estendida; falha em qualquer critério encerra sem ajuste/inferência, sem trocar população ou especificação.

Para o único coeficiente primário, usar o bootstrap percentil por doador da v15: 500 réplicas, semente 20260930, reamostrar doadores com reposição e manter juntas todas as visitas de cada sorteio; nunca reamostrar visitas isoladamente. Reportar IC95% percentil (2,5–97,5%) e o p bilateral pela regra bootstrap de sinais implementada em v15; só reportar se ≥200 réplicas e ≥80% convergirem. Sem correção por múltiplos testes, pois há um único teste primário; o p é nominal e exploratório.

## Gate e interpretação

Antes do ajuste, verificar de modo agregado a presença do score NRN1, contagens celulares sob a regra já existente, junção doador×expressão×visitas completas MEM_E×CPS, missingness, número final de doadores/visitas, temporalidade do lag, variância e posto do desenho. Reportar cada denominador; não remover casos por critério inventado após observar resultados. Se a extensão não for suportada ou o modelo não convergir segundo a regra fixada, parar e reportar o bloqueio. Mesmo se estimável, a análise é pós-hoc exploratória, não replica NRN1 proteico e não é confirmatória; não permite alegação causal, prova de resiliência ou benefício clínico.