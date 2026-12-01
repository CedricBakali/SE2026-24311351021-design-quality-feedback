# DesignScore Project Management Plan

## 1. Purpose and status

This is a **proposed forward-looking management baseline**, not a record of completed work. It plans a bounded completion and evidence programme for DesignScore from the inspected `v0.7-asbuilt` documentation baseline. It does not re-plan or claim the hours, costs, approvals, tests, participant sessions, or milestones behind the existing application.

The Git history provides a dated sequence of incremental features through commit `411b27c` (29 November 2026). It is evidence of repository changes only—not a time sheet or proof of acceptance. The historical preserved output records 286 passed in 324.44 seconds; its exit code and separate failed/skipped counts were not preserved. The full verbose output for the latest run lists all 295 tests as passed and ends with the 377.78-second summary; the launching shell separately recorded exit code 0. A cleanup `PermissionError` followed both summaries and was not a test failure. Claims of 218.85, 258.04, 222.95 and 322.55 seconds have no preserved output and are not reported as verified. Coverage, expert agreement, transformation consistency, cultural fairness, and production readiness are not established. Treat all future dates, durations, rates, effort, budget, benefits, and targets in this document set as **planning assumptions** until approved and measured.

## 2. Project definition

| Item | Planning baseline |
|---|---|
| Project | DesignScore (GDQA), an AI-assisted graphic-design quality assessment and feedback system |
| Approved aim | Support digital creative skills among ordinary users in Malawi by helping them understand the quality and intended-use suitability of completed digital designs |
| Product baseline | Existing Flask application with eight CV principle assessments, optional CLIP and NIMA opinions, combined score, user feedback, suitability guidance, history, reports, and administrator functions |
| Proposed project outcome | Maintain the working baseline, close prioritized requirements and verification gaps where approved and feasible, and produce traceable, honest evidence and handover documentation |
| Planning horizon | 9 working weeks (45 assumed working days), with a 42.3-workday PERT/CPM expected critical path |
| Cost limit | MWK 8,500,000 maximum planning ceiling, including a separately controlled MWK 500,000 reserve |
| Delivery method | Short, reviewable increments with explicit evidence gates; risk-focused review for model validity, privacy, security, and fairness |

The workflow is conditional: expert ratings, user evaluation, or any collection of personal/design data must not start until authorization, consent, sampling, retention, and access controls are confirmed. If those prerequisites cannot be satisfied, record the study as blocked/not performed and report the gap; do not fabricate results.

## 3. Scope and boundaries

### In scope

- Keep a controlled requirements, design, test, risk, and change trace for the existing application.
- Define and, subject to approval, perform targeted functional, integration, security/reliability, accessibility/usability, and regression verification.
- Plan expert-rating, image-transformation consistency, and Malawian-design fairness evaluations as separate studies with protocols and explicit gates.
- Prioritize limited refinements against the existing design and requirements evidence; do not equate proposed designs with implemented features.
- Record actual results only when evidence is produced; distinguish not measured, blocked, partial, and passed.
- Prepare an auditable completion and handover package.

### Out of scope unless separately authorized

- Recreating the complete application or attributing historical development effort/cost.
- Claiming scientific validation, fairness, accessibility, performance, or production readiness without corresponding results.
- Promising that a model meets expert-agreement thresholds before the specified study is completed.
- Collecting identifiable participant information, ratings, or images without approved governance and consent.
- Implementing a VLM, lecturer override, region-highlighting, or other proposed feature merely because it appears in design documents.
- Any production deployment, external service, or new system integration not approved through change control.

## 4. Deliverables and acceptance

The work breakdown structure (WBS), function-point/effort estimate, CPM/PERT model, schedule, RACI/budget, and EVM control plan are maintained in this directory.

| Deliverable | Acceptance evidence |
|---|---|
| Requirements and scope baseline | Approved scope, traceability to SRS/RTM, explicit exclusions and unresolved assumptions |
| Study protocols and gates | Sampling, measures, analysis, data handling, consent/approval prerequisites, and stop conditions documented before any study |
| Incremental refinements (only if approved) | Reviewed change, relevant tests, integration result, and updated traceability; no unrelated source changes |
| Verification/evaluation record | Actual command, date, environment, outcomes, exclusions, and limitations; no imputed results |
| Completion/handover package | Consistent as-built status, open risks, maintenance notes, and supervisor/owner decision recorded |

