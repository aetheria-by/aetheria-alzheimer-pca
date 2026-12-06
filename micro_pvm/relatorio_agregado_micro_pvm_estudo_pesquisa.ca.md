# SEA-AD MTG: associació exploratòria entre Micro-PVM i senyalització sinàptica

**Finalitat: estudi i recerca.** Aquest és un informe exploratori d'una anàlisi transversal; no és un resultat mèdic, clínic ni diagnòstic. La versió anterior va ser enviada a la Margaret el 5 de desembre de 2026 i, el 6 de desembre, ella va informar que l'havia aplicada al repositori públic. Aquesta v3 corregeix la llicència/provenança i l'estatus de distribució, per substituir aquella còpia; encara no ha estat enviada ni publicada. Els resultats i l'anàlisi romanen inalterats.

## Pregunta i abast

L'anàlisi va explorar l'associació entre la puntuació d'expressió de gens d'activació del complement en el grup mieloide etiquetat **Micro-PVM** i una puntuació de senyalització sinàptica neuronal en el gir temporal mitjà (MTG) de la cohort SEA-AD. Es tracta d'una anàlisi d'expressió agregada per donant, amb el donant com a unitat inferencial. La mostra analítica va ser de **83 donants**.

L'etiqueta Micro-PVM no separa microglia de macròfags perivasculars (PVM). Per tant, el resultat fa referència només a aquest proxy cel·lular combinat i no pot ser presentat com a específic de microglia.

## Resultats agregats

| Model | N | β estandarditzat (IC 95%) | p bilateral | q (BH; dos tests planificats) |
|---|---:|---:|---:|---:|
| Associació total, sense ajust | 83 | 0,357 (0,155 a 0,559) | 0,000707 | 0,001414 |
| Ajustada per CPS local MTG, edat a l'òbit, sexe, PMI i fracció mitjana del mètode 10Xv3.1 | 83 | 0,192 (−0,017 a 0,402) | 0,0715 | 0,0715 |

β representa la diferència, en desviacions estàndard, en la puntuació sinàptica neuronal associada a una desviació estàndard en la puntuació de complement Micro-PVM. L'associació total observada va ser positiva. En el model ajustat, l'estimació va disminuir i l'interval de confiança va incloure zero; per tant, el resultat ajustat no va ser estadísticament significatiu al nivell convencional de 0,05.

Aquestes associacions transversals no demostren causalitat, poda sinàptica, efecte d'intervenció, protecció ni recomanació clínica. El test és exploratori i no sustenta una conclusió sobre microglia aïllada.

## Dades, provenança i llicències

L'anàlisi va utilitzar els H5AD processats públics del release de nuclis finals SEA-AD MTG de **22 de juny de 2026**, un objecte per donant, i el full de càlcul públic de CPS regional `sea-ad_global_and_local_cps_050126.xlsx` (release d'**1 de maig de 2026**). La pàgina [SEA-AD Data and Downloads](https://brain-map.org/consortia/sea-ad/our-data) declara que l'ús dels arxius està subjecte als [Allen Institute Terms of Use](https://alleninstitute.org/terms-of-use/) i als termes de socis externs, amb citació del dataset específic i de la publicació primària. En les fonts oficials consultades, **no s'ha localitzat una declaració específica de CC BY-NC 4.0 per als pseudobulks SEA-AD de 22/06/2026 ni per al full de càlcul CPS**; per això, no se'ls ha d'atribuir aquesta llicència. L'ús descrit aquí és de recerca no comercial i requereix l'atribució prevista en els termes aplicables. Les dades cel·lulars i el workbook d'origen no acompanyen aquesta còpia i no s'han de redistribuir.

Els conjunts de gens van ser definits a partir de Gene Ontology: **GO:0006956** (complement activation) i **GO:0099536** (synaptic signaling), amb descendents i anotacions humanes conforme al protocol documentat. L'ontologia i les anotacions utilitzades van ser obtingudes el 30 de setembre de 2026; la Gene Ontology informa llicència **CC BY 4.0** i orientacions de citació en la seva [política de citació](https://geneontology.org/docs/go-citation-policy/).

L'atribució de l'atles SEA-AD ha d'incloure l'article principal de Gabitto et al. (2024), *Integrated multimodal cell atlas of Alzheimer's disease*, [DOI 10.1038/s41593-024-01774-5](https://doi.org/10.1038/s41593-024-01774-5), a més de la citació específica del dataset, conforme a la [política de citació de l'Allen Institute](https://alleninstitute.org/citation-policy/).

## Mètode i dependències

Segons la documentació de l'execució preexistent, es van agregar recomptes UMI per donant, regió i tipus cel·lular; les puntuacions de mòduls van ser estandarditzades entre donants i els dos grups neuronals van ser combinats sense ponderació. El model primari estima associació total; el secundari inclou CPS local MTG i covariables demogràfiques/tècniques disponibles. Es va aplicar correcció Benjamini–Hochberg als dos tests planificats.

Les dependències declarades per a l'execució són Python 3.12.3, NumPy 2.5.3, pandas 3.0.6, h5py 3.16.0, SciPy 1.18.1, statsmodels 0.15.0, openpyxl 3.1.5 i matplotlib 3.11.2. Scripts, taules per donant, imatges i dades d'entrada no estan inclosos en aquesta còpia.

## Estatus i auditoria

L'execució original està registrada com a realitzada el **30 de setembre de 2026**. La documentació reporta recàlcul independent agregat dels dos models, amb concordança de les estadístiques reportades fins a tolerància de 1×10⁻¹⁰. **Això no equival a una auditoria Curie. No s'ha localitzat un PASS de Curie vinculat als hashes exactes dels artefactes; per tant, aquest material no s'ha de descriure com a auditat.** La Margaret va informar el 6 de desembre de 2026 que va aplicar la versió anterior al repositori públic. Aquesta v3 corregeix la descripció de llicència/provenança i l'estatus de distribució; encara no ha estat enviada ni publicada i no reexecuta scripts, models ni anàlisis.

## Limitacions

El disseny és transversal i observacional; residus de confusió són possibles. El proxy Micro-PVM barreja microglia i macròfags perivasculars, i la taxonomia disponible no permet separar-los. El resultat total positiu s'aténua després de l'ajust, l'interval de confiança del qual inclou zero. La interpretació ha de romandre restringida a una associació exploratòria en el conjunt SEA-AD MTG descrit, sense extrapolació causal, clínica o microglia-específica.
