# DesignScore v0.7-asbuilt System Inventory

## 1. System identity and purpose

**System name:** DesignScore (GDQA)<br>
**Project title:** AI-Powered Graphic Design Quality Assessment Assistant<br>
**Baseline designation:** v0.7-asbuilt. The annotated tag was created retrospectively on 30 November 2026, points to commit `411b27cc4c3b9adc68ec3e0bea494cc66fb6e564`, and exists locally and on `origin`; this report did not create it.

DesignScore is a Flask web application for assessing uploaded graphic-design images, including posters, adverts, flyers and social-media designs. It calculates rule-based computer-vision scores, presents optional pretrained-model assessments, and provides feedback, intended-use guidance, history and reports.

The primary application users are registered users who submit designs and review their assessments. Administrators manage accounts and the separate design-labelling workflow. These roles are evidenced by the application routes; this inventory does not claim that a particular external population has validated or adopted the system.

This document describes the inspected implementation, not a feature roadmap or evidence of model accuracy, production readiness or complete security.

## 2. Technology stack

| Area | As-built technology |
|---|---|
| Application server and routes | Python, Flask and Werkzeug |
| User interface | Jinja templates, HTML, CSS and JavaScript |
| Database | SQLite through Python's `sqlite3` interface |
| Image processing | OpenCV, NumPy and Pillow |
| AI inference | PyTorch, Hugging Face Transformers and `timm` |
| PDF reporting | ReportLab |
| Automated tests | pytest |

The stack is reflected in the application modules, [requirements.txt](../../requirements.txt), and the [as-built audit](../../documentation/AS_BUILT_SYSTEM_AUDIT.md). Model weights are external runtime assets; the audit found local CLIP and NIMA weights during its inspection but does not establish their availability on another installation.

## 3. Application structure

| Component | Responsibility and implementation status |
|---|---|
| [app.py](../../app.py) | Flask application setup and main request flow, including image analysis, result/history pages, reports, PDF download, CSRF checks and upload privacy handling. The `/analyze` route is defined here. |
| [config.py](../../config.py) | Application configuration, secret-key resolution, upload settings and configurable default combined-score weights. |
| [app/routes/auth.py](../../app/routes/auth.py) | Registration, login, logout and authentication/administrator guards. |
| [app/routes/dashboard.py](../../app/routes/dashboard.py) | Signed-in user dashboard and password/account-related routes. |
| [app/routes/admin.py](../../app/routes/admin.py) | Administrator dashboard, user list/details, account activation and account deletion. |
| [app/routes/training.py](../../app/routes/training.py) | Administrator-facing design labelling and the separate experimental training workflow. |
| [app/routes/analysis.py](../../app/routes/analysis.py) | Contains analysis helpers, but its blueprint is not registered in the active application; the main upload route is in `app.py`. |
| [app/services/analysis.py](../../app/services/analysis.py) | Image loading/preprocessing orchestration and eight computer-vision principle assessments. |
| [app/services/scoring.py](../../app/services/scoring.py) | Computer-vision overall score and letter-grade assignment. |
| [app/services/combined.py](../../app/services/combined.py) | Weighted combined score from available CV, CLIP and NIMA components. |
| [app/services/feedback.py](../../app/services/feedback.py), [plain_language.py](../../app/services/plain_language.py), [suitability.py](../../app/services/suitability.py) | Strengths, weaknesses, recommendations, plain-language presentation and intended-use guidance. |
| [app/services/pdf_report.py](../../app/services/pdf_report.py) | ReportLab PDF construction. |
| [app/models/database.py](../../app/models/database.py), [user.py](../../app/models/user.py) | SQLite schema, persistence/history queries and user/password operations. |
| [app/ai/clip_analyzer.py](../../app/ai/clip_analyzer.py), [model_loader.py](../../app/ai/model_loader.py) | CLIP inference and model loading/caching. |
| [app/ai/nima_analyzer.py](../../app/ai/nima_analyzer.py) | VGG-16 NIMA model construction, checkpoint loading and inference. |
| [app/ai/vlm_analyzer.py](../../app/ai/vlm_analyzer.py) | Empty placeholder; a visual-language model assessment is not implemented. |
| [app/cv/](../../app/cv/), [app/templates/](../../app/templates/), [static/](../../static/) | Shared image helpers, rendered pages and static presentation assets. |

The application import path has side effects in source: application setup can initialize the database, ensure upload directories exist and start CLIP warm-up. These side effects are not exercised by this inventory.

## 4. Data model

The application database is identified in source as [app/models/designscore.db](../../app/models/designscore.db). The schema was inspected without reading personal records or credential values.

| Table | Principal data and purpose | Relationship/constraints |
|---|---|---|
| `users` | User ID, username, unique email, password hash, role, active state and creation time. | Integer primary key; email is unique. Fresh schema constrains role to `user` or `admin`. |
| `analyses` | Assessment ID, user ID, filename/path, CV overall and grade, serialized palette/categories, optional CLIP and NIMA values/model identifiers, combined-score metadata, suitability/image properties and timestamp. | Integer primary key; `user_id` references `users.id` with `ON DELETE CASCADE`. |
| `design_labels` | Administrator-collected `good`/`weak` labels, image path, score, serialized features and creation time. | Integer primary key; image path is unique; no foreign key to `analyses` was identified. |

