# Notes de fonts de viabilitat de resiliència pública SEA-AD (comprovades el 2026-09-30)

## Release oficial i termes d'ús

La pàgina oficial actual de dades i descàrregues SEA-AD és https://brain-map.org/consortia/sea-ad/our-data. Informa de l'actualització de juny de 2026 i distingeix dades processades obertes de single-nucleus a AWS de dades brutes 10x RNA/ATAC/Multiome controlades a l'AD Knowledge Portal. Afirma que l'ús ha de seguir els termes de l'Allen Institute i els termes de socis externs, i demana la citació de l'article primari i del dataset específic. La pàgina de termes és https://alleninstitute.org/terms-of-use/; generalment limita l'ús del contingut i derivats d'Allen a fins de recerca/no comercials, llevat que s'acordi per separat. La política de citació és https://alleninstitute.org/citation-policy/.

El release actual de dades processades és SEA-AD Multiregion 2026; els objectes de pseudobulk tenen el segell 2026-06-22. Els white papers tècnics oficials es van actualitzar el juny de 2026. Arxius públics actuals de suport inspeccionats: workbook de metadades de donant 2024-07-24; workbook de cognició harmonitzada 2024-12-13; workbook CPS global/local de Travaglini 2026 2026-05-01; workbook de neuropatologia quantitativa 2026-06-30.

Article oficial d'informació de cohort: https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a457ebab63d450fdab62af0_sea-ad_cohort_information_063026.pdf. Diu que els espècimens cerebrals van venir d'ACT i de l'UW ADRC, la selecció es va basar en la recollida de teixit per procediment ràpid de precisió durant un període d'inclusió, i la mostra va ser seleccionada per representar tot l'espectre de patologia d'AD amb comorbiditats comunes relacionades amb l'edat; les exclusions neurodegeneratives especificades limiten la generalització.

## Provenïència i fets de pseudobulk

Notebook oficial públic de construcció de pseudobulk: https://github.com/AllenInstitute/SEA-AD_Multiregion_2026/blob/main/00_data_curation/00_single_nucleus_multiome/06_finalize_data_assets/05_build_pseudobulk_objects.ipynb. Crida `sc.get.aggregate` agrupat per `Brain Region`, `Supertype` i `library_prep`, utilitza la capa `UMIs` i `func='sum'`, escriu la suma a `pb.X` i calcula `Number of nuclei` com el nombre de nuclis d'aquest grup. Per tant, les files publicades encara no són a nivell de donant; agregueu per donant i regió per a una puntuació de mòdul.

Objecte L2/3-IT tal com es va publicar: 7,243 files × 36,601 gens; el filtre MTG reté 1,954 files, 84 IDs de donant, 289,940 nuclis. Té 61 files MTG marcades `experiment_component_failed` que cobreixen 1,238 nuclis; excloent files marcades queden 1,893 files, 83 donants, 288,702 nuclis. Cada donant tal com es va publicar té ≥20 nuclis; 83 tenen ≥50 i ≥100; 82 tenen ≥200.

Objecte Immune tal com es va publicar filtrat al prefix de Supertype `Micro-PVM`: 961 files MTG, 84 IDs de donant, 35,907 nuclis. Té 39 files MTG marcades `experiment_component_failed` que cobreixen 705 nuclis; excloent files marcades queden 922 files, 83 donants, 35,202 nuclis. Els 84 donants tal com es van publicar tenen ≥20 i ≥50 nuclis; 82 tenen ≥100. Entre donants no marcats, els 83 tenen ≥20, 82 ≥50 i 81 ≥100.

El notebook font no documenta si `experiment_component_failed` és específic per a RNA; l'script, per tant, reporta recomptes tal com es van publicar més una sensibilitat conservadora que exclou grups marcats. No tracta silenciosament aquesta marca ambigua com un criteri estricte d'exclusió d'RNA.

## Definicions de mòdul i unions reals

Els camins públics de pseudobulk/model-output inspeccionats no contenien cap taula ja computada de puntuació de gene-set sinàptic o de complement a nivell de donant. L'índex oficial de model-output inclou carpetes de puntuació contínua de pseudo-progressió, expressió diferencial i modelatge composicional, no els resums de mòdul candidats sol·licitats.

MSigDB v2025.1.Hs GO:BP `GOBP_SYNAPTIC_SIGNALING`: 850 gens únics, 828 presents a la matriu SEA-AD de 36,601 features. `GOBP_COMPLEMENT_ACTIVATION`: 66 gens, 63 presents. Llicència oficial MSigDB: https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp. El release aplicable és CC BY 4.0, amb excepcions anomenades per a algunes fonts; citeu Broad Institute/MIT/UC Regents i MSigDB.

