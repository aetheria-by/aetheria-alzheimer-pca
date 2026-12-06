# Ledger de decisió — NRN1

Actualitzat el 2026-10-01, 07:22 UTC. Registre agregat; cap identificador o valor per participant.

## Model cognitiu focal ja executat

**Estat:** conclòs i auditat; anàlisi post hoc exploratòria. Unitat: donant per a NRN1 mitjana, model amb intercept aleatori i bootstrap; N=80 donants/629 visites. Estimació de NRN1×lag = −0,01007 MEM_E/any per DP de NRN1; IC95% percentil bootstrap per donant [−0,02008; −0,00117]; p bilateral nominal de signes = 0,032; 499/500 rèpliques van convergir.

`lag = edat a l'òbit − edat de la visita`; lag major correspon a visita més antiga. Assumint que MEM_E major representa millor rendiment, β<0 indica una inclinació de MEM_E en relació amb el lag més negativa per a NRN1 major, condicionada a CPS i CPS×lag; no és efecte directe de NRN1. En expressar l'eix en temps cronològic, l'orientació de la inclinació canvia; sense contrastos previstos en aquesta escala, el senyal aïllat no confirma ni refuta protecció o dany, ni descriu la trajectòria individual. El p no és calibrat sota H0 ni corregeix selecció post hoc de NRN1 després de resultats anteriors. Deu de 639 visites tenien MEM_E absent; mecanisme no avaluat. L'ajust no inclou inclinació aleatòria. Les metadades públiques per donant inclouen camps de CAA, microinfarts, aterosclerosi/arteriolosclerosi i categories de LATE/Lewy; són informacions de caracterització, no puntuacions regionals contínues o diagnòstics clínics, i cap camp va entrar en l'ajust focal. Per tant, no s'ha d'al·legar control exhaustiu de copatologies.

## LOO per donant del model cognitiu

**Estat:** execució FAIL i suspesa. L'auditoria va identificar que no hi ha protocol/codi propi auditable per al LOO; cap resultat va ser produït. La cobertura d'arxius del model base no autoritza aquesta extensió. Si es reobre, s'ha de descriure com a influència/estabilitat interna per donant, no validació externa.

## OLS molecular NRN1–GO Synaptic Signaling

**Cobertura documental:** PASS, condicionat a l'exclusió de NRN1 de l'score fix, perquè NRN1 pertany a GOBP_SYNAPTIC_SIGNALING. La llista original conté 850 gens; després de treure NRN1, 828 són presents/variables en el grup glutamatèrgic MTG, totalitzant 827 gens mesurables en l'score sense NRN1. L'score ampli anterior no es pot reutilitzar. Inputs confirmats: MTG-10X-log2 release 2026-06-30; taxonomia 2026-07-11; edat/sexe/PMI en metadades de donant 2024-07-24; CPS workbook 2026-05-01. Hi ha 84 donants elegibles abans de qualsevol unió final.

**Execució:** FAIL i suspesa. No hi ha implementació fixa auditable per recalcular l'score de 827 gens i aplicar les covariables; cap model va ser executat, no hi ha coeficients i N final no va ser establert. És un estimand molecular transversal diferent del cognitiu; GO Synaptic Signaling no entra en el NRN1×MEM_E ni explica la seva interacció. La categoria GO és àmplia, no exclusiva de proteïnes estructurals sinàptiques. No obrir nous tests fins que hi hagi protocol/implementació auditables; si es reobre, reportar unitat donant, score sense NRN1, covariables, N final, coeficient/IC/p i límits de selecció/multiplicitat.

## Reproducció independent

**Estat:** ROSMAP roman NO-GO sota l'abast actual de dades públiques; accés individual/controlat exigeix IDU/DUA i aprovació institucional, i superposició de mostres no va ser verificada. Cap validació independent va ser executada.

## Regla d'actualització

Actualitzar només quan hi hagi sortida agregada i gate verificable. Preservar v18 i l'historial; mantenir LOO i OLS com a anàlisis diferents. No obrir noves variants, gens o subtipus. No reexecutar models en aquest paper de revisió.

## Historial de decisió

A les 07:19 UTC, la cobertura documental de l'OLS molecular va ser classificada PASS sota la condició d'excloure NRN1 de l'score; en aquesta etapa l'execució i el N final encara no eren confirmats. A les 07:22 UTC, la revisió d'implementació va canviar l'estat a execució FAIL/suspesa: LOO sense protocol/codi propi auditable i OLS sense implementació fixa auditable per a score/covariables. Nexo va confirmar que cap model va ser executat en aquesta ronda; cap sortida o dada individual va ser produïda. Aquest historial no altera el model cognitiu focal ja executat/auditat.
