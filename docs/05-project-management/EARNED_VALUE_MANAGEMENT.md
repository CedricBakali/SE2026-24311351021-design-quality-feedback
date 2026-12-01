# Earned Value Management Plan

## 1. Purpose and measurement rules

This document defines how to monitor the proposed [schedule](GANTT_AND_SCHEDULE.md) and [budget](RACI_AND_BUDGET.md); it does not report project performance. No actual hours, spend, earned value, or milestone completion is available or asserted here.

Use the cost-loaded time-phased budget baseline (BAC) of **MWK 8,000,000**. The MWK 500,000 management reserve is outside BAC until an approved change transfers it into the performance measurement baseline. Currency is nominal MWK. Set a status date only when reporting actual evidence.

Definitions:

- **PV (Planned Value):** approved budgeted work scheduled by a status date.
- **EV (Earned Value):** approved budgeted value of scope objectively completed by that date.
- **AC (Actual Cost):** supported cost incurred for that completed/in-progress work, reconciled to source records.
- `SV = EV − PV`; `SPI = EV / PV`; `CV = EV − AC`; `CPI = EV / AC`.
- EAC/ETC/TCPI are forecasts and must state method, assumptions, and remaining scope. Ratios are undefined when denominator is zero or missing.

## 2. Planned-value time phasing

The phase allocations below are a provisional profile aligned to the relative schedule. They are planned values only; they are not payments, actual spend, nor evidence that a phase has occurred. Re-baseline only through approved change control.

| Relative period | Planned scope grouping | Incremental PV (MWK) | Cumulative PV (MWK) |
|---|---|---:|---:|
| Weeks 1–2 | Initiation, scope, protocols, design | 800,000 | 800,000 |
| Weeks 3–4 | Approved refinements and evaluation harness | 1,600,000 | 2,400,000 |
| Weeks 5–6 | Evaluation activities and review | 2,000,000 | 4,400,000 |
| Week 7 | Integrated regression and evidence review | 1,200,000 | 5,600,000 |
| Week 8 | Findings, approved remediation, and retest | 1,400,000 | 7,000,000 |
| Week 9 | Acceptance and handover | 1,000,000 | 8,000,000 |
| **Total / BAC** |  | **8,000,000** | **8,000,000** |

This is a proposed value distribution, not a confirmed staffing or procurement plan. If study gates are not approved, do not claim their PV as earned; reforecast and approve any baseline change.

## 3. Rules for earning value

Use objectively verifiable completion criteria and avoid subjective percent-complete estimates:

| Work type | EV recognition rule |
|---|---|
| Requirements, protocol, and design artifact | 0/100: earn assigned budget only after review/approval and required trace links are recorded |
| Code/test increment | 0/100 per approved increment after change review, focused tests, integration evidence, and documentation are complete |
| Evaluation or study | Earn only when the approved protocol is executed and the report includes data provenance, method, results, exclusions, and limitations; blocked/partial work earns no full package value |
| Integrated verification | Earn after the approved test set has an actual dated run record and findings are dispositioned |
| Handover | Earn after actual accountable acceptance and required handover records exist |
| Continuous project control | Use a pre-agreed apportioned-effort rule only if tasks and effort are independently recorded; otherwise exclude from EV until complete |

Do not treat passing a historical test run, creating a planned document, completing a source commit, or reaching a schedule date as earned value by itself.

## 4. Actuals and reporting

At each approved reporting date, maintain a controlled row per work package with: baseline budget/PV, measurable EV evidence, actual cost source and amount, actual labor record if available, schedule start/finish evidence, forecast, variance explanation, risk/blocker, and approver. Reconcile invoices/receipts and labor records; where no reliable actual cost exists, enter **not available** rather than zero. This project has no approved status-date actuals in this plan.

| Metric | Present status in this plan |
|---|---|
| BAC | MWK 8,000,000 estimated planning baseline |
| Management reserve | MWK 500,000, controlled outside BAC |
| PV | Only the provisional future time-phased baseline above |
| EV | Not assessed; no milestone completion is claimed |
| AC | Not provided; no spend or labor actual is asserted |
| SPI/CPI/SV/CV/EAC | Not calculable without dated EV and AC evidence |

## 5. Variance and forecast thresholds

As proposed control thresholds, investigate and escalate any schedule or cost variance greater than **10% of the relevant cumulative PV or EV**, any zero/negative trend in two consecutive actual reporting periods, any forecast breach of the MWK 8,500,000 ceiling, or any risk that invalidates a validation/consent gate. These are management assumptions, not assignment acceptance criteria. The sponsor decides corrective action, scope trade-offs, reforecasting, or re-baselining. Never change the baseline to conceal variance; retain the old version and approval record.

