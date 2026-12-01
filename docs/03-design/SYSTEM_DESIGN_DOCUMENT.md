# System Design Document

## DesignScore

**Project title:** An AI-Based Graphic Design Quality Assessment and Feedback System for Improving Digital Creative Skills in Malawi  
**Student registration number:** 24311351021  
**Assignment token:** CB21-G3PN-TG26  
**Baseline:** v0.7-asbuilt

## Document status

This document separates observed implementation from justified proposed improvements. “Existing” means source evidence was found in the repository. “Proposed” means a design direction is recommended but code or deployment evidence was not found.

# A. Introduction

## A.1 Purpose

This document describes the as-built architecture and detailed design of DesignScore, evaluates its architectural fit, and proposes improvements for future development. It is intended for developers, maintainers, testers, assessors and project supervisors.

## A.2 Scope

The design covers browser interfaces, Flask routes, authentication, image upload and CV processing, optional CLIP and NIMA inference, combined scoring, feedback, suitability, persistence, report generation and administration. It does not claim scientific model validity or production deployment.

## A.3 Design objectives

1. Preserve the approved project title and Malawi ordinary-user direction.
2. Keep the rule-based assessment usable if pretrained AI components fail.
3. Present a single understandable combined result to ordinary users.
4. Keep technical principle/model details available to administrators or detailed views.
5. Protect per-user assessments and uploaded files.
6. Persist assessment values so later reports do not depend on live model availability.
7. Separate as-built architecture from future pattern and infrastructure improvements.

## A.4 Definitions and abbreviations

| Term | Definition |
|---|---|
| CV | Rule-based computer-vision heuristic assessment. |
| CLIP | Pretrained `openai/clip-vit-base-patch32` zero-shot visual assessment. |
| NIMA | Pretrained VGG-16 NIMA checkpoint producing a native 0–10 rating. |
| Combined score | 0–100 weighted result from available CV, CLIP and NIMA components. |
| ADR | Architecture Decision Record. |
| Pipe-and-filter | A style in which processing elements pass data through ordered transformations. |
| 3NF | Third normal form. |
| Proposed | Design only; not evidenced in current source. |

## A.5 References

- `README.md`
- `documentation/AS_BUILT_SYSTEM_AUDIT.md`
- `documentation/DesignScore_Thesis.docx`
- `docs/00-baseline/SYSTEM_INVENTORY.md`
- `docs/00-baseline/BASELINE_METRICS.md`
- `docs/00-baseline/SIGNATURE_CHALLENGE_GAP_ANALYSIS.md`
- `docs/01-process/PROCESS_MODEL_RECONSTRUCTION.md`
- `docs/02-requirements/`
- Application source and tests.

# B. Architectural design

## B.1 Existing architectural style

DesignScore is primarily a **layered modular monolith** implemented with Flask:

`Browser -> Flask routes -> service/model helpers -> SQLite/local filesystem -> Jinja/PDF presentation`

It also contains a pipeline-like sequence inside the `/analyze` route and `app/services/analysis.py`. This gives part of the system pipe-and-filter characteristics, but shared route orchestration and direct filesystem/database access prevent it from being a full pipe-and-filter implementation.

## B.2 Flask application structure

`app.py` creates the Flask application, initializes SQLite and directories, registers blueprints and owns several main routes:

- `/`
- `/analyze`
- `/result/<id>`
- `/report/<id>`
- `/report/<id>/download`
- `/history`

Blueprints:

- `auth_bp`: registration, login, logout and guards.
- `dashboard_bp`: dashboard and profile/password operations.
- `admin_bp`: administration and account management.
- `training_bp`: administrator-only labelling workflow.

`app/routes/analysis.py` is not registered in the active application. Its upload helper is therefore not the active analysis route.

## B.3 Route and blueprint organisation

Authentication guards re-read user status and role from SQLite rather than trusting only the session. `login_required` protects normal signed-in routes. `admin_required` protects administrator routes and must be stacked below `login_required`.

