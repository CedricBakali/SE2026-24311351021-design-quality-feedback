# DesignScore Development Process Model Reconstruction

## Project and evidence scope

**Project:** An AI-Based Graphic Design Quality Assessment and Feedback System for Improving Digital Creative Skills in Malawi<br>
**System:** DesignScore (GDQA)<br>
**Student registration number:** 24311351021<br>
**Assignment token:** CB21-G3PN-TG26<br>
**Repository:** `AI-Graphic-Design-Quality-Assessment`

This reconstruction uses the available Git commit history, current refs and reflog, the [README](../../README.md), the [as-built system audit](../../documentation/AS_BUILT_SYSTEM_AUDIT.md), the [baseline test report](../../documentation/BASELINE_TEST_REPORT.md), and the [baseline inventory](../00-baseline/SYSTEM_INVENTORY.md), [metrics](../00-baseline/BASELINE_METRICS.md) and [Signature Challenge gap analysis](../00-baseline/SIGNATURE_CHALLENGE_GAP_ANALYSIS.md).

Git records changes, author metadata and commit timestamps. It does not record all work between commits, actual working hours, user meetings or the exact time an activity began. Interpret the timeline as repository evidence, not as a complete personal diary.

## Repository history summary

- The earliest available project commit is `eab8ecf88f5b283412a8c92e852a1e6d934deaa9`, dated 14 October 2026, titled “Initial DesignScore app: Flask upload + analysis, auth, dashboard, DB migration.”
- The latest commit is `411b27cc4c3b9adc68ec3e0bea494cc66fb6e564`, dated 29 November 2026, titled “Add administrator account deletion.”
- The repository contains 25 commits on the available history, across 10 distinct Git committer calendar dates, from 14 October through 29 November 2026. The commit records use both `+02:00` and `-08:00` offsets. The distinct-day count uses Git's recorded short committer dates and is not a UTC-normalized count.
- All 25 commits have `CedricBakali` in the Git author field. This records the configured author string; it is not independent identity verification.
- The checked-out branch is `main`; `origin/main` is also present. No Git tag was present at the original reconstruction snapshot. The annotated tag `v0.7-asbuilt` was created retrospectively on 30 November 2026, points to commit `411b27cc4c3b9adc68ec3e0bea494cc66fb6e564`, and was pushed to `origin`; it did not exist before the documentation work.
- The accessible reflog records the commit sequence, pushes to `origin/main`, and a rename from `master` to `main` at the initial commit. The reflog is local and subject to expiry; it is not evidence that no earlier unrecorded or expired activity existed.

## A. Reconstruction of the original development process

### Evidence-based interpretation

The history most strongly resembles **incremental development combined with evolutionary prototyping**, rather than a documented, formal Waterfall or Spiral process.

Evidence for incremental development includes a working Flask foundation followed by separately titled phases and modules: dashboard and feedback work, administrator support, completion of eight assessment principles and a test suite, later AI feature steps, and subsequent scoring/reporting/admin increments. Individual commits describe functioning additions or fixes, and test files were added alongside several feature groups.

Evidence consistent with evolutionary prototyping includes an explicit dashboard redesign followed by a revert when the design refresh was deferred, and later UI refinements to controls, results, reports and administration. This shows that at least some design decisions were revised through implementation. It does **not** establish that external users or participants evaluated the prototypes.

The November 5 commit title refers to an “independent review” and records NIMA, security hardening and a validation scaffold. This is evidence of a review-related change set and risk-reducing work. The available record does not show a repeated, formally documented Spiral cycle with risk plans, stakeholder approvals and exit criteria.

UML diagrams were committed early, but their presence alone does not demonstrate a complete requirements/design phase followed by sequential implementation and acceptance gates. No formal phase sign-offs or full Waterfall plan were identified. Consequently:

- **Incremental development:** strongly supported by the dated, feature-oriented sequence.
- **Evolutionary prototyping:** supported as an interpretation of UI iteration and revision, but no user-evaluation sessions are evidenced.
- **Spiral development:** some risk-oriented activities are present, but a formal Spiral process is not established.
- **Waterfall:** no evidence of a formal sequential lifecycle or phase approvals; some design documentation exists, but that is insufficient to classify the whole process as Waterfall.

### B. Evidence timeline

Confidence describes confidence in the documentary/Git fact, not confidence about undocumented personal activity.

