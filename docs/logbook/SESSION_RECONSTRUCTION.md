# DesignScore Engineering Logbook — Preliminary Reconstruction

## Student and project details

| Field | Record |
|---|---|
| Project title | An AI-Based Graphic Design Quality Assessment and Feedback System for Improving Digital Creative Skills in Malawi |
| System name | DesignScore (GDQA) |
| Student registration number | `24311351021` |
| Assignment token | `CB21-G3PN-TG26` |
| Evidence basis | Git history, accessible reflog, README, as-built audit and baseline reports |

## Important interpretation

This is a **preliminary reconstruction of repository-recorded activity**, not a contemporaneous personal diary. A Git commit date confirms that Git recorded a commit on that date; it does not prove the full duration of work, the time the session began, or that all related work happened that day. Git author metadata is recorded as `CedricBakali`, but it is not independent identity verification.

No hours, personal reflections, meetings, supervisor discussions, participant sessions, approvals or user-study outcomes are inferred here. Where such fields are needed for the institution's logbook, the student must complete them from personal or contemporaneous records.

## Commit-recorded activity dates

The repository contains 25 commits on 10 distinct Git committer calendar dates. Entries below group commits by Git-recorded date. “Outcome” describes repository changes evidenced by the commit subjects and files, not an unverified claim that a feature was accepted by users.

| Date | Related commits | Recorded activity and outcome | Evidence | Confidence / confirmation needed |
|---|---|---|---|---|
| 2026-10-14 | `eab8ecf`, `48d65d8`, `ca67ee0`, `878d363`, `67bb90c`, `d6d0705`, `69cb9ac` | Initial Flask application features (upload/analysis, authentication, dashboard and database migration); UML diagrams; requirements/configuration and route cleanup; real dashboard stats; dashboard theme iteration, revert and UTF-8 repair. | Git subjects and changes; [README](../../README.md); `UML Diagrams/`. | Commits and artifacts confirmed. Confirm actual session hours, decision context and whether any external feedback prompted the design revert. |
| 2026-10-15 | `d25f07e`, `f65b844` | Added feedback strengths/weaknesses/recommendations and role-guarded administrator dashboard/user management. | Git subjects and service/route changes. | Implementation change confirmed. Confirm whether requirements or reviews were discussed outside the repository. |
| 2026-10-16 | `561ccc5`, `69aa320`, `a36719a`, `387be86`, `9ffa614`, `b4d1b00` | Added Layout and Visual Hierarchy to reach eight principles, separated scoring and added a 19-test suite; followed by UI-control, role-display, login-guide, administrator-style and result-page refinements. | Git subjects; `561ccc5` includes `tests/conftest.py`, `test_analysis.py`, `test_auth.py`, `test_scoring.py` and `test_upload.py`. | Code and test additions confirmed. The history does not identify manual test sessions, feedback participants or hours. |
| 2026-10-19 | `efb2e12` | Added upload progress presentation, skeleton loading, notifications and icon changes. | Git subject and UI/static file changes. | Commit-recorded implementation confirmed; no user evaluation inferred. |
| 2026-10-20 | `9e720a4`, `bac49c5` | Added image preprocessing and 12 explainable features for experimental model work, then administrator-only good/weak labelling pages. | Git subjects and changes under `app/cv/`, `app/routes/training.py`, templates and supporting files. | Implementation confirmed. No labelled dataset size or labelling session is established by these commits. |
| 2026-10-23 | `2a8d725` | Added profile page and refinements to My Designs, user management, flash messages and authentication-page UI. | Git subject and file changes. | Commit-recorded work confirmed; actual session length is unknown. |
| 2026-10-31 | `559f181` | Added a train/save/load/predict aesthetic-model experiment, training script, report estimate panel and model tests. | Git subject; `app/ai/`, `scripts/train_model.py`, templates and `tests/test_ai_model.py`. | Implementation and tests confirmed. Do not interpret the commit title as evidence of model accuracy or completed training evaluation. |
| 2026-11-02 | `5f7c5b3`, `a340cd0` | Integrated CLIP design assessment; redesigned results and added a full report/download flow. | Git subjects; CLIP modules, result/report templates and tests. | Code changes confirmed. No human-validation result is established. |
| 2026-11-05 | `b37187e` | Added NIMA as another assessment, security-related changes and a CLIP rating-validation scaffold. | Git subject; NIMA, validation, CSRF, security and upload-privacy source/tests. | Changes confirmed. The title references an independent review, but no review transcript, reviewer identity or approval record was found in the inspected documents. |
| 2026-11-29 | `4fe75b2`, `411b27c` | Added combined scoring, PDF reporting, suitability and plain-language feedback; then administrator account deletion and associated tests. | Git subjects; `app/services/`, `app/routes/admin.py` and `tests/test_admin_delete.py`. | Implementation and test files confirmed. The commits do not establish hours or user acceptance. |

## Other dated evidence and undated records

### Baseline test execution

The historical preserved output records 286 passed in 324.44 seconds; its exit code and separate failed/skipped counts were not preserved. The full verbose output for the latest execution lists all 295 tests as passed and ends with the 295-pass summary; the launching shell separately recorded exit code 0. A pytest cleanup `PermissionError: [WinError 5] Access is denied` followed both summaries and was not a test failure. The execution dates are not established, so neither result is assigned to a dated work-session entry. Claims of 218.85 s, 258.04 s, 222.95 s and 322.55 s have no preserved output and are not reported as verified.

### As-built and baseline documentation

The [as-built audit](../../documentation/AS_BUILT_SYSTEM_AUDIT.md) and the [baseline documents](../00-baseline/) describe observed implementation and metrics. These files are present in the working tree but are not part of the inspected Git commit history. Filesystem modification metadata is not, by itself, proof of who performed the work or when a student work session took place. Confirm the date and personal contribution before entering these as student logbook activities.

### Reflog evidence

The accessible reflog includes commit and push records and the initial `master`-to-`main` branch rename. No meeting, participant session, supervisor feedback or hours are recorded there. Reflogs are local and may expire; their contents should not be treated as a complete activity history.

## Information requiring student confirmation

Before submitting this as an official personal logbook, confirm or complete the following from the student's own records:

- Actual start/end times and total hours for each work session; none are derivable from commit timestamps.
- Personal contribution to each commit and whether the Git author field reflects the student's identity.
- Any planning, research, meetings, supervisor feedback, design reviews or decisions that happened outside the repository.
- Whether any users or experts participated in prototype reviews, labelling or evaluation. No such sessions or participant counts are asserted here.
- Personal reflections, challenges, lessons learned and next actions for each date.
- Confirm the execution dates and personal context for the historical preserved run and the latest shell-verified run. Earlier claimed durations (218.85 s, 258.04 s, 222.95 s, 322.55 s) have no preserved output and should not be entered as verified activities.
- Dates, authorship and effort for the uncommitted documentation files.
- Any approval, consent or data-governance record for future expert or Malawian-design studies.

## Student-completion entry template

Use only for a session the student can verify; leave unknown fields blank until confirmed.

| Field | Student entry |
|---|---|
| Verified date | |
| Start/end time and actual hours | |
| Objective for the session | |
| Work personally completed | |
| Evidence (commit, file, test result or approved meeting record) | |
| Outcome and unresolved issue | |
| Feedback actually received | |
| Reflection in the student's own words | |
| Next action | |