El càlcul agregat de mòdul és la mitjana de `log2(CPM + 1)` sobre gens mapats després de sumar files UMI de pseudobulk per donant i població MTG. És una puntuació exploratòria, no validada per SEA-AD; les puntuacions romanen només en memòria. Aparellament tal com es va publicar a ≥20 nuclis en ambdues poblacions amb cognició, CPS MTG i QNP de Grey-matter: 81 donants, amb 81 puntuacions sinàptiques i 81 de complement. Excloent totes les files marcades: 80 donants, puntuacions 80/80. Llindars neuronals ≥50/≥100/≥200 (Micro-PVM ≥20) donen parelles tal com es van publicar de 80/80/79; parelles d'exclusió de marcats 80/79/79.

## Fonts de cognició/patologia

Fonts actuals de metadades de puntuació: workbook de cognició harmonitzada de https://brain-map.org/consortia/sea-ad/our-data i els mètodes de puntuació de factor co-calibrats a https://pubmed.ncbi.nlm.nih.gov/35925737/; resum de camps de donant de juny de 2026 https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a458356cbaf777f617ae687_sea-ad_donorindex_dataelementbriefdescriptions_063026.pdf; tutorial/diccionari de dades QNP públic https://cdn.prod.website-files.com/689cfbd308fa7373b604d290/6a4584cb0e0018d98867f61c_sea-ad_quantitativeneuropathology_awsdocumentationtutorial_063026.pdf.

Workbook cognitiu: 639 files, 81 donants, 22 etiquetes de visita, 3–14 files/donant (mediana 7), edat a la visita 56–100, mediana d'abast d'edat dins del donant 12 anys (rang 3–24). Conté edat a la visita `age_vis`, estimacions/SE co-calibrats a nivell de visita (`MEM_E`, `EXF_E`, `LAN_E`, `VSP_E` i `*_SE`) i cinc camps `slope_*`. Files de puntuació no absents: MEM/SE 629, EXF/SE 629, LAN/SE 625, VSP/SE 609; camps de pendent cadascun 551 files; cada pendent present en 69 donants aparellats tal com es van publicar (68 després d'excloure files fallides). Per als donants aparellats N=81 tal com es van publicar, la disponibilitat MEM/EXF/LAN/VSP en qualsevol visita és 80/80/80/81; la disponibilitat en la darrera visita és 75/75/74/71. Bretxa de la darrera edat-vis a la mort: mediana 3 anys, rang 0–10; 9/40/58/72 dins de 1/2/3/5 anys.

Cognició directa d'índex de donant: 84 donants; puntuació CASI i interval en mesos 69/84, MMSE 80/84, MoCA 15/84. Entre N=81 aparellats: CASI 69, MMSE 80, MoCA 14; interval CASI mediana 25.8 mesos (0.7–127.2), interval MMSE mediana 27.7 mesos (1.8–117.6). El resum de metadades diu CASI 0–100, MMSE 0–30 derivat de components CASI, MoCA 0–30. Un dels 80 valors MMSE no absents és 33, fora del rang indicat.

Workbook CPS actual: el full Travaglini 2026 té 632 files; MTG 84 donants. Camps exactes `CPS_Global`, `CPS_Global_ABeta`, `CPS_Global_pTau`, `CPS_Local`, `CPS_Local_ABeta`, `CPS_Local_pTau`, tots 84/84 complets a MTG. El README defineix CPS com a puntuació bayesiana contínua de pseudo-progressió; més alt significa més patologia. MTG `CPS_Local` mín 0.0200157632, mediana 0.522917745, màx 0.808892575.

Workbook QNP actual: el full MTG té 504 files, 84 donants × 6 regions (`Grey matter`, `Layer1`, `Layer2`, `Layer3`, `Layer4`, `Layer5-6`); 84 files Grey-matter. Camps de Grey-matter `percent AT8 positive area`, `number of AT8 positive cells per area`, `percent 6e10 positive area`, `percent Iba1 positive area`, `number of Iba1 positive cells per area` són complets 84/84 i aparellats 81/81 (80/80 excloent marcats). Els documents QNP oficials defineixen els camps de percentatge com a percentatge d'àrea i els recomptes per àrea com a mesures normalitzades, per µm² per a les sortides documentades.

Metadades de 84 donants: edat a la mort, sexe, anys d'educació, APOE, estat de demència, ADNC, Thal, Braak, CERAD, RIN, PMI, Lewy, LATE i arteriolosclerosi complets. L'aterosclerosi és present en 77/84 (75/81 aparellats). Recomptes ADNC complets Not AD 9, Low 12, Intermediate 21, High 42; estat cognitiu 42 demència / 42 sense demència. ADNC aparellat N=81: 9/12/21/39.
