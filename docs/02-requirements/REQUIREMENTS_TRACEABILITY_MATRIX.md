# Requirements Traceability Matrix

This matrix audits traceability for the three Stage 3 requirements documents and links them to the as-built source, Stage 4 design, and Stage 5 testing evidence.

## 1. Functional requirements

| FR | Related objective | Use case | Existing/proposed implementation | Design component | Test case/source evidence | Status |
|---|---|---|---|---|---|---|
| FR-001 | Objectives 3–4 | UC-001 | Normal `user` registration | Auth route/user model | TC-AUTH-001/002; `test_auth.py` | BUILT |
| FR-002 | Objectives 3–4 | UC-001 | Email/password login and session | Auth guard/session | TC-AUTH-003/004; `test_auth.py` | BUILT |
| FR-003 | Objective 3 | UC-001 | Session clearing logout | Auth route | TC-SEC-005; `test_auth.py`; GET logout remains a gap | BUILT/PARTIAL |
| FR-004 | Objective 3 | UC-001 | Password verification/change | Dashboard/password model | TC-AUTH-006; `test_csrf.py` | BUILT |
| FR-005 | Objectives 3–4 | UC-001–003 | Active signed-in route guard | AuthGuard | TC-AUTH-005; `test_auth.py`/`test_security.py` | BUILT |
| FR-006 | Objective 3 | UC-003 | Database-role administrator guard | Admin/auth guard | TC-SEC-001; `test_role_visibility.py` | BUILT |
| FR-007 | Objectives 3–4 | UC-002 | Owner-scoped result/upload access | Lookup/upload guard | TC-DB-003, TC-SEC-002; privacy tests | BUILT |
| FR-008 | Objectives 3–4 | UC-001 | Multipart upload, safe filename and UUID | Upload/Storage component | TC-UP-001/002; `test_upload.py` | BUILT |
| FR-009 | Objective 4 | UC-001 | Extension/size checks; content validation future | Upload validator | TC-UP-003–006; `test_upload.py` | PARTIAL |
| FR-010 | Objectives 2–4 | UC-001 | RGB conversion and 1000-pixel maximum-side resize | Preprocessing | TC-CV-001; `test_analysis.py` | BUILT |
| FR-011 | Objectives 1–2,4 | UC-001 | Eight 0–100 category scores | CV Strategy area | TC-CV-002/005; `test_analysis.py` | BUILT |
| FR-012 | Objectives 2–4 | UC-001 | Mean and CV letter grade | Scoring service | TC-CV-003/004; `test_scoring.py` | BUILT |
| FR-013 | Objectives 1–4 | UC-001 | Optional pretrained CLIP 0–100 | CLIP provider | TC-AI-001/002; `test_clip_analyzer.py` | BUILT |
| FR-014 | Objectives 1–4 | UC-001 | Optional pretrained NIMA 0–10 | NIMA provider | TC-AI-003/004; `test_nima.py` | BUILT |
| FR-015 | Objectives 2–4 | UC-001 | 50/25/25 combination and renormalisation | Combined scorer | TC-COMB-001–005; `test_combined.py` | BUILT |
| FR-016 | Objectives 3–5 | UC-002 | Simple combined result, appearance and suitability | Plain presentation/report | TC-FEED-004; `test_simple_result.py` | BUILT |
| FR-017 | Objectives 2–4 | UC-002 | Plain strengths, weaknesses and weakest-first actions | Feedback/PlainLanguage | TC-FEED-001–003; `test_plain_language.py` | BUILT |
| FR-018 | Objective 4 | UC-002 | Poor-score improvement guidance | Feedback/Suitability | TC-SUIT-004; `test_simple_result.py` | BUILT |
| FR-019 | Objectives 2–4 | UC-002 | Automatic four-category use assessment | Suitability service | TC-SUIT-001–004; `test_suitability.py` | BUILT |
| FR-020 | Objectives 3–4 | UC-002 | Plain detailed assessment for users; technical view for admins | Report role/presentation | TC-RPT-003; `test_simple_result.py`, `test_role_visibility.py` | BUILT |
| FR-021 | Objectives 3–4 | UC-002 | Per-owner history and lifetime stats | Database/history | TC-DB-003; `test_pages_render.py` | BUILT |
| FR-022 | Objective 3 | UC-002 | HTML report and genuine ReportLab PDF | Report/PDF component | TC-RPT-001–004; `test_pdf_download.py` | BUILT |
| FR-023 | Objective 3 | UC-003 | Admin dashboard statistics/activity | Admin dashboard | TC-ADM-001; `test_pages_render.py` | BUILT |
| FR-024 | Objective 3 | UC-003 | Account enable/disable/delete | Admin/account service | TC-ADM-002–004; `test_admin_delete.py` | BUILT |
| FR-025 | Objective 4/security | UC-001–003 | CSRF present; POST logout/cookie hardening proposed | Security middleware | TC-SEC-003–005; `test_csrf.py` | PARTIAL |
| FR-026 | Objective 4/reliability | UC-001 | Friendly failures and optional AI fail-soft | Error handling/pipeline | TC-SEC-006; AI and upload tests | PARTIAL |
| FR-027 | Objectives 3–4 | UC-001–002 | SQLite persistence and migration | DatabaseRepository | TC-DB-001/002/004; `test_migrations.py` | BUILT |

