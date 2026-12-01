# Software Requirements Specification

## DesignScore

**Project title:** An AI-Based Graphic Design Quality Assessment and Feedback System for Improving Digital Creative Skills in Malawi  
**Student registration number:** 24311351021  
**Assignment token:** CB21-G3PN-TG26  
**Baseline:** v0.7-asbuilt

## Document status

This document describes requirements for the implementation inspected in the repository. It distinguishes implemented behaviour from partial or proposed work. “BUILT” is supported by source evidence and, where available, the recorded automated-test baseline; it is not a claim of expert accuracy or production readiness.

# 1. Introduction

## 1.1 Purpose

This Software Requirements Specification (SRS) defines the functional and non-functional requirements for DesignScore. It provides a common basis for implementation verification, academic assessment and future issue planning.

## 1.2 Scope

DesignScore is a Flask web application that allows ordinary users to upload completed graphic designs and receive a combined 0–100 quality assessment, a plain-language explanation, improvement guidance and automatic suitability guidance for four intended uses: Social media, Printing, Professional use and General digital sharing. The system also provides assessment history and reports.

**Approved project aim:** To design, develop, and evaluate a web-based AI-assisted graphic design quality assessment and feedback system that supports digital creative skills among ordinary users in Malawi by helping them understand the quality and intended-use suitability of completed digital designs.

The implemented assessment combines:

- a rule-based analysis of eight computer-vision principles;
- a pretrained CLIP visual-quality opinion;
- a pretrained NIMA aesthetic opinion;
- weighted combination of available components, with weights renormalised when components are unavailable.

Default combined weights are Computer Vision 50%, CLIP 25% and NIMA 25%. NIMA’s native 0–10 score is converted to 0–100 for combination. The output is software-generated guidance, not an expert determination or DPI/print-quality guarantee.

## 1.3 Intended audience

- Students and other ordinary users with limited or no professional graphic-design knowledge.
- Small business owners, teachers and entrepreneurs.
- Administrators responsible for accounts and system review.
- Developers and testers maintaining or extending the application.
- Supervisors and assessors reviewing requirements and evidence.

## 1.4 Definitions and abbreviations

| Term | Definition |
|---|---|
| AI component | An optional pretrained CLIP or NIMA model result. |
| CLIP | A pretrained vision-language model used for zero-shot visual-quality comparisons. |
| CV | The deterministic rule-based computer-vision assessment. |
| NIMA | A pretrained Neural Image Assessment model producing a native 0–10 rating. |
| Combined score | The 0–100 weighted score calculated from available CV, CLIP and NIMA components. |
| Ordinary user | A signed-in user with the `user` role. |
| Administrator | A signed-in user with the `admin` role. |
| BUILT | Source implementation and relevant tests or source evidence demonstrate the feature. |
| PARTIAL | Some implementation exists but a required validation, control or complete workflow is missing. |
| NEW | Required behaviour has not been identified in the implementation. |
| p95 | The value below which 95 percent of measured response times fall. |

## 1.5 References

- `README.md`
- `documentation/DesignScore_Thesis.docx`
- `documentation/AS_BUILT_SYSTEM_AUDIT.md`
- `documentation/BASELINE_TEST_REPORT.md`
- `docs/00-baseline/SYSTEM_INVENTORY.md`
- `docs/00-baseline/BASELINE_METRICS.md`
- `docs/00-baseline/SIGNATURE_CHALLENGE_GAP_ANALYSIS.md`
- `docs/01-process/PROCESS_MODEL_RECONSTRUCTION.md`
- `docs/03-design/SYSTEM_DESIGN_DOCUMENT.md`
- `docs/04-testing/SOFTWARE_TEST_PLAN.md`
- `docs/04-testing/TEST_CASE_REGISTER.md`
- Software Engineering assignment targets supplied for this specification.

# 2. Overall description

## 2.1 Product perspective

DesignScore is a standalone browser application with a Python/Flask server, Jinja templates, SQLite persistence and local image-processing assets. It is not a replacement for a professional reviewer and is not integrated with a production payment, print or social-media platform.

## 2.2 Product functions

- Account registration, login, logout and password change.
- Role and account-status access control.
- Image upload, storage and assessment.
- Eight-principle CV analysis, CLIP analysis, NIMA analysis and combined scoring.
- Grade and plain-language feedback.
- Automatic suitability recommendations for four use categories.
- Detailed assessment, history and HTML/PDF report generation.
- Administrator system statistics, account review and account management.

## 2.3 User classes and characteristics

| User class | Characteristics | Needs |
|---|---|---|
| Ordinary user | Students, small-business owners, teachers or entrepreneurs; variable literacy and limited design knowledge | A simple combined result, a short explanation, improvement actions and use recommendations |
| Administrator | Trusted account responsible for oversight | Account and assessment visibility, account enable/disable and deletion |
| Maintainer/developer | Technical operator or developer | Maintainable modules, test evidence, configuration and diagnostics |