| Date (Git-recorded) | Commit or evidence | Recorded development activity / outcome | Evidence source | Confidence |
|---|---|---|---|---|
| 2026-10-14 | `eab8ecf`, `48d65d8`, `ca67ee0`, `878d363`, `67bb90c`, `d6d0705`, `69cb9ac` | Initial Flask upload/analysis, authentication, dashboard and database migration; UML diagrams; requirements/configuration work and duplicate route cleanup; dashboard statistics; dashboard theme experiment, subsequent revert and UTF-8 repair. | Commit subjects and file summaries; UML sources under `UML Diagrams/`. | High for commits and changed artifacts; medium for broader interpretation. |
| 2026-10-15 | `d25f07e`, `f65b844` | Added feedback classification/recommendation service and role-guarded administrator dashboard/user-management backend. | Commit subjects and changes to services/routes. | High for recorded implementation. |
| 2026-10-16 | `561ccc5`, `69aa320`, `a36719a`, `387be86`, `9ffa614`, `b4d1b00` | Completed eight principle assessments, split scoring into a service and added an initial 19-test suite; then refined upload controls, role display, login guidance, administrator styling and result/report presentation. | Commit subjects; `561ccc5` changes analysis, scoring, README and four test files. | High for recorded changes; medium for inference that this was iterative refinement. |
| 2026-10-19 | `efb2e12` | Added upload progress, loading placeholders, notifications and icon updates. | Commit subject and UI/static changes. | High. |
| 2026-10-20 | `9e720a4`, `bac49c5` | Added preprocessing and 12 explainable features for model work, followed by administrator-only good/weak design-labelling pages. | Commit subjects and changes in `app/cv/`, `app/routes/training.py`, templates and related files. | High. |
| 2026-10-23 | `2a8d725` | Added profile page, restyled “My Designs,” expanded administrator user-management presentation and app-wide flash/UI-kit work. | Commit subject and file summary. | High. |
| 2026-10-31 | `559f181` | Added aesthetic-model train/save/load/predict workflow, training script and report estimate panel; added model tests. | Commit subject and changes in AI, scripts, templates and tests. | High for code changes; the title alone does not verify model accuracy. |
| 2026-11-02 | `5f7c5b3`, `a340cd0` | Integrated CLIP design assessment, then redesigned results and added a full report/download flow. | Commit subjects and changes to AI loader/analyzer, routes, templates and tests. | High for implementation; no human-validation result is implied. |
| 2026-11-05 | `b37187e` | Added NIMA as a third opinion, security-related changes and a CLIP/human-rating validation scaffold. | Commit subject; NIMA, CSRF, security, upload-privacy and validation tests/files appear in the change set. | High for recorded code; medium for characterization as a formal review cycle. |
| 2026-11-29 | `4fe75b2`, `411b27c` | Added weighted combined scoring, PDF reports, suitability guidance and plain-language feedback; then administrator account deletion and its tests. | Commit subjects and file summaries. | High. |
| Date not established | `BASELINE_TEST_REPORT.md` and `AS_BUILT_SYSTEM_AUDIT.md` | The historical preserved output records 286 passed in 324.44 seconds, with no preserved exit code. The full verbose output for the latest run lists all 295 tests as passed and includes the 377.78-second summary; the launching shell separately recorded exit code 0. Both summaries were followed by a non-fatal cleanup exception. Unpreserved duration claims are not treated as verified. | [Baseline test report](../../documentation/BASELINE_TEST_REPORT.md), [as-built audit](../../documentation/AS_BUILT_SYSTEM_AUDIT.md). | High for the historical output and shell-verified latest result; execution dates and unpreserved duration claims are unverified. |
| Date not established | Current `docs/00-baseline/` documents | Baseline inventory, metrics and Signature Challenge gaps are available as working-tree documentation, not Git commits. Their contents are not evidence of a student meeting, participant study or recorded work hours. | [System inventory](../00-baseline/SYSTEM_INVENTORY.md), [metrics](../00-baseline/BASELINE_METRICS.md), [gap analysis](../00-baseline/SIGNATURE_CHALLENGE_GAP_ANALYSIS.md). | High for document presence; authorship/session timing requires confirmation. |

### Testing, security, AI and documentation milestones

