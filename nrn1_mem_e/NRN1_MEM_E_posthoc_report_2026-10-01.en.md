This is an **exploratory post-hoc analysis**, not confirmatory and **not a replication of protein NRN1**. In the single frozen primary test, the interaction between donor-standardised NRN1 and lag to death was β = **−0.01007 MEM_E/year per 1 SD of NRN1** (95% per-donor bootstrap percentile CI: **−0.02008 to −0.00117**; nominal two-sided p = **0.032**). The model included **80 donors and 629 visits**.

### Gate and sample

The aggregate gate passed without altering the v15 population. In the public processed object `MTG-10X-log2` (release 2026-06-30), the NRN1 symbol was present in a single column; the literal taxonomy `Neuronal: Glutamatergic` mapped **647,339 cells/nuclei** in **84 donors**, and all 84 met the already existing rule of at least 20 nuclei. NRN1 had a non-zero value in **84/84** eligible donors and in **373,804** cells; zeros were kept as values, not treated as missing. Expression was the mean of log2 `X` across all target cells per donor, including zeros, followed by a sample z-score across the 80 donors in the analysis, without weighting by visits.

The harmonised cognitive spreadsheet (release 2024-12-13) had **639 visits and 81 donors**. No ID, visit or visit age was missing; there were **10/639 missing MEM_E** and **10/639 missing MEM_E_SE**. There were no invalid or duplicate keys; all **639/639** rows joined to age at death and terminal MTG CPS, with no negative lag. Under the v15 complete unweighted mask, **629 visits in 80 donors** remained; each donor contributed 3 to 14 visits (median 7). The join to expression retained **80/80 donors and 629/629 visits** — no visit or donor was lost.

Lag `Age at Death − age_vis` ranged from **0 to 27 years**, with median **10 years**; centring at **3 years** was kept by specification, it is not the observed median. The extended fixed design had rank **6/6** and condition number **19.72**. Sources/release: [public SEA-AD data](https://brain-map.org/consortia/sea-ad/our-data), cell metadata/taxonomy 2026-07-11, terminal MTG CPS 2026-05-01.

### Model and estimate

Only the v15 Gaussian REML random-donor-intercept model was fitted, extended by the NRN1 terms; terminal CPS and CPS×lag were kept:

```text
MEM_E ~ lag_c3 + CPS_Local_z + NRN1_z
       + lag_c3:CPS_Local_z + lag_c3:NRN1_z
       + (1 | Donor ID)
```

`lag_c3 = lag − 3`; CPS and NRN1 were standardised once per complete donor, without weighting by visit count. As in v15, age at visit enters only in the lag calculation; no separate terms for age, sex or PMI were added. The single primary inference is `lag_c3:NRN1_z`: for each 1 SD higher mean per-donor NRN1, the association of MEM_E with lag (years before death) was **0.01007 units/year more negative**, conditional on terminal CPS and its interaction with lag. This describes association, not causal change.

The model converged by profiled REML with L-BFGS-B. The planned bootstrap was per donor, with 500 replicates and seed 20260930; **499/500** converged. The 95% CI is percentile. p = 0.032 uses exactly the two-sided bootstrap sign rule documented in v15, so it is **nominal and exploratory**, not a confirmatory test calibrated under the null hypothesis. There was no scan or correction for multiple testing: only the coefficient previously designated as primary was run.

### Limitations

The result is post-hoc, from a single cohort and public processed data; it does not confirm a hypothesis or replicate protein NRN1 evidence. NRN1 and CPS are terminal measures, while MEM_E is followed at earlier visits; that temporal difference and the observational design do not support causality, proven individual resilience or clinical benefit. The 10 visits without MEM_E were excluded by the already defined complete mask; the missingness mechanism was not assessed and MAR is not presumed. MEM_E_SE was not used, since the primary v15 analysis is unweighted.

The specification does not adjust separately for age, sex, PMI or cohort, as in v15; residual confounding, cohort heterogeneity, cell composition and sample selection limit interpretation and transport. The model keeps a random intercept (without promoting an alternative random-effects structure). The p is nominal and based on the bootstrap sign rule inherited from v15; the evidence should be read as an exploratory finding, not as independent validation.

### Files

- Frozen protocol: `/workspace/seaad_nr_nrn1_gate/NRN1_MEM_E_posthoc_protocol_v1_2026-10-01.md`
- Registered SHA-256: `/workspace/seaad_nr_nrn1_gate/NRN1_MEM_E_posthoc_protocol_v1_2026-10-01.sha256`
- Aggregate gate code: `/workspace/seaad_nr_nrn1_gate/run_nrn1_mem_e_gate.py`
- Aggregate gate output: `/workspace/seaad_nr_nrn1_gate/nrn1_mem_e_gate_summary.json`
- Single primary model code: `/workspace/seaad_nr_nrn1_gate/run_nrn1_mem_e_primary.py`
- Aggregate model result: `/workspace/seaad_nr_nrn1_gate/nrn1_mem_e_primary_summary.json`
- Aggregate table of the primary coefficient: `/workspace/seaad_nr_nrn1_gate/nrn1_mem_e_primary_estimate.csv`

Protocol SHA-256 hash: `24031b56ccd50b65ede07d76a86737571d260d98d6b027d83bf6d1fdb96abab0`.