## 2.4 Operating environment

- Windows or a comparable environment capable of running Python and Flask.
- A supported modern web browser.
- SQLite as the database engine.
- OpenCV, NumPy, Pillow and ReportLab.
- Optional CPU-only CLIP and NIMA inference when compatible pretrained weights and dependencies are available.

## 2.5 Design and implementation constraints

- The approved project title and Malawi-oriented scope must remain unchanged.
- The application is implemented in Python using Flask and Jinja.
- Persistent application data is held in SQLite.
- Uploaded files are stored in the server upload directory.
- The live assessment must not depend on successful external AI model loading.
- The ordinary-user view must not present eight technical principles or model identifiers by default.
- The system must not present a DPI guarantee or scientific validation claim without evidence.

## 2.6 Assumptions and dependencies

- The server has sufficient disk space and image libraries.
- A browser can upload files and receive HTML/PDF responses.
- CLIP and NIMA are optional runtime components; model weights may be absent or fail to load.
- NIMA is an AI opinion trained for a photographic aesthetics domain and is not project-validated for graphic design.
- Test evidence distinguishes the historical preserved output (286 passed in 324.44 seconds; exit code and separate failed/skipped counts not preserved) from the latest full execution: the preserved verbose output lists all 295 tests as passed in 377.78 seconds, and the launching shell separately recorded exit code 0. A Windows cleanup `PermissionError` followed the summaries and was not a test failure. Claims of 218.85 s, 258.04 s, 222.95 s and 322.55 s have no preserved output and are not reported as verified. These facts alone do not prove all requirements or deployment qualities.

# 3. Functional requirements

## FR-001: Register a normal user account

- **Description:** The system shall allow a visitor to create a `user` account using a username, valid email address and password of at least eight characters.
- **Primary actor:** Visitor.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** A successful registration creates a normal user account and redirects to login; duplicate emails and invalid/short credentials are rejected.
- **Evidence/reason:** `app/routes/auth.py`, `app/models/user.py` and `tests/test_auth.py`.
- **Verification method:** Integration test; verify a normal-user row and login redirect.

## FR-002: Authenticate a user

- **Description:** The system shall authenticate a registered active account using email and password and create a server-side session.
- **Primary actor:** Normal user or administrator.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** Valid credentials establish the correct role session; invalid credentials or disabled accounts receive an unsuccessful-login response.
- **Evidence/reason:** `app/routes/auth.py` and authentication tests.
- **Verification method:** Route test for valid, invalid and disabled credentials.

## FR-003: End a user session

- **Description:** The system shall provide logout and clear the current session.
- **Primary actor:** Signed-in user.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** Logout clears identity and role from the session and redirects to login.
- **Evidence/reason:** `/logout` in `app/routes/auth.py`. Note: logout is currently GET; CSRF hardening is a future requirement.
- **Verification method:** Session test; protected route is redirected after logout.

## FR-004: Change an account password

- **Description:** A signed-in user shall change a password after successful verification of the current password.
- **Primary actor:** Normal user.
- **Priority:** Medium.
- **Implementation status:** BUILT.
- **Acceptance criteria:** Current password must match; new password must meet length and confirmation rules and differ from the current password.
- **Evidence/reason:** `app/routes/dashboard.py` and password tests.
- **Verification method:** Route and password-hash test for accepted and rejected changes.

## FR-005: Restrict protected routes

- **Description:** The system shall require an active authenticated account for dashboard, upload, result, history and profile routes.
- **Primary actor:** Normal user.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** Anonymous, disabled or deleted accounts are redirected or blocked and cannot access protected operations.
- **Evidence/reason:** `login_required` in `app/routes/auth.py`.
- **Verification method:** Route guard tests using signed-out, disabled and deleted accounts.

## FR-006: Enforce administrator access

- **Description:** The system shall permit administrator-only routes only to active accounts whose database role is `admin`.
- **Primary actor:** Administrator.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** Normal users receive 403; disabled, deleted and demoted accounts cannot access admin routes.
- **Evidence/reason:** `admin_required` in `app/routes/auth.py` and admin route guards.
- **Verification method:** Authorization tests for normal, promoted, demoted and disabled accounts.

## FR-007: Prevent cross-account assessment access

- **Description:** The system shall return only assessments owned by the current normal user and shall protect uploaded design files by owner or administrator role.
- **Primary actor:** Normal user or administrator.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** Direct result, history and upload URL access for another ordinary user is denied; administrators may view all submissions.
- **Evidence/reason:** Owner-scoped database queries and `_protect_uploaded_designs()` in `app.py`; upload privacy tests.
- **Verification method:** Cross-owner result, history and static-upload tests.

## FR-008: Upload an image