## 2. Non-functional requirements

| NFR | Objective/quality | Use case or cross-cutting component | Design component | Test/verification | Status |
|---|---|---|---|---|---|
| NFR-001 | Performance | UC-001 | Pipeline/model/cache/deployment | 4 GB-RAM/2 Mbps p95 test | NOT MEASURED |
| NFR-002 | Concurrency | UC-001–003 | WSGI/database/model capacity | 90-user load test | NOT MEASURED |
| NFR-003 | Availability | All | Production deployment/monitoring | 30-day availability report | NOT DEPLOYMENT-VERIFIED |
| NFR-004 | Scalability/storage | UC-001/003 | SQLite/object-data capacity | 20,000-record load test | NOT LOAD-TESTED |
| NFR-005 | Retention | UC-001/003 | Proposed retention service | 12-month or policy/audit test | NOT IMPLEMENTED |
| NFR-006 | Reference environment | UC-001/002 | Flask/model/filesystem stack | Constrained environment smoke test | NOT MEASURED |
| NFR-007 | Reliability | UC-001 | CV-first fail-soft pipeline | 100-image fail-soft test | PARTIAL/BASELINE |
| NFR-008 | Security | UC-001–003 | Password/session/CSRF/role controls | Security/OWASP test plan | PARTIAL |
| NFR-009 | Usability | UC-002 | Plain-language/report UI | ≥10-user UAT/task test | IMPLEMENTED; UAT REQUIRED |
| NFR-010 | Accessibility | UC-001/002 | Jinja/static/CSS/report UI | Keyboard/contrast audit | NOT VERIFIED |
| NFR-011 | Maintainability | Cross-cutting | Modular services/pipeline proposals | Traceability/static/complexity review | PARTIAL |
| NFR-012 | Portability | Cross-cutting | Flask/dependencies/configuration | Windows/comparable setup matrix | PARTIAL |
| NFR-013 | Data integrity | UC-001/003 | SQLite/fk/migration/deletion | Migration/cascade/orphan tests | PARTIAL |
| NFR-014 | Privacy | UC-002/003 | Ownership/upload guards/retention | Cross-owner and static privacy tests | PARTIAL |
| NFR-015 | Error handling | UC-001 | Error middleware/logging | Stack-trace/log test | NOT VERIFIED |
| NFR-016 | Model honesty | UC-002 | Plain language/report wording | Terminology/no-DPI guarantee scan | BUILT/PRESENTATION |
| NFR-017 | Cultural fairness | Cross-cutting | Proposed fairness audit/model review | Real Malawian-design audit | NOT DONE |
| NFR-018 | Model human-validation | UC-001/002 | Model metadata/validation status | 100-design/three-expert study | EVIDENCE REQUIRED |

## 3. Use-case trace

| Use case | Primary actor | Related functional requirements | Related non-functional requirements | Design component |
|---|---|---|---|---|
| UC-001 Upload and assess | Normal user | FR-005,008–015,018–019,025–027 | NFR-001–008,011–015,018 | `/analyze`, CV, CLIP, NIMA, Combined, Suitability, Database |
| UC-002 View feedback/report | Normal user | FR-007,016–022 | NFR-009,010,014,016,018 | Result/report, PlainLanguage, Feedback, PDF |
| UC-003 Administer users/system | Administrator | FR-006,023–024,025,027 | NFR-008,013,014,015 | Admin blueprint, User/Analysis repositories |

## 4. Volere shell trace

| Shell | Requirement/FR or NFR | Design component | Test/verification |
|---|---|---|---|
| V-001 | NFR-001 | Pipeline/cache/deployment | Performance test |
| V-002 | NFR-002 | WSGI/SQLite/model capacity | 90-user load test |
| V-003 | FR-009 | Upload validator/storage cleanup | TC-UP-004/006 |
| V-004 | FR-016–FR-019 | Plain presentation and suitability | UAT plus TC-FEED/TC-SUIT |
| V-005 | NFR-018 | Model validation/lifecycle | Expert-rating study |

