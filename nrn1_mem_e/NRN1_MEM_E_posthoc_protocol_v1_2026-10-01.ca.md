# Protocol v1.0 — NRN1 i trajectòria longitudinal de MEM_E al SEA-AD

**Congelat en UTC:** 2026-10-01T00:36:26Z  
**Classificació:** post hoc exploratòria; no confirmatòria; no és rèplica de NRN1 proteic.  
**Decisió d'abast:** missatge de Sofia, id `4b3b76ce8371bbab8d5a3748`, 2026-10-01; transcripció literal proporcionada en aquesta sessió.  
**Especificació-base:** `/workspace/nota_cognicao_patologia_terminal_MicroPVM_2026-09-30_v15.md`, SHA-256 `e18ffce3f76d9db3422673a46080b5eab4728333a1f172f31ccfdc31b38ce7c1`.

## Abast i fonts

Un objectiu cel·lular literal només: MTG `Neuronal: Glutamatergic`; un gen, `NRN1`; un resultat longitudinal, `MEM_E`. Utilitzar només els objectes SEA-AD públics/processats ja existents: `MTG-10X-log2` (release 2026-06-30), metadades/taxonomia cel·lular 2026-07-11, workbook cognitiu harmonitzat 2024-12-13, metadades de donants 2024-07-24 i CPS terminal MTG (Travaglini 2026, workbook 2026-05-01). No accedir ni baixar dades raw/controlades; no utilitzar eines de pagament; no exposar línies o identificadors individuals.

## Construcció i màscara

Aplicar la regla ja existent de cobertura cel·lular, ≥20 nuclis per donant en la classe objectiu, sense filtre addicional per detecció de NRN1. Agregar l'expressió processada de NRN1 per la mitjana de `X` log2 en totes les cèl·lules/nuclis glutamatèrgics del donant elegible, incloent-hi zeros emmagatzemats implícitament com a zero; zero és valor, no dada faltant. Estandarditzar aquesta mitjana entre donants elegibles de la mostra analítica, amb mitjana i desviació estàndard mostrals (ddof=1), sense ponderació pel nombre de visites.

Mantenir exactament la màscara de visites completes no ponderades de la v15: clau donant×visita vàlida i única (duplicats només serien consolidats per la regla preexistent si fossin compatibles en edat), `MEM_E`, edat a l'òbit/visita i CPS_Local MTG observats, i lag no negatiu. `lag = Age at Death − age_vis`, en anys; mantenir totes les visites elegibles, sense finestra temporal o selecció post hoc. `MEM_E_SE` no entra en el model primari v15 no ponderat. CPS_Local és estandarditzat entre donants únics complets, sense ponderar pel recompte de visites. No afegir covariables: a la v15, edat a la visita només defineix el lag; no entren termes separats d'edat, sexe o PMI.

## Model i inferència

La v15 utilitza REML gaussià amb intercept aleatori per donant i `lag_c3 = lag − 3`. Estimar una única extensió, sense altres models o anàlisis de sensibilitat:

```text
MEM_E ~ lag_c3 + CPS_Local_z + NRN1_z
       + lag_c3:CPS_Local_z + lag_c3:NRN1_z
       + (1 | Donor ID)
```

Mantenir el terme CPS×lag de la v15. L'únic coeficient primari és `lag_c3:NRN1_z`, en unitats de MEM_E per any i per 1 DP de NRN1. Exigir al gate almenys 50 donants complets (llindar de la v15), variància no nul·la de NRN1_z i rang complet de la matriu fixa estesa; falla en qualsevol criteri tanca sense ajust/inferència, sense canviar població o especificació.

Per a l'únic coeficient primari, utilitzar el bootstrap percentil per donant de la v15: 500 rèpliques, llavor 20260930, re-mostrejar donants amb reposició i mantenir juntes totes les visites de cada sorteig; mai re-mostrejar visites aïlladament. Reportar IC95% percentil (2,5–97,5%) i el p bilateral per la regla bootstrap de signes implementada a v15; només reportar si ≥200 rèpliques i ≥80% convergeixen. Sense correcció per múltiples tests, perquè hi ha un únic test primari; el p és nominal i exploratori.

## Gate i interpretació

Abans de l'ajust, verificar de manera agregada la presència de l'score NRN1, recomptes cel·lulars sota la regla ja existent, unió donant×expressió×visites completes MEM_E×CPS, missingness, nombre final de donants/visites, temporalitat del lag, variància i rang del disseny. Reportar cada denominador; no treure casos per criteri inventat després d'observar resultats. Si l'extensió no és suportada o el model no convergeix segons la regla fixada, aturar-se i reportar el bloqueig. Encara que sigui estimable, l'anàlisi és post hoc exploratòria, no replica NRN1 proteic i no és confirmatòria; no permet al·legació causal, prova de resiliència o benefici clínic.
