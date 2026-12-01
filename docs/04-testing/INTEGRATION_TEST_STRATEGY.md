# Integration Test Strategy

**Assignment token:** CB21-G3PN-TG26

# 1. Bottom-up approach

The existing Flask application will be validated from low-level services upward:

1. Scoring and scoring helpers.
2. Combined, feedback, plain-language and suitability services.
3. Database and migration functions.
4. CLIP/NIMA wrappers with stubs and selected real weights.
5. Flask route plus service orchestration.
6. Jinja/PDF presentation.
7. Browser-level workflow, if browser tooling is approved.

# 2. Module dependencies

| Module | Depends on | Integration risk |
|---|---|---|
| `app/services/scoring.py` | Category values | Boundary and rounding |
| `app/services/combined.py` | CV/CLIP/NIMA values/config | Missing/zero/negative weights |
| `app/services/suitability.py` | Image properties/combined score | Resolution threshold |
| `app/models/database.py` | SQLite schema | Legacy migration/data integrity |
| `app/ai/*` | Weights/PyTorch/Transformers | Availability/performance |
| `app.py` | All services/database/filesystem | Route orchestration |
| Report/PDF | Stored assessment/context | Role detail and genuine PDF |

# 3. Integration order

1. Pure service tests.
2. Database migration and persistence tests.
3. Route/auth tests.
4. Upload/pipeline tests.
5. CLIP/NIMA fail-soft tests.
6. Combined/suitability/report tests.
7. Administrator cascade/privacy tests.
8. Browser and performance tests if tools/environment exist.

# 4. Drivers and stubs

- Flask `test_client` acts as an HTTP driver.
- Temporary SQLite fixtures act as database substitutes and isolation drivers.
- Temporary upload directories isolate files.
- CLIP/NIMA can be stubbed for deterministic integration tests.
- PDF parsing acts as a document content driver.
- Real model tests are separate and depend on locally available weights.

# 5. Test data

- Known score tuples.
- Generated small/large valid images.
- Missing/corrupt/unsupported uploads.
- Legacy/fresh databases.
- Normal/admin/disabled accounts.
- Cross-owner assessment IDs.
- CLIP/NIMA available/unavailable stubs.

# 6. Expected outcomes

- Lower layers return documented structures.
- Database writes and reads preserve native scales.
- Route orchestration stores a complete or honest partial assessment.
- Ordinary/admin views differ only where role policy requires.
- No cross-owner or cross-session leak.
- Future browser testing must be real-browser evidence, not just Flask test client evidence.

# 7. Integration dependencies and entry gates

Each integration group must enter testing only after its lower-level modules pass focused unit tests. Database tests require a temporary database. Route tests require the Flask test app and temporary upload fixture. PDF tests require ReportLab and PDF text parsing.

# 8. Test driver responsibilities

- Flask test client: HTTP request/response and session/CSRF driver.
- Database fixture: isolate schema and data; initialize/rollback state.
- Upload fixture: isolate file writes and static privacy checks.
- CLIP/NIMA stubs: return deterministic available/unavailable values.
- PDF reader: verify MIME, signature and role-appropriate content.
- Browser driver: future real-browser evidence only; no tool is currently evidenced.

# 9. Integration evidence record

Each integration run shall record:

- Git revision and environment.
- Fixture and stub versions.
- Test command.
- Pass/fail/error/skip counts.
- Known cleanup warnings.
- Defects and retest status.
