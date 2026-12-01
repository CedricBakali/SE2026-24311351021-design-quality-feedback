# DesignScore v0.7-asbuilt System Audit

## 1. Report Purpose

This report documents the observed implementation state of DesignScore for the `v0.7-asbuilt` baseline. It is based on read-only inspection of application source, configuration, templates, tests, repository metadata and database schema.

“BUILT” means that implementation for the feature was found in the inspected source. It does not establish accuracy, production readiness, or successful operation in every deployment. Test results are reported separately from implementation findings. No application, test suite, migration, or manual runtime validation was performed for this audit.

## 2. Repository and Version Baseline

| Property | State observed at audit start |
|---|---|
| Repository | `C:\Users\Cedric Bakali\Desktop\AI-Powered Graphic Design Quality Assessment Assistant\PROJECT\AI-Graphic-Design-Quality-Assessment` |
| Branch | `main` |
| HEAD | `411b27cc4c3b9adc68ec3e0bea494cc66fb6e564` (`411b27c`) |
| Latest commit | `Add administrator account deletion` |
| Existing tags | None |
| Staged paths | `.gitignore`; `documentation/DesignScore_Thesis.docx` |
| Unstaged tracked paths | `documentation/DesignScore_Thesis.docx` |
| Existing untracked path | `documentation/BASELINE_TEST_REPORT.md` |

The thesis path appeared as `AM` in Git status: it is staged as an addition and also has a working-copy modification relative to the staged version. This differs from the previously expected state, which had no unstaged tracked changes. The thesis contents were not inspected or changed for this report. No discrepancy was observed in branch, HEAD, commit message, or tags.

At the audit start, no Git tags were present. The annotated tag `v0.7-asbuilt` was created retrospectively on 30 November 2026, points to the original baseline commit `411b27cc4c3b9adc68ec3e0bea494cc66fb6e564`, and was pushed to `origin`. It records the baseline for traceability and does not mean the tag existed before the documentation work.

## 3. System Overview

DesignScore is a Flask application that accepts graphic-design images, calculates eight heuristic computer-vision scores, and produces assessment results, recommendations, intended-use guidance, history and reports. The active assessment flow also calls pretrained CLIP and NIMA inference when available and calculates a combined score from available components.

The computer-vision score and the AI components are distinct calculations. The code defines a combined weighted score for user-facing results; it is therefore inaccurate to describe the current implementation as having no combined score. The AI assessments are implemented, but their accuracy for graphic-design assessment has not been established by a completed project-specific human-rating study.

## 4. System Architecture and Main Components

- **Flask entry point and request flow:** [app.py](../app.py) creates the Flask app and handles `/`, `/analyze`, `/result/<id>`, `/report/<id>`, PDF download and `/history`. It registers authentication, dashboard, admin and training blueprints. The `/analyze` route is defined directly in `app.py`; [app/routes/analysis.py](../app/routes/analysis.py) contains a helper blueprint that is not registered.
- **Authentication and user records:** [app/routes/auth.py](../app/routes/auth.py) implements registration, login, logout and route guards. [app/models/user.py](../app/models/user.py) contains user persistence operations and password hashing.
- **Database access:** [app/models/database.py](../app/models/database.py) provides SQLite connections, schema initialization, analysis storage, history, statistics and human-label persistence.
- **Computer vision and scoring:** [app/services/analysis.py](../app/services/analysis.py) implements the eight heuristic category scores; [app/services/scoring.py](../app/services/scoring.py) calculates their mean and assigns a letter grade.
- **AI models:** [app/ai/clip_analyzer.py](../app/ai/clip_analyzer.py) implements CLIP inference; [app/ai/model_loader.py](../app/ai/model_loader.py) loads and caches CLIP. [app/ai/nima_analyzer.py](../app/ai/nima_analyzer.py) builds and runs NIMA. The experimental scikit-learn training code is separate from the active assessment flow. [app/ai/vlm_analyzer.py](../app/ai/vlm_analyzer.py) is empty.
- **Feedback and suitability:** [app/services/feedback.py](../app/services/feedback.py), [app/services/plain_language.py](../app/services/plain_language.py) and [app/services/suitability.py](../app/services/suitability.py) generate feedback, plain-language presentation and four-category usage guidance.
- **Administration:** [app/routes/admin.py](../app/routes/admin.py) implements the admin dashboard and user-management actions. [app/routes/training.py](../app/routes/training.py) implements admin-only design labelling.
- **Reports and presentation:** [app/services/pdf_report.py](../app/services/pdf_report.py) builds PDF output. Jinja templates are under [app/templates/](../app/templates/); CSS and JavaScript are under [static/](../static/).
- **Configuration:** [config.py](../config.py) resolves the session-signing key and defines configurable default combined-score weights and upload-related settings.