- **Description:** The system shall accept a design image through the analysis interface and save it under a UUID-prefixed safe filename.
- **Primary actor:** Normal user.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** PNG, JPG/JPEG, WEBP, BMP or GIF is accepted when under the configured request limit; missing or unsupported files receive a clear error.
- **Evidence/reason:** `/analyze` in `app.py`, `secure_filename`, UUID naming and upload tests.
- **Verification method:** Multipart integration test with valid and missing uploads.

## FR-009: Validate upload size and format

- **Description:** The system shall reject unsupported filename extensions and request bodies exceeding 10 MiB.
- **Primary actor:** Normal user.
- **Priority:** High.
- **Implementation status:** PARTIAL.
- **Acceptance criteria:** Oversized and disallowed extensions return a clear 400/413 response. Independent MIME/magic-byte validation and orphan cleanup for failed decoding remain required.
- **Evidence/reason:** Extension allowlist and `MAX_CONTENT_LENGTH` exist; audit found no explicit content-signature validation.
- **Verification method:** Existing extension/size tests plus future boundary and corrupt-file tests.

## FR-010: Preprocess an uploaded design

- **Description:** The system shall decode the image to RGB and downscale the longest side to at most 1000 pixels before CV analysis.
- **Primary actor:** System.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** Valid images are converted to RGB and downscaled when necessary without changing the stored original file.
- **Evidence/reason:** `app/services/analysis.py`.
- **Verification method:** Unit test on RGB conversion and maximum-side resizing.

## FR-011: Calculate eight CV principle scores

- **Description:** The system shall calculate scores for Contrast, Color Harmony, Typography, Alignment, White Space, Readability, Layout and Visual Hierarchy.
- **Primary actor:** System.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** All eight categories are present, each score is in the 0–100 range, and a category result includes summary and suggestions.
- **Evidence/reason:** `app/services/analysis.py` and `tests/test_analysis.py`.
- **Verification method:** Unit test for category names, range, summaries and suggestions.

## FR-012: Generate the CV overall score and grade

- **Description:** The system shall calculate the CV overall as the arithmetic mean of the eight category scores and assign A–E using fixed thresholds.
- **Primary actor:** System.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** Overall is in 0–100 and grade is A at 90+, B 80–89, C 70–79, D 60–69 and E below 60.
- **Evidence/reason:** `app/services/scoring.py` and scoring tests.
- **Verification method:** Boundary-value unit tests for overall and grade thresholds.

## FR-013: Generate a CLIP visual assessment

- **Description:** The system shall use the pretrained CLIP model to return an optional 0–100 visual-quality opinion.
- **Primary actor:** System.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** With available weights, a valid design produces a 0–100 score and model identifier; load/inference failure returns unavailable without blocking the CV assessment.
- **Evidence/reason:** `app/ai/clip_analyzer.py`, `app/ai/model_loader.py` and CLIP tests.
- **Verification method:** Stubbed, unavailable-model and real-local-weight tests.

## FR-014: Generate a NIMA visual assessment

- **Description:** The system shall use the pretrained NIMA model to return an optional native 0–10 opinion.
- **Primary actor:** System.
- **Priority:** Medium.
- **Implementation status:** BUILT.
- **Acceptance criteria:** With available weights, the score remains on the native 0–10 scale and model identifier is stored; failure returns unavailable without blocking.
- **Evidence/reason:** `app/ai/nima_analyzer.py` and NIMA tests.
- **Verification method:** Unit/integration tests for native scale and fail-soft behavior.

## FR-015: Combine available assessment components

- **Description:** The system shall combine available CV, CLIP and NIMA components using default weights 50%, 25% and 25%, convert NIMA to 0–100, and renormalise available weights.
- **Primary actor:** System.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** Missing components are excluded and remaining weights sum to 1; a component is never substituted with zero; no usable component returns no combined score.
- **Evidence/reason:** `app/services/combined.py`, `config.py` and combined-score tests.
- **Verification method:** Unit tests for full, partial and missing component combinations.

## FR-016: Present a single ordinary-user result

- **Description:** The default result shall show one combined score, a short explanation of appearance and four-category intended-use suitability.
- **Primary actor:** Normal user.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** The result page does not expose technical principle scores or model identifiers by default and includes a short next-step recommendation.
- **Evidence/reason:** Result/report routes and plain-language/suitability modules; template and PDF tests.
- **Verification method:** Route/page test separating default ordinary content from technical details.

## FR-017: Generate grade and plain-language feedback

- **Description:** The system shall present understandable strengths, weaknesses and ordered improvement suggestions.
- **Primary actor:** Normal user.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** Principles at least 75 are strengths, below 60 are weaknesses, and recommendations are ordered by lowest score first.
- **Evidence/reason:** `app/services/feedback.py` and plain-language tests.
- **Verification method:** Boundary and ordering unit tests plus ordinary-page rendering.

## FR-018: Provide poor-quality improvement guidance

