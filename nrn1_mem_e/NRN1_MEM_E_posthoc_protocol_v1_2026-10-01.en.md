# Protocol v1.0 — NRN1 and longitudinal MEM_E trajectory in SEA-AD

**Frozen in UTC:** 2026-10-01T00:36:26Z  
**Classification:** exploratory post-hoc; not confirmatory; not a replication of protein NRN1.  
**Scope decision:** message from Sofia, id `4b3b76ce8371bbab8d5a3748`, 2026-10-01; literal transcription supplied in this session.  
**Base specification:** `/workspace/nota_cognicao_patologia_terminal_MicroPVM_2026-09-30_v15.md`, SHA-256 `e18ffce3f76d9db3422673a46080b5eab4728333a1f172f31ccfdc31b38ce7c1`.

## Scope and sources

A single literal cell target only: MTG `Neuronal: Glutamatergic`; one gene, `NRN1`; one longitudinal outcome, `MEM_E`. Use only the already existing public/processed SEA-AD objects: `MTG-10X-log2` (release 2026-06-30), cell metadata/taxonomy 2026-07-11, harmonised cognitive workbook 2024-12-13, donor metadata 2024-07-24 and terminal MTG CPS (Travaglini 2026, workbook 2026-05-01). Do not access or download raw/controlled data; do not use paid tools; do not expose individual rows or identifiers.

## Construction and mask

Apply the already existing cell-coverage rule, ≥20 nuclei per donor in the target class, with no additional filter by NRN1 detection. Aggregate processed NRN1 expression by the mean of log2 `X` across all eligible donor glutamatergic cells/nuclei, including zeros stored implicitly as zero; zero is a value, not missing data. Standardise that mean across eligible donors in the analytical sample, with sample mean and standard deviation (ddof=1), without weighting by number of visits.

Keep exactly the v15 complete-visits unweighted mask: valid and unique donor×visit key (duplicates would only be consolidated by the pre-existing rule if compatible in age), observed `MEM_E`, age at death/visit and MTG `CPS_Local`, and non-negative lag. `lag = Age at Death − age_vis`, in years; keep all eligible visits, with no time window or post-hoc selection. `MEM_E_SE` does not enter the primary unweighted v15 model. `CPS_Local` is standardised across unique complete donors, without weighting by visit count. Do not add covariates: in v15, age at visit only defines the lag; no separate terms for age, sex or PMI enter.

## Model and inference

v15 uses Gaussian REML with a random donor intercept and `lag_c3 = lag − 3`. Estimate a single extension, with no other models or sensitivity analyses:

```text
MEM_E ~ lag_c3 + CPS_Local_z + NRN1_z
       + lag_c3:CPS_Local_z + lag_c3:NRN1_z
       + (1 | Donor ID)
```

Keep the v15 CPS×lag term. The single primary coefficient is `lag_c3:NRN1_z`, in units of MEM_E per year and per 1 SD of NRN1. Require at the gate at least 50 complete donors (the v15 threshold), non-zero variance of NRN1_z and full rank of the extended fixed matrix; failure on any criterion ends without fitting/inference, without changing population or specification.

For the single primary coefficient, use the v15 per-donor percentile bootstrap: 500 replicates, seed 20260930, resample donors with replacement and keep together all visits of each draw; never resample visits in isolation. Report the 95% percentile CI (2.5–97.5%) and the two-sided p by the bootstrap sign rule implemented in v15; report only if ≥200 replicates and ≥80% converge. No correction for multiple testing, since there is a single primary test; the p is nominal and exploratory.

## Gate and interpretation

Before fitting, check in aggregate the presence of the NRN1 score, cell counts under the already existing rule, the donor×expression×complete MEM_E visits×CPS join, missingness, final donor/visit numbers, lag temporality, variance and design rank. Report each denominator; do not remove cases by a criterion invented after observing results. If the extension is not supported or the model does not converge under the fixed rule, stop and report the block. Even if estimable, the analysis is exploratory post-hoc, does not replicate protein NRN1 and is not confirmatory; it does not allow a causal claim, proof of resilience or clinical benefit.