Application import has side effects in source: `app.py` ensures the upload directory exists, calls `database.init_db()` and may start CLIP warm-up. These operations were inspected but not executed during this audit.

## 5. Functional Implementation Assessment

| Feature | Status | Evidence and explanation |
|---|---|---|
| User registration | **BUILT** | Registration logic in [auth.py](../app/routes/auth.py); tests in [test_auth.py](../tests/test_auth.py). |
| User login and logout | **BUILT** | Password and active-account checks are implemented. Logout clears the session, but is a GET route; see security assessment. |
| Password hashing and password changes | **BUILT** | Werkzeug hash/check helpers in [user.py](../app/models/user.py); password-change route in [dashboard.py](../app/routes/dashboard.py). |
| User access control | **BUILT** | Route guards and owner-scoped database lookups; ownership/privacy tests include [test_uploads_privacy.py](../tests/test_uploads_privacy.py). |
| Administrator authentication | **BUILT** | `admin_required` in [auth.py](../app/routes/auth.py) re-reads the role from the database. |
| Image upload | **BUILT** | Upload and analysis path in [app.py](../app.py); request-flow tests in [test_upload.py](../tests/test_upload.py). |
| Image format and file-size validation | **PARTIALLY BUILT** | Extension allowlist and 10 MiB request-body cap exist. Content-signature/MIME validation is not explicit; the image is saved before decoding, and a failed analysis does not remove that saved file. |
| Image preprocessing | **BUILT** | RGB decoding and downscaling are implemented in [analysis.py](../app/services/analysis.py); helper conversions are in [preprocessing.py](../app/cv/preprocessing.py). |
| Eight computer-vision principles | **BUILT** | Eight category functions and an orchestrator are in [analysis.py](../app/services/analysis.py). [test_analysis.py](../tests/test_analysis.py) checks category count, range and mean behavior. |
| CLIP inference | **BUILT** | Zero-shot inference and model loading in [clip_analyzer.py](../app/ai/clip_analyzer.py) and [model_loader.py](../app/ai/model_loader.py). Prior baseline tests exercised real inference; that does not prove deployment-independent availability or accuracy. |
| NIMA inference | **BUILT** | VGG-16 NIMA inference in [nima_analyzer.py](../app/ai/nima_analyzer.py). Prior baseline tests exercised real inference with the local checkpoint. |
| Combined scoring | **BUILT** | Weighted combination in [combined.py](../app/services/combined.py), with unit tests in [test_combined.py](../tests/test_combined.py). |
| Letter-grade assignment | **BUILT** | CV grade thresholds in [scoring.py](../app/services/scoring.py). Combined-score labels use a separate scale. |
| Feedback generation | **BUILT** | Strengths, weaknesses and weakest-first recommendations in [feedback.py](../app/services/feedback.py). |
| Intended-use suitability recommendations | **BUILT** | Four usage categories and resolution/quality tiers in [suitability.py](../app/services/suitability.py). |
| Plain-language results | **BUILT** | Presentation translation in [plain_language.py](../app/services/plain_language.py). |
| Detailed assessment | **BUILT** | Result and report routes/templates include detailed sections; technical details are role-gated. |
| Assessment history | **BUILT** | Per-user history route and queries in [app.py](../app.py) and [database.py](../app/models/database.py). |
| PDF reports | **BUILT** | ReportLab PDF construction in [pdf_report.py](../app/services/pdf_report.py); PDF contract tests in [test_pdf_download.py](../tests/test_pdf_download.py). |
| Administrator dashboard and user management | **BUILT** | Dashboard, user listing, detail, enable/disable and account deletion in [admin.py](../app/routes/admin.py). |
| Assessment/data management | **PARTIALLY BUILT** | Assessment persistence and admin visibility exist. Account deletion cascades assessments and attempts upload cleanup, but a separate admin workflow to edit or delete individual assessments was not identified. Label management is available separately. |
| Security controls | **PARTIALLY BUILT** | Several controls are implemented, but gaps and unverified deployment settings remain; see Section 12. |
| Error handling and logging | **PARTIALLY BUILT** | Some errors are converted to responses and optional AI fails soft. Several exceptions are swallowed without logging; upload-analysis errors expose exception text to the caller. |
| VLM assessment | **NOT BUILT** | [vlm_analyzer.py](../app/ai/vlm_analyzer.py) has no implementation. |
| Completed human validation study for CLIP and NIMA | **NOT BUILT** | No project-specific human-rated dataset or completed validation results were identified. The CLIP validation script is a scaffold requiring supplied ratings. |

