# Gantt and Schedule Baseline

## 1. Relative schedule

This is a **proposed** relative schedule derived from the [CPM/PERT analysis](CPM_PERT_ANALYSIS.md). No start date, holiday calendar, approved staffing plan, or historical milestone completion evidence was supplied. Week 1 is therefore a planning label only. Each week represents five assumed working days; activities may overlap only where the dependency network allows.

| Activity | WBS | Planned relative window | Dependency / gate |
|---|---|---|---|
| A. Initiation and baseline confirmation | 1.1 | Week 1 | Start |
| B. Scope, requirements trace, acceptance | 2.1 | Week 1 | A |
| C. Evaluation protocols and governance gate | 2.2 | Week 2 | B |
| D. Design/prioritization and verification approach | 3.1–3.3 | Week 2 | B |
| E. Upload-handling refinement, if approved | 4.1 | Weeks 3–4 | D |
| F. Feedback/localization refinement, if approved | 4.2 | Weeks 3–4 | D |
| G. Evaluation harness/reproducibility | 4.3 | Weeks 3–4 | D |
| H. Expert-rating study, if approved | 5.1 | Weeks 4–6 | C, F, G |
| I. Transformation consistency evaluation | 5.2 | Weeks 4–5 | G |
| J. Fairness evaluation, if approved | 5.3 | Weeks 4–5 | C, G |
| K. Security/reliability verification | 5.4 | Weeks 4–5 | E, G |
| L. Usability/accessibility review, if approved | 5.5 | Weeks 4–5 | E, F |
| M. Integrated regression and evidence review | 6.1 | Weeks 6–7 | H, I, J, K, L |
| N. Findings/remediation/retest | 6.2 | Weeks 7–8 | M |
| O. Acceptance and handover | 6.3 | Weeks 8–9 | N |

## 2. Gantt view

`X` marks an estimated activity window only; it is not a status indicator. `*` identifies an approval-gated activity. Week buckets are approximate renderings of the expected-day CPM network, not a replacement for its dependency and float calculations.

| Activity | W1 | W2 | W3 | W4 | W5 | W6 | W7 | W8 | W9 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| A Initiation | X |  |  |  |  |  |  |  |  |
| B Scope and acceptance | X |  |  |  |  |  |  |  |  |
| C Protocols/governance* |  | X |  |  |  |  |  |  |  |
| D Design/verification plan |  | X |  |  |  |  |  |  |  |
| E Upload refinement* |  |  | X | X |  |  |  |  |  |
| F Feedback refinement* |  |  | X | X |  |  |  |  |  |
| G Evaluation harness |  |  | X | X |  |  |  |  |  |
| H Expert-rating study* |  |  |  | X | X | X |  |  |  |
| I Consistency evaluation |  |  |  | X | X |  |  |  |  |
| J Fairness evaluation* |  |  |  | X | X |  |  |  |  |
| K Security/reliability |  |  |  | X | X |  |  |  |  |
| L Usability/accessibility* |  |  |  | X | X |  |  |  |  |
| M Integrated regression |  |  |  |  |  | X | X |  |  |
| N Remediation/retest |  |  |  |  |  |  | X | X |  |
| O Acceptance/handover |  |  |  |  |  |  |  | X | X |

## 3. Schedule controls

- Expected critical-path duration: **42.33 working days**; planning window: **45 working days**. The difference is only an estimated schedule allowance and must not be represented as earned or completed time.
- The critical path and float are listed in the [CPM/PERT document](CPM_PERT_ANALYSIS.md). Week boxes are intentionally coarse; they do not supersede float.
- Activities involving human participants or Malawian design samples remain **not scheduled for execution until approval and access prerequisites are satisfied**. If approval takes longer, revise the forecast rather than compressing consent or evaluation.
- Review dependencies and availability before committing to parallel work. The plan's overlap does not establish that people or tools are available.
- Baseline changes require an approved change record. Report forecast changes separately from actual completion, and never backdate a milestone.