The inspected active database had been upgraded additively from an older schema: its `analyses.user_id` was nullable and its `users.role` lacked the fresh-schema `CHECK` constraint. New analysis writes supply a user ID, but the older schema does not enforce that value as non-null. See the [database audit](../../documentation/AS_BUILT_SYSTEM_AUDIT.md#10-database-design-and-data-storage).

## 5. Implemented functionality

The following features were found in source and are classified as implemented; this classification does not mean they have been validated in every deployment.

- Registration, login/logout, password hashing and password change.
- User and administrator authorization checks, active-account checks and owner-scoped assessment access.
- Image upload using an extension allowlist, a 10 MiB request-body cap, `secure_filename` and a UUID-based stored name.
- Image decoding to RGB and downscaling when the longest side exceeds 1000 pixels.
- Eight 0–100 computer-vision categories: contrast, colour harmony, typography, alignment, white space, readability, layout and visual hierarchy.
- Separate CLIP and NIMA inference paths, with a combined score when usable components are available.
- Computer-vision overall score and A–E grade; separate combined-score descriptive levels.
- Strengths, weaknesses, ordered recommendations, plain-language summaries and suitability guidance for social media, printing, professional use and general digital sharing.
- Per-user assessment history, detailed result/report pages and PDF download.
- Administrator dashboard and user management, including account enable/disable and account deletion.
- Design-label storage and an administrator labelling/training workflow separate from active assessment scoring.

The implementation evidence is summarized in the [functional feature assessment](../../documentation/AS_BUILT_SYSTEM_AUDIT.md#5-functional-implementation-assessment).

## 6. Partial, absent and unverified functionality

| Area | Status | As-built qualification |
|---|---|---|
| Upload validation | **PARTIALLY BUILT** | Filename extension and request size are checked, but independent MIME or image-signature validation was not identified. Files are saved before decoding/analysis; failed processing may leave an upload. |
| Assessment/data administration | **PARTIALLY BUILT** | Persistence, administrator visibility and account-deletion cascade exist. A separate administrator workflow to edit or delete individual assessment records was not identified. |
| Security controls | **PARTIALLY BUILT** | Password hashing, authorization, CSRF checks and owner-scoped access exist. Other security and deployment limitations are listed in the [security assessment](../../documentation/AS_BUILT_SYSTEM_AUDIT.md#12-security-assessment). |
| Error handling and logging | **PARTIALLY BUILT** | Some failures receive user-facing handling and optional AI components can fail soft. Broad catches and limited logging reduce diagnostic information; upload-analysis exception text may be returned to the caller. |
| Human validation of CLIP/NIMA for graphic-design quality | **NOT BUILT / NOT EVIDENCED** | A CLIP validation scaffold exists, but no project-specific human-rating dataset or completed validation results were identified. |
| Region-highlighted feedback | **NOT EVIDENCED** | Text recommendations exist, but the inspected implementation does not establish feedback anchored to highlighted image regions. |
| VLM assessment | **NOT BUILT** | `app/ai/vlm_analyzer.py` is an empty placeholder. |
| Deployment guarantees | **NOT VERIFIED** | Production WSGI server, TLS, explicit cookie policy, deployment secret handling, monitoring and performance/load behavior were not established. |

Earlier README versions contained claims that conflicted with the inspected implementation and baseline: they referred to 128 passed tests, described six principles in one place, and said no combined weighted total existed. The source and audit document eight principles and a combined-score service. The historical preserved output records 286 passed in 324.44 seconds; its exit code and separate failed/skipped counts were not preserved. The full verbose output for the latest run lists all 295 tests as passed and ends with the 377.78-second summary; the launching shell separately recorded exit code 0. Both summaries were followed by a non-fatal cleanup `PermissionError`. Claimed runs of 218.85 s, 258.04 s, 222.95 s and 322.55 s have no preserved output and are not reported as verified.

## 7. AI models and scoring roles

- **Computer vision:** deterministic, rule-based image heuristics in `app/services/analysis.py`. The CV overall is the rounded arithmetic mean of the eight category scores. Readability is itself a weighted blend of contrast, white space and typography and is also included among the eight categories, so those factors have additional indirect influence.
- **CLIP:** `openai/clip-vit-base-patch32`, loaded lazily for CPU inference. Image and text embeddings are compared using a positive and negative design-quality prompt; a two-class softmax produces a 0–100 score. It is an implemented second opinion, not a project-validated measure of graphic-design quality.
- **NIMA:** VGG-16 architecture with `timm` and an AVA-trained checkpoint. The output is presented on a 0–10 scale; combined scoring converts it to the common 0–100 scale. The photographic AVA domain has not been validated specifically for graphic-design quality.
- **Combined score:** defaults are CV 50%, CLIP 25% and NIMA 25%, configurable through environment settings. Unavailable or zero-weight components are excluded and remaining weights renormalized. The combined score and CV score are distinct outputs.
- **Experimental model work:** the admin labelling and scikit-learn training code is separate from the active CV/CLIP/NIMA assessment path. No VLM implementation was identified.

Prior baseline tests exercised real CLIP and NIMA inference with locally available weights. That is runtime evidence for that test environment, not expert agreement, model accuracy or deployment-independent weight availability.

## 8. Test organisation

The suite contains **21 test modules** and **295 collected test cases**. The latest verified full execution passed all 295 in 377.78 seconds; the historical preserved output records 286 passed. The test tree includes shared fixtures in [tests/conftest.py](../../tests/conftest.py) and modules covering analysis, authentication, scoring/feedback, upload/privacy, combined scoring, suitability, plain language, reports/PDF, CLIP/NIMA, migrations, page rendering, authorization and CSRF.

Fixtures redirect database operations to a temporary database and upload writes to a temporary directory, and disable CLIP warm-up. This establishes isolation for the fixture-controlled operations described in the report, not every possible side effect. The preserved test outcomes and cleanup exceptions are recorded in [BASELINE_TEST_REPORT.md](../../documentation/BASELINE_TEST_REPORT.md).