## 6. Image Upload and Preprocessing

The `/analyze` handler in [app.py](../app.py) accepts an uploaded file, checks its filename extension against the configured image extensions, applies `secure_filename`, prefixes the stored filename with a UUID and saves it under `static/uploads/`. Flask's `MAX_CONTENT_LENGTH` is 10 MiB, which limits the request body; it is not an independent image-signature check.

Decoding happens later when the analysis pipeline opens the saved file using Pillow. Thus a permitted extension does not itself prove the content is a valid image. The source does not identify independent MIME or magic-byte validation. Because the file is saved before analysis, a decode or analysis failure can leave an upload without a corresponding successful analysis record.

The CV analysis path converts images to RGB and downsizes images whose longest side exceeds 1000 pixels. Additional grayscale and HSV preprocessing helpers exist in [app/cv/preprocessing.py](../app/cv/preprocessing.py), used by the experimental feature workflow.

## 7. AI Assessment Components

### CLIP

The implemented model identifier is `openai/clip-vit-base-patch32`. The loader in [model_loader.py](../app/ai/model_loader.py) lazily loads pretrained weights, caches the model and configures CPU inference. [clip_analyzer.py](../app/ai/clip_analyzer.py) compares image and text embeddings for one positive and one negative design-quality prompt, applies a two-class softmax and maps the positive probability to a score from 0 to 100. Additional prompt pairs are reported as impressions and do not enter that score.

CLIP weight files were present during the audit. The prior baseline run had no skipped tests and included tests that require model loading and real inference. This establishes that inference ran in that test environment; it does not establish availability in every deployment. No human-rating dataset or completed graphic-design validation result was identified. [scripts/validate_clip.py](../scripts/validate_clip.py) requires ratings supplied by the project owner.

### NIMA

The implementation in [nima_analyzer.py](../app/ai/nima_analyzer.py) builds a VGG-16 network with `timm`, loads an AVA NIMA checkpoint and predicts a probability distribution over ratings 1–10. Its reported estimate is the expected rating on a 0–10 display scale. The combined scorer converts it to the common 0–100 scale by multiplying by ten.

The checkpoint was present during the audit, and the prior baseline run included unskipped real-inference tests. NIMA’s AVA training domain concerns photographic aesthetics; project-specific validation for graphic-design assessment has not been completed.

### VLM and experimental training

