# Technical Debt Assessment

This assessment distinguishes confirmed source limitations from proposed improvements and does not claim debt cost or code effort.

## 1. Confirmed debt and constraints

| ID | Debt/constraint | Evidence | Quality impact | Priority | Proposed action | Gate |
|---|---|---|---|---|---|---|
| TD-01 | Upload validation lacks independent content signatures | As-built audit | Security, integrity | High | Validate magic bytes/MIME and decode before final persistence | Before upload hardening release |
| TD-02 | Orphan uploads may remain after failed processing | Audit/source | Storage, privacy | High | Add transaction/lifecycle cleanup and reconciliation | Before production |
| TD-03 | Legacy DB constraints differ from fresh schema | Active database audit | Integrity | High | Back up, design migration and verify constraints | Before schema release |
| TD-04 | Admin training path lacks canonical post-join containment check | Audit/source | Security | High | Canonicalize and test out-of-root paths | Before training release |
| TD-05 | Logout GET and no login throttling/cookie policy | Audit/source | Security | High | POST logout, throttling and deployment cookie policy | Before production |
| TD-06 | Account deletion and file cleanup are not atomic | Audit/source | Integrity, privacy | High | Staged deletion, reconciliation and audit log | Before deletion hardening |
| TD-07 | Limited structured logging and broad exception handling | Audit/source | Reliability, security | Medium | Structured logs and sanitized user errors | Before operations |
| TD-08 | CV k-means randomness is not explicitly seeded | Audit/source | Repeatability | Medium | Approved repeatability decision and tests | Before consistency claim |
| TD-09 | High custom-estimate complexity functions | Baseline metrics | Maintainability | Medium | Characterise, review and refactor selectively | When touching code |
| TD-10 | README contradicts source/baseline | Audit | Traceability | Medium | Reconcile statements and verify links | Before release |
| TD-11 | Coverage tooling/report absent | Baseline | Testability | Medium | Add approved tooling and preserve reports | Before coverage target |
| TD-12 | Pytest cleanup exception unresolved | Test report | CI reliability | Low | Investigate environment and cleanup behavior | Before CI dependence |
| TD-13 | VLM placeholder remains | Audit/source | Scope | Low/future | Decide implementation or remove placeholder claims | Product roadmap |

## 2. Debt treatment principles

- Do not infer effort, cost or quantitative interest from the existence of debt.
- Prioritize security/privacy/data-integrity risks over cosmetic inconsistency.
- Add characterization tests before behavior-changing refactors.
- Preserve native AI scales and score separation.
- Do not implement these items merely to create debt artifacts; change only under approved scope.

## 3. Paydown sequence

1. Upload and path/security hardening.
2. Legacy schema and deletion reconciliation.
3. Logout/session controls and structured logging.
4. Repeatability and testing evidence.
5. Documentation reconciliation and coverage setup.
6. Maintainability refactoring and future VLM decision.

## 4. Debt status record

| Review date | ID | Status | Evidence | Decision |
|---|---|---|---|---|
|  | TD-01–TD-13 | Open |  |  |