- **Description:** The system shall place improvement guidance before use for poor-quality designs.
- **Primary actor:** Normal user.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** A combined quality level below the application thresholds is accompanied by visible improvement suggestions and a caution in the suitability output.
- **Evidence/reason:** `feedback.py`, `suitability.py` and `plain_language.py`.
- **Verification method:** Poor-score fixture test across result/report output.

## FR-019: Recommend intended uses automatically

- **Description:** The system shall assess Social media, Printing, Professional use and General digital sharing automatically without user purpose selection.
- **Primary actor:** Normal user.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** All four category outcomes are returned as Suitable, Suitable with improvements, Needs technical checking or Not recommended.
- **Evidence/reason:** `app/services/suitability.py` and suitability tests.
- **Verification method:** Boundary and category matrix tests for dimensions and quality.

## FR-020: Provide detailed assessment

- **Description:** The system shall retain and, where allowed, display eight principle scores, component scores and model identifiers.
- **Primary actor:** Administrator or normal user.
- **Priority:** Medium.
- **Implementation status:** BUILT.
- **Acceptance criteria:** The ordinary default view excludes technical component scores and model identifiers. A normal user may open the plain-language detailed assessment, but must not see technical CV/CLIP/NIMA numbers or model identifiers. An administrator may see the technical component, principle and model details.
- **Evidence/reason:** Detailed report/result context and role-based PDF rendering.
- **Verification method:** Role-visibility tests for ordinary default/detailed view and administrator technical view.

## FR-021: Display assessment history

- **Description:** The system shall show the signed-in ordinary user a per-user assessment history.
- **Primary actor:** Normal user.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** Only the account owner’s assessments are listed; current totals and combined averages are derived from all stored rows.
- **Evidence/reason:** `/history`, dashboard and `database.get_history/get_user_stats`.
- **Verification method:** Cross-owner history and dashboard aggregation tests.

## FR-022: Produce HTML and PDF reports

- **Description:** The system shall generate a full HTML report and a genuine PDF report for an owned assessment.
- **Primary actor:** Normal user or administrator.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** HTML and PDF carry the same role-appropriate values; PDF downloads have `application/pdf` content and remain readable.
- **Evidence/reason:** `app.py` report/PDF routes and `app/services/pdf_report.py`.
- **Verification method:** HTML/PDF MIME, signature, content and role tests.

## FR-023: Provide administrator dashboard information

- **Description:** The system shall show administrators aggregate statistics, user counts and recent assessment activity.
- **Primary actor:** Administrator.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** The dashboard is role-guarded and reflects database data.
- **Evidence/reason:** `app/routes/admin.py` and admin tests.
- **Verification method:** Admin route test with database-count fixtures.

## FR-024: Manage users as an administrator

- **Description:** The administrator shall list users, view user detail/history, enable or disable accounts and permanently delete another account.
- **Primary actor:** Administrator.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** A specified user record is updated/deleted; self-disable and self-delete are prevented; deleted assessments cascade and upload cleanup is attempted.
- **Evidence/reason:** `app/routes/admin.py`, `app/models/user.py` and account-deletion tests.
- **Verification method:** Route/database/filesystem integration tests for toggle, delete and guards.

## FR-025: Apply CSRF protection

- **Description:** State-changing HTTP requests shall require a valid session-bound CSRF token outside the testing configuration.
- **Primary actor:** Normal user or administrator.
- **Priority:** High.
- **Implementation status:** PARTIAL.
- **Acceptance criteria:** Missing or mismatched tokens are rejected and logout is no longer an unsafe state-changing GET route.
- **Evidence/reason:** `_verify_csrf()` exists; logout remains GET and secure-cookie/deployment settings remain unverified.
- **Verification method:** CSRF tests; future POST logout and cookie-policy tests.

## FR-026: Handle upload and assessment errors safely

- **Description:** The system shall provide clear user-facing failures for invalid or unsupported uploads and fail softly if optional AI components cannot run.
- **Primary actor:** Normal user.
- **Priority:** High.
- **Implementation status:** PARTIAL.
- **Acceptance criteria:** Invalid upload/analysis exceptions do not expose stack traces or break the rule-based assessment; AI failure is represented as unavailable.
- **Evidence/reason:** Friendly upload responses and optional AI catches exist; audit notes broad exception handling and possible exposed exception text.
- **Verification method:** Negative upload/model-exception tests and log/response review.

## FR-027: Preserve assessment data

- **Description:** The system shall persist analysis scores, components, suitability, image properties and timestamps for each user-owned assessment.
- **Primary actor:** System.
- **Priority:** High.
- **Implementation status:** BUILT.
- **Acceptance criteria:** A completed assessment can be retrieved after a model becomes unavailable and stored values remain unchanged.
- **Evidence/reason:** `app/models/database.py` save/get operations and migration tests.
- **Verification method:** Persistence, migration and repeat retrieval tests.

# 4. Non-functional requirements

