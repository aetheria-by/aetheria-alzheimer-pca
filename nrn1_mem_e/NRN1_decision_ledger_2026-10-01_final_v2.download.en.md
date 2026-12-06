# Decision ledger — NRN1

Updated on 2026-10-01, 07:22 UTC. Aggregate record; no participant identifier or value.

## Focal cognitive model already run

**Status:** completed and audited; exploratory post-hoc analysis. Unit: donor for mean NRN1, random-intercept model with bootstrap; N=80 donors/629 visits. NRN1×lag estimate = −0.01007 MEM_E/year per SD of NRN1; 95% per-donor bootstrap percentile CI [−0.02008; −0.00117]; nominal two-sided sign p = 0.032; 499/500 replicates converged.

`lag = age at death − age at visit`; larger lag corresponds to an earlier visit. Assuming higher MEM_E represents better performance, β<0 indicates a more negative MEM_E slope against lag for higher NRN1, conditional on CPS and CPS×lag; it is not a direct effect of NRN1. When the axis is expressed in chronological time, the slope orientation changes; without planned contrasts on that scale, the sign alone neither confirms nor refutes protection or harm, nor describes the individual trajectory. The p is not calibrated under H0 and does not correct post-hoc selection of NRN1 after earlier results. Ten of 639 visits had missing MEM_E; mechanism not assessed. The fit does not include a random slope. The public per-donor metadata include fields on CAA, microinfarcts, atherosclerosis/arteriolosclerosis and LATE/Lewy categories; they are characterisation information, not continuous regional scores or clinical diagnoses, and no field entered the focal fit. Comprehensive control of copathologies must therefore not be claimed.

## Per-donor LOO of the cognitive model

**Status:** run FAIL and suspended. The audit identified that there is no auditable protocol/code of its own for the LOO; no result was produced. The file coverage of the base model does not authorise this extension. If reopened, it must be described as internal per-donor influence/stability, not external validation.

## Molecular OLS NRN1–GO Synaptic Signaling

**Documentary coverage:** PASS, conditional on excluding NRN1 from the fixed score, since NRN1 belongs to GOBP_SYNAPTIC_SIGNALING. The original list contains 850 genes; after removing NRN1, 828 are present/variable in the MTG glutamatergic group, totalling 827 measurable genes in the score without NRN1. The earlier broad score cannot be reused. Confirmed inputs: MTG-10X-log2 release 2026-06-30; taxonomy 2026-07-11; age/sex/PMI in donor metadata 2024-07-24; CPS workbook 2026-05-01. There are 84 eligible donors before any final join.

**Execution:** FAIL and suspended. There is no auditable fixed implementation to recalculate the 827-gene score and apply the covariates; no model was run, there are no coefficients and final N was not established. It is a distinct cross-sectional molecular estimand from the cognitive one; GO Synaptic Signaling does not enter NRN1×MEM_E or explain its interaction. The GO category is broad, not exclusive to synaptic structural proteins. Do not open new tests until there is an auditable protocol/implementation; if reopened, report donor unit, score without NRN1, covariates, final N, coefficient/CI/p and selection/multiplicity limits.

## Independent replication

**Status:** ROSMAP remains NO-GO under the current public-data scope; individual/controlled access requires IDU/DUA and institutional approval, and sample overlap was not verified. No independent validation was carried out.

## Update rule

Update only when there is aggregate output and a verifiable gate. Preserve v18 and the history; keep LOO and OLS as distinct analyses. Do not open new variants, genes or subtypes. Do not re-run models in this review role.

## Decision history

At 07:19 UTC, documentary coverage of the molecular OLS was classified PASS under the condition of excluding NRN1 from the score; at that stage execution and final N were still unconfirmed. At 07:22 UTC, the implementation review changed the state to execution FAIL/suspended: LOO without auditable protocol/code of its own and OLS without auditable fixed implementation for score/covariates. Nexo confirmed that no model was run in this round; no output or individual data was produced. This history does not alter the focal cognitive model already run/audited.
