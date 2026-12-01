# Software Configuration Management Plan

**Project:** An AI-Based Graphic Design Quality Assessment and Feedback System for Improving Digital Creative Skills in Malawi  
**Assignment token:** CB21-G3PN-TG26

# 1. Purpose

This plan defines configuration control for source, database, documentation, model assets and generated evidence. It does not claim that a formal CM system was used historically.

# 2. Baseline

- Repository baseline: commit `411b27cc4c3b9adc68ec3e0bea494cc66fb6e564` was the latest inspected commit in the process reconstruction.
- Baseline tag: the annotated `v0.7-asbuilt` tag was created retrospectively on 30 November 2026, points to `411b27cc4c3b9adc68ec3e0bea494cc66fb6e564`, and exists locally and on `origin`. It did not exist before the documentation work.
- Working documents may be untracked or staged and shall not be overwritten without review.

# 3. Configuration items

| Item | Examples | Control |
|---|---|---|
| Application source | `app.py`, `app/` | Version-controlled and review-tested |
| Configuration | `config.py`, requirements | Environment variables and reviewed changes |
| Database | `app/models/designscore.db` | Schema migrations; backup before change |
| Uploads | `static/uploads/` | Excluded as application source; retention policy needed |
| Model assets | `app/ai/weights/` | Gitignored runtime assets; version/checksum |
| Tests | `tests/` | Isolated temporary DB/uploads |
| Documentation | `README.md`, `docs/`, `documentation/` | Working-tree/commit review |
| Presentation | `docs/presentation/` | Source and rendered evidence |

# 4. Git strategy

The observed repository uses `main`. A future strategy shall use short-lived feature branches, pull-style review and protected `main`. Branch types may include `feature/*`, `fix/*`, `docs/*` and `release/*`.

No branch/tag/refactor is claimed as already present. Commits shall be scoped, reproducible and tested. Do not force-push or rewrite history for documentation-only corrections.

# 5. Change management

Every change shall record:

- requestor and date;
- reason and affected requirement;
- implementation scope;
- tests and review evidence;
- rollback plan;
- approval and release identifier.

Use `CHANGE_REQUEST_TEMPLATE.md`.

# 6. Version and release management

The design baseline is v0.7-asbuilt. Proposed release v1.0.0 requires:

- requirement and test closure;
- migration review;
- dependency/SBOM review;
- security review;
- performance evidence or explicit deferral;
- release notes and rollback instructions.

No v1.0.0 release is claimed complete.

# 7. Configuration integrity

- Never commit secrets or model weights.
- Use environment variables or a protected secret store.
- Verify database migrations on a copy.
- Check upload paths and orphan cleanup.
- Preserve existing working-tree changes during documentation work.

# 8. Change classification since the v0.7-asbuilt baseline

The following classifications describe evidence found in the Git-ledger and source/audit, not unreviewed later changes:

| Change class | Evidence-based examples | Historical classification |
|---|---|---|
| Functional | Authentication, eight CV principles, feedback, CLIP, NIMA and combined scoring | Incremental feature additions |
| Corrective | Route cleanup, dashboard revert/UTF-8 repair, dead-control fixes | Git-evidenced fixes/refinements |
| Security | CSRF, upload privacy and account/role guards | Security hardening |
| Data/schema | Additive SQLite migration columns and combined/suitability data | Backward-compatible migration with legacy constraints |
| Administrative | Account enable/disable and deletion | Feature and data-cleanup change |
| Documentation | Baseline, process, requirements, design and testing packages | Working-tree or repository evidence as recorded |
| Proposed/emergency | Upload magic-byte validation, POST logout, retention and region feedback | No implementation claim |

Future changes shall use the change request template, a classification, affected requirement/test links and rollback evidence.
