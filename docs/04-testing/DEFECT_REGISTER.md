# Defect Register

**Assignment token:** CB21-G3PN-TG26

No real defects or resolutions are invented. The register distinguishes source-inspected gaps, confirmed execution defects and potential risks.

# 1. Severity and priority classification

| Severity | Definition |
|---|---|
| Critical | Loss of privacy/security, wrong-user data exposure, complete core assessment failure or data loss |
| High | Major requirement not satisfied or a workflow unusable without practical workaround |
| Medium | Partial behavior or error-handling defect with workaround |
| Low | Cosmetic, wording or minor usability defect |

| Priority | Definition |
|---|---|
| P1 | Immediate correction or release block |
| P2 | Correct in the planned release |
| P3 | Schedule in backlog |
| P4 | Defer with documented rationale |

# 2. Confirmed defects

No defect is listed as confirmed because no test suite or investigation is being executed by this documentation stage.

| Defect ID | Description | Severity | Priority | Reproduction steps | Expected result | Actual result | Evidence | Status | Resolution | Verification |
|---|---|---|---|---|---|---|---|---|---|---|
| PENDING | PENDING STUDENT/TESTER INPUT | | | | | | | Open | | |

# 3. Source-inspected known gaps

These are implementation limitations, not confirmed executable defects:

| Gap ID | Source evidence | Category | Potential impact | Required confirmation |
|---|---|---|---|---|
| GAP-001 | `/logout` is a GET route | Security/risk | Forced logout via unsafe state change | Executable CSRF/security review |
| GAP-002 | Upload validation uses extension/request cap but no explicit magic-byte/MIME validation | Security/risk | Corrupt/disguised image persistence | Corrupt renamed-file test |
| GAP-003 | Uploaded file is saved before analysis and failed analysis may leave an orphan | Data integrity/risk | Storage accumulation or inaccessible upload | Decode-failure test and cleanup review |
| GAP-004 | Legacy `analyses.user_id` may be nullable | Data integrity/risk | Orphan or unowned legacy assessment | Migration/data reconciliation |
| GAP-005 | Logout/cookie settings, login throttling and deployment cookie attributes are not fully verified | Security/risk | Session misuse or brute-force risk | Security/deployment review |
| GAP-006 | Broad exception handling and limited logging may expose or hide internal text | Reliability/security/risk | Poor diagnosis or user-disclosed exception | Response/log review |
| GAP-007 | A Windows pytest atexit cleanup `PermissionError` was recorded after the historical passing summary | Test-environment issue | Repeated cleanup warning | Reproduce and preserve environment evidence |

# 4. Git bisect procedure

When a real regression is confirmed:

1. Record a minimal test or reproducible route action.
2. Record an expected result and observed actual result.
3. Identify a known-good revision and suspected regression range.
4. Run `git bisect start`, select the bad revision and a good revision.
5. Record each tested revision and result.
6. Stop at the first bad commit.
7. Do not rewrite history or alter unrelated changes.
8. Link the first bad commit and retest evidence to the defect register.

# 5. Defect lifecycle

`Source gap -> reproduced? -> Confirmed defect -> assigned -> fixed -> regression retested -> reviewed -> closed`

A source gap without reproduction remains an open investigation, not a confirmed defect.