- **Testing:** `561ccc5` records an initial 19-test suite. Subsequent commits add tests for model work, CLIP, reports, CSRF, NIMA, security, privacy, validation scaffolding and administrator deletion. One historical run has preserved output (286 passed in 324.44 seconds); the full verbose output for the latest run lists all 295 tests as passed and includes the 377.78-second summary, while the launching shell separately recorded exit code 0. Neither execution date is established, and unpreserved duration claims should not be backdated to any commit.
- **Authentication/security:** authentication and a database migration are named in the initial commit. Administrator roles appear in the October 15 work. The November 5 commit is explicitly titled as security hardening; the audit records CSRF, upload privacy and related controls, alongside remaining gaps.
- **AI:** the October 20 sequence adds features and labelling for an experimental model workflow; October 31 adds the train/save/load/predict experiment; November 2 integrates CLIP; November 5 adds NIMA and a validation scaffold. The audit distinguishes these implemented inferences from the absence of project-specific human-rating validation.
- **Documentation:** UML was committed on October 14; README refreshes are recorded on October 16 and later commits. The current README has been reconciled to the implemented behaviour and the available test evidence. The as-built audit, baseline test report and current baseline documents are working-tree files, not committed history.
- **Maintenance/refinement:** duplicate route cleanup, dashboard revert/encoding repair, dead-control fixes, module split, styling and account deletion are directly represented in commit subjects and/or file changes.

### Available commit ledger

The following ledger transcribes all commits reachable from the inspected history, in chronological order. Dates and times are the Git author timestamps as displayed by `git log`; author fields are shown exactly as stored.

| Full commit hash | Author timestamp | Git author | Commit message |
|---|---|---|---|
| `eab8ecf88f5b283412a8c92e852a1e6d934deaa9` | `2026-10-14T08:51:00+02:00` | `CedricBakali` | Initial DesignScore app: Flask upload + analysis, auth, dashboard, DB migration |
| `48d65d8c14f0713b25f64f30df210b56e42e05f1` | `2026-10-14T09:24:19+02:00` | `CedricBakali` | Add UML diagrams (puml sources + rendered PNG, exclude plantuml tooling) |
| `ca67ee068d126235ec541a73ec71f25a1270de9e` | `2026-10-14T09:47:34+02:00` | `CedricBakali` | Phase 1: fill requirements+config, remove duplicate /analyze route (keep helper blueprint) |
| `878d3639009f81ac2df89c55b36f7074ee63cd3c` | `2026-10-14T10:00:03+02:00` | `CedricBakali` | Phase 4: dashboard shows real stats + recent assessments from DB |
| `67bb90c93e9b419c0b4f60a46f2a7794eff9e186` | `2026-10-14T10:15:40+02:00` | `CedricBakali` | Dashboard: unique darkroom theme, real stats, contact-sheet previews, flash messages |
| `d6d07058f88704b7e3b62134c36f5725a2921d56` | `2026-10-14T10:20:39+02:00` | `CedricBakali` | Revert dashboard to pre-darkroom version; design refresh deferred until backend done |
| `69cb9ac21342086c15504ec2fcbfd2ee98b05dbc` | `2026-10-14T10:23:10+02:00` | `CedricBakali` | Fix revert encoding: restore dashboard as UTF-8 text |
| `d25f07e2769ccaecf25f442c5cc432e0c3a23413` | `2026-10-15T09:44:36+02:00` | `CedricBakali` | Module 6: feedback service splits scores into strengths, weaknesses, recommendations |
| `f65b8446c50e7d83568750febfb34409a4a4f676` | `2026-10-15T10:08:44+02:00` | `CedricBakali` | Phase 10: admin backend with role-guarded dashboard, user management, stats |
| `561ccc50f6d9ad6219a492ee9a71fdba781c0d57` | `2026-10-16T11:26:14+02:00` | `CedricBakali` | Finish backend: Layout + Visual Hierarchy scorers (8 principles), scoring module split, 19-test suite, README refresh |
| `69aa320a57c567b0adf10e86903fe1e4a981543b` | `2026-10-16T11:44:09+02:00` | `CedricBakali` | Fix dead UI controls: file-select preview + size check, admin nav for admins, remove dead login links |
| `a36719abe4a726d24dabc82160404e17cfcdc4fc` | `2026-10-16T11:53:03+02:00` | `CedricBakali` | Show logged-in username and Administrator/Designer role in dashboard topbar |
| `387be867b526afa6e5646ca9ee4a4fb59ddaef51` | `2026-10-16T12:00:39+02:00` | `CedricBakali` | Login: pressable admin sign-in guide button + styles, explains shared-form flow |
| `9ffa614617d89284d2f7caceab1e8585ef5b18f1` | `2026-10-16T13:33:22+02:00` | `CedricBakali` | Admin visual identity: amber admin bar, stat tiles, styled tables (admin pages only) |
| `b4d1b0094fa7e61a105116a2352fd5eb0d1e1ba6` | `2026-10-16T14:10:32+02:00` | `CedricBakali` | Styling: result report cards+bars+grade badge, professional admin console theme, constrained upload preview |
| `efb2e1233fc3974331a26050bb5989b7470d2309` | `2026-10-19T20:15:53+02:00` | `CedricBakali` | UI: real upload progress bar, skeleton loading screens, toasts, SVG icons replacing star glyphs |
| `9e720a4ce93582619e68230ca2597c978ab3ba20` | `2026-10-20T09:13:11+02:00` | `CedricBakali` | AI Phase 11 step 1: image pre-processing + 12 explainable visual features for the model |
| `bac49c57d0fbdb1b46655451390b6b42b661803e` | `2026-10-20T09:31:56+02:00` | `CedricBakali` | AI Phase 11 step 2: admin-only labelling pages to collect good/weak training examples |
| `2a8d725753414cc69109d9d131f7e884fc2aadfd` | `2026-10-23T03:13:46+02:00` | `CedricBakali` | Finish remaining pages: Profile page, restyled My Designs, admin user management, flash messages app-wide, UI kit on auth pages |
| `559f1811753755d7a14e000b9056d1068795d19c` | `2026-10-31T15:54:00+02:00` | `CedricBakali` | AI Phase 11 step 3: trained aesthetic model (train/save/load/predict), training script, AI estimate panel on reports |
| `5f7c5b3de1769674fa9cce9c10cf087a29b3b8b2` | `2026-11-02T09:07:50+02:00` | `CedricBakali` | Integrate CLIP AI design assessment |
| `a340cd0582ec318d8278f6cb38f36ad4b76c6a8d` | `2026-11-02T11:32:54+02:00` | `CedricBakali` | Redesign results page and add full report with download |
| `b37187eba18c47cd9d73d4ab078b66c9fe254921` | `2026-11-05T00:01:13+02:00` | `CedricBakali` | Address independent review: NIMA third opinion, security hardening, validation scaffold |
| `4fe75b2509a54129e6ce368bcf1590a24139db52` | `2026-11-29T18:28:08-08:00` | `CedricBakali` | Add combined scoring, PDF reports, suitability and plain-language feedback |
| `411b27cc4c3b9adc68ec3e0bea494cc66fb6e564` | `2026-11-29T18:29:24-08:00` | `CedricBakali` | Add administrator account deletion |