The `/analyze` route performs orchestration directly. It validates and stores a file, runs CV and optional models, combines scores, computes suitability, persists and redirects.

## B.4 Service layer

Existing service modules include:

- `app/services/analysis.py`: preprocessing and eight principle functions.
- `app/services/scoring.py`: CV mean and letter grade.
- `app/services/combined.py`: combined-score arithmetic.
- `app/services/feedback.py`: strengths, weaknesses and weakest-first recommendations.
- `app/services/plain_language.py`: ordinary-user wording.
- `app/services/suitability.py`: four intended-use outcomes.
- `app/services/pdf_report.py`: ReportLab PDF generation.

The route remains an orchestration point, so service boundaries are modular but not fully isolated by interfaces.

## B.5 AI components

- CLIP is loaded lazily and cached through `app/ai/model_loader.py`.
- `app/ai/clip_analyzer.py` performs zero-shot positive/negative quality inference.
- `app/ai/nima_analyzer.py` performs AVA-trained NIMA inference on a native 0–10 scale.
- `app/ai/vlm_analyzer.py` is an empty placeholder and is not active.
- The experimental label/training workflow is separate from active assessment scoring.

## B.6 Database layer

SQLite access is centralized in `app/models/database.py` and `app/models/user.py`. Context-managed connections enable foreign keys and roll back exceptions. Database JSON is used for palettes, categories, model factors, combined metadata and suitability.

## B.7 Template and presentation

Jinja templates render authentication, dashboard, profile, result/report, history and administration views. CSS and JavaScript provide presentation and upload UX. The PDF builder returns a real `application/pdf` response.

Ordinary-user views use the combined score and plain language. The collapsible ordinary detailed assessment can expose the eight plain-language principle areas and their numerical principle scores; separate CLIP/NIMA/component identifiers and combined component breakdowns are role-gated to the administrator view.

## B.8 External dependencies

- Flask/Werkzeug
- SQLite
- Pillow
- OpenCV
- NumPy
- PyTorch
- Transformers
- `timm`
- ReportLab

Optional model weights can be downloaded or are expected to exist in the local runtime. These dependencies do not validate model accuracy for the intended population.

## B.9 Request and response flow

1. Browser submits an authenticated request.
2. Flask applies CSRF and authentication guards where applicable.
3. The route reads or writes a module/database/file.
4. Services return values or explicit unavailable states.
5. Jinja or PDF rendering produces the response.

## B.10 Existing deployment topology

The observed implementation is a local/development Flask process with:

- process server;
- SQLite file;
- local upload directory;
- local or lazily downloaded model weights.

No production WSGI server, TLS termination or production monitoring has been verified.

# C. Architecture evaluation

## C.1 Pipe-and-filter resemblance

The live image pipeline has filter-like stages:

`RGB load/downscale -> dominant-colour extraction -> eight CV scorers -> CV overall -> CLIP -> NIMA -> combination -> feedback/suitability -> persistence/presentation`

Each stage produces data consumed by the next and optional AI stages explicitly return unavailable results. This resembles pipe-and-filter data flow and makes fail-soft optional components possible.

## C.2 Deviations from pipe-and-filter

- `/analyze` directly orchestrates all stages.
- Filters share dictionaries, dataclasses and database/route context rather than a common formal pipeline contract.
- CV, CLIP and NIMA produce heterogeneous native structures.
- Persistence and presentation are coupled to orchestration.
- File storage and result display are not separate ports.
- CLIP/NIMA execute as optional calls but do not pass through a reusable pipeline object.
- Direct database and filesystem access occur across route/service modules.

## C.3 Advantages

- Straightforward for a small Flask monolith.
- CV analysis remains available when optional models fail.
- Stored results remain stable after model changes.
- Modules can be unit-tested independently.
- Ordinary-user wording is separated from calculations.

## C.4 Limitations

- Route complexity is high.
- Pipeline behavior is harder to reorder or reuse.
- Error, timeout and cancellation behavior are not formalized.
- Model availability is returned inconsistently in addition to exceptions.
- Database, upload and presentation concerns are interleaved.
- No formal interfaces support Strategy, Composite or Decorator implementations.

