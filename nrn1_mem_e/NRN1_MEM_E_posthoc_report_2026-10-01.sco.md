This is an **exploratory post-hoc analysis**, no confirmatory an **no a replication o protein NRN1**. In the single frozen primary test, the interaction atween donor-standardised NRN1 an lag tae death wis β = **−0.01007 MEM_E/year per 1 SD o NRN1** (95% per-donor bootstrap percentile CI: **−0.02008 tae −0.00117**; nominal twa-sided p = **0.032**). The model includit **80 donors an 629 visits**.

### Gate an sample

The aggregate gate passed wioot alterin the v15 population. In the public processed object `MTG-10X-log2` (release 2026-06-30), the NRN1 symbol wis present in a single column; the literal taxonomy `Neuronal: Glutamatergic` mapped **647,339 cells/nuclei** in **84 donors**, an aw 84 met the already existin rule o at least 20 nuclei. NRN1 haed a non-zero value in **84/84** eligible donors an in **373,804** cells; zeros wir keepit as values, no treatit as missin. Expression wis the mean o log2 `X` athort aw target cells per donor, includin zeros, follaed bi a sample z-score athort the 80 donors in the analysis, wioot weightin bi visits.

The harmonised cognitive spreadsheet (release 2024-12-13) haed **639 visits an 81 donors**. Nae ID, visit or visit age wis missin; thare wir **10/639 missin MEM_E** an **10/639 missin MEM_E_SE**. Thare wir nae invalid or duplicate keys; aw **639/639** rows jyned tae age at death an terminal MTG CPS, wi nae negative lag. Unner the v15 complete unweighted mask, **629 visits in 80 donors** bade; ilka donor contributit 3 tae 14 visits (median 7). The jyne tae expression retainit **80/80 donors an 629/629 visits** — nae visit or donor wis lost.

Lag `Age at Death − age_vis` ranged frae **0 tae 27 years**, wi median **10 years**; centrin at **3 years** wis keepit bi specification, it isna the observed median. The extended fixed design haed rank **6/6** an condition nummer **19.72**. Soorces/release: [public SEA-AD data](https://brain-map.org/consortia/sea-ad/our-data), cell metadata/taxonomy 2026-07-11, terminal MTG CPS 2026-05-01.

### Model an estimate

Juist the v15 Gaussian REML random-donor-intercept model wis fitted, extended bi the NRN1 terms; terminal CPS an CPS×lag wir keepit:

```text
MEM_E ~ lag_c3 + CPS_Local_z + NRN1_z
       + lag_c3:CPS_Local_z + lag_c3:NRN1_z
       + (1 | Donor ID)
```

`lag_c3 = lag − 3`; CPS an NRN1 wir standardised aince per complete donor, wioot weightin bi visit coont. As in v15, age at visit enters juist in the lag calculation; nae sindry terms for age, sex or PMI wir added. The single primary inference is `lag_c3:NRN1_z`: for ilka 1 SD heicher mean per-donor NRN1, the association o MEM_E wi lag (years afore death) wis **0.01007 units/year mair negative**, conditional on terminal CPS an its interaction wi lag. This describes association, no causal chynge.

The model converged bi profiled REML wi L-BFGS-B. The planned bootstrap wis per donor, wi 500 replicates an seed 20260930; **499/500** converged. The 95% CI is percentile. p = 0.032 uises exactly the twa-sided bootstrap sign rule documentit in v15, sae it is **nominal an exploratory**, no a confirmatory test calibratit unner the null hypothesis. Thare wis nae scan or correction for multiple testin: juist the coefficient previously designatit as primary wis run.

### Leemitations

The result is post-hoc, frae a single cohort an public processed data; it disna confirm a hypothesis or replicate protein NRN1 evidence. NRN1 an CPS are terminal meisures, while MEM_E is follaed at earlier visits; that temporal difference an the observational design dinna support causality, proven individual resilience or clinical benefit. The 10 visits wioot MEM_E wir excludit bi the already defined complete mask; the missingness mechanism wisna assessed an MAR isna presumed. MEM_E_SE wisna uised, acause the primary v15 analysis is unweighted.

The specification disna adjust separately for age, sex, PMI or cohort, as in v15; residual confoundin, cohort heterogeneity, cell composition an sample selection leemit interpretation an transport. The model keeps a random intercept (wioot promotin an alternative random-effects structure). The p is nominal an based on the bootstrap sign rule inheritit frae v15; the evidence shuid be read as an exploratory findin, no as independent validation.

### Files

- Frozen protocol: `/workspace/seaad_nr_nrn1_gate/NRN1_MEM_E_posthoc_protocol_v1_2026-10-01.md`
- Registered SHA-256: `/workspace/seaad_nr_nrn1_gate/NRN1_MEM_E_posthoc_protocol_v1_2026-10-01.sha256`
- Aggregate gate code: `/workspace/seaad_nr_nrn1_gate/run_nrn1_mem_e_gate.py`
- Aggregate gate ootput: `/workspace/seaad_nr_nrn1_gate/nrn1_mem_e_gate_summary.json`
- Single primary model code: `/workspace/seaad_nr_nrn1_gate/run_nrn1_mem_e_primary.py`
- Aggregate model result: `/workspace/seaad_nr_nrn1_gate/nrn1_mem_e_primary_summary.json`
- Aggregate table o the primary coefficient: `/workspace/seaad_nr_nrn1_gate/nrn1_mem_e_primary_estimate.csv`

Protocol SHA-256 hash: `24031b56ccd50b65ede07d76a86737571d260d98d6b027d83bf6d1fdb96abab0`.
