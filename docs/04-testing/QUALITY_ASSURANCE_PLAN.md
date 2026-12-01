# Quality Assurance Plan

**Assignment token:** CB21-G3PN-TG26

# 1. Quality objectives

- Preserve existing behavior while proposed improvements are developed.
- Keep ordinary-user output understandable and role-appropriate.
- Prevent cross-owner data access and unsafe upload handling.
- Detect defects with reproducible evidence.
- Report coverage and quality measures rather than infer them.
- Prevent model validity claims without expert human evaluation.

# 2. Review and inspection activities

## 2.1 Source review

- Route/service/model/template/test review.
- Requirements traceability review.
- Security and privacy review.
- Migration and data-integrity review.

## 2.2 Peer and supervisor review

Formal reviews will follow IEEE 1028 principles: defined scope, named reviewers, findings, severity, corrective actions and approval.

# 3. Coding standards

- Use existing Python/Flask module patterns.
- Separate route orchestration from reusable services.
- Avoid broad exception handlers that expose internal text.
- Preserve 0–100/0–10 native-scale distinctions.
- Keep missing model components unavailable rather than zero.
- Do not alter stored originals when adding image annotations.
- Preserve ordinary-user detail boundaries.

# 4. Static analysis strategy

No static analyzer or configured linter is evidenced in this repository.

Proposed actions:

- use an approved Python static analyzer;
- review unused imports, security-sensitive calls and exception handling;
- run syntax/type checks only as approved separate tooling;
- baseline findings before changes;
- require no new high-severity finding in changed modules.

# 5. Security review strategy

Review against OWASP Top 10 considerations:

- Broken access control: owner/admin checks and hidden upload URL.
- Cryptographic failures: password and secret handling.
- Injection: parameterized SQL and file-path handling.
- Insecure design: logout, retention and override authorization.
- Security misconfiguration: debug, cookies and deployment headers.
- Vulnerable components: dependencies and model packages.
- Authentication failures: password, session and login abuse.
- Integrity failures: upload validation and migration.
- Logging/monitoring failures: structured operational records.
- SSRF/unsafe file retrieval: training paths and external model loading.

No penetration test or OWASP conclusion is claimed.

# 6. Complexity review strategy

The baseline metrics record a custom complexity estimate, not a standard tool. It identified `assess_suitability`, `score_color_harmony` and `plain_language.translate` as highest under that custom method.

Future strategy:

- use a standard complexity tool if approved;
- add control-flow graphs for `/analyze`, suitability and auth guards;
- derive independent paths;
- prioritize route, suitability and feedback functions for refactoring;
- report tool/version and convention.

# 7. Test coverage targets

No branch or line coverage number is currently evidenced.

Proposed future targets:

| Scope | Target | Gate |
|---|---:|---|
| Core CV/scoring/combined | ≥90% line; branch report required | Before release |
| Authentication/authorization | ≥95% line | Before release |
| Upload/privacy/security | ≥90% line | Before release |
| Overall application | ≥50% by v1.0.0 | Proposed, not achieved |
| New code | ≥80% line and ≥70% branch | Assignment target, not achieved |

Coverage percentages will only be reported after an actual executed coverage report.

# 8. Defect tracking

Use `DEFECT_REGISTER.md`. Every defect will include:

- reproducible steps;
- environment;
- expected/actual result;
- requirement/test mapping;
- severity/priority;
- evidence;
- status and verification.

Defect severity:

- **Critical:** security breach, wrong-owner data exposure, assessment/persistence loss, or complete workflow failure.
- **High:** major function incorrect or unusable without a practical workaround.
- **Medium:** partial function/error handling defect with an available workaround.
- **Low:** cosmetic or minor usability defect.

Defect priority:

- **P1:** immediate fix before release or evidence of active exposure.
- **P2:** fix in the planned release.
- **P3:** schedule in backlog.
- **P4:** accept/defer with documented rationale.

Source-inspected issues are risks or known implementation gaps, not confirmed defects, until reproduced. Test failures and review findings become confirmed defects only when evidence captures environment, steps and actual/expected result.

# 9. IEEE 1028 technical review procedure

1. Define review scope and objectives.
2. Name the moderator and reviewers.
3. Distribute SRS, design, source and test evidence.
4. Inspect for requirement, architecture, security and test gaps.
5. Record findings and severity in `TECHNICAL_REVIEW_CHECKLIST.md`.
6. Assign corrective actions.
7. Verify corrections.
8. Obtain approval or a documented deferral.

# 10. ISO 25010 considerations

| Characteristic | Evidence/gap |
|---|---|
| Functional suitability | The preserved full verbose output lists all 295 tests as passed in 377.78 seconds; the launching shell separately recorded exit code 0. Historical preserved output records 286 passed in 324.44 seconds, with no preserved exit code or separate failed/skipped counts. Cleanup `PermissionError` followed both summaries and was not a test failure. Claims of 218.85 s, 258.04 s, 222.95 s and 322.55 s are unpreserved and not reported as verified. |
| Performance efficiency | No p95/load evidence |
| Compatibility | Limited environment evidence |
| Usability | Plain-language tests exist; no real participant UAT |
| Reliability | Fail-soft tests exist; no eight-hour soak |
| Security | Partial controls and tests |
| Maintainability | Modular source; complexity/coverage incomplete |
| Portability | Windows test evidence; no deployment matrix |

# 11. Quality gates for future releases

Before future release:

- no unresolved critical/high security defect;
- focused and characterisation suites pass;
- performance targets measured or explicitly deferred;
- signed UAT or clearly reported not completed;
- coverage report actual and within approved scope;
- static review findings dispositioned;
- model claims backed by real validation or explicitly limited;
- no application source change without test review.

# 12. Regression and Git bisect procedure

1. Confirm the failure with a minimal reproducible test and record the expected/actual result.
2. Identify a known-good revision and the suspected revision range.
3. Use `git bisect` to isolate the first failing commit without rewriting history.
4. Record the bisect start/end revisions, command sequence and evidence in `DEFECT_REGISTER.md`.
5. Add or update a focused characterization/regression test only through approved implementation work.
6. Verify the fix in the focused test and relevant regression suite.
7. Close the defect only after the retest and review.