## C.5 Realistic refactoring direction

The proposed target is still a modular monolith, not microservices:

1. Introduce a single `AssessmentPipeline` orchestration service.
2. Define typed stage inputs/outputs for validation, preprocessing, CV, CLIP, NIMA, combination and feedback.
3. Move filesystem and database operations behind repositories/services.
4. Convert optional model calls to explicit providers implementing a common interface.
5. Add a report assembly service that composes content segments.
6. Add a separate annotation stage that does not mutate the original upload.

This refactoring is proposed. Git history does not establish that it has been implemented.

# D. Component design

## D.1 Authentication

**Existing:** registration and login in `app/routes/auth.py`; Werkzeug password hashing in `app/models/user.py`; session `user_id/username/role`; active-account and role checks.

**Proposed:** POST-based logout, login throttling, explicit cookie policy and audit logging.

## D.2 Image upload and validation

**Existing:** 10 MiB request limit, extension allowlist, `secure_filename`, UUID filename and private upload guard.

**Partial:** independent MIME/magic-byte validation, corrupt-image policy and orphan cleanup are not complete.

**Proposed:** validate content before persistence, return structured validation errors and remove orphan files transactionally.

## D.3 Image preprocessing

**Existing:** Pillow RGB conversion and downscaling to a 1000-pixel maximum side.

**Proposed:** a typed `PreprocessedImage` object carrying decoded pixels, dimensions, format and provenance.

## D.4 Eight-principle CV analysis

**Existing:** functions in `app/services/analysis.py` assess Contrast, Color Harmony, Typography, Alignment, White Space, Readability, Layout and Visual Hierarchy. Category scores are 0–100.

**Proposed:** Strategy interfaces for independently replaceable scorers. The existing `score_*` functions would remain the concrete strategies.

## D.5 CLIP inference

**Existing:** zero-shot pretrained CLIP returns a 0–100 score and optional factors.

**Limitations:** no project-specific human validation, no guarantee of deployment weight availability.

**Proposed:** provider interface and model registry; human-validation metadata.

## D.6 NIMA inference

**Existing:** VGG-16 NIMA checkpoint returns native 0–10.

**Limitations:** AVA-trained photographic model, not validated for graphic-design quality.

**Proposed:** versioned model metadata and validation status.

## D.7 Combined scoring

**Existing:** CV 50%, CLIP 25%, NIMA 25% by default. Missing components are excluded and available weights renormalised.

**Proposed:** Strategy or policy object for configurable weighting and auditable weight provenance.

## D.8 Grade generation

**Existing:** CV letter grades in `app/services/scoring.py`: A 90+, B 80–89, C 70–79, D 60–69, E below 60.

The combined quality level uses separate thresholds 85/70/55/45 and is not the CV letter grade.

## D.9 Feedback generation

**Existing:** strength/weakness classification and weakest-first recommendation text.

**Proposed:** Composite report components for summary, strengths, weaknesses, recommendations and suitability.

## D.10 Suitability recommendation

**Existing:** automatic outcomes for Social media, Printing, Professional use and General digital sharing based on resolution and quality tiers.

Printing uses ppi assumptions and explicitly does not claim DPI or print acceptance.

## D.11 History and persistence

**Existing:** per-owner history is limited to 30 in the route, and aggregate lifetime statistics come from SQLite.

**Proposed:** retention policy, data export/deletion workflow and migration constraints.

## D.12 PDF reporting

**Existing:** ReportLab PDF from the same stored role-aware context as the HTML report.

**Proposed:** report component service shared by HTML and PDF to reduce renderer duplication.

## D.13 Administrator functions

**Existing:** dashboard, user list/detail, enable/disable and permanent account deletion. Experimental design labelling also exists.

**No lecturer override:** no assessment override entity, route or score field exists.

# E. AI assessment pipeline

## E.1 Exact implemented sequence

The source sequence in `/analyze` is:

