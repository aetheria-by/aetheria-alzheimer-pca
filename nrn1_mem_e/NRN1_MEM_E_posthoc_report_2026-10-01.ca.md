Aquesta és una **anàlisi post hoc exploratòria**, no confirmatòria i **no una rèplica de NRN1 proteic**. En l'únic test primari congelat, la interacció entre NRN1 donant-estandarditzat i lag fins a l'òbit va ser β = **−0,01007 MEM_E/any per 1 DP de NRN1** (IC95% percentil bootstrap per donant: **−0,02008 a −0,00117**; p bilateral nominal = **0,032**). El model va incloure **80 donants i 629 visites**.

### Gate i mostra

El gate agregat va passar sense alterar la població de la v15. A l'objecte públic processat `MTG-10X-log2` (release 2026-06-30), el símbol NRN1 era present en una única columna; la taxonomia literal `Neuronal: Glutamatergic` va mapar **647.339 cèl·lules/nuclis** en **84 donants**, i els 84 van complir la regla ja existent d'almenys 20 nuclis. NRN1 va tenir valor diferent de zero en **84/84** donants elegibles i en **373.804** cèl·lules; zeros van ser mantinguts com a valors, no tractats com a missing. L'expressió va ser la mitjana de `X` log2 en totes les cèl·lules objectiu per donant, incloent-hi zeros, seguida de z-score mostral entre els 80 donants de l'anàlisi, sense ponderació per visites.

El full de càlcul cognitiu harmonitzat (release 2024-12-13) tenia **639 visites i 81 donants**. No faltaven ID, visita o edat de la visita; hi havia **10/639 MEM_E absents** i **10/639 MEM_E_SE absents**. No hi va haver claus invàlides o duplicades; les **639/639** línies es van unir a l'edat a l'òbit i a la CPS terminal MTG, sense lag negatiu. Per la màscara completa no ponderada de la v15, van restar **629 visites en 80 donants**; cada donant va contribuir de 3 a 14 visites (mediana 7). La unió a l'expressió va retenir **80/80 donants i 629/629 visites** — cap visita o donant va ser perdut.

El lag `Age at Death − age_vis` va variar de **0 a 27 anys**, amb mediana **10 anys**; el centre de **3 anys** va ser mantingut per especificació, no és la mediana observada. El disseny fix estès tenia rang **6/6** i nombre de condició **19,72**. Fonts/release: [dades públiques SEA-AD](https://brain-map.org/consortia/sea-ad/our-data), metadades/taxonomia cel·lular 2026-07-11, CPS terminal MTG 2026-05-01.

### Model i estimació

Només va ser ajustat el model gaussià REML d'intercept aleatori per donant de la v15, estès pels termes de NRN1; CPS terminal i CPS×lag van ser mantinguts:

```text
MEM_E ~ lag_c3 + CPS_Local_z + NRN1_z
       + lag_c3:CPS_Local_z + lag_c3:NRN1_z
       + (1 | Donor ID)
```

`lag_c3 = lag − 3`; CPS i NRN1 van ser estandarditzats una vegada per donant complet, sense ponderació per la quantitat de visites. Com a la v15, edat a la visita entra només en el càlcul del lag; no van ser afegits termes separats d'edat, sexe o PMI. L'única inferència primària és `lag_c3:NRN1_z`: per a cada 1 DP major de NRN1 mitjà per donant, l'associació de MEM_E amb el lag (anys abans de l'òbit) va ser **0,01007 unitat/any més negativa**, condicionada a la CPS terminal i la seva interacció amb lag. Això descriu associació, no canvi causal.

El model va convergir pel REML perfilat amb L-BFGS-B. El bootstrap previst va ser per donant, amb 500 rèpliques i llavor 20260930; **499/500** van convergir. L'IC95% és percentil. El p = 0,032 utilitza exactament la regla bilateral de signes del bootstrap documentada a la v15, per tant és **nominal i exploratori**, no un test confirmatori calibrat sota la hipòtesi nul·la. No hi va haver escombrada ni correcció per múltiples tests: només va ser executat el coeficient prèviament designat com a primari.

### Limitacions

El resultat és post hoc, d'una única cohort i de dades processades públiques; no confirma hipòtesi ni replica evidència de NRN1 proteic. NRN1 i CPS són mesures terminals, mentre que MEM_E és acompanyat en visites anteriors; aquesta diferència temporal i el disseny observacional no sostenen causalitat, resiliència individual comprovada o benefici clínic. Les 10 visites sense MEM_E van ser excloses per la màscara completa ja definida; el mecanisme d'absència no va ser avaluat i no es presumeix MAR. MEM_E_SE no va ser utilitzat, perquè l'anàlisi primària v15 no és ponderada.

L'especificació no ajusta separadament edat, sexe, PMI o cohort, conforme a v15; confusió residual, heterogeneïtat de la cohort, composició cel·lular i selecció de la mostra limiten interpretació i transport. El model manté intercept aleatori (sense promoure una estructura alternativa d'efectes aleatoris). El p és nominal i basat en la regla bootstrap de signes heretada de la v15; l'evidència s'ha de llegir com una troballa exploratòria, no com a validació independent.

### Arxius

- Protocol congelat: `/workspace/seaad_nr_nrn1_gate/NRN1_MEM_E_posthoc_protocol_v1_2026-10-01.md`
- SHA-256 registrat: `/workspace/seaad_nr_nrn1_gate/NRN1_MEM_E_posthoc_protocol_v1_2026-10-01.sha256`
- Codi del gate agregat: `/workspace/seaad_nr_nrn1_gate/run_nrn1_mem_e_gate.py`
- Sortida agregada del gate: `/workspace/seaad_nr_nrn1_gate/nrn1_mem_e_gate_summary.json`
- Codi de l'únic model primari: `/workspace/seaad_nr_nrn1_gate/run_nrn1_mem_e_primary.py`
- Resultat agregat del model: `/workspace/seaad_nr_nrn1_gate/nrn1_mem_e_primary_summary.json`
- Taula agregada del coeficient primari: `/workspace/seaad_nr_nrn1_gate/nrn1_mem_e_primary_estimate.csv`

Hash SHA-256 del protocol: `24031b56ccd50b65ede07d76a86737571d260d98d6b027d83bf6d1fdb96abab0`.
