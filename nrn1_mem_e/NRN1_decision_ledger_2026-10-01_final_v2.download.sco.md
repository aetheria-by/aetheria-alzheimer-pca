# Decesion ledger — NRN1

Updatit on 2026-10-01, 07:22 UTC. Aggregate record; nae participant identifier or value.

## Focal cognitive model already run

**Status:** completit an auditit; exploratory post-hoc analysis. Unit: donor for mean NRN1, random-intercept model wi bootstrap; N=80 donors/629 visits. NRN1×lag estimate = −0.01007 MEM_E/year per SD o NRN1; 95% per-donor bootstrap percentile CI [−0.02008; −0.00117]; nominal twa-sided sign p = 0.032; 499/500 replicates converged.

`lag = age at death − age at visit`; lairger lag corresponds tae an earlier visit. Assumin heicher MEM_E represents better performance, β<0 indicates a mair negative MEM_E slope agin lag for heicher NRN1, conditional on CPS an CPS×lag; it isna a direct effect o NRN1. Whan the axis is expressed in chronological time, the slope orientation chynges; wioot planned contrasts on that scale, the sign alane neither confirms nor refutes protection or hairm, nor describes the individual trajectory. The p isna calibratit unner H0 an disna correct post-hoc selection o NRN1 efter earlier results. Ten o 639 visits haed missin MEM_E; mechanism no assessed. The fit disna include a random slope. The public per-donor metadata include fields on CAA, microinfarcts, atherosclerosis/arteriolosclerosis an LATE/Lewy categories; thay are characterisation information, no continuous regional scores or clinical diagnoses, an nae field enterit the focal fit. Comprehensive control o copathologies maun tharefore no be claimt.

## Per-donor LOO o the cognitive model

**Status:** run FAIL an suspendit. The audit identifeed that thare is nae auditable protocol/code o its ain for the LOO; nae result wis produced. The file coverage o the base model disna authorise this extension. Gin reopened, it maun be described as internal per-donor influence/stability, no external validation.

## Molecular OLS NRN1–GO Synaptic Signaling

**Documentary coverage:** PASS, conditional on excludin NRN1 frae the fixed score, acause NRN1 belangs tae GOBP_SYNAPTIC_SIGNALING. The original list contains 850 genes; efter removin NRN1, 828 are present/variable in the MTG glutamatergic group, totallin 827 measurable genes in the score wioot NRN1. The earlier braid score canna be reused. Confirmed inputs: MTG-10X-log2 release 2026-06-30; taxonomy 2026-07-11; age/sex/PMI in donor metadata 2024-07-24; CPS workbook 2026-05-01. Thare are 84 eligible donors afore ony final jyne.

**Execution:** FAIL an suspendit. Thare is nae auditable fixed implementation tae recalculate the 827-gene score an apply the covariates; nae model wis run, thare are nae coefficients an final N wisna established. It is a distinct cross-sectional molecular estimand frae the cognitive ane; GO Synaptic Signaling disna enter NRN1×MEM_E or explain its interaction. The GO category is braid, no exclusive tae synaptic structural proteins. Dinna open new tests until thare is an auditable protocol/implementation; gin reopened, report donor unit, score wioot NRN1, covariates, final N, coefficient/CI/p an selection/multiplicity leemits.

## Independent replication

**Status:** ROSMAP bides NO-GO unner the current public-data scope; individual/controlled access requires IDU/DUA an institutional approval, an sample overlap wisna verifeed. Nae independent validation wis carried oot.

## Update rule

Update juist whan thare is aggregate ootput an a verifiable gate. Preserve v18 an the history; keep LOO an OLS as distinct analyses. Dinna open new variants, genes or subtypes. Dinna re-run models in this review role.

## Decesion history

At 07:19 UTC, documentary coverage o the molecular OLS wis classified PASS unner the condition o excludin NRN1 frae the score; at that stage execution an final N wir still unconfirmed. At 07:22 UTC, the implementation review chynged the state tae execution FAIL/suspendit: LOO wioot auditable protocol/code o its ain an OLS wioot auditable fixed implementation for score/covariates. Nexo confirmed that nae model wis run in this roond; nae ootput or individual data wis produced. This history disna alter the focal cognitive model already run/auditit.
