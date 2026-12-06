**L'anàlisi s'ha d'aturar al control de viabilitat.** Els dos panells fixos sumen 16 gens; cap apareix a la llista de gens de l'objecte processat ni a la Taula Suplementària 3 del panell MERFISH. Per això, no hi ha observació d'expressió per calcular les puntuacions fixes de complement i sinàptic, i no es va calcular associació, efecte, interval de confiança o valor de *p*. Com que l'associació no és viable, cap protocol inferencial va ser congelat.

| Control | Evidència auditada | Resultat |
|---|---|---|
| Font pública i termes | Objecte processat del bucket espacial oficial SEA-AD; ús sota els Termes d'Ús de l'Allen Institute | **Passa** per a auditoria de recerca no comercial, amb atribució/citació obligatòries |
| Gens fixos | Panell publicat amb 140 gens; objecte amb 180 features; 0/9 gens de complement i 0/7 sinàptics presents | **Falla — interrupció obligatòria** |
| Regió i neighborhood | Objecte de MTG identificat pel camí oficial; no hi ha columna explícita `region` ni etiqueta/crosswalk `neighborhood` a l'`obs` | **Insuficient per al crosswalk exigit** |
| Etiquetes cel·lulars i donant | Classes `Microglia-PVM` i `L2/3 IT` a `Subclass`; `Donor ID`, secció i dades clinico-patològiques disponibles | **Passa parcialment** |
| Aparellament espacial de les classes | Les dues subclasses coexisteixen en els 27/27 donants i en les 69/69 seccions | **Passa per a cobertura, no supleix els gens/neighborhood absents** |

## Provenïència i termes

La font utilitzada va ser l'arxiu processat públic `SEAAD_MTG_MERFISH.2024-12-11.h5ad` a `middle-temporal-gyrus/combined_anndata_object/`, dins del [bucket espacial públic SEA-AD](https://sea-ad-spatial-transcriptomics.s3.amazonaws.com/), llistat per la pàgina oficial [SEA-AD Data and Downloads](https://brain-map.org/consortia/sea-ad/our-data). No es van accedir dades brutes controlades ni altres conjunts o fronts d'anàlisi.

Hi ha una diferència important entre el nom i la versió de l'objecte: el nom de l'arxiu conté `2024-12-11`, mentre que l'objecte S3 auditat informa darrera modificació en **2026-06-30 16:16:56 UTC**. Per fixar exactament l'objecte inspeccionat, es van registrar el version ID `fWAwM_2t_DJJN_Vqi7pl1CS2MzCVT_0W`, ETag `0b36ab1f3524510e20e6352129da1f6d-60` i SHA-256 `3e3dac22446a8ce66afd07c209cd74df260b2f3d7c4085ffe4732390d2054a24` (497,737,587 bytes). La pàgina oficial informa actualitzacions d'arxius el juny de 2026; per tant, la data del nom no s'ha de tractar com la data de la còpia actualment servida.

El registre AWS remet als [Termes d'Ús de l'Allen Institute](https://alleninstitute.org/legal/terms-use/), no a una llicència Creative Commons o domini públic. Els termes autoritzen ús per a recerca o altres fins no comercials, prohibeixen redistribució comercial sense autorització escrita i exigeixen atribució conforme a la [política de citació](https://alleninstitute.org/legal/citation-policy/). Si les dades es citen en publicació científica, la política demana la citació tant del dataset específic com de la publicació primària, [Gabitto et al., *Nature Neuroscience* (2024)](https://doi.org/10.1038/s41593-024-01774-5).

## Controls de gens, etiquetes i aparellament

La [Taula Suplementària 3](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41593-024-01774-5/MediaObjects/41593_2024_1774_MOESM3_ESM.xlsx) de l'article llista el panell cortical MERFISH de 140 gens. L'objecte AnnData conté 1.887.729 observacions i 180 features, però **0/16** objectius fixos coincideixen amb les seves features o amb els 140 gens de la taula: C1QA, C1QB, C1QC, C3, C4A, C4B, ITGAM, ITGAX, C3AR1, SNAP25, SYP, DLG4, GRIN1, GRIA1, CAMK2A i VAMP2. Així, la cobertura de cèl·lules per a cada objectiu fix és zero a l'objecte; no és un cas de baixa detecció o baixa potència, sinó de gens no mesurats/disponibles.

L'estructura suporta una verificació descriptiva d'aparellament, no el test sol·licitat: hi ha 27 donants i 69 seccions de MTG; 195.620 observacions etiquetades `Microglia-PVM` i 171.215 `L2/3 IT`; ambdues subclasses són presents en cada donant i en cada secció. Les metadades `Age at Death`, `Sex`, `Cognitive Status`, `Overall AD neuropathological Change`, `Continuous Pseudo-progression Score`, `APOE4 Status`, `Braak`, `CERAD score` i `Thal` tenen informació en tots els 27 donants. La taula de recomptes per donant és al CSV lliurat.

El crosswalk no és complet al nivell demanat: l'arxiu és de MTG, però no porta una columna `region` per cèl·lula; principalment, no té etiqueta explícita ni crosswalk de neighborhood/veïnatge. Hi ha coordenades espacials i `Layer annotation`, però aquesta última té anotació no buida en només 341.595 de 1.887.729 cèl·lules (18,1%) i no és equivalent a un neighborhood. No la vam substituir per un veïnatge construït. `Class`, `Subclass`, `Supertype`, `Donor ID` i `Section` són presents. L'índex d'observació de l'AnnData és únic; la columna bruta `Cell ID` aïlladament no és única, per això no s'ha d'usar sola com a clau de cèl·lula.

## Resultat i limitacions

La decisió és **inviabilitat per a l'anàlisi preespecificada** pels motius concrets anteriors: panell fix íntegrament absent i crosswalk explícit de neighborhood absent. El fet que Microglia-PVM i L2/3 IT estiguin aparellades per donant/secció no corregeix aquests defectes. No hi va haver substitució de gens, regions, crosswalk o dades; tampoc es va cercar dada controlada. La matriu registra normalització `ln(Spots per 10K +1)`, però els seus valors ni tan sols van ser llegits per a associacions en aquesta auditoria.

Conseqüentment, no hi ha mètrica primària ni IC apropiat a reportar. Si un test diferent fos proposat després, seria una nova decisió d'abast; aquesta auditoria no suggereix gens alternatius ni crea neighborhood. Cap inferència sobre colocalització proteica, poda sinàptica, replicació externa o causalitat és sostinguda per aquests controls; tampoc s'afirma triangulació d'RNA reeixida, perquè els objectius no van ser mesurats en aquest objecte.

## Arxius d'auditoria

El script següent només llegeix metadades i la llista de features; evita llegir els valors de `X` i s'atura abans de qualsevol associació. El JSON registra proveniència, recomptes, controls i decisió; el CSV porta els recomptes `Microglia-PVM`/`L2/3 IT` per donant.

- Codi: `/workspace/seaad_merfish_audit/audit_seaad_merfish.py`
- Mètriques i controls: `/workspace/seaad_merfish_audit/audit_metrics.json`
- Recomptes aparellats per donant: `/workspace/seaad_merfish_audit/paired_counts_by_donor.csv`
- Aquest informe: `/workspace/seaad_merfish_audit/audit_report.md`
- Objecte processat auditat: `/workspace/seaad_merfish_audit/SEAAD_MTG_MERFISH.2024-12-11.h5ad`
- Suplement utilitzat per conferir el panell: `/workspace/seaad_merfish_audit/SEAAD_2024_supplementary_tables.xlsx`
