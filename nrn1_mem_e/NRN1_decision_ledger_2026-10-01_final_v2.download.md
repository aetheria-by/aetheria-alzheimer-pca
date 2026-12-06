# Ledger de decisão — NRN1

Atualizado em 2026-10-01, 07:22 UTC. Registro agregado; nenhum identificador ou valor por participante.

## Modelo cognitivo focal já executado

**Status:** concluído e auditado; análise pós-hoc exploratória. Unidade: doador para NRN1 média, modelo com intercepto aleatório e bootstrap; N=80 doadores/629 visitas. Estimativa de NRN1×lag = −0,01007 MEM_E/ano por DP de NRN1; IC95% percentil bootstrap por doador [−0,02008; −0,00117]; p bilateral nominal de sinais = 0,032; 499/500 réplicas convergiram.

`lag = idade ao óbito − idade da visita`; lag maior corresponde a visita mais antiga. Assumindo que MEM_E maior representa melhor desempenho, β<0 indica uma inclinação de MEM_E em relação ao lag mais negativa para NRN1 maior, condicionada a CPS e CPS×lag; não é efeito direto de NRN1. Ao expressar o eixo em tempo cronológico, a orientação da inclinação muda; sem contrastes previstos nessa escala, o sinal isolado não confirma nem refuta proteção ou dano, nem descreve a trajetória individual. O p não é calibrado sob H0 nem corrige seleção pós-hoc de NRN1 após resultados anteriores. Dez de 639 visitas tinham MEM_E ausente; mecanismo não avaliado. O ajuste não inclui inclinação aleatória. Os metadados públicos por doador incluem campos de CAA, microinfartos, aterosclerose/arteriolosclerose e categorias de LATE/Lewy; são informações de caracterização, não escores regionais contínuos ou diagnósticos clínicos, e nenhum campo entrou no ajuste focal. Portanto, não se deve alegar controle abrangente de copatologias.

## LOO por doador do modelo cognitivo

**Status:** execução FAIL e suspensa. A auditoria identificou que não há protocolo/código próprio auditável para o LOO; nenhum resultado foi produzido. A cobertura de arquivos do modelo-base não autoriza essa extensão. Se reaberto, deve ser descrito como influência/estabilidade interna por doador, não validação externa.

## OLS molecular NRN1–GO Synaptic Signaling

**Cobertura documental:** PASS, condicionado à exclusão de NRN1 do score fixo, pois NRN1 pertence a GOBP_SYNAPTIC_SIGNALING. A lista original contém 850 genes; após retirar NRN1, 828 estão presentes/variáveis no grupo glutamatérgico MTG, totalizando 827 genes mensuráveis no score sem NRN1. O score amplo anterior não pode ser reutilizado. Inputs confirmados: MTG-10X-log2 release 2026-06-30; taxonomia 2026-07-11; idade/sexo/PMI em metadados de doador 2024-07-24; CPS workbook 2026-05-01. Há 84 doadores elegíveis antes de qualquer junção final.

**Execução:** FAIL e suspensa. Não há implementação fixa auditável para recalcular o score de 827 genes e aplicar as covariáveis; nenhum modelo foi executado, não há coeficientes e N final não foi estabelecido. É um estimando molecular transversal distinto do cognitivo; GO Synaptic Signaling não entra no NRN1×MEM_E nem explica sua interação. A categoria GO é ampla, não exclusiva de proteínas estruturais sinápticas. Não abrir novos testes até haver protocolo/implementação auditáveis; se reaberto, relatar unidade doadora, score sem NRN1, covariáveis, N final, coeficiente/IC/p e limites de seleção/multiplicidade.

## Reprodução independente

**Status:** ROSMAP permanece NO-GO sob o escopo atual de dados públicos; acesso individual/controlado exige IDU/DUA e aprovação institucional, e sobreposição de amostras não foi verificada. Nenhuma validação independente foi executada.

## Regra de atualização

Atualizar apenas quando houver saída agregada e gate verificável. Preservar v18 e o histórico; manter LOO e OLS como análises distintas. Não abrir novas variantes, genes ou subtipos. Não reexecutar modelos neste papel de revisão.

## Histórico de decisão

Às 07:19 UTC, a cobertura documental do OLS molecular foi classificada PASS sob a condição de excluir NRN1 do score; nessa etapa a execução e o N final ainda não estavam confirmados. Às 07:22 UTC, a revisão de implementação mudou o estado para execução FAIL/suspensa: LOO sem protocolo/código próprio auditável e OLS sem implementação fixa auditável para score/covariáveis. Nexo confirmou que nenhum modelo foi executado nesta rodada; nenhuma saída ou dado individual foi produzido. Esse histórico não altera o modelo cognitivo focal já executado/auditado.
