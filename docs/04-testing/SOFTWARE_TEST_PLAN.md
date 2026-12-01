# Software Test Plan

## DesignScore

**Project title:** An AI-Based Graphic Design Quality Assessment and Feedback System for Improving Digital Creative Skills in Malawi  
**Student registration number:** 24311351021  
**Assignment token:** CB21-G3PN-TG26

# 1. Introduction and purpose

This plan defines the testing strategy for the existing DesignScore v0.7-as-built application and for proposed future improvements. It records existing evidence, planned testing and untested assignment targets. It does not represent a test run or claim that targets have passed.

# 2. Scope of testing

## 2.1 In-scope existing functionality

- Registration, login, logout and password change.
- Normal-user and administrator access control.
- Image upload and basic extension/type/size validation.
- RGB preprocessing and eight CV principle assessments.
- Optional CLIP and NIMA inference.
- Combined 50/25/25 scoring and missing-component renormalisation.
- CV grades, feedback, plain language and suitability.
- Assessment persistence, history and PDF/HTML reports.
- Administrator dashboard, user review, enable/disable and deletion.
- CSRF and upload privacy controls.

## 2.2 Proposed but not tested functionality

- Content-signature upload validation and orphan cleanup.
- Region-highlighted feedback.
- Lecturer/reviewer role and assessment override.
- Formal production deployment and monitoring.
- Retention automation.
- Pattern refactoring for Strategy, Composite and Decorator.

# 3. Testing objectives

- Establish whether implementation continues to satisfy the SRS.
- Detect regressions in assessment, authentication, authorization and reporting.
- Distinguish unit, integration and browser-level evidence.
- Record actual performance, load, reliability, accessibility and usability evidence only after execution.
- Preserve honest limitations and future actions.

# 4. System under test

- Python/Flask application.
- SQLite database.
- Local upload filesystem.
- Jinja and static presentation assets.
- ReportLab PDF output.
- Optional CLIP and NIMA runtimes.
- No production deployment or external browser infrastructure is in scope as existing evidence.

# 5. Testing levels

| Level | Existing evidence | Planned |
|---|---|---|
| Unit | Pure scoring, combined, suitability, plain-language, migration/helper tests | Expand boundaries and decision tables |
| Component | CLIP/NIMA/model helpers and database functions | Add mock and fail-soft matrix |
| Integration | Flask test client with temporary database/uploads | Bottom-up route/service/database tests |
| System | HTTP route and report flows under Flask test client | Browser-level workflow with Playwright/Selenium, if approved |
| Acceptance | Existing automated HTTP contract tests | Gherkin and signed UAT |

# 6. Testing types

- Functional and regression testing.
- Characterisation testing.
- Equivalence partitioning and boundary-value analysis.
- Decision-table testing.
- White-box, control-flow and basis-path testing.
- Branch and line coverage.
- Security testing and OWASP Top 10 review.
- Static analysis and complexity review.
- IEEE 1028 technical review.
- Performance/load, eight-hour reliability and accessibility testing.
- Usability and UAT.

## 6.1 Unit testing

Unit testing shall cover pure functions and small modules, including score arithmetic, grade boundaries, NIMA conversion, missing-component renormalisation, suitability tiers, plain-language translation and database helpers. Unit tests should isolate external files and model weights through stubs.

## 6.2 Integration testing

Integration testing shall cover authentication guards, upload-to-database flows, CV/CLIP/NIMA orchestration, role-aware report rendering and account-deletion cascades. Temporary databases and uploads are the existing integration-test isolation mechanism.

Bottom-up integration will proceed from services to database/repository components, route drivers and presentation. Integration-test drivers and stubs are documented in `INTEGRATION_TEST_STRATEGY.md`.

## 6.3 System testing

System testing shall verify complete HTTP workflows through registration, login, upload, assessment, result, history, report/PDF and administration. A Flask test client is existing evidence, but it is not a substitute for an approved real-browser end-to-end test.

## 6.4 Acceptance testing

Acceptance testing is divided into:

- existing Gherkin scenarios mapped to implemented behavior;
- proposed Gherkin scenarios that require future implementation;
- moderated signed UAT for ordinary users and stakeholder roles.

