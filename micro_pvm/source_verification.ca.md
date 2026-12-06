# Registre de verificació pública SEA-AD (snapshot observat el 2026-09-30)

## Releases, disponibilitat i llicència

- El portal [SEA-AD Data](https://brain-map.org/consortia/sea-ad/our-data) informa que diversos arxius van ser actualitzats el juny de 2026; processats snRNA-seq/snATAC-seq amb atribucions cel·lulars són oberts a l'AWS; raw 10x RNA/ATAC/Multiome a l'AD Knowledge Portal/Synapse és controlat i va ser exclòs. La mateixa pàgina ofereix full de càlcul públic de metadades de donant, CPS, neuropatologia quantitativa i puntuacions cognitives harmonitzades, i exigeix seguir Allen Institute Terms of Use i termes de socis, a més de citar publicació primària i dataset.
- L'[AWS Open Data Registry SEA-AD](https://registry.opendata.aws/allen-sea-ad-atlas/) marca els buckets públics `sea-ad-single-cell-profiling`, `sea-ad-quantitative-neuropathology` i `sea-ad-spatial-transcriptomics` com a accessibles sense compte AWS (`--no-sign-request`). Apunta als Allen Institute Terms of Use. Els [termes actuals](https://alleninstitute.org/legal/terms-use/) permeten copiar/distribuir/crear derivats per a recerca o altres fins no comercials, subjecte a la citació; no confereixen permís per a objectes controlats.
- La descripció ABC [SEA-AD Multiregion 10X](https://alleninstitute.github.io/abc_atlas_access/descriptions/SEA-AD-Multiregion-10X.html) declara 8.641.342 nuclis/84 donants, expression matrices versió **20260630** (144,2 GB per a totes les regions) i metadades versió **20260711** (2,0 GB). Declara expressament CC BY-NC 4.0 per a aquests arxius. La descripció [Multiregion taxonomy](https://alleninstitute.github.io/abc_atlas_access/descriptions/SEA-AD-Multiregion-taxonomy.html) documenta deu regions, 84 donants, ~6 milions de nuclis high-quality + ~2,6 milions reprovats en QC, i taxonomia de 207 cell types, 28 subclasses i 3 classes; metadades CC BY-NC 4.0.
- L'article primari [Nature Neuroscience / SEA-AD](https://www.nature.com/articles/s41593-024-01774-5) descriu MTG en 84 donants, CPS i perfilament snRNA/snATAC/Multiome/MERFISH. Discuteix nomenclatura micro-PVM i myeloid lineages; això no separa una signatura confirmatòria de microglia aïllada en la taxonomia pública de 2026.

## Objectes autoritzats i comprovacions d'accés

- Matriu processada seleccionada: `s3://allen-brain-cell-atlas/expression_matrices/SEA-AD-Multiregion-10X/20260630/MTG-10X-log2.h5ad`. Llistat S3 i HEAD anònims: HTTP 200; 15.567.624.303 bytes; Last-Modified 2026-07-07. Llicència del release conforme a la descripció ABC: CC BY-NC 4.0. És log2-normalitzada/processada. L'arxiu separat `MTG-10X-raw.h5ad` (15.190.788.656 bytes) va ser llistat/comprovat, però no serà baixat ni utilitzat.
- Metadades de cèl·lules: `.../metadata/SEA-AD-Multiregion-10X/20260711/cell_metadata.csv`, HEAD 200, 1.642.181.745 bytes; inclou cell label, mostra, donant, `feature_matrix_label` i dataset. Donant CSV (17.068 bytes) també va respondre 200. `cell_to_cluster_membership.csv` a la taxonomia 20260711 (294.684.600 bytes) va respondre HEAD 200 i Range 206; petita taula de termes/cluster també accessible. La versió de taxonomia és CC BY-NC 4.0.
- Els arxius anteriors van ser classificats com a públics/processats i els objectes exactes van ser comprovats sense compte. Fulls de càlcul públics i els seus bytes/checksums són a `provenance/metadata_downloads.json`; cap objecte Synapse/raw/controlat va ser obert.

## Taxonomia i identificabilitat

La taula de termes de la taxonomia 20260711 conté sis supertypes denominats `Micro-PVM_1`, `Micro-PVM_2`, `Micro-PVM_2_1-SEAAD`, `Micro-PVM_2_3-SEAAD`, `Micro-PVM_3-SEAAD` i `Micro-PVM_4-SEAAD`, tots amb pare `Immune`; `Immune` és subclasse del grup no neuronal. També conté la classe `Neuronal: Glutamatergic`. La classe/gene-set taxonòmica, per tant, permet agrupar Micro-PVM com a compost, però no identificar microglia sense macròfags perivasculars per a aquest test. La informació del grup confirma que la denominació junta microglia i macròfags perivasculars; el proxy serà sempre etiquetat **Micro-PVM**, mai «microglia aïllada».

## Cognició longitudinal i patologia terminal

El portal [SEA-AD Data](https://brain-map.org/consortia/sea-ad/our-data) ofereix fulls de càlcul públics de donor metadata, puntuacions cognitives harmonitzades i CPS local/global, subjectes als termes Allen i dels socis. `MEM_E` és la puntuació de memòria per visita; `age_vis` i edat a l'òbit permeten només lag aproximat en anys sencers; el full Travaglini 2026 proporciona `CPS_Local` per regió. El mètode públic de cocalibració ([Mukherjee et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9898463/)) descriu factor-puntuacions i errors estàndard per visita; el portal no defineix específicament la columna `MEM_E_SE`.

Al snapshot, el workbook cognitiu té 639 línies i 81 IDs de donant; 10 línies no tenen `MEM_E`/`MEM_E_SE`. Les 639 línies uneixen l'edat a l'òbit i CPS local MTG, sense claus duplicades, camps d'unió absents o lag negatiu. L'anàlisi longitudinal utilitza 629 visites de 80 donants (tots amb ≥2 visites completes), lags 0–27 anys, mediana 10. La sensibilitat de lag 0–5 utilitza 141 visites de 72 donants, mediana 4; `MEM_E_SE` és positiu en les 629 visites amb puntuació. Una auditoria descriptiva anterior de visita única (N=37/72 en 0–2/0–5) va ser substituïda per a inferència pel model de visites repetides; les estimacions i diagnòstics finals són a `results/cognitive_longitudinal_summary.json` i `results/cognitive_longitudinal_estimates.csv`.

## Spatial/proteomic

El portal documenta MERFISH i Xenium al bucket públic spatial; l'índex anònim del prefix `middle-temporal-gyrus/` va retornar 30 subcarpetes de primer nivell (això és recompte de carpetes/índex, no s'ha d'anomenar N de donants sense validació per manifest). És transcriptòmica espacial, no mesura de proteïna a la sinapsi. El portal i el registre AWS descriuen quantificació histopatològica amb Aβ/6E10, IBA1, α-synuclein, GFAP, H&E-LFB, NeuN, pTau/AT8 i pTDP43; C1q/C3 no apareixen a la llista de stains/quantificacions. Per tant, deposició de C1q/C3 a la sinapsi, colocalització proteica i fagocitosi no són verificades per aquests recursos.


## Conjunts de gens — MSigDB (comprovació legal/versionada abans de l'anàlisi)

La pàgina oficial de [MSigDB](https://www.gsea-msigdb.org/gsea/msigdb) indicava la col·lecció humana corrent **v2026.1.Hs**, actualitzada el gener de 2026. Els termes oficials de versions recents ([MSigDB license terms](https://www.gsea-msigdb.org/gsea/msigdb_license_terms.jsp)) apliquen CC BY 4.0 a v2022.1 i posteriors; les pàgines individuals dels conjunts també declaren CC BY 4.0. La pàgina [REACTOME_COMPLEMENT_CASCADE](https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/REACTOME_COMPLEMENT_CASCADE.html) declara versió 2026.1.Hs, actualització Reactome 95 i 115 gens. La pàgina [GOBP_SYNAPTIC_SIGNALING](https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/GOBP_SYNAPTIC_SIGNALING.html) descriu GO:0099536 («cell-cell signaling to, from or within a synapse»), 850 gens i actualització de la definició en l'historial a MSigDB 2025.1.Hs / GO Release 2025-03-16. El GMT oficial actual baixat a `download_geneset.jsp` té exactament els mateixos 850 membres de l'arxiu 2025.1 ja obtingut; aquesta comparació va ser feta abans d'obrir la matriu. El GMT congelat actual té SHA-256 `25db673b4c117fd43c736df48fe701d0f343b32c7ec005187cb4f8f5d3cdb559`.


## Estructura de l'objecte després del download (30/09/2026; sense llegir expressió)

La matriu `MTG-10X-log2.h5ad` va obrir en mode AnnData `backed='r'`: **1.178.694 observacions × 36.601 features**, IDs d'observació únics; `obs` conté barcode, etiqueta de mostra/biblioteca/alignment i `var` conté gene symbol, feature type i genome. El metadata públic va tenir 1.861.334 `cell_label` MTG-10X. Tots els 1.178.694 IDs de la matriu s'uneixen al metadata (100,0% matrix→metadata); 1.178.694/1.861.334 = 63,3252% dels labels al metadata són a la matriu. Els labels extres del metadata queden fora de la unitat d'expressió seleccionada, no són imputats; aquesta direcció d'unió va ser corregida a l'script abans de l'agregació.

La mateixa comprovació directa va ser feta per al GMT corrent [REACTOME_COMPLEMENT_CASCADE](https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/REACTOME_COMPLEMENT_CASCADE.html): HTTP 200, 891 bytes, 115 membres i identitat exacta a la còpia prèviament obtinguda. SHA-256 del GMT corrent: `09896e576661cb1e4cff37c83c5f6cbc0c9c1f068000783f3239102e8163ad24`. La URL anterior és la pàgina de download individual del MSigDB; la seva llicència CC BY 4.0 és vinculada a la pàgina del conjunt i als termes generals citats anteriorment.

Al workbook CPS públic, `CPS_Local` MTG és continu, no una categoria ordinal d'estadi per dicotomitzar: N=84, sense missing, mínim 0,020016, mediana 0,522918, màxim 0,808893. El top 5 per rank és només una verificació de retenció al roster i no una anàlisi de subgrup.


## Incertesa de la puntuació cognitiva (30/09/2026)

El portal oficial [SEA-AD Data](https://brain-map.org/consortia/sea-ad/our-data) llista el full de càlcul públic de puntuacions cognitives harmonitzades (`20241213`) i informa que memòria, funció executiva, llenguatge i visuoespacial van ser co-calibrats entre ACT, ADNI, ROS, MAP i PITT. L'article obert de mètode de cocalibració ([Mukherjee et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9898463/)) descriu extreure, en cada visita, factor-puntuacions individuals i els seus errors estàndard corresponents. El full de càlcul observat té 639 línies; `MEM_E_SE` és finit/positiu en totes les 629 línies amb `MEM_E` observat (mínim 0,134; mediana 0,427; màxim 0,606), i absent en les mateixes 10 línies sense puntuació. La pàgina del portal no porta diccionari específic per a la columna individual; per això, el seu quadrat serà utilitzat només com a variància de mesura coneguda en una sensibilitat, sumada a una variància residual estimada, i comparat al model primari no ponderat. Cap arxiu controlat/Synapse va ser accedit.


## Auditoria de camps proteics públics (30/09/2026)

A més de la llista oficial de stains al portal, es va fer una escombrada de noms/strings als workbooks públics `MTG_Luminex_amyloid_tau.xlsx` (1 pestanya) i `quantitative_neuropathology_20260630.xlsx` (13 pestanyes). No es van trobar camps/strings anomenats `C1q`, `C3` o `complement`; cap mesura individual va ser utilitzada en model. Això no és evidència d'absència biològica, però confirma que aquests objectes públics no proporcionen un resultat proteic C1q/C3 compatible per a triangulació. Les dades MERFISH/Xenium públiques són transcriptòmiques; cap arxiu espacial va ser baixat/analitzat.


## Reconciliació taxonòmica i unitat MERFISH (2026-09-30)

A la taula pública `cluster_annotation_term.csv` de la taxonomia 20260711, el terme de subclasse `CS20260630_SCLA_010` és `L2/3 IT`, amb pare `Neuronal: Glutamatergic`. Es van identificar 11 termes de supertipus el `parent_term_name` dels quals és exactament `L2/3 IT`; l'script nou selecciona aquests termes literalment i exclusivament. Així, la subclasse exacta és identificable en aquesta taxonomia, tot i que la signatura immune continua composta Micro-PVM.

Correcció de recompte de l'objecte MERFISH MTG: **1.887.729 observacions cel·lulars** a l'AnnData inspeccionat; `Number of spots` és el recompte de transcrits per cèl·lula. Aquest nombre de cèl·lules no és N inferencial i les metadades espacials encara no proporcionen una validació conclosa del contrast L2/3 IT.
