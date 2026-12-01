# DesignScore Work Breakdown Structure

## 1. Basis

This deliverable-oriented WBS decomposes the proposed forward-looking completion and evidence programme in the [Project Management Plan](PROJECT_MANAGEMENT_PLAN.md). It does not describe the historical implementation as future work and does not imply that any package has started or finished. Durations and effort are estimates; the study branches require prior approval.

## 2. WBS dictionary

| WBS | Work package | Included work / completion evidence | Exclusions / control |
|---|---|---|---|
| 1.0 | Governance and control | Confirm scope, baseline inputs, change/risk log, status cadence, and decisions | No retroactive timesheet or cost reconstruction |
| 1.1 | Initiation and baseline | Confirm owner, objectives, boundaries, and source evidence; baseline approved records | No new feature commitment |
| 1.2 | Project controls | Maintain WBS, schedule, budget, traceability, issues, and status | Record only supported actuals |
| 2.0 | Requirements and evaluation design | Reconcile existing SRS, RTM, gap analysis, design, and test evidence | Do not recast proposed requirements as built |
| 2.1 | Scope and acceptance | Prioritize requirements and define measurable acceptance, entry/exit criteria | No unapproved acceptance-threshold change |
| 2.2 | Study protocol and governance | Protocols for expert agreement, transformation consistency, fairness, and user review; consent/data gate | No recruitment or data collection before approval |
| 3.0 | Design and solution preparation | Review boundaries and define limited, traceable changes | Maintain modular-monolith baseline unless approved |
| 3.1 | Security/reliability design | Prioritize upload validation/cleanup and related controls; document risks and tests | No claim that proposed control is implemented |
| 3.2 | Feedback/UI design | Define actionable feedback evidence and region-localization acceptance if approved | Region highlighting is not evidenced in baseline |
| 3.3 | Evaluation harness | Specify inputs, transformations, scoring, and reproducible analysis records | Test scaffolding is not a study result |
| 4.0 | Authorized implementation increments | Implement only approved high-priority refinements with focused tests and reviews | Each increment requires change approval |
| 4.1 | Upload handling increment | If approved, address validated content handling, failure cleanup, and regression evidence | Do not overstate residual security assurance |
| 4.2 | Feedback increment | If approved, implement/test specific actionable and region-associated guidance | No unsupported accuracy claim |
| 4.3 | Verification support | Reproducible test/evaluation scripts or fixtures as authorized | No participant data embedded in source |
| 5.0 | Verification and evaluation | Execute approved test and study protocols; preserve raw evidence and limitations | Blocked studies remain blocked/not measured |
| 5.1 | Expert-agreement study | If approved: collect the specified expert/design ratings, calculate agreed statistic, report uncertainty | The baseline scaffold is not proof of completion |
| 5.2 | Transformation consistency | Compare original and transformed images using approved procedure and ±5% criterion | No assertion before results |
| 5.3 | Cultural fairness review | Assess agreed Malawian-design sample and document mitigation or limits | No representative sample is assumed to exist |
| 5.4 | Security/reliability checks | Run approved control and failure-path tests; document unresolved risks | No penetration testing beyond authorization |
| 5.5 | Usability/accessibility review | Review user comprehension and applicable accessibility criteria | No participant sessions assumed |
| 6.0 | Integration and acceptance | Regression, traceability reconciliation, evidence review, and owner decision | No acceptance inferred from test count |
| 6.1 | Integrated regression | Execute the approved focused test set; capture environment and result | Historical preserved output: 286 passed in 324.44 s; exit code not preserved. Latest full verbose output lists all 295 tests as passed and includes the 377.78 s summary; launching shell recorded exit code 0. The post-summary cleanup exception was not a test failure. Claims of 218.85, 258.04, 222.95 and 322.55 s are unpreserved and not reported as verified. |
| 6.2 | Findings/remediation | Prioritize findings, approve fixes, retest changed behavior | Preserve findings that cannot be closed |
| 6.3 | Handover and closure | Update as-built status, limitations, maintenance and decision record | Close only on actual approval |

## 3. Work-package control

Each package has one accountable owner in the [RACI](RACI_AND_BUDGET.md). Before execution, record a work-package brief with: package/WBS ID, linked FR/NFR and risk, expected artifact, owner/reviewer, prerequisites, estimate, acceptance test, data classification, and planned completion window. At review, attach the real evidence or record the blocker. A WBS label or planned date is not a progress claim.

## 4. CPM activity crosswalk

| CPM ID | WBS work represented |
|---|---|
| A | 1.1 |
| B | 2.1 |
| C | 2.2 |
| D | 3.1–3.3 design and acceptance |
| E | 4.1 |
| F | 4.2 |
| G | 4.3 |
| H | 5.1 |
| I | 5.2 |
| J | 5.3 |
| K | 5.4 |
| L | 5.5 |
| M | 6.1 |
| N | 6.2 |
| O | 6.3 |

This crosswalk enables work-package-to-schedule traceability. Package 1.2 controls are continuous and are not a separate CPM activity. Study execution in H, J, or L is conditional on approvals and feasible access to appropriate participants/design data.

## 5. Explicit 25-task leaf decomposition

The following task list is a planning aid, not a record of completed work.

| Task | Work package | Proposed completion evidence |
|---|---|---|
| T-01 Approve scope and baseline | 1.1 | Signed scope decision and source snapshot |
| T-02 Establish project controls | 1.2 | WBS, schedule, risk and change records |
| T-03 Reconcile FR/NFR traceability | 2.1 | Updated RTM and unresolved evidence list |
| T-04 Finalize acceptance entry/exit criteria | 2.1 | Approved measurable criteria |
| T-05 Prepare elicitation protocol | 2.2 | Consent and participant sampling plan |
| T-06 Prepare expert-rating protocol | 2.2 | 100-design and three-expert protocol |
| T-07 Prepare fairness protocol | 2.2 | Representative Malawian design sampling plan |
| T-08 Review upload security design | 3.1 | Approved content-validation and cleanup design |
| T-09 Review session/logout design | 3.1 | Approved cookie, CSRF and logout changes |
| T-10 Define feedback region acceptance | 3.2 | Testable observation-to-region criterion |
| T-11 Select characterization tests | 3.3 | Named existing tests and new regression set |
| T-12 Build evaluation harness | 3.3 | Reproducible transformation and human-rating input format |
| T-13 Implement approved upload refinement | 4.1 | Reviewed source, tests and migration notes |
| T-14 Implement approved feedback refinement | 4.2 | Reviewed source, tests and UI evidence |
| T-15 Implement approved test support | 4.3 | Reproducible fixture/script and evidence log |
| T-16 Execute expert-rating study | 5.1 | Raw ratings, exclusions and agreement report |
| T-17 Execute transformation consistency study | 5.2 | Original/transformed matrix and difference report |
| T-18 Execute Malawian fairness study | 5.3 | Dataset, method and fairness report |
| T-19 Execute security checks | 5.4 | Threat review and test evidence |
| T-20 Execute usability/accessibility review | 5.5 | UAT/SUS/contrast and keyboard evidence |
| T-21 Run integrated regression | 6.1 | Dated environment and test report |
| T-22 Triage findings | 6.2 | Reproducible defects and disposition list |
| T-23 Apply approved remediation | 6.2 | Reviewed fix and retest evidence |
| T-24 Perform technical review | 6.3 | IEEE 1028-style checklist and approval |
| T-25 Complete handover and closure | 6.3 | As-built status, maintenance notes and owner decision |