No acceptance scenario is passed unless its required evidence is executed and recorded.

## 6.5 Black-box techniques

- Equivalence partitioning: partition valid/invalid image extensions, password lengths, roles, file sizes and component availability.
- Boundary-value analysis: test 59/60/69/70/79/80/89/90 grade boundaries, combined quality thresholds 45/55/70/85, 10 MiB, password length 8 and suitability dimensions.
- Decision-table testing: combine valid/invalid account state, role, ownership and CSRF state; combine available CV/CLIP/NIMA components and weights.
- Randomized testing may supplement, but shall not replace reproducible boundary cases.

## 6.6 White-box techniques

- Statement and branch coverage shall be measured only with an executed coverage report.
- Basis-path testing shall derive independent paths from documented control-flow graphs.
- Cyclomatic complexity shall be calculated using a named standard tool and a recorded convention.
- Priority functions include `/analyze`, `assess_suitability`, `combine`, `score_color_harmony`, `plain_language.translate` and authentication guards.

The assignment targets require at least 80% line coverage and 70% branch coverage for new code, and at least 50% whole-system coverage by v1.0.0. They are future quality gates, not achieved results.

## 6.7 Regression testing

Characterisation tests shall preserve observable as-built behavior during refactoring. A regression run shall execute the focused changed module plus the relevant route, database and PDF suites. Git bisect shall be used only after a reproducible regression is confirmed.

## 6.8 Security, usability and non-functional testing

- Security testing shall cover OWASP Top 10 considerations, access control, CSRF, file privacy, session/secret handling and upload/file containment.
- Usability shall include a five-user SUS study, task completion and signed UAT; no participant count or score is claimed here.
- Accessibility shall include keyboard operation and measured 4.5:1 normal text and 3:1 large/non-text contrast checks.
- Performance shall measure p95 response on a documented environment. The assignment target is p95 no greater than 8 seconds per image.
- Load testing shall verify 90 concurrent users and operation/error targets.
- Reliability shall include an eight-hour soak and a Goel-Okumoto NHPP analysis with recorded failure counts and environment.

# 7. Test environment

Existing fixture evidence:

- pytest 8.3.4 under project `.venv`.
- Python 3.14.10 recorded by the baseline report.
- Windows environment, exact version not verified.
- Temporary SQLite database per test.
- Temporary upload directory.
- CLIP warm-up disabled by fixtures.
- Flask test client.

The environment is not evidence of production readiness. No performance, 90-user or eight-hour environment is established.

# 8. Test tools already available

| Tool/evidence | Status |
|---|---|
| pytest | Existing |
| Pillow-generated test images | Existing |
| Flask test client | Existing |
| ReportLab/PDF parsing with pypdf | Existing |
| Temporary database/upload fixtures | Existing |
| Coverage configuration | No evidence/configuration found |
| Static analysis configuration | No evidence found |
| Browser automation | No genuine E2E implementation found |
| Load/performance tool | Not evidenced |
| Accessibility scanner | Not evidenced |

# 9. Existing test-suite inventory

The repository has 21 test modules and 270 source test functions. The historical preserved output records 286 passed in 324.44 seconds; its exit code and separate failed/skipped counts were not preserved. The full verbose output for the latest execution lists all 295 tests as passed and ends with the 377.78-second summary; the launching shell separately recorded exit code 0. Both summaries were followed by a non-fatal cleanup `PermissionError`. Claims of 218.85 s, 258.04 s, 222.95 s and 322.55 s have no preserved output and are not reported as verified. Parameterized source tests account for collected-case expansion.