The VLM module [vlm_analyzer.py](../app/ai/vlm_analyzer.py) is empty. The admin labelling and scikit-learn training experiment in [training.py](../app/routes/training.py), [model_manager.py](../app/ai/model_manager.py) and [scripts/train_model.py](../scripts/train_model.py) is separate from the active assessment pipeline; it is not the CLIP or NIMA inference implementation.

## 8. Scoring and Grade Calculation

Each of the eight CV principle functions returns a score in the 0–100 range. In [scoring.py](../app/services/scoring.py), the CV overall is the rounded arithmetic mean of the eight category scores. CV letter grades are:

| Grade | Threshold |
|---|---:|
| A - Excellent | 90 or higher |
| B - Good | 80–89 |
| C - Fair | 70–79 |
| D - Needs work | 60–69 |
| E - Poor | Below 60 |

The combined score in [combined.py](../app/services/combined.py) uses default weights of CV 50%, CLIP 25% and NIMA 25%, defined in [config.py](../config.py). Environment variables can override the defaults. The function converts NIMA to 0–100, excludes unavailable or zero-weight components, renormalizes the remaining weights, calculates a weighted mean and rounds to an integer. If all applicable weights are zero, available components share equally; if none are usable, no combined score is returned.

Combined-score descriptive levels have separate thresholds: Excellent at 85+, Very good at 70+, Good at 55+, Fair at 45+, otherwise Needs improvement. These are not the CV letter grades.

**Weighting limitation:** Readability is itself a weighted composite of Contrast, White Space and Typography, and Readability is then included as one of the eight averaged categories. Those inputs therefore have indirect additional influence on the CV overall. Also, the CV k-means calls do not explicitly set OpenCV’s RNG seed, so the source does not guarantee bit-for-bit repeatability for that portion of analysis.

## 9. Feedback and Intended-Use Suitability

[feedback.py](../app/services/feedback.py) classifies scores of 75 or more as strengths and scores below 60 as weaknesses; recommendations are ordered from lowest category score upward. [plain_language.py](../app/services/plain_language.py) transforms stored category results into concise positives, improvements and summaries without generating new scores.

[suitability.py](../app/services/suitability.py) always evaluates social media, printing, professional use and general digital sharing. It combines resolution tiers with the combined quality tier, uses the weaker tier for each intended use, and provides notes about formats and file size. Printing guidance explicitly treats pixel density as an assumption and warns that pixel dimensions do not reveal actual DPI. These recommendations are guidance, not guarantees of acceptance by a printer or platform.

## 10. Database Design and Data Storage

The application database path identified in source is [app/models/designscore.db](../app/models/designscore.db). The schema was inspected read-only; no user records or credential values were queried.

| Table | Purpose and principal structure |
|---|---|
| `users` | User identity and account fields: integer primary key, username, unique email, password hash, role, active flag and creation time. |
| `analyses` | Per-assessment data: integer primary key, user reference, file metadata, CV overall/grade, serialized palette and categories, optional CLIP/NIMA values and identifiers, combined score metadata, suitability and image properties. |
| `design_labels` | Admin-collected training labels: integer primary key, unique image path, constrained `good`/`weak` label, score, serialized features and creation time. |

`analyses.user_id` references `users.id` with `ON DELETE CASCADE`. The active database reflects an older schema upgraded additively: its `user_id` is nullable, and its `users.role` column lacks the fresh-schema `CHECK` constraint. New analysis writes supply a user ID, but the migrated database does not enforce that non-null condition. `design_labels` is keyed by a unique path and has no foreign key to `analyses`.

## 11. Authentication and User Roles

Registration creates normal user accounts; the role is not selected by the registration form. User passwords are hashed with Werkzeug helpers in [user.py](../app/models/user.py). Login checks the credentials and active flag, clears the previous session and assigns user identity fields.