NFR labels in this section distinguish assignment expectations, implementation evidence and remaining verification. Assignment targets are requirements to verify or implement, not claims of achieved performance.

| ID | Quality | Measurable criterion and verification method | Status |
|---|---|---|---|
| NFR-001 Performance | Feedback response time p95 shall be no greater than 8 seconds per image on the student-laptop reference environment. | 95% of 100 or more timed uploads complete within 8 seconds on a documented 4 GB-RAM laptop with a 2 Mbps profile. Verify by load/performance report. | NOT YET MEASURED |
| NFR-002 Concurrency | The system shall support 90 concurrent users performing normal read/upload operations. | A controlled 90-user test completes the defined workflow with 95% of actions within NFR-001 and no unhandled server errors. | NOT YET MEASURED |
| NFR-003 Availability | Production monthly availability shall be at least 99%. | Monitor the approved production endpoint for 30 days; downtime shall not reduce availability below 99%. | NOT DEPLOYMENT-VERIFIED |
| NFR-004 Scalability/storage | The design shall store at least 20,000 design records and associated metadata without loss. | Insert/export/read 20,000 valid assessment fixtures and reconcile all counts; no lost or orphaned records. | NOT LOAD-TESTED |
| NFR-005 Retention | Design and analysis records shall be retained for at least one year unless account deletion or an approved privacy rule deletes them. | An audit record shows that eligible records remain available for 12 months; policy/deletion exceptions are logged. | POLICY NOT IMPLEMENTED/VERIFIED |
| NFR-006 Environment | Core operation shall remain usable on a student laptop with 4 GB RAM and 2 Mbps connectivity. | Repeated core upload/result/report smoke tests complete in the defined constrained environment. | NOT MEASURED |
| NFR-007 Reliability | Rule-based assessment shall complete for each valid image; optional CLIP/NIMA failure shall not prevent storage of an assessment. | 100 valid representative images produce a CV result and stored record even when AI components fail. | VERIFIED ONLY AS UNIT/BASELINE EVIDENCE |
| NFR-008 Security | Passwords shall be hashed; protected routes shall enforce role/account status; upload access shall be owner/admin scoped; state-changing requests shall use CSRF. | Security tests cover all implemented controls, and no unresolved critical finding remains. Logout and cookie hardening remain explicit gates. | PARTIALLY VERIFIED |
| NFR-009 Usability | An ordinary user shall understand the combined score and immediate next step without design terminology. | In moderated UAT, at least 90% identify the main score and 80% identify the next action. | IMPLEMENTED; USER TESTING REQUIRED |
| NFR-010 Accessibility | Core flows and reports shall support keyboard operation and readable text with 4.5:1 normal-text contrast and 3:1 large-text/non-text contrast where applicable. | A documented WCAG check covers keyboard flow and measured contrast; no unresolved WCAG-A/AA blocker is reported. | NOT VERIFIED |
| NFR-011 Maintainability | Requirements shall map to modules and focused tests; configuration shall separate weights and environment settings. | Every FR/NFR is traceable and changed modules have focused tests; standard analysis reports no new high-severity finding. | PARTIAL |
| NFR-012 Portability | The application shall run with documented dependencies in Windows and comparable supported Python environments. | A repeatable setup run succeeds on each documented environment; no undocumented native dependency is required. | PARTIAL |
| NFR-013 Data integrity | Stored assessments shall be linked to valid owners and preserve component values; account deletion shall be transactional for database records. | Migration/fresh-schema tests preserve values and cascades; orphan or inconsistent records equal zero in test fixtures. | PARTIALLY VERIFIED |
| NFR-014 Privacy | Uploaded designs and assessment results shall be accessible only to their owner or an authorized administrator. | 100 cross-owner/static/report access attempts are denied for ordinary users; admin access is explicitly authorized. | PARTIAL |
| NFR-015 Error handling | Operational errors shall be logged without exposing internals to users. | Tests verify no stack trace/internal exception is rendered and the log contains a diagnosable event ID. | NOT VERIFIED |
| NFR-016 Model honesty | Model and combined outputs shall be labelled as software opinions and not scientific validation or professional assurance. | A terminology scan of result/report/PDF text finds no scientific-validity or DPI guarantee claim. | BUILT FOR PRESENTATION; VALIDATION OUTSTANDING |
| NFR-017 Cultural fairness | Before Malawian deployment, a representative Malawian-design audit shall document systematic score penalties or mitigation. | The audit dataset and review report are approved; no unmitigated systematic penalty is demonstrated or the residual risk is explicit. | NOT DONE |
| NFR-018 Model human-validation transparency | No CLIP/NIMA scientific validity claim shall be made until project-specific human agreement evidence exists. | The validation report is linked to an approved 100-design, three-expert protocol and correlation result; otherwise UI/report language remains qualified. | EVIDENCE REQUIRED |

# 5. External interface requirements

## 5.1 User interface