| Test area | Existing tests | What they verify | Gaps |
|---|---:|---|---|
| Authentication | 5 in `test_auth.py`; 15 CSRF tests | Registration, login, role default, logout, guards, CSRF forms/tokens | Password-change success matrix, brute-force/rate-limit behavior, secure cookie policy |
| CV analysis | 4 in `test_analysis.py` | Eight categories, ranges, mean, grade context and basic images | Resize/recompression consistency, real transformation tolerance |
| Scoring/feedback | 5 in `test_scoring.py`; 24 plain-language | Thresholds, weakest-first recommendations, jargon-free translation | Region highlights, human agreement |
| Combined scoring | 19 in `test_combined.py` | 50/25/25 arithmetic, renormalisation, missing values and bands | Verified 90-user/performance behavior not relevant |
| Suitability | 24 in `test_suitability.py` | Four categories, outcomes, print disclaimer, format/size rules | Real destination requirements, expert usability |
| CLIP | 10 in `test_clip_analyzer.py` | Lazy import, fail-soft, caching, deterministic stub/real behavior | 100-design/three-expert correlation |
| NIMA | 17 in `test_nima.py` | Native scale, fail-soft, storage and ordinary/admin wording | Human agreement and graphical-domain validation |
| Experimental AI | 17 in `test_ai_model.py` | Legacy model training/prediction/report wiring | Experimental model not active and not scientifically valid |
| Upload | 5 in `test_upload.py`; 11 privacy tests | Allowed helper, route flow, owner isolation, traversal refusal | Content-signature validation and orphan cleanup |
| PDF/HTML reports | 14 PDF; 18 report; 15 role-visibility; 17 simple-result | MIME/signature, report content, role split and print behavior | Formal accessibility, real PDF reader/browser matrix |
| Database/migrations | 16 in `test_migrations.py` | Additive migration, old-row behavior, JSON and aggregate metadata | Retention, backup/recovery and one-year policy |
| Administration | 9 delete tests; 4 page-render tests | Delete cascade/file cleanup, role guards and rendering | Assessment edit/delete, retention, audit log |
| Security | 12 security tests; 15 CSRF tests | Secret resolution, disabled accounts, debug and CSRF | OWASP review, login abuse, cookie policy, static analysis |
| Validation scaffold | 9 subprocess tests | Honest refusal without ratings, CSV/database failures | Actual expert ratings and completed correlation |

# 10. Test category counts

No pytest markers or separate unit/integration suite configuration exist. Therefore exact collected counts cannot be derived solely from names.

- **270 source test functions**: counted from `def test_*`/async test definitions.
- **295 executed cases**: the preserved full verbose output lists all 295 tests as passed in 377.78 seconds; the launching shell separately recorded exit code 0.
- **Clearly algorithm/unit-oriented modules**: 76 source functions (analysis, scoring, combined, suitability, plain-language).
- **Clearly route/system-integration-oriented modules**: 113 source functions (authentication, upload, CSRF, PDF, reports, role, simple result, pages, admin, privacy).
- **Mixed component/integration modules**: 81 source functions (AI model, CLIP, NIMA, migrations, security, validation).
- **Genuine browser end-to-end tests**: none found.
- **Minimum 60 tests assignment**: source contains far more than 60 test functions and the latest verified full execution passed all 295 cases. Classification and coverage targets remain incomplete.

# 11. Characterisation testing

The following existing tests qualify because they pin observable existing behavior, outputs or data contracts rather than asserting that a proposed design already exists:

1. `test_analyze_image_returns_eight_categories`
2. `test_overall_is_mean_of_categories`
3. `test_full_blend_uses_configured_weights`
4. `test_missing_component_renormalises_instead_of_zeroing`
5. `test_quality_bands_are_fixed_and_inclusive`
6. `test_all_four_categories_are_always_reported`
7. `test_printing_always_carries_the_dpi_disclaimer`
8. `test_format_never_changes_an_outcome_on_its_own`
9. `test_all_eight_principles_have_plain_wording`
10. `test_improvements_are_weakest_first_and_capped_at_three`
11. `test_register_defaults_to_normal_user`
12. `test_protected_routes_need_login`
13. `test_upload_analyze_result_history`
14. `test_users_cannot_see_each_others_results`
15. `test_download_body_starts_with_the_pdf_signature`
16. `test_download_content_type_is_application_pdf`
17. `test_old_rows_have_null_combined_values_not_zeros`
18. `test_migration_is_idempotent`
19. `test_admin_deletes_an_account_with_its_assessments`
20. `test_admin_cannot_delete_their_own_account`
21. `test_disabled_account_loses_the_images_immediately`
22. `test_token_differs_between_sessions`
23. `test_login_with_the_session_token_is_accepted`
24. `test_nima_is_never_rescaled_to_100`