`login_required` re-reads account state from SQLite; `admin_required` also checks the current database role. Admin routes cover system dashboard, user list and detail, toggling active state and deleting another user. Deletion removes the account and cascades assessment rows, then attempts to remove its uploaded files and labels. Filesystem cleanup is outside the database transaction and failed `OSError` removals are ignored, so complete cleanup is not guaranteed by the database cascade.

## 12. Security Assessment

This is a source-level review, not a penetration test or complete security audit.

| Area | Finding |
|---|---|
| Password storage | **Protection present.** Werkzeug password hashing/checking is used; plaintext passwords are not stored as the password field. |
| Authentication and authorization | **Protection present.** Protected routes verify active accounts and admin roles from the database; assessment lookups are owner-scoped. |
| CSRF | **Partial protection.** A session token is rendered into forms, checked with `compare_digest`, and required on non-safe methods. Enforcement is bypassed when Flask testing mode is on or `CSRF_ENABLED` is false. `/logout` remains a GET route that clears session state. |
| Session secret | **Protection present.** Secret resolution prefers `DESIGNSCORE_SECRET`, otherwise uses a generated, ignored local secret file. If it cannot persist, a process-only key is used. |
| Cookie attributes | **Not verified in application source.** Explicit secure-cookie, SameSite and related settings were not identified; deployment-level configuration was not inspected. |
| Upload validation and privacy | **Partial protection.** Extension allowlist, request cap, safe filename and owner/admin access checks exist. Independent content-signature validation was not identified. |
| Admin training path | **Potential concern.** [training.save](../app/routes/training.py) checks a string prefix and joins the supplied path to the project root without a post-join canonical containment check. The route is admin-only; this path handling merits review and regression tests. |
| Debug mode | **Protection present in inspected configuration.** Debug is off unless `FLASK_DEBUG` explicitly opts in; deployment server settings remain unknown. |
| Brute-force protection | **Not identified.** No login rate limit, lockout or backoff implementation was found in inspected source. |
| Error handling and logging | **Partial protection.** Some optional AI errors fail soft and 413 has a handler. Broad catches and limited logging reduce diagnostic visibility; upload analysis exception text may be returned to the user. |
| Database access | **Protection present in inspected queries.** Queries use bound parameters; connections enable foreign keys and roll back exceptions. Application startup invokes schema initialization, which can alter a database if the app is run. |

## 13. Testing Evidence

The source of the established test evidence is [BASELINE_TEST_REPORT.md](BASELINE_TEST_REPORT.md). The preserved verbose output in `TEST_RUN_2026-11-30.txt` lists all 295 tests as passed and ends with the 295-pass summary; the launching shell separately recorded exit code 0. A Windows cleanup `PermissionError` followed the summary and was not a test failure. The historical preserved output records 286 passed in 324.44 seconds; its exit code and separate failed/skipped counts were not preserved.

| Result | Evidence |
|---|---|
| Latest verified full execution | 295 passed; 0 failed; 0 skipped; 0 errors; 0 xfailed; 0 xpassed; 377.78 seconds |
| Latest execution exit code | 0, recorded by the launching shell; the full verbose test output is preserved separately |
| Historical preserved execution (`pytest_out.txt`, local and ignored) | 286 passed in 324.44 seconds |
| Historical run failed/skipped counts | Not separately recorded in the preserved output |
| Historical run exit code | Not preserved |
| Unpreserved claims (218.85, 258.04, 222.95, 322.55 seconds) | No raw output located; not reported as verified |

No tests were rerun for this report.

The fixtures in [tests/conftest.py](../tests/conftest.py) redirect database operations to a temporary database and application/admin upload writes to a temporary directory, and disable CLIP warm-up. This evidence does not establish that every possible side effect is isolated.

The suite covers authentication, role visibility, CSRF, analysis output contracts, combined-score arithmetic, upload privacy, suitability, report/PDF behavior, migrations and real model inference when weights are present. It does not establish expert agreement, production readiness, complete security, performance under load or defect-free behavior.