- Browser pages for registration, login, dashboard, upload/analyse, result, detailed report, history, profile and administration.
- Ordinary-user result pages use a simple combined score and suitability summary.
- Detailed technical values are available in administrator/detailed views.
- PDF download and browser print/save are supported.

## 5.2 Software interfaces

- SQLite through Python `sqlite3`.
- OpenCV and NumPy for CV processing.
- Pillow for decoding and image properties.
- Hugging Face Transformers/PyTorch for CLIP.
- `timm`/PyTorch for NIMA.
- ReportLab for PDF generation.
- Werkzeug for password hashing and Flask sessions.

## 5.3 Hardware interfaces

No dedicated sensor or hardware interface is required. The deployment host requires CPU, RAM, persistent storage and network access for the browser and optional model-weight retrieval. The assignment reference environment is a 4 GB-RAM student laptop on 2 Mbps connectivity.

## 5.4 Communication interfaces

- HTTP/HTTPS browser-server communication.
- Form-encoded uploads and session cookies.
- JSON/XHR feedback for the asynchronous upload interface.
- SQLite local file access.
- Optional network access to pretrained-model repositories.

# 6. Data requirements

## 6.1 Existing entities

| Entity | Principal fields |
|---|---|
| `users` | ID, username, unique email, password hash, role, active flag, created date |
| `analyses` | ID, owner, filename/path, CV result/grade, palette/categories, optional CLIP/NIMA values and identifiers, combined score metadata, suitability, image properties, timestamp |
| `design_labels` | ID, unique image path, good/weak label, score, feature JSON, timestamp |

## 6.2 Relationships

- One user may own zero or many analyses.
- One analysis belongs to one user in newly written records.
- Assessment deletion cascades with account deletion in a fresh/fk-enabled schema.
- Design labels are keyed separately by image path and are not foreign-keyed to analyses.

## 6.3 Retention and privacy

No implemented automated retention or archival process satisfies the one-year assignment target. Production policy must define creation, review, retention, anonymisation and deletion schedules. Stored passwords shall remain hashed; upload paths and assessment records shall remain owner/admin controlled.

## 6.4 Security and privacy requirements

- Passwords shall be stored only as password hashes.
- Protected routes shall re-check active account state.
- Administrator routes shall re-check the database role.
- Ordinary users shall not retrieve another user's result, history or upload.
- Administrator access shall not expose technical details to ordinary users.
- State-changing requests shall use CSRF tokens outside the testing harness.
- Upload names shall be safe and owner-controlled.
- Sensitive internal exceptions shall not be returned to users.
- Upload, account and assessment data shall follow an approved consent, retention and deletion policy.
- Session-secret and deployment-cookie settings shall be configured rather than left to implicit defaults.

# 7. Business rules

- Registration always creates a normal `user` role.
- The ordinary-user default shall contain one combined score, short appearance explanation, improvement guidance and intended-use suitability.
- Technical eight-principle scores and CLIP/NIMA model details shall remain outside the ordinary default view. The current interface exposes a plain-language detailed assessment to ordinary users, but not technical component/model numbers.
- The default combined weights shall be CV 50%, CLIP 25% and NIMA 25%.
- NIMA shall remain on its native 0–10 scale in storage; it shall be converted to 0–100 only for combination.
- Missing components shall be excluded and remaining weights renormalised; no missing component shall be treated as zero.
- If no component is usable, no combined score shall be fabricated.
- Printing advice shall describe pixel assumptions only and shall not guarantee DPI or final print acceptance.
- CLIP/NIMA shall be labelled as optional pretrained-model opinions, not scientific truth.
- Lecturer score override and recorded expert calibration shall remain proposed functionality until source and data evidence exists.
- Poor-quality designs shall receive improvement guidance before use.

# 8. Constraints and dependencies

- 10 MiB request limit.
- Allowed extensions: PNG, JPG, JPEG, WEBP, BMP, GIF.
- Pretrained model weights may be unavailable.
- Internet availability is not required for the rule-based CV path after dependencies are installed.
- SQLite and local filesystem persistence are deployment constraints.
- No dedicated PDF/print platform integration is required.
- The NIMA and CLIP outputs are not scientifically validated for the project population.

# 9. Requirements traceability

See `REQUIREMENTS_TRACEABILITY_MATRIX.md`. Every functional and non-functional requirement is mapped to a use case or quality objective, existing/proposed design component, test method and evidence status.

# 10. Acceptance and verification approach

Requirements shall be verified at the smallest appropriate level:

- Unit tests for scoring, feedback, combined arithmetic and data helpers.
- Route tests for authentication, roles, upload privacy and CSRF.
- Integration tests for upload-to-result-to-history and report flows.
- PDF contract tests for genuine PDF content and role-aware detail.
- Automated test baseline review for regression evidence.
- Performance tests for p95, concurrency and storage under the stated targets.
- Retention/audit testing for one-year retention and deletion policies.
- Human elicitation, prototype evaluation and expert-rating studies for usability and cultural/model validity.