These are genuine characterisation tests because they capture thresholds, route contracts, role behavior, migration behavior or output wording before refactoring. Characterisation is not inferred merely from being a passing test.

# 12. Requirements with no or weak test evidence

Direct or strong evidence is lacking for:

- FR-009 content-signature validation and orphan cleanup.
- FR-025 complete logout/secure-cookie/session abuse controls.
- FR-026 safe error handling with no internal text.
- NFR-001 p95 response time.
- NFR-002 90 concurrent users.
- NFR-003 production availability.
- NFR-004 20,000-design storage behavior.
- NFR-005 one-year retention.
- NFR-010 formal accessibility audit.
- NFR-012 cross-platform deployment.
- Human agreement and Malawian fairness requirements referenced by V-005 and the gap analysis.
- Region annotation and lecturer override are proposed and have no implemented requirement evidence.

# 13. Assignment testing requirements checklist

| Requirement | Existing evidence | Status | Next action | Verification |
|---|---|---|---|---|
| 60+ appropriately classified and executed tests | 270 source test functions; latest verified full execution passed all 295 cases in 377.78 s; historical preserved output records 286 passed | PARTIAL/EVIDENCE REQUIRED | Create explicit unit/integration/system/acceptance classifications and execute the approved suite | Classified execution report with revision/environment |
| 20 characterisation tests | 24 source tests identified above | EVIDENCE REQUIRED | Preserve through refactoring and record an actual characterisation-suite execution | Characterisation suite report |
| 10 Gherkin tests | 12 valid scenarios now documented | PARTIAL | Execute existing/proposed scenarios through an approved runner or documented accepted mapping | Gherkin execution/report; proposed scenarios remain not executable |
| Equivalence partitioning | Boundary examples in combined/suitability/auth tests | PARTIAL | Define partitions for upload, role and score inputs | Test-case register and execution |
| Boundary-value analysis | Grade, quality, password and dimensions thresholds | PARTIAL | Add explicit boundary cases | Boundary tests with exact values |
| Decision-table testing | Suitability combinations and role/access cases exist implicitly | NOT DONE | Build and execute decision tables | Documented table plus tests |
| White-box testing | Source-specific assertions exist | PARTIAL | Select key functions and document branches | Controlled branch review |
| Control-flow graphs | None found | NOT DONE | Create graphs for analyze, suitability and auth guards | Documented CFG review |
| Basis-path testing | None found | NOT DONE | Derive independent paths | Record path-to-test mapping |
| Branch/line coverage | Not measured | EVIDENCE REQUIRED | Measure with approved coverage tooling, if added | Coverage report |
| Bottom-up integration | Temporary DB and route fixtures exist | PARTIAL | Create module dependency order and drivers | Integration strategy/execution |
| Integration drivers | pytest fixtures act as test setup | PARTIAL | Document stubs/drivers and missing real dependencies | Integration test evidence |
| Security/OWASP | CSRF, owner isolation, secret and role tests | PARTIAL | Perform OWASP-oriented threat review | Review report and test cases |
| Static analysis/complexity | Baseline has custom complexity estimate; no linter evidence | EVIDENCE REQUIRED | Use approved standard analyzer | Static report |
| IEEE 1028 technical review | No formal review record | NOT DONE | Conduct checklist-led review | Signed checklist |
| At least five real defects | No defect register with verified defects | EVIDENCE REQUIRED | Conduct and reproduce five defects, if found | Defect register/evidence |
| 90 users/p95 ≤8 sec | Not measured | NOT DONE | Create load environment and test | p95, concurrency and error report |
| Eight-hour reliability | Not measured | NOT DONE | Plan/execute soak test | Eight-hour evidence |
| WCAG contrast 4.5:1 and 3:1 | No contrast verification | NOT DONE | Audit UI and three text/graphics contexts | Automated/manual contrast report |
| Signed UAT | No participant/signature evidence | EVIDENCE REQUIRED | Recruit, consent and execute UAT | Blank template plus signed evidence |