Both available summaries are followed by an atexit cleanup exception: `PermissionError: [WinError 5] Access is denied` in pytest’s `_pytest.pathlib.cleanup_numbered_dir` while attempting to unlink the temporary `pytest-current` path. The exception occurs after the passing summary and is not a test failure. The latest launching shell recorded exit code 0, and the complete verbose output is preserved separately. The historical exit code was not preserved. The reason Windows denied access remains unknown and the issue is unresolved.

## 14. Known Limitations and Technical Debt

- The CV scores are rule-based pixel heuristics with fixed thresholds. They do not prove semantic understanding or expert judgment of design quality.
- Readability reuses other scores in the overall mean, giving its component principles additional indirect influence.
- No completed human-rated validation dataset/results for CLIP or NIMA were identified.
- The VLM module is empty.
- The experimental training workflow is not part of active assessment scoring.
- Upload checks rely on filename extension and later image decoding; failed analysis may leave an upload behind.
- The admin training file path needs canonical containment review.
- The legacy database schema lacks some constraints present in a newly created schema.
- No login throttling/lockout was identified; logout remains GET.
- Explicit session-cookie security options and deployment server configuration were not verified.
- Broad exception handling and limited logging make operational diagnosis harder.
- Account deletion can leave files if filesystem cleanup fails after the database operation.
- The CV k-means source does not explicitly seed OpenCV’s RNG.

## 15. Deployment and Operational Limitations

Model weight files were present locally during the audit, and the prior test run exercised real CLIP and NIMA inference without skipped tests. The loaders can download missing weights and run on CPU; this does not verify network access, package compatibility, startup behavior, filesystem permissions or model availability on another machine.

The source’s direct-run path binds to localhost and gates Flask debug mode behind an explicit environment setting. A production WSGI server, TLS termination, cookie policy, environment-secret management and deployment monitoring were not verified. Application startup also initializes the database and may create upload directories or start background CLIP warm-up; deployment operators should account for those effects.

No performance benchmark or large-scale load test was established by the reviewed evidence.

## 16. Recommended Improvement Priorities

These are recommendations, not completed changes:

1. Documentation has been reconciled with source: the [README](../README.md) now describes the eight implemented principles, the ordinary-user combined score, one historical preserved test output and the separately verified latest run. Re-check future README edits against the source and baseline report.
2. Strengthen upload validation with content-based format checks and ensure failed analyses do not leave orphan files.
3. Use a state-changing method for logout, add login abuse controls, and define explicit production session-cookie settings.
4. Review admin training-path containment and test rejection of out-of-root paths.
5. Design and document a human-rating evaluation for CLIP and NIMA specific to graphic designs; do not treat inference tests as accuracy validation.
6. Plan a safe migration strategy for legacy schema constraints, including existing nullable user references.
7. Improve structured error logging while avoiding disclosure of internal exception details to users; review multi-step account/file deletion recovery.
8. Track down the repeated Windows pytest cleanup exception without hiding it or treating it as a test failure.
9. Add measured reliability and deployment validation, including production configuration review and load testing, before making readiness claims.

## 17. Overall As-Built Assessment

DesignScore has a substantial implemented Flask application: account registration and access control, image analysis using eight computer-vision heuristics, separate CLIP and NIMA inference, combined scoring, user-facing guidance, history, administration and PDF reporting. The established test baseline provides useful behavioral evidence, including real model inference in the recorded test environment.

The system is not established as scientifically validated for graphic-design quality, production-ready, or comprehensively security-tested. Upload validation and data management are partial; the VLM is not implemented; model accuracy for the intended domain remains unvalidated; several deployment controls are unknown; and the prior test run had an unresolved post-test cleanup exception.

**As-built conclusion:** the requested implementation baseline is suitable for documenting the project’s current code state, provided it is not presented as a claim of model accuracy, complete security, or production readiness.
