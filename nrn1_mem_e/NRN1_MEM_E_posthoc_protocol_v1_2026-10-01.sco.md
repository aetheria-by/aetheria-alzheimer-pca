# Protocol v1.0 — NRN1 an longitudinal MEM_E trajectory in SEA-AD

**Frozen in UTC:** 2026-10-01T00:36:26Z  
**Classification:** exploratory post-hoc; no confirmatory; no a replication o protein NRN1.  
**Scope decesion:** message frae Sofia, id `4b3b76ce8371bbab8d5a3748`, 2026-10-01; literal transcription supplied in this session.  
**Base specification:** `/workspace/nota_cognicao_patologia_terminal_MicroPVM_2026-09-30_v15.md`, SHA-256 `e18ffce3f76d9db3422673a46080b5eab4728333a1f172f31ccfdc31b38ce7c1`.

## Scope an soorces

Ae single literal cell target juist: MTG `Neuronal: Glutamatergic`; ae gene, `NRN1`; ae longitudinal ootcome, `MEM_E`. Uise juist the already existin public/processed SEA-AD objects: `MTG-10X-log2` (release 2026-06-30), cell metadata/taxonomy 2026-07-11, harmonised cognitive workbook 2024-12-13, donor metadata 2024-07-24 an terminal MTG CPS (Travaglini 2026, workbook 2026-05-01). Dinna access or doonload raw/controlled data; dinna uise paid tools; dinna expose individual rows or identifiers.

## Construction an mask

Apply the already existin cell-coverage rule, ≥20 nuclei per donor in the target class, wi nae additional filter bi NRN1 detection. Aggregate processed NRN1 expression bi the mean o log2 `X` athort aw eligible donor glutamatergic cells/nuclei, includin zeros stored implicitly as zero; zero is a value, no missin data. Standardise that mean athort eligible donors in the analytical sample, wi sample mean an standard deviation (ddof=1), wioot weightin bi nummer o visits.

Keep exactly the v15 complete-visits unweighted mask: valid an unique donor×visit key (duplicates wad juist be consolidatit bi the pre-existin rule gin compatible in age), observed `MEM_E`, age at death/visit an MTG `CPS_Local`, an non-negative lag. `lag = Age at Death − age_vis`, in years; keep aw eligible visits, wi nae time window or post-hoc selection. `MEM_E_SE` disna enter the primary unweighted v15 model. `CPS_Local` is standardised athort unique complete donors, wioot weightin bi visit coont. Dinna add covariates: in v15, age at visit juist defines the lag; nae sindry terms for age, sex or PMI enter.

## Model an inference

v15 uises Gaussian REML wi a random donor intercept an `lag_c3 = lag − 3`. Estimate ae single extension, wi nae ither models or sensitivity analyses:

```text
MEM_E ~ lag_c3 + CPS_Local_z + NRN1_z
       + lag_c3:CPS_Local_z + lag_c3:NRN1_z
       + (1 | Donor ID)
```

Keep the v15 CPS×lag term. The single primary coefficient is `lag_c3:NRN1_z`, in units o MEM_E per year an per 1 SD o NRN1. Require at the gate at least 50 complete donors (the v15 threshold), non-zero variance o NRN1_z an full rank o the extended fixed matrix; failure on ony criterion ends wioot fittin/inference, wioot chyngin population or specification.

For the single primary coefficient, uise the v15 per-donor percentile bootstrap: 500 replicates, seed 20260930, resample donors wi replacement an keep thegither aw visits o ilka draw; never resample visits in isolation. Report the 95% percentile CI (2.5–97.5%) an the twa-sided p bi the bootstrap sign rule implemented in v15; report juist gin ≥200 replicates an ≥80% converge. Nae correction for multiple testin, acause thare is ae single primary test; the p is nominal an exploratory.

## Gate an interpretation

Afore fittin, check in aggregate the presence o the NRN1 score, cell coonts unner the already existin rule, the donor×expression×complete MEM_E visits×CPS jyne, missingness, final donor/visit nummers, lag temporality, variance an design rank. Report ilka denominator; dinna remove cases bi a criterion invented efter observin results. Gin the extension isna supported or the model disna converge unner the fixed rule, stop an report the block. E'en gin estimable, the analysis is exploratory post-hoc, disna replicate protein NRN1 an isna confirmatory; it disna allou a causal claim, proof o resilience or clinical benefit.