1. Authentication and missing-file checks.
2. Filename-extension and request-size validation.
3. Safe UUID filename, save, then RGB/preprocessing/downscaling.
4. Eight CV principle assessments.
5. CV overall and grade.
6. Optional CLIP inference.
7. Optional NIMA inference.
8. Weighted combined-score calculation.
9. Automatic four-category suitability calculation.
10. Feedback/plain-language content is generated later for the result/report, not during CV orchestration.
11. Persistence of all available values and metadata.
12. Redirect/presentation of the stored record.

The pipeline performs feedback generation after storage, when the result route builds `build_feedback` and plain-language context.

## E.2 Eight CV principles

| Principle | Existing role |
|---|---|
| Contrast | WCAG-style ratio and tonal spread. |
| Color Harmony | Hue relationships and palette saturation/busy-ness. |
| Typography | Text-region size-tier heuristic using MSER. |
| Alignment | Edge-profile concentration and guides. |
| White Space | Edge density and quadrant balance. |
| Readability | Weighted Contrast/White Space/Typography composite. |
| Layout | 3×3 grid balance and rule-of-thirds detail. |
| Visual Hierarchy | Focal dominance and headline-position evidence. |

## E.3 CLIP role

CLIP compares the design with positive and negative quality prompt descriptions and returns a 0–100 positive probability. It is an optional second opinion, not the CV score and not a project-validated expert measure.

## E.4 NIMA role

NIMA predicts an aesthetic mean on 0–10 from a photographic-domain checkpoint. The combined service converts it to 0–100. It remains a separate native-scale stored opinion.

## E.5 Default weighting

- CV: 50%
- CLIP: 25%
- NIMA: 25%

Weights are configurable but default to these values.

## E.6 Missing-component renormalisation

Unavailable or weight-zero components are excluded. Remaining weights are renormalised to sum to one. If no component is usable, no combined score is stored. This avoids treating missing AI results as zero.

## E.7 Limitations

The CV formulas are heuristics, CLIP/NIMA are pretrained models and no completed project-specific expert human-evaluation dataset establishes accuracy or agreement. No result should be described as scientifically valid or professionally guaranteed.

# F. Database design

## F.1 Existing tables

### users

| Field | Type/constraint |
|---|---|
| `id` | INTEGER PRIMARY KEY AUTOINCREMENT |
| `username` | TEXT NOT NULL |
| `email` | TEXT NOT NULL UNIQUE |
| `password_hash` | TEXT NOT NULL |
| `role` | TEXT NOT NULL DEFAULT `user`; fresh schema checks `user/admin` |
| `is_active` | INTEGER NOT NULL DEFAULT 1 |
| `created_at` | TEXT NOT NULL |

### analyses

| Field | Type/constraint |
|---|---|
| `id` | INTEGER PRIMARY KEY AUTOINCREMENT |
| `user_id` | INTEGER, foreign key to `users.id`, ON DELETE CASCADE |
| `filename` | TEXT NOT NULL |
| `image_path` | TEXT NOT NULL |
| `overall` | INTEGER NOT NULL |
| `grade` | TEXT NOT NULL |
| `palette` | TEXT JSON NOT NULL |
| `categories` | TEXT JSON NOT NULL |
| `ai_score` | INTEGER, nullable |
| `ai_factors` | TEXT JSON, nullable |
| `ai_model` | TEXT, nullable |
| `nima_score` | REAL, nullable |
| `nima_model` | TEXT, nullable |
| `combined_score` | INTEGER, nullable |
| `combined_level` | TEXT, nullable |
| `combined_meta` | TEXT JSON, nullable |
| `suitability` | TEXT JSON, nullable |
| `image_width` | INTEGER, nullable |
| `image_height` | INTEGER, nullable |
| `image_format` | TEXT, nullable |
| `image_size_bytes` | INTEGER, nullable |
| `created_at` | TEXT NOT NULL |

### design_labels