## C. Comparison of development process models

| Model | Advantages | Disadvantages | Suitability for DesignScore |
|---|---|---|---|
| **Waterfall** | Clear phase boundaries, predictable documentation and review gates; useful when requirements and acceptance criteria are stable. | Feedback and testing can arrive late; changes to uncertain AI behaviour or UI can require costly rework. | Useful for fixing assignment requirements, ethics/data handling and formal documentation. The changing interface and unvalidated AI/fairness requirements make a purely sequential model a poor fit for remaining work. |
| **Incremental** | Delivers usable capabilities in small additions; each increment can be tested and documented; progress is visible. | Can produce inconsistent architecture if increments are not integrated and refactored; assumptions may persist if feedback is weak. | Strong fit for remaining backend improvements and measurable acceptance criteria. The Git history already shows feature-oriented increments. |
| **Spiral** | Makes risk analysis explicit in each cycle; supports prototypes and repeated evaluation for technically or ethically uncertain work. | Requires disciplined risk reviews and more planning; can be heavyweight for a small student project. | Useful selectively for high-risk areas such as human-rating validity, upload security, fairness and data governance. The existing history does not prove that a formal Spiral process was used. |

## D. Recommended process for remaining development

Use **evolutionary prototyping within short, testable increments**. This is a recommendation for future work, not a description of work already completed.

For each iteration:

1. Select one requirement and define observable acceptance criteria before implementation.
2. Record assumptions, risks, data/privacy constraints and a small prototype boundary.
3. Build the smallest working prototype that can be reviewed without changing unrelated features.
4. Collect feedback only through actually arranged, approved reviews; record who participated and what was said only when those events occur.
5. Add or update focused automated tests and run them in the isolated test environment; record real results, warnings and elapsed time.
6. Review security, accessibility, fairness and reliability impacts relevant to that increment.
7. Refine or reject the prototype based on evidence, then document the decision, limitations and next step.
8. Make a separate Git commit only when the student authorizes it and the increment is verified.

Recommended early prototypes are: region-linked feedback; a controlled image-transformation consistency experiment; an expert-rating protocol and analysis; and a fairness-audit plan for Malawian designs. Participant data should not be collected until consent, storage and evaluation procedures are agreed. Keep implementation outcomes separate from proposed requirements and do not mark a Signature Challenge property as passed without its measured acceptance result.
