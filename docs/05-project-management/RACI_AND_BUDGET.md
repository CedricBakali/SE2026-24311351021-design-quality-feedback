# RACI and Budget Baseline

## 1. Role definitions

Roles below are proposed planning responsibilities, not evidence of named or appointed personnel. A single student may perform several delivery roles; approval independence should be preserved where feasible.

| Code | Role |
|---|---|
| SP | Sponsor / supervisor / accountable project owner |
| PM | Project manager and requirements analyst |
| DEV | Developer / implementer |
| QA | Independent quality and evaluation reviewer |
| EXP | Design-domain expert(s), only if approved/available |
| UR | Ordinary-user representative(s), only if approved/available |
| OPS | Operations/security/privacy reviewer, if assigned |

`R` = responsible for doing; `A` = accountable for the decision (one per row); `C` = consulted; `I` = informed. `—` = no routine assignment. Assignments require confirmation before execution.

## 2. RACI matrix

| Activity / decision | SP | PM | DEV | QA | EXP | UR | OPS |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Approve charter, scope, budget ceiling | A | R | I | C | I | I | C |
| Maintain requirements, WBS, risks, status | C | A/R | C | C | I | I | I |
| Approve evaluation protocol and data gate | A | R | I | C | C | C | C |
| Design authorized technical increments | I | A | R | C | C | C | C |
| Implement and test approved changes | I | C | A/R | C | I | I | C |
| Execute automated/integration verification | I | C | R | A | — | — | C |
| Review expert-rating results | A | C | I | R | R | — | I |
| Review fairness/usability evidence | A | R | I | R | C | C | C |
| Security/privacy review | A | C | R | C | — | — | R |
| Approve release/acceptance and handover | A | R | C | C | C | C | C |
| Approve change to scope/schedule/budget | A | R | C | C | I | I | C |

## 3. Assumption-based budget

All values are **planning estimates in MWK**, not quotes, commitments, available funding, invoices, or actual spend. The ceiling includes a separately controlled reserve. Estimates require review against local rates, institutional policy, participant honoraria rules, procurement, and tax/treatment requirements before approval.

| Cost category | Planning basis (assumption) | Estimated amount (MWK) |
|---|---|---:|
| Labour | 605 planned person-hours × assumed blended MWK 8,000/hour | 4,840,000 |
| Expert-review allowance | Provisional provision for approved design-rating/review participation | 1,200,000 |
| User research/UAT | Provisional support for approved ordinary-user review | 550,000 |
| Hosting, compute, and test resources | Limited environment and test resource allowance | 450,000 |
| Security/accessibility specialist review | Provisional independent review allowance | 450,000 |
| Data, transport, and connectivity | Provisional study/logistics allowance | 250,000 |
| Release and documentation | Provisional reproducibility/handover production costs | 260,000 |
| **Estimated cost baseline (BAC)** | Sum of planned cost categories | **8,000,000** |
| Management reserve | Separately controlled; release only with sponsor approval | **500,000** |
| **Maximum planning ceiling** | BAC + management reserve; not a spending authorization | **8,500,000** |

No contingency is silently included in actual cost. Use reserve only for approved, in-scope, evidenced risks; update the cost baseline and EVM records through change control. If quotes or actual rates exceed the ceiling, reduce/re-sequence scope or seek explicit re-authorization—do not imply that the ceiling has been met by an assumed estimate.

## 4. Net present value (NPV) scenario

NPV is included as a transparent illustrative scenario, not as a substantiated business case. Assume:

- discount rate `r = 20%` per year;
- initial time-zero project outflow equals the **MWK 8,000,000 planned BAC** (assumed; no actual outflow is asserted);
- **MWK 3,500,000 net benefit** occurs at each year-end for three years, solely as a sensitivity assumption; no revenue, avoided labour, or adoption evidence supports this value;
- management reserve of MWK 500,000 is unused and excluded from base-case initial cash outflow; if fully spent, initial outflow is MWK 8,500,000;
- no terminal value, inflation, tax, residual value, or additional operating cost is modeled; benefits are net of assumed ongoing cost by definition.

Amounts below are in MWK millions:

| Time | Assumed net cash flow | Discount factor at 20% | Present value |
|---|---:|---:|---:|
| 0 | -8.000 | 1.000000 | -8.000 |
| Year 1 | +3.500 | 1 / 1.20 = 0.833333 | +2.917 |
| Year 2 | +3.500 | 1 / 1.20² = 0.694444 | +2.431 |
| Year 3 | +3.500 | 1 / 1.20³ = 0.578704 | +2.025 |
| **NPV** |  |  | **-0.627** |

Calculation: `NPV = -8.000 + 3.500/1.20 + 3.500/1.20² + 3.500/1.20³ = -0.627 MWK million` (approximately **-MWK 627,000**). If the entire reserve is spent at time zero with benefits unchanged, the illustrative NPV becomes about **-MWK 1.127 million**. The negative base-case result means the stated assumed benefits do not recover the modeled investment at 20%; actual investment decisions require evidence-based cash flows and timing.