The application baseline is not accepted as scientifically accurate by passing software tests. Any stated performance or model criterion must use its own pre-agreed protocol and measured evidence.

## 5. Governance and controls

- **Accountable sponsor/assessor:** supervisor or project owner; approves scope, gates, budget, and acceptance.
- **Project manager/analyst:** maintains baseline, WBS, schedule, risks, change log, decisions, and status.
- **Developer:** implements only authorized, traceable increments and maintains focused tests.
- **QA/evaluation lead:** independently checks evidence quality, test scope, and reporting limitations.
- **Data/research gate:** authorized supervisor/ethics authority approves any participant or design-data study before recruitment or collection.

These are role assignments, not evidence that separate people are currently engaged. One person may hold more than one role where the assessor accepts the independence trade-off; approval and evaluation should be reviewed independently when feasible.

Use the repository documents as requirements and design inputs: [SRS](../02-requirements/SOFTWARE_REQUIREMENTS_SPECIFICATION.md), [RTM](../02-requirements/REQUIREMENTS_TRACEABILITY_MATRIX.md), [system design](../03-design/SYSTEM_DESIGN_DOCUMENT.md), [baseline metrics](../00-baseline/BASELINE_METRICS.md), [gap analysis](../00-baseline/SIGNATURE_CHALLENGE_GAP_ANALYSIS.md), [process reconstruction](../01-process/PROCESS_MODEL_RECONSTRUCTION.md), and the [as-built audit](../../documentation/AS_BUILT_SYSTEM_AUDIT.md).

## 6. Schedule, effort, and financial baseline

- The schedule is a relative, nine-week planning window, not a calendar commitment. Start date and non-working days are not evidenced and remain to be agreed.
- The CPM/PERT estimate is 42.3 working days on the expected critical path. The balance of the 45-day window is a small schedule allowance, not a promised contingency or completed milestone.
- IFPUG size and whole-system equivalent effort are indicative assumptions; they are not historical hours and are not the effort required for the forward-looking verification work alone.
- The forward-looking effort point estimate is 605 person-hours (planning estimate; see the estimation document). It is not a time sheet or evidence of work performed.
- The cost baseline is MWK 8,000,000 planned estimate plus MWK 500,000 management reserve, capped at MWK 8,500,000. None of these amounts represents spend, an approved quote, or available funding.
- The illustrative NPV uses 20% and explicitly assumed future net benefits; it is not a forecast supported by observed revenue or savings.

## 7. Quality, risk, and change

Use the existing test plan and register as starting evidence, not proof that every requirement has passed. For every change: identify affected FR/NFR, design component, test, security/privacy implications, reviewer, acceptance evidence, and rollback or containment plan. Keep existing defects and baseline caveats distinct from new findings.

Priority risks include unvalidated AI agreement, absent fairness and transformation results, participant/data governance, incomplete upload content validation and cleanup, deployment controls not verified, and effort/schedule uncertainty. The detailed schedule and gate dependencies are in [CPM/PERT](CPM_PERT_ANALYSIS.md) and [Gantt/schedule](GANTT_AND_SCHEDULE.md); status is controlled under [EVM](EARNED_VALUE_MANAGEMENT.md).

Any change to scope, acceptance criteria, dates, cost ceiling, study protocol, or technical baseline must be logged with rationale, impact, author, approver, and decision date before it is treated as approved. Do not silently convert an assumption into an actual result.

## 8. Reporting and records

Use a weekly status cadence as a planning assumption: scope/change decisions, next work, risks/issues, quality evidence, planned-value baseline, actual cost only when supported by records, and explicit blockers. Preserve dated test output and approval records through the normal project repository process. No milestone is marked complete in this plan.

## 9. Document set

| Document | Purpose |
|---|---|
| [WBS](WORK_BREAKDOWN_STRUCTURE.md) | Deliverable-oriented work packages and boundaries |
| [Function-point and effort estimate](FUNCTION_POINT_AND_EFFORT_ESTIMATION.md) | Assumed IFPUG sizing, conversions, and uncertainty |
| [CPM/PERT](CPM_PERT_ANALYSIS.md) | Logic network, expected durations, critical path, and float |
| [Gantt/schedule](GANTT_AND_SCHEDULE.md) | Relative 9-week activity baseline |
| [RACI and budget](RACI_AND_BUDGET.md) | Proposed role accountability and MWK ceiling |
| [EVM](EARNED_VALUE_MANAGEMENT.md) | Planned-value control and rules for future actuals |