| Field | Type/constraint |
|---|---|
| `id` | INTEGER PRIMARY KEY AUTOINCREMENT |
| `image_path` | TEXT NOT NULL UNIQUE |
| `label` | TEXT NOT NULL check `good/weak` |
| `score` | REAL NOT NULL |
| `features` | TEXT JSON NOT NULL |
| `created_at` | TEXT NOT NULL |

## F.2 Relationships

- `users` 1-to-many `analyses`.
- `analyses.user_id` cascades on deleting a user.
- `design_labels` has no foreign key to `analyses`; it is linked by image-path convention.

## F.3 Existing constraints and limitations

- Migrated databases may lack the fresh role check.
- Migrated `analyses.user_id` may remain nullable.
- JSON strings reduce relational integrity for nested palette/category/suitability data.
- No analysis edit/delete route exists separately from account deletion.
- Account deletion and filesystem cleanup are not one atomic transaction.
- No implemented retention scheduler or policy table exists.

## F.4 Proposed logical data model

The proposed ERD includes at least seven entities:

1. **User** — existing.
2. **Analysis** — existing.
3. **DesignLabel** — existing.
4. **Submission** — proposed: raw upload metadata and lifecycle state.
5. **AssessmentComponent** — proposed: CV/CLIP/NIMA component values and model versions.
6. **FeedbackItem** — proposed: strengths, weaknesses and recommendations with optional image region.
7. **SuitabilityResult** — proposed: category/outcome/details.
8. **ModelArtifact** — proposed: model name, version, checkpoint, validation status.
9. **AssessmentReview** — proposed: lecturer/administrator review and optional override.
10. **ConsentRecord** — proposed: participant approval and elicitation evidence metadata.

“Lecturer” is not implemented as an application role. The proposed role/entity is separate and should not be described as existing.

## F.5 3NF discussion

The current schema is roughly normalized:

- user identity is isolated in `users`;
- owner-linked assessments are isolated in `analyses`;
- experiment labels are isolated in `design_labels`.

However, repeated JSON structures and image metadata stored directly inside `analyses` do not provide referential integrity for nested fields. A proposed 3NF model should:

- identify one user per `submission`/`analysis`;
- split component results into `assessment_component`;
- split feedback observations into `feedback_item`;
- split suitability category outcomes into `suitability_result`;
- store model/version facts once in `model_artifact`;
- store reviews and overrides separately.

# G. Design patterns

## G.1 Strategy pattern for assessment rules

**Simple meaning:** choose an algorithm from a family of interchangeable algorithms.

**Current state:** not formalized. Eight scorers are separate functions in `app/services/analysis.py`, but the orchestrator does not hold a list of strategy objects.

**Relevant existing functions:** `score_contrast`, `score_color_harmony`, `score_typography`, `score_alignment`, `score_white_space`, `score_readability`, `score_layout`, `score_visual_hierarchy`.

**Proposed illustration:**

```text
PrincipleStrategy
  +score(image, palette): CategoryResult

ContrastStrategy
  +score(image, palette): CategoryResult

LayoutStrategy
  +score(image, palette): CategoryResult

AssessmentPipeline
  -strategies: list[PrincipleStrategy]
  +assess(image): list[CategoryResult]
```

**UML:** see `docs/diagrams/06-uml-class.puml`.

## G.2 Composite pattern for feedback reports

**Simple meaning:** treat one report section and a whole report uniformly.

**Current state:** `build_feedback` returns three lists, while plain-language and suitability are separate dictionaries. No report component interface exists.

**Proposed illustration:**

```text
ReportComponent
  +render(context): ReportSection

FeedbackComposite
  -components: list[ReportComponent]
  +render(context): ReportSection

SummaryComponent
StrengthComponent
WeaknessComponent
RecommendationComponent
SuitabilityComponent
```

The HTML/PDF renderers could consume the same rendered component tree.

## G.3 Decorator pattern for image annotations

**Simple meaning:** wrap a base operation to add behavior without changing the original.

**Current state:** not implemented. The application stores no region annotations and does not highlight feedback areas.