A requirement is not accepted solely because source code exists. It is accepted only when its acceptance criteria and supporting evidence are recorded.

# 11. Three complete use-case specifications

## UC-001 Upload a design and receive an assessment

- **Use-case ID:** UC-001
- **Name:** Upload a design and receive an assessment
- **Primary actor:** Normal user
- **Supporting actors:** SQLite database, local image pipeline, optional CLIP and NIMA model services
- **Preconditions:** The user is registered and signed in; the upload area is available.
- **Trigger:** The user chooses a design and submits it for analysis.
- **Main success flow:**
  1. The system confirms the user session.
  2. The user selects an image and submits `/analyze`.
  3. The system validates presence, extension and request size.
  4. The system saves a UUID-prefixed, safe filename.
  5. The system decodes and preprocesses the image.
  6. The system calculates eight CV scores and the CV overall/grade.
  7. The system attempts CLIP and NIMA inference.
  8. The system combines available components with renormalised weights.
  9. The system assesses all four intended uses and stores the assessment.
  10. The system redirects the user to the result page.
- **Alternative flows:**
  - CLIP or NIMA is unavailable: the available components continue and partial metadata is stored.
  - An older assessment has no combined score: its report states that a combined result is unavailable.
- **Exception flows:**
  - No file or empty filename: the system shows a clear error.
  - Unsupported extension or oversized request: the system rejects the upload.
  - Image decoding or analysis fails: the system reports a friendly failure and no false assessment.
- **Postconditions:** A persisted assessment exists for the owner, or no assessment is saved after a failed upload/analysis.
- **Related functional requirements:** FR-005, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-018, FR-019, FR-027.

## UC-002 View plain-language feedback and intended-use suitability

- **Use-case ID:** UC-002
- **Name:** View feedback and intended-use recommendation
- **Primary actor:** Normal user
- **Supporting actors:** Assessment database and report/PDF service
- **Preconditions:** The user owns a completed assessment and is signed in.
- **Trigger:** The user opens the result or report for the assessment.
- **Main success flow:**
  1. The system verifies ownership.
  2. The system loads the stored combined score and suitability record.
  3. The system presents one combined score and short appearance explanation.
  4. The system presents automatic outcomes for Social media, Printing, Professional use and General digital sharing.
  5. The system presents strengths, weaknesses and ordered improvement guidance.
  6. The user may open a detailed report or download a PDF.
- **Alternative flows:**
  - A combined score is unavailable: the system omits the numeric result and explains the component state.
  - The viewer is an ordinary user: the collapsible detailed assessment presents plain-language principle information but no technical component/model numbers.
  - The viewer is an administrator: the detailed and technical sections may include component, principle and model identifiers.
- **Exception flows:**
  - The assessment belongs to another ordinary user: deny access.
  - The assessment or uploaded file is missing: show a clear not-found/unavailable response.
- **Postconditions:** The user has viewed or exported role-appropriate feedback; ordinary default output excludes technical component and model identifiers.
- **Related functional requirements:** FR-007, FR-016, FR-017, FR-018, FR-019, FR-020, FR-022.

## UC-003 Manage users or review system information

- **Use-case ID:** UC-003
- **Name:** Administer users and review system information
- **Primary actor:** Administrator
- **Supporting actors:** SQLite database and upload file service
- **Preconditions:** The administrator is signed in and has an active `admin` role.
- **Trigger:** The administrator opens `/admin/` or an account-management action.
- **Main success flow:**
  1. The system re-reads the account role and active status.
  2. The administrator views aggregate stats, users and recent assessments.
  3. The administrator opens a user detail page.
  4. The administrator enables/disables the account or deletes it as a separate confirmed action.
  5. The system updates/deletes the database record and attempts upload cleanup.
  6. The system confirms the outcome.
- **Alternative flows:**
  - The administrator opens the view only.
  - An account has no assessments or uploaded files.
- **Exception flows:**
  - A normal user requests an admin route: return 403.
  - The administrator attempts to disable or delete self: reject and retain the account.
  - The target account does not exist: return 404.
  - Upload cleanup fails: database deletion remains recorded and the UI reports the account outcome.
- **Postconditions:** Account status or deletion is persisted and current user/assessment lists reflect the change.
- **Related functional requirements:** FR-006, FR-023, FR-024.

## 11.1 Volere-style representative requirement shells

## V-001: Feedback response time

