# Quality Assurance Control Plan

## 1. Quality objectives

- Preserve traceability from requirements to implementation, tests and evidence.
- Detect defects close to the changed component.
- Prevent owner, privacy or role regressions.
- Keep model, fairness and performance claims within available evidence.
- Separate planned targets from measured outcomes.

## 2. Reviews and controls

| Control | Activity | Evidence | Frequency | Owner |
|---|---|---|---|---|
| Requirements review | Check completeness, ambiguity, status and traceability | Review record, updated RTM | Per milestone | QA lead |
| Source review | Inspect changed source against requirements and coding controls | Checklist/findings | Per change | Technical lead |
| Security review | Review auth, roles, uploads, paths, secrets and error handling | Threat/control checklist | Before release | Security reviewer |
| Test review | Verify case relevance, isolation, expected results and scope | Test register and run log | Per suite update | QA lead |
| Defect review | Validate reproducibility and disposition | Defect register | Weekly or after run | Technical lead |
| Risk review | Review exposure, triggers and treatment evidence | Risk register | Milestone/weekly | Project owner |
| Documentation review | Reconcile README, reports and source status | Review note | Before release | QA lead |

## 3. Entry and exit criteria

**Entry**
- Change or baseline scope is identified.
- Relevant requirements and source snapshot are available.
- Environment and test data are isolated and documented.

**Exit**
- Required tests executed against the intended revision.
- Findings dispositioned or approved exceptions recorded.
- Evidence filenames/revision/time are preserved.
- Risks and quality gates reviewed.

## 4. Inspection controls

- Use a dated technical-review checklist.
- Record reviewer, scope, finding severity, action and closure evidence.
- Source-inspected issues remain risks until reproduced or formal defect evidence exists.
- Do not close defects solely by code inspection; require retest evidence where practical.

## 5. Test controls

- Use existing test fixtures and temporary database/upload directories.
- Record pytest version, environment and command.
- Separate post-run cleanup exceptions from test pass/fail counts.
- Report actual collected, passed, failed, skipped and error counts.
- Execute line/branch coverage only through an approved coverage tool and preserve the report.

## 6. Model and AI controls

- Clearly label CLIP/NIMA as optional assessments, not ground truth.
- Preserve native scales and separate deterministic, CLIP and NIMA outputs.
- Do not use inference tests as validation of expert agreement.
- Treat unapproved human-rating, fairness and repeatability studies as open evidence gaps.

## 7. Configuration and change control

No code, test, config or database change is part of this risk-document package. Future implementation changes require:
- approved change record;
- requirement/design/test impact review;
- focused and relevant regression evidence;
- risk register update;
- source snapshot and evidence location.