**Proposed illustration:**

```text
ImageAnnotation
  +render(image): image

BaseReportImage
  +render(image): original image

RegionDecorator
  -inner: ImageAnnotation
  -regions: list[ImageRegion]
  +render(image): annotated copy

ArrowDecorator
LabelDecorator
```

Decorators should add annotations to a copy and never alter the stored original.

## G.4 Assignment pattern status

The assignment requires at least two patterns in new code and an existing-module refactoring for the third. These patterns are proposed design work and must not be marked complete until source evidence and tests are added.

# H. Security and privacy design

## H.1 Verified or implemented controls

- Werkzeug password hashing and checking.
- Active-account recheck on protected routes.
- Database re-read of administrator role.
- Owner-scoped assessment lookup.
- Upload URL owner/admin guard.
- UUID-based filenames and `secure_filename`.
- 10 MiB request limit.
- Session-bound CSRF token check for non-safe methods outside test mode.
- Random/persisted session secret resolution with environment override.
- Debug disabled unless explicitly enabled.
- SQL parameters in database queries.

## H.2 Incomplete or unverified controls

- Independent image content/MIME verification.
- Logout remains GET.
- Explicit Secure/HttpOnly/SameSite cookie settings are not verified.
- Login throttling/lockout is absent.
- Production TLS, WSGI server and monitoring are unverified.
- Broad exception handling can expose some upload-analysis text.
- Orphan files may remain after failed analysis.
- Account deletion and file cleanup are not one atomic workflow.
- No retention/deletion automation or archival policy is evidenced.
- Administrator training-path canonical containment needs review.

# I. Deployment and operating environment

## I.1 Current local development architecture

```text
Browser
  -> Flask development process
  -> Jinja/static assets
  -> Service modules
  -> SQLite file
  -> local uploads directory
  -> optional local/pre-download CLIP and NIMA weights
```

The Flask entry point initializes SQLite, ensures upload directories exist and may start CLIP warm-up. No deployed production topology is evidenced.

## I.2 Proposed production architecture

This is a conceptual proposal, not a claim of existing infrastructure:

```text
Browser
  -> TLS reverse proxy/load balancer
  -> production WSGI application
  -> assessment pipeline and background job queue
  -> object storage for uploads
  -> managed transactional database
  -> model registry/storage
  -> structured logs and metrics
  -> PDF/report service
```

Before deployment, the project needs a 4 GB-RAM/2 Mbps performance test, production secret management, backup/recovery, retention, monitoring and load testing.

## I.3 Interface design

The interface is browser-based HTML/CSS/Jinja with the following principal views:

- authentication: login and registration;
- dashboard and profile: current account and assessment summaries;
- upload/analyse: image selection and asynchronous progress handling;
- result: combined score, short appearance explanation, main fix and suitability;
- detailed assessment: optional plain-language principle detail for ordinary users;
- full report and PDF: role-aware report views;
- history: the latest 30 assessments for the signed-in owner;
- administrator: dashboard, user list/detail, account toggle and deletion.

Ordinary-user interfaces shall not expose technical model/component identifiers or a separate technical component breakdown by default. The implemented collapsible ordinary detailed assessment may show all eight plain-language principle areas and their individual scores, while CLIP/NIMA numbers and model identifiers remain in the administrator technical view. Upload, login and password forms are the CSRF-sensitive interfaces.

# J. Design decisions

## ADR-001: Flask modular monolith

- **Status:** Retrospective/accepted.
- **Context:** The project needed a browser-based implementation with a small development team and SQLite-backed local deployment.
- **Decision:** Use Flask, Jinja, blueprints and Python service modules.
- **Alternatives considered:** Django monolith; microservices; client-side-only application.
- **Consequences:** Fast development and straightforward deployment; limited separation, horizontal scaling and async workload management.
- **Evidence:** `app.py`, `app/routes/`, `app/templates/` and requirements.

## ADR-002: SQLite as the initial database