## 5. Stage 4 design trace

The following design records are referenced by this Stage 3 baseline:

- `docs/03-design/SYSTEM_DESIGN_DOCUMENT.md`
- `docs/03-design` existing/proposed component and pipeline sections.
- `docs/diagrams/04-dfd-level2.puml`
- `docs/diagrams/09-erd-proposed.puml`
- `docs/diagrams/12-data-lineage.puml`
- `docs/diagrams/13-model-lifecycle.puml`

Lecturer override and region annotation are proposed design items. No lecturer override or score-calibration entity is implemented in source.

## 6. Stage 5 testing trace

- `docs/04-testing/SOFTWARE_TEST_PLAN.md`
- `docs/04-testing/TEST_CASE_REGISTER.md`
- `docs/04-testing/ACCEPTANCE_TESTS.feature`
- `docs/04-testing/QUALITY_ASSURANCE_PLAN.md`
- `docs/04-testing/TESTING_GAPS_AND_ACTION_PLAN.md`

The historical preserved output records 286 passed in 324.44 seconds; its exit code and separate failed/skipped counts were not preserved. The full verbose output for the latest execution lists all 295 tests as passed and ends with the 377.78-second summary; the launching shell separately recorded exit code 0. Both summaries were followed by a non-fatal cleanup `PermissionError`. Claims of 218.85 s, 258.04 s, 222.95 s and 322.55 s have no preserved output and are not reported as verified. Test evidence does not prove performance, expert agreement, fairness, coverage or UAT.

## 7. Remaining future requirements

| Future requirement | Related FR/NFR | Evidence gap | Issue status |
|---|---|---|---|
| Content-signature upload validation and cleanup | FR-009, NFR-013 | No implementation or corrupt-file test evidence | FUTURE |
| Region-highlighted feedback | FR-017, NFR-009 | Region design not implemented | FUTURE |
| Lecturer review/override | Proposed | No role, route, review table or override field | FUTURE |
| Expert human-rating validation | NFR-018 | No 100-design/three-expert results | FUTURE |
| Malawian fairness audit | NFR-017 | No representative audit/results | FUTURE |
| 90-user and p95 performance evidence | NFR-001/002 | No load/performance report | FUTURE |
| One-year retention implementation | NFR-005 | No policy or retention process | FUTURE |
| Secure POST logout/cookie policy/login abuse controls | FR-025, NFR-008 | Logout remains GET; cookie policy/throttling unverified | FUTURE/PARTIAL |

## 8. Stage 3 assignment-compliance summary

- **Documentation fully satisfied:** approved project title and aim are preserved; 27 FRs and 18 NFRs are identified; actors, priorities, statuses and acceptance criteria are provided; 3 use cases and 5 Volere shells are present; existing/proposed functionality is distinguished; the elicitation pack includes stakeholders, consent, interview, recording, card-sort, prototype feedback, findings and change-log templates.
- **Partially satisfied:** verification evidence, security/privacy maturity, traceability implementation status and non-functional measurement.
- **Requires real-world evidence:** at least 10 completed elicitation sessions and signatures, 100-design/three-expert agreement, Malawian fairness audit, 90-user load, p95, one-year retention, accessibility, UAT and defect evidence.
- **No separate assignment-brief file was located by repository filename/content search.** The audit used the supplied Stage 3 task and existing project/requirements/baseline/design/testing documents as the available assignment evidence.

## 9. Stage 5 testing traceability audit

Existing test evidence is strongest for FR-001–FR-024, FR-027 and selected security/privacy requirements. It is partial for FR-025 and FR-026. It is absent or not yet performed for the assignment performance/reliability/usability/fairness targets.

| Traceability category | Requirements |
|---|---|
| Existing test evidence | FR-001–FR-024, FR-027; NFR-007, NFR-008, NFR-009 implementation evidence, NFR-016; selected security/privacy |
| Partial test evidence | FR-025, FR-026; NFR-008, NFR-013, NFR-014, NFR-011 |
| No or future test evidence | NFR-001–NFR-006, NFR-010, NFR-012, NFR-015, NFR-017, NFR-018 |
| Proposed—not testable in current implementation | Lecturer override, region annotations and formal MLOps lifecycle |

The complete test register is in `docs/04-testing/TEST_CASE_REGISTER.md`. Existing test names and historical source counts do not establish that the associated assignment targets passed.