- **Requirement ID:** V-001
- **Requirement type:** Performance
- **Description:** A normal image upload and feedback response shall achieve p95 no greater than 8 seconds.
- **Rationale:** Feedback should be usable on low-bandwidth, limited-capacity student devices.
- **Source:** Assignment target and intended Malawian ordinary-user context.
- **Fit criterion:** On a 4 GB-RAM reference laptop over 2 Mbps, with a representative image set and 100 repeated requests, p95 response time is ≤ 8 seconds.
- **Customer satisfaction:** 5 — fast feedback is a core usability benefit.
- **Customer dissatisfaction:** 5 — waiting more than 8 seconds makes the feedback workflow impractical.
- **Priority:** High
- **Dependencies:** V-002 for concurrent load; model warm-up/load performance and deployment resources.
- **Conflicts:** First-run model download can delay response unless warm-up or caching is treated separately.
- **Supporting materials:** `docs/00-baseline/SIGNATURE_CHALLENGE_GAP_ANALYSIS.md`; performance test report (not yet created).
- **History:** Created from assignment requirements; status untested.

## V-002: Concurrent use

- **Requirement ID:** V-002
- **Requirement type:** Capacity
- **Description:** The deployment shall support 90 concurrent users using normal dashboard/upload/report operations.
- **Rationale:** The system should handle a practical class or organisational usage peak.
- **Source:** Assignment target.
- **Fit criterion:** A controlled load test at 90 concurrent virtual users completes 95% of operations within NFR-001 and has no unhandled server errors.
- **Customer satisfaction:** 4 — 90-user use is likely during classes or organisational events.
- **Customer dissatisfaction:** 5 — slow or failed use could prevent a group from completing its tasks.
- **Priority:** High
- **Dependencies:** NFR-001 evidence, production server configuration and database/concurrency testing.
- **Conflicts:** SQLite write concurrency and CPU-bound model inference may limit throughput.
- **Supporting materials:** Baseline metrics and audit deployment limitations.
- **History:** Created for assignment verification; status untested.

## V-003: Image upload validation

- **Requirement ID:** V-003
- **Requirement type:** Functional/security
- **Description:** Upload handling shall verify image content, not only filename extensions, and shall limit request size to 10 MiB.
- **Rationale:** Prevents unsupported, corrupt or disguised content and orphaned files.
- **Source:** As-built audit and FR-009.
- **Fit criterion:** 1000 generated files containing valid PNG/JPG/WEBP/BMP/GIF signatures are accepted; renamed or corrupted/non-image files are rejected before persistence; requests above 10 MiB receive a 413/clear error.
- **Customer satisfaction:** 4 — predictable validation protects users and storage.
- **Customer dissatisfaction:** 5 — corrupt or disguised uploads can create misleading or harmful reports.
- **Priority:** High
- **Dependencies:** FR-008, PIL/OpenCV decoding, storage cleanup.
- **Conflicts:** GIF animation/multi-frame handling may require a supported decoding policy.
- **Supporting materials:** `documentation/AS_BUILT_SYSTEM_AUDIT.md`, upload tests.
- **History:** Identified PARTIAL in baseline audit.

## V-004: Plain-language ordinary-user result

- **Requirement ID:** V-004
- **Requirement type:** Usability
- **Description:** The default result shall display one combined score, a short appearance explanation and automatic four-category suitability with beginner-readable language.
- **Rationale:** Ordinary users need useful feedback without professional design terminology.
- **Source:** Project-specific decisions and thesis.
- **Fit criterion:** In a moderated test with at least 10 target users, at least 90% correctly identify the main score and at least 80% correctly describe the recommended next action, with no technical principle terms required to complete the task.
- **Customer satisfaction:** 5 — the main result is understandable and immediately useful.
- **Customer dissatisfaction:** 5 — terminology or overload could prevent ordinary users from acting.
- **Priority:** High
- **Dependencies:** Usability elicitation evidence and FR-016–FR-019.
- **Conflicts:** Technical detail must remain available without overloading the default view.
- **Supporting materials:** `ELICITATION_PLAN_AND_EVIDENCE.md`, UI templates and plain-language modules.
- **History:** New evidence-based usability shell; no participant evidence yet.

## V-005: Human-agreement validation

- **Requirement ID:** V-005
- **Requirement type:** Validation/model quality
- **Description:** The system’s output shall be evaluated against ratings from at least three human experts on at least 100 designs.
- **Rationale:** Prevents inference of scientific validity from passing software tests.
- **Source:** Signature Challenge gap analysis.
- **Fit criterion:** A reproducible study reports Spearman correlation ≥ 0.6 on the 100-design, three-expert dataset with exclusions and uncertainty documented.
- **Customer satisfaction:** 4 — validated agreement would increase trust and allow stronger claims.
- **Customer dissatisfaction:** 5 — unsupported validation claims would mislead users and stakeholders.
- **Priority:** High
- **Dependencies:** Ethics/consent, expert sampling, data governance and a validated protocol.
- **Conflicts:** No project-wide evidence may claim CLIP/NIMA scientific validity until this criterion passes.
- **Supporting materials:** `scripts/validate_clip.py`, Signature Challenge gap analysis.
- **History:** Identified as NOT DEMONSTRATED.