- **Status:** Retrospective/accepted.
- **Context:** The project began as a local Flask application requiring relational account and assessment persistence.
- **Decision:** Store users, analyses and design labels in SQLite.
- **Alternatives considered:** PostgreSQL/MySQL; file-based JSON; external cloud database.
- **Consequences:** Simple setup and testing; migration constraints and concurrency limits at larger scale.
- **Evidence:** `app/models/database.py`, active database schema and test fixtures.

## ADR-003: Fail-soft pretrained model inference

- **Status:** Retrospective/accepted.
- **Context:** CLIP/NIMA weights, hardware or loading may be unavailable.
- **Decision:** CV remains mandatory while CLIP and NIMA are optional.
- **Alternatives considered:** require all models; block upload until models load; infer synthetic missing values.
- **Consequences:** Reliable degraded assessment and honest partial metadata; model availability can change result composition.
- **Evidence:** `/analyze` catches model exceptions and stores null/availability metadata.

## ADR-004: 50/25/25 combined weighting

- **Status:** Retrospective/accepted.
- **Context:** A single ordinary-user score was needed alongside separately stored model opinions.
- **Decision:** Use CV 50%, CLIP 25%, NIMA 25% by default and renormalise available components.
- **Alternatives considered:** CV-only score; equal split; fixed AI-only weighting.
- **Consequences:** One configurable headline score; provisional weighting remains scientifically unvalidated.
- **Evidence:** `config.py`, `app/services/combined.py` and thesis/baseline documents.

## ADR-005: Plain-language ordinary-user view

- **Status:** Retrospective/accepted.
- **Context:** The target users may have limited professional design knowledge.
- **Decision:** Show one combined score and short plain-language explanation; keep technical details in detailed/admin views.
- **Alternatives considered:** expose all principle scores in the default view; hide all feedback.
- **Consequences:** Better accessibility and comprehension potential; technical detail is less visible to ordinary users.
- **Evidence:** `plain_language.py`, result/report templates and requirements decisions.

## ADR-006: Local upload and PDF storage/report generation

- **Status:** Retrospective/accepted.
- **Context:** The project needed to retain image references and generate shareable reports without external services.
- **Decision:** Store uploads in `static/uploads/` and generate PDF locally with ReportLab.
- **Alternatives considered:** object storage; external PDF service; HTML-only report.
- **Consequences:** Simple current operation; privacy, backup and horizontal scaling concerns remain.
- **Evidence:** `app.py`, `app/services/pdf_report.py`, audit deployment findings.

## ADR-007: Proposed modular pipeline refactoring

- **Status:** Proposed.
- **Context:** Route orchestration and heterogeneous stage output are difficult to maintain and test.
- **Decision:** Introduce typed stage interfaces and a `AssessmentPipeline` orchestration service while keeping the monolith.
- **Alternatives considered:** leave the route monolithic; split into microservices.
- **Consequences:** Better testability and strategy/provider substitution; moderate implementation effort and migration risk.
- **Evidence:** architecture evaluation and requirement gaps.

# K. Diagram inventory and assignment coverage

The repository contains 23 editable PlantUML sources:

1. System context.
2. DFD Level 0.
3. DFD Level 1.
4. DFD Level 2 for analysis and feedback.
5. UML use-case.
6. UML class.
7. Normal-user upload and assessment sequence.
8. Proposed lecturer review/override sequence.
9. Proposed ERD with current entities distinguished.
10. C4 container.
11. Submission state.
12. Data lineage.
13. MLOps/model lifecycle.
14. Nassi-Shneiderman.
15. Control-flow graph.
16. V-model.
17. CPM/PERT.
18. Gantt (illustrative relative durations; no invented calendar dates).
19. Risk heat map.
20. Annotated Git branch graph (reconstructed, with only evidenced main-line events; documentation work is labelled working-tree).
21. Rich picture.
22. Fault tree.
23. Kano model.

The assignment token `CB21-G3PN-TG26` is repeated in diagram titles/footers. Proposed lecturer override, region annotation, model calibration and MLOps are not represented as existing implementation.