# 14. Entry criteria

- Test plan approved.
- Source snapshot recorded.
- Temporary test database/upload isolation available.
- Requirements and test-case mappings current.
- No application/test files need modification for this stage.
- Required test data and stubs are identified.
- A baseline source snapshot and revision are recorded.
- The relevant requirement and test cases are approved.

# 15. Exit criteria

- Proposed test cases reviewed.
- Required existing tests identifiable and mapped.
- Gaps have evidence needs and next actions.
- No performance or user acceptance claim is made without evidence.
- Defects have severity, reproduction and verification status.
- Coverage and formal review targets are reported, not invented.
- Execution evidence links to environment, revision, tool and result.

# 16. Roles and responsibilities

| Role | Responsibility |
|---|---|
| Student/developer | Execute approved tests and resolve implementation defects |
| Supervisor/assessor | Approve scope and review evidence |
| Tester | Prepare data, execute cases and report defects |
| Security reviewer | OWASP/static review |
| Participant | Complete consented UAT |
| Project owner | Provide ratings, participants and performance environment |

# 17. Test data requirements

- Generated PNG/JPG/WEBP/BMP/GIF images.
- Oversized/corrupt/renamed files.
- Empty, whitespace and duplicate registration values.
- Normal and admin accounts.
- Cross-owner assessments.
- Legacy and fresh SQLite databases.
- Model available/unavailable stubs.
- No real participant or expert data is created in this stage.

# 18. Defect management process

1. Record unique ID and reproduction steps.
2. Attach evidence and environment.
3. Assign severity and priority.
4. Link to requirement/test case.
5. Fix only through approved implementation work.
6. Re-run focused and regression tests.
7. Close only after verification evidence.

# 19. Risks and mitigation

| Risk | Mitigation |
|---|---|
| No actual coverage measurement | Use only NOT MEASURED until a report exists |
| Model weights unavailable | Treat AI unavailable paths separately |
| SQLite concurrency false positives | Use controlled load profiles and production-like backend |
| Participant evidence fabricated | Keep all blank fields marked student input required |
| Browser behavior not equivalent to test client | Add real-browser review only with approved tooling |
| Real defects unknown | Do not claim discoveries without reproducible evidence |

# 20. Test deliverables

- This test plan.
- Test case register.
- Gherkin acceptance scenarios.
- QA plan.
- Defect register.
- UAT template.
- Technical review checklist.
- Integration test strategy.
- Testing gaps and action plan.

# 21. Measurable assignment targets and evidence status

| Target | Required target | Evidence status | Verification |
|---|---|---|---|
| Classified test suite | At least 60 tests appropriately classified and executed | PARTIAL; 270 source functions and a latest shell-verified execution of 295 passing cases (377.78 s) exist, but classification by test level remains outstanding. | Execution report grouped by unit/integration/system/acceptance |
| Characterisation tests | At least 20 characterisation tests with evidence | PARTIAL; 24 source tests identified, execution evidence not established by this plan | Characterisation suite run and source/evidence log |
| New-code coverage | At least 80% line and 70% branch coverage | NOT MEASURED | Executed coverage report for changed/new code |
| Whole-system coverage | At least 50% line coverage by v1.0.0 | NOT MEASURED | Executed whole-system coverage report |
| Real defects | At least five real defects with resolution evidence | NOT VERIFIED | Reproducible defect records and re-tests |
| Concurrent performance | 90 concurrent users and p95 no more than 8 seconds/image | NOT MEASURED | Load report with environment, operation mix and p95 |
| Reliability | Eight-hour run and Goel-Okumoto NHPP analysis | NOT MEASURED | Time-stamped soak log and statistical result |
| SUS usability | Five-user SUS evaluation | NOT PERFORMED | Signed/anonymized protocol and SUS scores |
| Signed UAT | Signed UAT completed | NOT PERFORMED | Signed UAT records |
| Image consistency | ±5% under specified resize/recompression | NOT MEASURED | Original/transformed matrix and score differences |
| Model agreement/fairness | Three experts on 100 designs and Malawian fairness audit | NOT DEMONSTRATED | Expert-rating/fairness reports |
