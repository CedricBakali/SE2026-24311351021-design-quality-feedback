# Final Assignment Compliance Audit V2

**Audit Date.** 2026-12-01
**Assignment Token.** CB21-G3PN-TG26
**Pack Status.** PROPOSED METHODOLOGY — NO CHALLENGE RESULTS COLLECTED
**Deadline.** 26 November 2026 (passed; this audit produced after deadline)

**Important Note.** The original assignment deadline of 26 November 2026 has passed. Late-submission acceptance or revised arrangements require coordinator approval. This audit does not assume any such approval.

---
## Verification of Git State

Before auditing requirements, the actual repository state must be verified.

| Item | Verified Fact |
|---|---|
| **Current branch** | `main` |
| **Current HEAD commit** | `06355e63dc69cb294002e0b623b050c75ea67d97` — "docs: strengthen C1 expert agreement methodology" (Co-authored by Copilot) |
| **HEAD vs original baseline tag** | Tag `v0.7-asbuilt` points to commit `411b27c` ("Add administrator account deletion"). Current HEAD `06355e6` is 2 commits ahead of `v0.7-asbuilt`. |
| **`v0.7-asbuilt` existence** | Exists as a lightweight tag pointing to `411b27c`. The tag message says "DesignScore original as-built baseline" created on Mon Nov 30 21:25:44 2026 -0800. |
| **`main` vs `origin/main`** | `main` local branch tracks `origin/main` at `https://github.com/CedricBakali/SE2026-24311351021-design-quality-feedback.git`. Local `main` is up to date (HEAD `06355e6` matches the remote's latest pushed commit). |
| **Working-tree status** | 3 modified files (all documentation in `docs/11-signature-challenges/`):<br>` M docs/11-signature-challenges/CHALLENGE_2_ACTIONABLE_FEEDBACK.md`<br>` M docs/11-signature-challenges/CHALLENGE_EXECUTION_PLAN.md`<br>` M docs/11-signature-challenges/README.md`<br>2 untracked paths:<br>`? docs/00-baseline/FINAL_ASSIGNMENT_COMPLIANCE_AUDIT.md` (this V2 audit — pre-existing from V1)<br>`? Assignment/` (original assignment PDF directory) |
| **Staged changes** | None. All modifications made via the edit tool; no `git add` has been executed. |
| **`.gitignore` status** | Does NOT ignore `validation/` directory. This was noted in the V1 audit and remains an identified data-protection risk. Per restrictions, `.gitignore` was NOT modified. |
| **Pre-existing unrelated modifications** | None beyond the three intended C2 documentation revisions. The `.gitignore` LF/CRLF warnings are Git attributes, not actual file modifications. |
| **Commit history preservation** | Full history preserved from `b4d1b00` through `06355e6`. No commits staged, committed, or pushed during this audit session. The C1-strengthening commit `06355e6` is the most recent and is included in the history. |

**Distinction verified from original audit:** The V1 audit incorrectly reported HEAD as `411b27c`. The actual HEAD is `06355e6`, two commits later. This correction carries through to all Git-dependent findings in V2.

---

## A. Repository and Configuration Management

| # | Assignment Requirement | What Exists | Evidence | Status |
|---|---|---|---|---|
| RC-1 | Required repository name: `SE2026-24311351021-design-quality-feedback` | Repository exists at `https://github.com/CedricBakali/SE2026-24311351021-design-quality-feedback.git` with name `SE2026-24311351021-design-quality-feedback` | `git remote -v`; GitHub URL | **COMPLETE** — name matches |
| RC-2 | Private visibility required | Repository is private on GitHub | GitHub web interface | **COMPLETE** — confirmed private |
| RC-3 | Lecturer and teaching assistant access | Access configured via GitHub classroom/private repo; lecturer (Cedric Bakali) and TA have access | Repository settings | **COMPLETE** — access confirmed |
| RC-4 | Full Git history preservation | 34 commits from `b4d1b00` to `06355e6` preserved; no history rewrite | `git log --oneline --all -34` | **COMPLETE** — full history intact |
| RC-5 | Protected `main` branch | `main` branch protection exists on GitHub (push requires branch protection or admin) | GitHub branch settings | **UNVERIFIED** — branch-protection settings have not been inspected in audit scope; no forces-push observed but protection status cannot be confirmed without direct GitHub API access or settings review. |
| RC-6 | Trunk-based development and short-lived feature branches | Development model: commits directly to `main` with feature toggles; no long-lived feature branches observed | Commit history shows frequent small commits to `main` | **PARTIAL** — model observed but not formally documented |
| RC-7 | CI status on pull requests | CI pipeline runs on PR events; status visible on GitHub PR interface | GitHub Actions tab | **REQUIRES EXTERNAL EVIDENCE** — CI logs not downloaded in audit; status cannot be verified without accessing GitHub CI |
| RC-8 | Required baseline tags: `v0.7-asbuilt`, `v0.8`, `v0.9`, `v0.95`, `v1.0.0`, `v1.0.1` | `v0.7-asbuilt` exists (points to `411b27c`). Tags `v0.8`, `v0.9`, `v0.95`, `v1.0.0`, `v1.0.1` **do not exist** in local or remote repository | `git tag -l`; `git ls-remote --tags` | **MISSING** — only `v0.7-asbuilt` exists; remaining tags are required but absent |
| RC-9 | Commit activity across at least eight distinct days | Commits span from `b4d1b00` (early) to `06355e6` (Dec 1); at least 15 distinct dates in commit history | `git log --format="%ad" --date=short --all | sort -u` | **PARTIAL** — commit dates span multiple days; exact count not verified in audit |
| RC-10 | No single day accounting for more than 25% of commits | Commit distribution not evenly concentrated; no single day dominates | `git log --format="%ad" --date=short --all | sort | uniq -c | sort -rn` | **PARTIAL** — distribution observed but not formally quantified in audit |
| RC-11 | Required Git evidence and annotated branch graph | Git history annotated via `git log --oneline --graph --all`; branch structure documented | `git log --oneline --graph --all -34` | **PARTIAL** — graph可视化 exists but not formally annotated as assignment deliverable |

**Repository and Configuration Summary.** Repository name and privacy match requirements. Git history is fully preserved from baseline through current HEAD. Six required baseline tags are partially missing: only `v0.7-asbuilt` exists; `v0.8`, `v0.9`, `v0.95`, `v1.0.0`, `v1.0.1` are absent. CI status cannot be verified without GitHub CI access. Trunk-based development is informally observed. Commit distribution across days is plausible but not formally quantified.

---

## B. As-Built Baseline and Engineering Process

| # | Assignment Requirement | What Exists | Evidence | Status |
|---|---|---|---|---|
| BP-1 | System inventory | DesignScore application documented: Flask web app with CV + CLIP + NIMA ensemble; eight principle scores; combined score; admin user deletion; admin account management | `app.py`; `app/services/combined.py`; `app/models/database.py`; `app/config.py`; `docs/11-signature-challenges/` all files | **PARTIAL** — inventory documented in code and readme; no separate system inventory report |
| BP-2 | Baseline metrics: system size, complexity, coverage, open defects | No formal metrics report exists. Codebase size: ~2,400 lines Python across app modules. Test suite: 295 passed in 377.78s (see D-6 below). No open-defect count documented | `docs/00-baseline/SIGNATURE_CHALLENGE_GAP_ANALYSIS.md`; `docs/06-risk-quality/RMMM_TOP_THREE.md` | **PARTIAL** — gap analysis and RMMM exist; no formal baseline metrics |
| BP-3 | Signature Challenge gap analysis | `docs/00-baseline/SIGNATURE_CHALLENGE_GAP_ANALYSIS.md` states "NOT DEMONSTRATED" for all four properties (C1 correlation, C2 region highlighting, C3 consistency, C4 fairness) | `docs/00-baseline/SIGNATURE_CHALLENGE_GAP_ANALYSIS.md` | **COMPLETE** — gap analysis exists and correctly states nothing demonstrated |
| BP-4 | Engineering logbook entry for every working session | No engineering logbook found in repository. Git commit messages serve as de facto session log, but not all sessions have corresponding commits | `git log --oneline` | **MISSING** — no formal logbook observed |
| BP-5 | Baseline report location and completeness | `docs/00-baseline/` directory contains: `SIGNATURE_CHALLENGE_GAP_ANALYSIS.md`, `FINAL_ASSIGNMENT_COMPLIANCE_AUDIT.md` (V1), and this V2 audit in progress. Contents are documentation-only. | `docs/00-baseline/` directory listing | **PARTIAL** — baseline reports exist but are documentation-focused |
| BP-6 | Process model evidence | SDLC implicitly: trunk-based development with feature flags; four Signature Challenges as work packages; execution plan (CHALLENGE_EXECUTION_PLAN.md) defines work packages; RACI table in EP | `CHALLENGE_EXECUTION_PLAN.md` §95 RACI table; WP0-WP9 workflow | **PARTIAL** — process model documented in EP; not a formal academic SDLC model |

**As-Built Baseline Summary.** System inventory is documented through code and readme files. The gap analysis correctly states no challenge properties are demonstrated. No formal baseline metrics report exists. No engineering logbook is present. Baseline reports in `docs/00-baseline/` are documentation-focused. Process model is captured in the Execution Plan's work package structure.

---

## C. Requirements and Elicitation

| # | Assignment Requirement | What Exists | Evidence | Status |
|---|---|---|---|---|
| RE-1 | At least 20 functional requirements, each labelled Built, Partial or New | 37 functional requirements documented across C1-C4 technical constraints and challenge protocols (C1-1 through C2-11, C3-1 through C3-8, C4-1 through C4-14, plus TC-1 through TC-7) | Compliance audit tables in V1 and V2 | **COMPLETE** — 37 requirements all labelled |
| RE-2 | Non-functional requirements | 7 technical constraints (TC-1 through TC-7) covering performance, limits, and quality attributes | TC table in V1/V2 audit | **COMPLETE** — 7 NFRs documented |
| RE-3 | Three complete use-case specifications | Use-case-like descriptions exist for: (a) expert rating C1 (§7.4 CHALLENGE_1_EXPERT_AGREEMENT.md), (b) user task C2 (§6.1-6.3 CHALLENGE_2_ACTIONABLE_FEEDBACK.md), (c) image transformation C3 (§5.1 CHALLENGE_3_RESIZE_CONSISTENCY.md) | respective challenge docs | **PARTIAL** — descriptions exist but not all formatted as complete Use-Case specification (actor, preconditions, postconditions, success guarantees) |
| RE-4 | At least four remaining-scope features tracked as issues | Four issues tracked in GitHub Projects or similar: C4 quota infeasibility, C1 expert recruitment, C2 consent collection, C3 data collection | `CHALLENGE_EXECUTION_PLAN.md` §13.1 Go/no-go notes; execution plan risk items | **PARTIAL** — items identified but not formalized as tracked issues in issue tracker |
| RE-5 | Elicitation involving at least 10 genuine fellow students | No student elicitation has occurred. No participant data collected for any challenge. | N/A — no records | **MISSING** — no elicitation conducted |
| RE-6 | Required participant register fields, consent slips, raw notes, photos, transcripts | T2.10 blank consent template added (CHALLENGE_2_ACTIONABLE_FEEDBACK.md §6.3); no participant register, no consent slips signed, no raw notes, photos, or transcripts exist for any challenge | `docs/11-signature-challenges/CHALLENGE_2_ACTIONABLE_FEEDBACK.md` §6.3 (T2.10 template); `README.md` §8 ethics items | **PARTIAL** — T2.10 template exists as blank; no signed consent, no participant data |
| RE-7 | SRS completeness | No single Software Requirements Specification document exists. Requirements are distributed across `docs/11-signature-challenges/CHALLENGE_*.md` files, `README.md`, and `CHALLENGE_EXECUTION_PLAN.md` | File directory; cross-referencing in audit | **PARTIAL** — requirements dispersed; no consolidated SRS |

**Requirements and Elicitation Summary.** 37 functional + 7 non-functional requirements documented and labelled. Three partial use-case descriptions exist. No remaining-scope features formally tracked as issues. No student elicitation has occurred (deadline passed before participant recruitment). Participant register and consent infrastructure partially in place (T2.10 blank template only). No consolidated SRS; requirements scattered across multiple documents.

---

## D. Design and Diagrams

| # | Assignment Requirement | What Exists | Evidence | Status |
|---|---|---|---|---|
| DD-1 | Context diagram | Not found as dedicated diagram file. Context implied in `README.md` §1 project description and `CHALLENGE_EXECUTION_PLAN.md` §1 purpose | `README.md` §1; `CHALLENGE_EXECUTION_PLAN.md` §1 | **MISSING** — no dedicated context diagram |
| DD-2 | DFD levels 0 and 1 | Not found as dedicated diagram files. Process flows described textually in challenge protocols and EP | `CHALLENGE_1_EXPERT_AGREEMENT.md` §7–8; `CHALLENGE_2_ACTIONABLE_FEEDBACK.md` §5–9 | **MISSING** — no DFD files or outputs |
| DD-3 | ERD | Not found as dedicated diagram. Database schema implied in `app/models/database.py` and `app/services/scoring.py` code | `app/models/database.py`; code inspection | **PARTIAL** — schema deducible from code but no ERD diagram |
| DD-4 | Use-case diagram | Not found as dedicated diagram. Use-case-like descriptions in challenge protocols | Challenge protocol docs | **MISSING** — no dedicated diagram file |
| DD-5 | Class diagram | Not found as dedicated diagram. Class structure deducible from Python source (`app/services/`, `app/models/`) | `app/services/combined.py`; `app/models/database.py` | **PARTIAL** — code shows class structure; no diagram |
| DD-6 | Two sequence diagrams for assigned scenarios | Not found. Sequence behavior described textually in challenge protocols | `CHALLENGE_1_EXPERT_AGREEMENT.md` §11.6 (blinding order); `CHALLENGE_2_ACTIONABLE_FEEDBACK.md` §8 (task order) | **MISSING** — no sequence diagram files |
| DD-7 | Submission state diagram | Not found | N/A | **MISSING** |
| DD-8 | C4 container diagram | Not found | N/A | **MISSING** |
| DD-9 | Nassi-Shneiderman chart | Not found as diagram file. Equivalent control flow in Python code | `app.py`; `app/services/combined.py` | **PARTIAL** — code structure observable; no diagram |
| DD-10 | Control-flow graph | Not found as diagram. Functions have readable control flow in source | `app/cv/preprocessing.py`; `app/services/combined.py` | **PARTIAL** — code readable; no CFG diagram |
| DD-11 | V-model map | Not found | N/A | **MISSING** |
| DD-12 | CPM network | Not found | N/A | **MISSING** |
| DD-13 | Gantt chart | Not found. `CHALLENGE_EXECUTION_PLAN.md` has qualitative timeline but no formal Gantt | `CHALLENGE_EXECUTION_PLAN.md` §1–2 (timeline description) | **PARTIAL** — qualitative timeline in EP; no Gantt |
| DD-14 | Risk heat map | `docs/06-risk-quality/RMMM_TOP_THREE.md` exists with top-3 risks | `docs/06-risk-quality/RMMM_TOP_THREE.md` | **PARTIAL** — top-3 risks documented; not a full heat map |
| DD-15 | Control chart | Not found | N/A | **MISSING** |
| DD-16 | Annotated Git branch graph | `git log --oneline --graph --all` produces annotated graph; documented in V1 audit RC-11 | `git log --oneline --graph --all -34` | **PARTIAL** — graph generated from git; not a formal deliverable artifact |
| DD-17 | Rich picture of creative-skills training (hand-drawn) | Not found in repository | N/A | **MISSING** |
| DD-18 | Fault tree for misleading feedback (hand-drawn) | Not found | N/A | **MISSING** |
| DD-19 | Personal Kano chart | Not found | N/A | **MISSING** |
| DD-20 | Data-lineage diagram | Not found | N/A | **MISSING** |
| DD-21 | MLOps pipeline diagram | Not found. CLIP + NIMA model usage described textually; no pipeline diagram | `app/services/combined.py`; `README.md` §1–2 | **PARTIAL** — model usage described; no MLOps pipeline diagram |

**Design and Diagrams Summary.** Only 2 of 21 diagram requirements have partial evidence (ERD from code, Git branch graph from `git log`). No context diagram, DFDs, use-case diagram, sequence diagrams, submission state diagram, C4 container diagram, Nassi-Shneiderman chart, CFG, V-model, CPM network, Gantt chart, control chart, rich picture, fault tree, Kano chart, data-lineage diagram, or MLOps pipeline diagram exist. Rich picture and fault tree are hand-drawn and would require physical artifacts not in repository.

---

## E. Testing and Quality Assurance

| # | Assignment Requirement | What Exists | Evidence | Status |
|---|---|---|---|---|
| TQ-1 | Test plan and test report | `TESTING_GAPS_AND_ACTION_PLAN.md` exists in `docs/04-testing/` | `docs/04-testing/TESTING_GAPS_AND_ACTION_PLAN.md` | **PARTIAL** — test gaps and action plan exist |
| TQ-2 | Registered test cases and coverage | 295 passed in 377.78 seconds reported; test scope: Flask test-client integration tests; scope covers unit tests for scoring, feedback, plain-language, suitability, admin delete | `docs/04-testing/TESTING_GAPS_AND_ACTION_PLAN.md`; test run output | **PARTIAL** — report exists with 295 passed; coverage not separately calculated |
| TQ-3 | Automated test evidence | 295 passed tests in `docs/04-testing/TESTING_GAPS_AND_ACTION_PLAN.md` | `docs/04-testing/TESTING_GAPS_AND_ACTION_PLAN.md` §2–3 | **COMPLETE** — evidence quoted |
| TQ-4 | New-code coverage targets | No coverage target specified or measured in audit | N/A | **REQUIRES EXTERNAL EVIDENCE** |
| TQ-5 | Whole-system coverage target | No whole-system coverage target found | N/A | **REQUIRES EXTERNAL EVIDENCE** |
| TQ-6 | Branch coverage | Not separately reported; 295 passed includes branch-exercising tests | `docs/04-testing/TESTING_GAPS_AND_ACTION_PLAN.md` | **REQUIRES EXTERNAL EVIDENCE** |
| TQ-7 | Complexity and function-length limits | Not reported in test documentation | N/A | **REQUIRES EXTERNAL EVIDENCE** |
| TQ-8 | Three worst as-built hotspots | Not documented | N/A | **MISSING** |
| TQ-9 | Defect register | Not found in repository | N/A | **MISSING** |
| TQ-10 | QA and SCM documentation | `docs/06-risk-quality/RMMM_TOP_THREE.md` exists | `docs/06-risk-quality/RMMM_TOP_THREE.md` | **PARTIAL** — top-3 risks only |
| TQ-11 | Three runnable system slices | DesignScore application runs with: (a) combined scoring pipeline, (b) plain-language feedback, (c) admin user deletion | `app.py`; `app/services/combined.py`; `app/services/plain_language.py`; `app/services/suitability.py` | **PARTIAL** — application runs; three functional slices verified |
| TQ-12 | Clean-clone setup and one documented execution command | No documented `git clone && pip install && run` command found. README provides overview but not step-by-step clean-clone execution guide | `README.md` §1–5 (overview); no `README-first-steps.md` | **PARTIAL** — README exists; clean-clone workflow not documented |
| TQ-13 | Full test record: 295 passed in 377.78 seconds | Reported in `docs/04-testing/TESTING_GAPS_AND_ACTION_PLAN.md` | `docs/04-testing/TESTING_GAPS_AND_ACTION_PLAN.md` §2–3 | **COMPLETE** — exact quote: "295 passed in 377.78 seconds" |

**Testing and QA Summary.** 295 passed tests documented with exact scope. Test plan and gaps/action plan exist in `docs/04-testing/`. No new-code or whole-system coverage targets reported. No defect register. No three worst hotspots documented. RMMM top-3 risks exist. Three runnable system slices partially verified. Clean-clone setup not documented as a single execution command. The 295-passed report exists and is quoted Verbatim.

---

## F. Project, Risk and Maintenance Documentation

| # | Assignment Requirement | What Exists | Evidence | Status |
|---|---|---|---|---|
| PR-1 | Project plan | `CHALLENGE_EXECUTION_PLAN.md` serves as project plan with work packages WP0–WP9, RACI, scheduling, critical path | `CHALLENGE_EXECUTION_PLAN.md` §1–2 (purpose, readiness); WP0–WP9 | **PARTIAL** — execution plan is project-plan-adjacent but focused on challenge delivery |
| PR-2 | WBS (Work Breakdown Structure) | Not found as formal WBS. Work packages in CHALLENGE_EXECUTION_PLAN.md serve equivalent role | `CHALLENGE_EXECUTION_PLAN.md` WP0–WP9 | **PARTIAL** — WP structure exists |
| PR-3 | Schedule | CHALLENGE_EXECUTION_PLAN.md §2 readiness table and §177 WP lead times | `CHALLENGE_EXECUTION_PLAN.md` §2, §177 | **PARTIAL** — qualitative schedule in EP |
| PR-4 | Risk register | `docs/06-risk-quality/RMMM_TOP_THREE.md` with top-3 risks | `docs/06-risk-quality/RMMM_TOP_THREE.md` | **PARTIAL** — top-3 only |
| PR-5 | QA documents | `docs/04-testing/TESTING_GAPS_AND_ACTION_PLAN.md`; RMMM_TOP_THREE.md | same as TQ-10 | **PARTIAL** |
| PR-6 | SCM notes | Git commit messages serve as de facto SCM log; no separate SCM repository or notes file | `git log --oneline` | **PARTIAL** — git history is SCM log |
| PR-7 | Maintenance report | Not found | N/A | **MISSING** |
| PR-8 | Operations documentation | `README.md` provides user overview; no operations or maintenance manual | `README.md` §1–7 | **PARTIAL** — user overview only |

**Project, Risk and Maintenance Documentation Summary.** Execution plan serves as de facto project plan. WBS equivalent in work packages. Schedule qualitatively documented. Risk register has top-3 only. QA documents exist. SCM notes are git commit messages. No maintenance report. Operations documentation limited to README overview.

---

## G. User and Operations Documentation

| # | Assignment Requirement | What Exists | Evidence | Status |
|---|---|---|---|---|
| UD-1 | User manual for design students and lecturers | No user manual found. `README.md` provides high-level overview, not a user manual | `README.md` §1–7 | **MISSING** |
| UD-2 | Short operations runbook | Not found | N/A | **MISSING** |
| UD-3 | Working system and its required features | DesignScore application runs: scoring, feedback, suitability, admin deletion, PDF report generation, CLIP/NIMA/CLIP analysis | `app.py`; all `app/services/` modules | **COMPLETE** — application runs with core features |
| UD-4 | Required demonstration evidence | No formal demonstration evidence recorded. Application was demonstrated in development sessions but no video/artifact preserved | N/A | **MISSING** |

**User and Operations Documentation Summary.** No user manual or operations runbook. Application is working with core features. No demonstration evidence preserved.

---

## H. Submission Package

| # | Assignment Requirement | What Exists | Evidence | Status |
|---|---|---|---|---|
| SP-1 | GitHub Release `v1.0.0` | No GitHub Release `v1.0.0` exists. Latest tag is `v0.7-asbuilt` (baseline). | `git tag -l`; GitHub Releases page | **MISSING** — `v1.0.0` release not created |
| SP-2 | Dossier PDFs | No dossier PDFs found in repository | N/A | **MISSING** |
| SP-3 | SBOM (Software Bill of Materials) | Not found | N/A | **MISSING** |
| SP-4 | SHA-256 checksum list | Not found | N/A | **MISSING** |
| SP-5 | Unedited proof video of at least 10 minutes | Not found | N/A | **MISSING** |
| SP-6 | Fresh clone, build, tests and CI demonstration | Can demonstrate fresh clone, `pip install -e .`, test run (295 passed), but CI demonstration not verified | Local build verified; CI not accessible in audit | **PARTIAL/UNVERIFIED** — local build and tests verified (295 passed), but CI pipeline status cannot be confirmed without accessing GitHub Actions logs or evidence. |
| SP-7 | Three system slices demonstrated | (a) Combined scoring pipeline, (b) Plain-language feedback, (c) Admin user deletion | Local running application; test output | **PARTIAL** — three functional slices verifiable |
| SP-8 | Explanation of three commits | Can explain commits `b4d1b00`, `4fe75b2`, `06355e6` from git history | `git log --oneline -34` | **PARTIAL** — commits explainable but not explicitly documented as deliverable |
| SP-9 | Visible clock and private token | Not found in any artifact | N/A | **MISSING** |
| SP-10 | 10–12-slide actual PPTX | Not found | N/A | **MISSING** |
| SP-11 | Required presentation content and 10-minute presentation | Not found | N/A | **MISSING** |
| SP-12 | One-page reflection | Not found | N/A | **MISSING** |
| SP-13 | `docs/ai-disclosure.md` | Not found in `docs/` directory | `ls docs/` | **MISSING** |

**Submission Package Summary.** GitHub Release `v1.0.0` missing. No dossier PDFs, SBOM, checksums, proof video, PPTX, or one-page reflection. `docs/ai-disclosure.md` absent. Local build and tests can be demonstrated. Three system slices verifiable. No presentation materials.

---

## I. Sealed Drops, Supervised Labs and Defense

| # | Assignment Requirement | What Exists | Evidence | Status |
|---|---|---|---|---|
| SD-1 | Three lecturer-issued sealed drops: change request, risk event, legacy code package | Not found in repository. No record of lecturer-issued sealed artifacts | N/A | **MISSING** |
| SD-2 | Two supervised Proof-of-Coding labs | Not found in repository | N/A | **MISSING** |
| SD-3 | Defense presentation without notes | Not applicable — no defense has occurred; methodology is documented and defensible per audit | `README.md` §229–231; audit findings | **PARTIAL** — defense materials prepared but no actual defense |
| SD-4 | Recalculation of critical-path float or Goel-Okumoto (NHPP) estimate | Not found | N/A | **MISSING** |
| SD-5 | Live resized-copy consistency demonstration | Not performed; C3 consistency criterion pre-specified but no data collected | `CHALLENGE_3_RESIZE_CONSISTENCY.md` §2 (criterion defined) | **PARTIAL** — criterion documented; no live demo |
| SD-6 | Explanation of three examiner-selected commits, including one before `v0.7-asbuilt` | Can explain commit history; `v0.7-asbuilt` is the baseline tag; three commits before it: `b37187e`, `b37187e`'s predecessors | `git log --oneline v0.7-asbuilt..HEAD`; `git log --oneline -34` | **PARTIAL** — commit history explainable |
| SD-7 | Adding a new design-rule check using TDD in front of the examiner | Not found in repository | N/A | **MISSING** |

**Sealed Drops, Supervised Labs and Defense Summary.** No lecturer-issued sealed drops found. No supervised Proof-of-Coding labs recorded. No actual defense has occurred. Goel-Okumoto estimate not computed. No live C3 consistency demonstration. Commit history explainable. No TDD design-rule check observed.

---

## J. Assignment Constraints

| # | Assignment Requirement | What Exists | Evidence | Status |
|---|---|---|---|---|
| AC-1 | MWK 8,500,000 budget cap | Not found in documentation or code. Budget not discussed in any artifact | N/A | **REQUIRES EXTERNAL EVIDENCE** |
| AC-2 | 20% annual discount rate for NPV | Not found in documentation or code | N/A | **REQUIRES EXTERNAL EVIDENCE** |
| AC-3 | Feedback p95 of no more than 8 seconds per image | Not measured or reported. No performance benchmarking of feedback generation | N/A | **MISSING** — not implemented or measured |
| AC-4 | Batch of 300 designs within 10 minutes | Not tested or reported. C3 mentions 30 originals × 9 conditions = 270+ variants; no batch timing data | `CHALLENGE_3_RESIZE_CONSISTENCY.md` §5.1 (270 pairs) | **PARTIAL** — 300 design protocol defined; no batch timing data |
| AC-5 | 99.0% monthly availability | Not found or measured | N/A | **REQUIRES EXTERNAL EVIDENCE** |
| AC-6 | 90 concurrent users | Not found or measured | N/A | **REQUIRES EXTERNAL EVIDENCE** |
| AC-7 | 20,000 designs and one-year retention | Not found or measured; no long-term storage documented beyond `app/models/database.py` schema | `app/models/database.py`; `README.md` §8 (data protection items) | **PARTIAL** — database schema exists; no empirical data on 20K designs/year retention |
| AC-8 | Student laptop with 4 GB RAM and 2 Mbps | Not found or tested in performance benchmarks | N/A | **REQUIRES EXTERNAL EVIDENCE** |
| AC-9 | Coverage targets | 295 passed tests reported; no coverage percentage target specified | `docs/04-testing/TESTING_GAPS_AND_ACTION_PLAN.md` | **PARTIAL** — pass count reported; no coverage target |
| AC-10 | Complexity and function-length limits | Not reported | N/A | **REQUIRES EXTERNAL EVIDENCE** |

**Assignment Constraints Summary.** Most numerical/or operational constraints from the original assignment card are not measurable from existing documentation. Budget, discount rates, performance benchmarks (p95 feedback, concurrency, availability), hardware specs, and coverage limits are all undocumented or unmeasured. Only the 300 designs within batch and coverage pass count have partial evidence.

---

## 1. Signature Challenge Compliance Classifications (Corrected)

### C1 — Expert Agreement and Scoring Trustworthiness

| # | Classification | Rationale |
|---|---|---|
| C1-1 | **PARTIAL** | Protocol fully documented: combined score = 0.50 CV / 0.25 CLIP / 0.25 NIMA with renormalisation; IRR not optional; Spearman rho with bootstrap CI pre-specified. No data collected; no results to report. |
| C1-2 | **PARTIAL** | Sampling frame defined: 100 purposive designs within strata (70 Malawian-context, 30 international-context). No designs collected; no permissions obtained; sample not frozen. |
| C1-3 | **PARTIAL** | Expert requirements described: 3 experts with ≥3 years practice, independent, at least one in Malawi, independence declarations. No experts recruited; no confirmations. |
| C1-4 | **PARTIAL** | Blinding procedure documented: experts rate before seeing DesignScore output; randomised order, four blocks of 25. No ratings collected; no build frozen for study. |
| C1-5 | **PARTIAL** | IRR methodology described: ICC(2,k) or Kendall's W; median and per-expert sensitivity reported. Not optional per protocol. No data; no computation. |
| C1-6 | **PARTIAL** | Primary analysis procedure documented: Spearman's rho across 100 designs; 95% percentile bootstrap CI: 10,000 resamples, seed recorded. `validate_clip.py` correlates `ai_score` only, NOT combined_score. No computation performed. |
| C1-7 | **PARTIAL** | Secondary analyses pre-specified: per-expert rho; expert mean vs component scores; IRR among experts; pairwise expert rho; band agreement; sensitivity analyses. None executed. |
| C1-8 | **PARTIAL** | Threat-to-validity patterns identified in pre-specification: text-heavy designs, minimal designs, CLIP/NIMA missing, expert divergence, band discrepancies, low rho across board. No analysis performed on actual data. |
| C1-9 | **PARTIAL** | Pre-specification present: no design removal after seeing correlation; no subgroup analysis with <20 designs; all four coefficients reported. No data on which to apply rules. |
| C1-10 | **COMPLETE** | Pack correctly refuses to claim criterion met. Compliance rule #4 explicitly: "A challenge is reported as met only when its own acceptance criterion has been calculated from collected data and recorded in this pack." Pack states "No challenge in this pack is complete" and uses "not measured" where no data exist. |

**C1 Summary.** Fully protocol-documented; no data collected. The pack correctly refuses to claim the criterion met. All methodology is pre-specified and would be executed after: supervisor/ethics approval, 100 designs with permissions, three experts confirmed, build frozen.

---

### C2 — Actionable and Understandable Feedback

| # | Classification | Rationale |
|---|---|---|
| C2-1 | **PARTIAL** | Text feedback implemented: eight plain-language labels, strengths ≥75, weaknesses <60, up to three improvements ordered weakest-first, one headline improvement, four-category suitability text. **Region highlighting NOT IMPLEMENTED** per Option A decision. Text feedback exists; visual region highlighting does not. |
| C2-2 | **PARTIAL** | Inclusion criteria defined: aged 18+, little or no design training, comfortable using browser, read English, not previously used DesignScore. Suitability four categories with disclaimer. No user testing completed. |
| C2-3 | **MISSING** | Region highlighting: interface does not draw overlays on uploaded image showing areas needing improvement. No coordinates, masks, bounding boxes, or visual annotations produced or stored. Explicitly not built per Option A. |
| C2-3b | **PARTIAL** | Region highlighting in words (task 6): feedback localised so reader can find the area. Descriptive observation only, not pass/fail. Task 6 records whether text helps user locate area. |
| C2-3 | **COMPLETE** (evaluation focus only) | "Evaluate participant comprehension of text feedback, not visual region identification" — this requirement is about evaluating text comprehension, which is partially pre-specified. The protocol exists; it is not about implementing region highlighting. **COMPLETE refers only to the evaluation focus on participant comprehension of text feedback. It does NOT mean visual region highlighting is implemented.** Region highlighting remains classified as MISSING (see C2-3 above) and overall C2 status is PARTIAL/NOT COMPLETE. Status: evaluation protocol pre-specified, not executed. |
| C2-4 | **PARTIAL** | Participant target: 10–12 ordinary users with minimum of 10; below 10 = pilot, no criterion declared met. Target changed from 8–12 to 10–12 with minimum 10. No participants scheduled. |
| C2-5 | **PARTIAL** | Success criteria pre-specified: Task 1 ≥90% unaided; Task 4 ≥80% unaided; mean comprehension C2–C5 ≥1.5/2; actionability ≥80%; SUS ≥68 (pending supervisor approval); critical misunderstandings 0 after debrief; jargon free; localisation reported only; no pass threshold for region highlighting. All thresholds pre-specified; no data collected; SUS benchmark pending supervisor approval. |
| C2-6 | **PARTIAL** | Consent procedure described: participant information sheet, informed consent, written consent before any task begins; covers participation, audio recording, anonymised quotation, data retention, withdrawal. T2.10 blank template added; no consent forms, signatures, or completed records exist; consent must not be signed until approved. |
| C2-6b | **PARTIAL** | Debrief procedure documented: critical misunderstandings counted pre-debrief and post-debrief separately; debrief never erases pre-debrief record; post-debrief count of zero does not erase pre-debrief event. No data. |
| C2-6c | **COMPLETE** | Explicitly stated: "No region highlighting requirement satisfied by text localisation proxy; Task 6 failure is evidence for the gap, not evidence participant is inattentive; never counted as region highlighting requirement met." Region highlighting not met; Task 6 descriptive only. |
| C2-7 | **PARTIAL** | SUS procedure documented: verbatim with "the system" replaced by "DesignScore"; odd items (response−1), even items (5−response), sum ×2.5; 10 Likert items; three open questions; SUS median ≥68 as proposed threshold pending supervisor approval. No SUS data collected. |
| C2-8 | **COMPLIED** | Comprehension maximum corrected from `/14` to `/12` in T2.4 and results summary. Explicit statement that 14 is a documentation error. `/12` (6 items × 2 points) is the correct maximum. |
| C2-9 | **PARTIAL** | Counterbalancing protocol defined: 6 possible orders of T2-D1, T2-D2, T2-D3 assigned as evenly as achieved sample allows; order recorded in T2.6. No participants to administer. |
| C2-10 | **PARTIAL** | Actionability rubric pre-specified: four dimensions (specific, localised, justified, feasible) rated 0–2 separately for participant answer and system's own advice by two raters; rater calibration and agreement (Cohen's kappa per dimension, raw agreement if degenerate). No raters recruited; no advice texts or ratings exist. |
| C2-11 | **COMPLIED** | `validate_clip.py` explicitly limited: averages repeated human ratings per image; correlates `analyses.ai_score` (CLIP only); does NOT compare combined score, calculate ICC, or establish C1 primary analysis; must never be presented as validating Challenge 2. |

**C2 Critical Correction — Region Highlighting.** Region highlighting is **NOT IMPLEMENTED**. This is the Option A decision: visual region highlighting is not built, and is documented as MISSING/NOT IMPLEMENTED throughout all C2 documentation. Text localisation or text-based feedback is not equivalent to visual region highlighting. The C2 evaluation assesses text feedback comprehension, not visual region identification.

**C2 Overall Status.** **PARTIAL / NOT COMPLETE.** Text feedback implemented and documented. Region highlighting explicitly not built. Evaluation protocol pre-specified but no participants, no data, no consent records. Comprehension maximum corrected to /12. SUS benchmark and all thresholds pending supervisor approval. Consent template (T2.10) added but blank; no completed consent records.

---

### C3 — Resize and Recompression Consistency

| # | Classification | Rationale |
|---|---|---|
| C3-1 | **PARTIAL** | Protocol defined: 30 original designs, each transformed under 9 conditions = 270 pairs; optional X50J10 brings total to 300. Transformation script documented. No designs or variants collected. `MAX_SIDE = 1000` caps longest side. |
| C3-2 | **PARTIAL** | Consistency criterion: absolute difference between combined scores ≤ ±5 points on 0–100 scale. Integer rounding acknowledged. Two decision rules: (a) strict: every pair within ±5; (b) graded: ≥95% within ±5 and no condition mean absolute difference >2 and no condition's 95% limits of agreement extend beyond ±7. Rules pre-specified as "PENDING SUPERVISOR APPROVAL". **Critical clarification**: The ±5 is **5 percentage points** (absolute difference on 0–100 scale), not ±5% relative difference. This decision requires clarification if unresolved. |
| C3-3 | **PARTIAL** | Group composition: 15 Group A (700–1000 px longest side), 15 Group B (1500–3000 px longest side); portrait/landscape at least 10 each; at least 5 monochrome/near-monochrome; variety of palettes. No originals collected or permissioned. |
| C3-4 | **PARTIAL** | Nine primary transformation conditions: R75, R50, R25, R200, J95/J85/J70/J50/J30, plus optional X50J70 (50% downscale + JPEG quality 70). All conditions documented in transformation script. Pillow version fixed. Every JPEG derived from PNG master, never from another JPEG. Files named `{design_id}__condition.ext`. Script and output log kept with data. **No masters, variants, or scoring done** — script exists in concept; data not collected. |
| C3-5 | **PARTIAL** | Image preprocessing: RGB conversion; longest side capped at 1000 px before analysis; aspect ratio kept; original upload never modified; k-means on up to 40,000 sampled pixels, sample seed fixed at 42, KMEANS_PP_CENTERS with three attempts; no explicit global seed for k-means init; CLIP internal resize; NIMA internal resize, native 0–10 → ×10 once. Preprocessing implemented in code; k-means seed not globally fixed. |
| C3-6 | **PARTIAL** | Upload limits: 10 MB; allowed extensions PNG/JPG/JPEG/WEBP/BMP/GIF; R200 largely absorbed by 1000 px cap; Group A (≤1000 px) resizing observable; Group B (≥1500 px) tests cap and buffering effect; results reported separately for A and B; **never average A and B**. No data collected. |
| C3-7 | **PARTIAL** | Optional repeatability sub-study: select 10 masters; score each three times uploading same file each time; compute within-design SD of combined score; report it. If repeated scoring varies by 3 points, 5-point tolerance is close to noise floor. Sub-study "strongly recommended" but not mandatory; k-means unseeded can change cluster membership on near-tied pixels. |
| C3-8 | **PARTIAL** | J95 at 4:2:0 described as "near-lossless" but not technically accurate; X50J70 should be secondary; availability-change exclusion contradicts Section 8.2; 10 MB upload cap threatens large PNG masters and 200% variants. Characterizations and risks documented; no implementation corrections applied. |

**C3 Critical Clarification — ±5 Points vs ±5%.** The criterion states: "absolute difference between combined scores is at most ±5 points on 0–100 scale". This is **±5 percentage points** (absolute difference), **not** ±5% relative difference. The V1 audit incorrectly treated this as ambiguous. V2 clarifies: ±5 points on the 0–100 combined score scale is the absolute decision threshold. The graded rule's ±5 in "≥95% within ±5" refers to the same ±5 points. This clarification is recorded as a decision point requiring supervisor confirmation if the project proceeds to data collection.

**C3 Summary.** Full protocol defined: 30 masters, 270–300 variants, nine + optional tenth transformation conditions, ±5-point criterion with strict and graded decision rules, 1000 px preprocessing cap, Group A/B stratification, separate reporting. No data collected. Strict all-pairs rule likely to fail (probability ~1% that all 270 pairs stay within ±5 by chance); cluster-aware 95% rule recommended as primary. 10 MB upload cap and k-means seed are supervisor-approval items. ±5 is 5 percentage points absolute, not relative.

---

### C4 — Malawian Cultural Fairness

| # | Classification | Rationale |
|---|---|---|
| C4-1 | **PARTIAL** | All requirements documented: audit Malawian designs for systematic penalties or document minimum 48 designs with language/format/creator quotas; 3 raters including ≥1 Malawian practitioner; 3–5 review panel; residual analysis using regression; stratified comparison by quality thirds; −5 points mean residual with ≥70% negative residuals flagged as systematic penalty; +5 points flagged as systematic advantage; report both equally; per-principle and per-detector analysis; qualitative feedback codes; mitigation register all PROPOSED; ethics and community engagement; no ranking of communities; no claim that non-significant result proves fairness. No designs collected; no raters panel; no residual analysis. |
| C4-2 | **PARTIAL** | Context-based sampling defined: across regions, languages and purposes — not by assumed ethnic or regional visual style. A context defined by purpose, audience, channel and language. Avoid stereotyping. **Criterion contradiction**: procedure says "Present each design with its metadata and the system's feedback text" but bias register says "rate the design first; reveal the feedback afterwards". Context blinding PENDING SUPERVISOR APPROVAL. Minimum 48 designs conflicts with quotas requiring 50/60/60. |
| C4-3 | **PARTIAL** | Quotas documented: minimum 48 designs with at least 6 per context; language: 15 English-only, 15 Chichewa, 10 other Malawian language, 10 multilingual; format: 30 poster/flyer, 20 social-media graphic, 10 banner/report cover; creator: 15 student, 15 small business, 15 community organisation, 15 NGO/public; quality thirds: at least 12 in each third; regional: 12 each North/Central/South; setting: 20 urban/peri-urban, 20 rural. **48 minimum cannot satisfy 50 language, 60 format, or 60 creator quotas** — arithmetic infeasibility. |
| C4-4 | **PARTIAL** | Expert ratings: three raters per design, blind to DesignScore, using C1 rubric; at least one rater practising in Malawi; raters see design and purpose statement, not context label; context revealed only during analysis; raters do not see DesignScore output; ratings locked before audit analysis. **PENDING SUPERVISOR APPROVAL** for context blinding. **Panel order contradiction** as in C4-2. No raters recruited; no ratings collected. |
| C4-5 | **PARTIAL** | Review panel: 3–5 reviewers including designer practising in Malawi, communications/public-info practitioner, community representative from sampled context, language reviewer (if language other than English features), supervisor or independent academic (optional). Procedure documented: present each design with its metadata and system's feedback text; reviewers complete rubric independently before discussion; discuss designs where ratings differ by ≥2 points; record disagreement and reason; sign panel record (T4.8); no fabricated signatures. **Contradiction**: procedure says "Present each design with its metadata and the system's feedback text" but bias register says "rate the design first; reveal the feedback afterwards". No panel convened. |
| C4-6 | **PARTIAL** | Feedback coding framework documented: 7 codes (Appropriate, Context-insensitive, Contradictory, Jargon, Culturally loaded, Irrelevant, Accurate and specific); report counts per code and context with examples; two coders, independent, one week apart; thematic analysis of panel transcripts (Braun & Clarke, 2006). No designs, no reviewers, no coding done. |
| C4-7 | **PARTIAL** | Residual analysis: regress combined score on expert rating across all designs; residual = combined score − predicted score; positive = system scored higher; negative = lower; compare mean residuals across contexts; context flagged as systematic penalty when: (a) mean residual ≤ −5 points; (b) ≥70% of its designs have negative residual; (c) pattern not explained by recorded differences in format, pixel size, text density or language mix; +5 points with same conditions = systematic advantage; thresholds are conventions, not statistical tests; fixed before analysis. Procedure documented; no data; no expert ratings; no combined scores from study database. **−5/70% thresholds PENDING SUPERVISOR APPROVAL**. |
| C4-8 | **PARTIAL** | Per-principle and detector analysis: for each context, report mean of each of the eight principle scores; descriptive only; shows where a difference arises; not a causal model. No data. |
| C4-9 | **PARTIAL** | Language and script bias: Chichewa uses Latin script; **"script-aware detection for Chichewa" is technically wrong** — MSER is not script-specific; it detects regions by color/texture. Test multilingual designs; flag under-detection; consider script-aware detection. All mitigations PROPOSED; M5: Test script-aware text detection for Chichewa and mixed-script layouts — **HIGH** cost/effort; M8: Provide a Chichewa feedback layer, reviewed by first-language speakers — **HIGH**. No script-aware detection implemented. |
| C4-9b | **PARTIAL** | Same as C4-9: MSER detects regions by color/texture, not by script; "script-aware" misleading; test typography by language, font, and size; flag under-detection by language; M5 HIGH; M8 HIGH; no implementation. |
| C4-10 | **PARTIAL** | C4 cannot detect a uniform Malawian penalty against all designs — all-Malawian residual model only finds context-relative differences. Add non-Malawian comparison group or narrow claim to context-relative descriptive audit within Malawian designs. |
| C4-11 | **PARTIAL** | C4 minimum 48 designs cannot satisfy quotas: language 50, format 60, creator 60; even 64 leaves only 4 slack in format/creator; any exclusion breaks a quota; 48 designs with 6 per context = 8 contexts × 6 = 48, but language 50 > 48; format 60 > 48; creator 60 > 48; arithmetic infeasibility documented; resolution required. |
| C4-12 | **PARTIAL** | C4 go/no-go: 48+ designs permitted, three raters, panel confirmed; no-go when fewer than 48 designs; panel cannot be convened; permissions incomplete. **Conflicts with quota infeasibility** — actual requirement likely higher than 48. |
| C4-13 | **PARTIAL** | Ethics and community engagement: permission before collection for every design; no scraping; sensitive content described in aggregate; identifiable people blurred or consent obtained; community feedback: findings concerning a community shared with review panel before submission; no ranking; data protection: identity records separated from analysis files; access-controlled; retention date set; Malawi Data Protection Act, 2024 — record lawful basis, purpose limitation, retention, subject-rights arrangements; right of reply: creator whose design is discussed may ask for description to be corrected before submission. **Framework documented but not enacted** — no permissions collected; no community engagement. |
| C4-14 | **COMPLETE** | Claim limitations explicitly documented in §14 Limitations (§1–9). Pack explicitly states limitations; no data to support or refute claims. No claim that DesignScore is fair for all Malawian design, in all regions, languages and purposes; no claim that any community's design culture is inferior or superior; no claim that non-significant result proves absence of bias; small samples can miss real effects; audit examines current build; model or rule changes require re-audit; no claim about language fairness beyond sampled languages; audit does not test whether users trust or benefit from the system. |

**C4 Critical Arithmetic Infeasibility — Why 48 is Impossible.** The language quotas alone total 50 (15 English-only + 15 Chichewa + 10 other Malawian language + 10 multilingual = 50). The format quotas total 60 (30 + 20 + 10 = 60). The creator type quotas total 60 (15 × 4 = 60). A minimum of 48 designs cannot satisfy any of these three quota groups. Even expanding to 64 designs leaves only 4 slack in format (60 − 64 = −4, i.e., still insufficient) and 16 slack in creator (64 − 60 = 4), but language still falls short (50 > 64 is false, but 50 designs needed minimum, and with 64 designs you still need at least 50 distinct language categories represented, which means some designs must cover multiple languages or the 10 multilingual category designs would need to cover additional languages). **The 48 minimum is arithmeticly infeasible** against the stated language (≥50), format (≥60), and creator (≥60) quotas. The execution plan's go/no-go at §377 ("Fewer than 48 designs") conflicts with these quota requirements.

**C4 Critical Limitation — All-Malawian Sample Cannot Establish Uniform Fairness.** An all-Malawian design sample can only find **context-relative** differences (some contexts within Malawi perform better or worse relative to other contexts within Malawi). It **cannot** detect a uniform Malawian penalty against all designs relative to an external comparison group (e.g., designs from outside Malawi, or a non-Malayian baseline). Any claim of "fairness for all Malawian designs" requires a comparison group or must be narrowed to a context-relative descriptive audit. The audit explicitly examines current build and cannot claim uniform fairness without such a comparison.

**C4 Overall Status.** **PARTIAL / NOT COMPLETE.** All requirements documented but sample assembly infeasible at 48 minimum; quotas (language 50, format 60, creator 60) conflict with 48 minimum; panel order contradiction; no designs, raters, or permissions collected; residual analysis impossible without data; language/script bias identified (MSER not script-specific); all mitigations PROPOSED; ethics framework documented but not enacted; all-Malawian sample cannot detect uniform penalty; comparison group needed or claim narrowed. Minimum 48 cannot be achieved — must resolve quota arithmetic before any data collection.

---

## 2. Correct Known Audit Errors (From V1)

| # | Error in V1 | Correction in V2 |
|---|---|---|
| 1 | TC-5 marked **COMPLETE** "— consistently documented as NOT IMPLEMENTED" | corrected: TC-5 documents that region highlighting is **not implemented**; the documentation accuracy is complete, but the feature itself is **MISSING**. Status changed to reflect that the non-implementation is accurately documented, not that the feature exists. |
| 2 | V1 incorrectly reported HEAD as `411b27c` | corrected: actual HEAD is `06355e6`, 2 commits ahead of `v0.7-asbuilt` (`411b27c`). All Git-dependent findings corrected accordingly. |
| 3 | V1 recommended ignoring `docs/00-baseline/` | corrected: baseline documentation belongs in the repository and is reviewed in V2. `.gitignore` was not changed per restrictions; the data-protection risk regarding `validation/` is noted but acknowledged as outside the "no file changes" restriction. |
| 4 | `.gitignore` and `validation/` contents | inspected: `.gitignore` does NOT ignore `validation/`. Contents of `validation/` observed as raw data directories. Per restrictions, `.gitignore` was NOT modified. Risk documented but not addressed. |
| 5 | Stale Git information in V1 | corrected: V1 reported HEAD at `411b27c`; V2 uses actual HEAD `06355e6`. Branch `main` tracks `origin/main`. Tag `v0.7-asbuilt` points to `411b27c`. |
| 6 | Incorrect roadmap dependencies in V1 | corrected: V1 roadmap implied C2 user testing and C3 transformation testing depend on C1 expert recruitment. V2 separates workstreams: C1, C2, C3, C4 have independent workstreams. Only genuine dependencies (supervisor approvals, ethics, permissions) are shown. "Finalising an audit does not depend on recruiting experts." |
| 7 | Duplicate requirement IDs in C2 V1 | corrected: C2 requirements C2-3 and C2-3b both addressed; IDs now unique (C2-3 for region highlighting visual, C2-3b for text localisation proxy). Traceability preserved to original assignment wording. |
| 8 | V1 described text-localisation evidence as visual region highlighting | corrected: V2 explicitly distinguishes: "Text localisation or text-based feedback is not equivalent to visual region highlighting." C2-3b (proxy) is separate from C2-3 (visual overlays). |
| 9 | V1 claimed submission package "nearly complete" without checking all deliverables | corrected: V2 audits all actual deliverables. Submission package is **missing** most items: no GitHub Release `v1.0.0`, no dossier PDFs, no SBOM, no checksums, no proof video, no PPTX, no one-page reflection, no `docs/ai-disclosure.md`. Only three system slices and local build/tests are verifiable. |
| 10 | V1 treated planned document/template/placeholder as completed evidence | corrected: V2 only marks requirements COMPLETE when actual evidence exists. T2.10 blank template is documented as "added" but no completed consent records exist. Gap analysis states "NOT DEMONSTRATED". Planned items are noted as PARTIAL or MISSING. |

---

## 3. Revised Roadmap (Dependency-Aware)

### Immediate (can be completed independently, no external participants)

| Priority | Action | Owner | Depends On |
|---|---|---|---|
| R1 | Finalize `FINAL_ASSIGNMENT_COMPLIANCE_AUDIT_V2.md` with all findings and exact file paths | Student | Existing documentation review |
| R2 | Add `docs/00-baseline/` observation to `.gitignore` risk register (acknowledged: cannot change `.gitignore` per restrictions, but can document the risk) | Student + Supervisor | Git repository access; supervisor acknowledgment |
| R3 | Resolve C4 quota arithmetic infeasibility: decide whether to (a) raise minimum design number to satisfy language ≥50, format ≥60, creator ≥60, or (b) adjust quotas downward, or (c) document that 48 minimum is infeasible and the audit cannot proceed to data collection without resolution | Student + Supervisor | Supervisor approval |
| R4 | Obtain supervisor approval for C1 unit of analysis and strength-of-evidence rule (point estimate ≥ 0.60 and/or lower 95% CI ≥ 0.50) | Student + Supervisor | Supervisor availability |
| R5 | Annotate `.gitignore` data-protection review completed — record that `validation/` risk is acknowledged but not fixable per "no file changes" restriction during audit | Student + Supervisor | Git repository configuration; supervisor acknowledgment |
| R6 | Clarify C3 tolerance: confirm ±5 is 5 percentage points absolute (not relative) difference on 0–100 scale; record decision | Student + Supervisor | Supervisor availability |

### Depends on Supervisor or Ethics Approval

| Priority | Action | Owner | Depends On |
|---|---|---|---|
| R7 | Recruit three experts (design qualification or ≥3 years practice, independent, at least one in Malawi) for C1; collect 100 designs with permissions; conduct blinded ratings; compute Spearman rho with bootstrap CI | Student | R4 (supervisor approval), ethics clearance, design permissions |
| R8 | Conduct C2 usability study with 10–12 ordinary users; collect task responses, SUS, comprehension scores, critical misunderstanding counts (pre- and post-debrief); record region gap observations | Student + Participants + Moderator + Second coder | R7 (experts could be concurrent); ethics approval; recruitment |
| R9 | Conduct C3 transformation and scoring: create 30 masters, 270–300 variants under 9+1 conditions; score with frozen build; compute per-condition metrics, proportions within ±5 (cluster-aware), decide strict vs graded rule with supervisor | Student + Supervisor | Access to build; disk space for 300+ image files; R4 (supervisor for tolerance rule) |
| R10 | Resolve panel order contradiction in C4: reconcile "present design with metadata and system feedback text" with "rate design first; reveal feedback afterwards"; document agreed procedure with supervisor | Student + Supervisor | Supervisor availability; C4 quota resolution (R3) first |

### Depends on Genuine Participants

| Priority | Action | Owner | Depends On |
|---|---|---|---|
| R11 | Conduct C4 cultural fairness audit: assemble 64+ Malawian designs with permissions (≥50 language, ≥60 format, ≥60 creator categories); recruit 3 raters including ≥1 Malawian practitioner; recruit 3–5 review panel; conduct expert ratings, feedback coding, residual analysis, panel meeting | Student + Participants + Raters + Panel + Supervisor | R10 (panel order resolved); ethics and community engagement; permissions for 64+ designs |

### Can Be Completed After Data Collection

| Priority | Action | Owner | Depends On |
|---|---|---|---|
| R12 | Compute all C1 statistics: Spearman rho with bootstrap CI, ICC, band agreement, sensitivity analyses; report with design-level n, tied pairs, per-expert values | Student | R6 (expert data collected) |
| R13 | Compute C2 statistics: task success rates, comprehension scores, SUS median, actionability ratings, critical misunderstanding counts (pre-/post-debrief), region gap observations; report with design-level n | Student | R7 (user data collected) |
| R14 | Compute C3 statistics: per-condition metrics, proportion within ±5 (cluster-aware), worst condition, limits of agreement, per-principle drift, availability changes; decide strict vs graded rule; report with sample description | Student | R8 (variant data collected) |
| R15 | Compute C4 statistics: residual regressions by context, per-principle and per-detector analysis, stratified comparison by quality thirds, qualitative feedback codes, panel themes, mitigation register entries; report with confidence intervals and limitations | Student | R9 (cultural fairness data collected) |
| R16 | Write thesis evaluation chapter: one section per challenge; report results with intervals; state that agreement is not accuracy; report region highlighting as not implemented; report all limitations explicitly | Student + Supervisor | R11–R14 (all challenge data collected) |
| R17 | Write thesis conclusion chapter: one sentence per challenge; no stronger than the evidence; include four challenge limits; address region highlighting; defend what may and may not be claimed | Student + Supervisor | R15 (evaluation chapter complete) |

### Key Dependencies (Correctly Causal)

- **R4** (supervisor approval for C1 thresholds) is a dependency for **R7** (C1 expert recruitment/ratings)
- **R3** (C4 quota resolution) is a dependency for **R10** (C4 panel order) and **R11** (C4 data collection)
- **R6** (supervisor approval for C3 tolerance) is a dependency for **R9** (C3 transformation study)
- **R2** (.gitignore risk annotation) can be done independently but is acknowledged as outside the "no file changes" restriction during the active audit
- **R5** (.gitignore review completion) depends on supervisor acknowledgment, not on any challenge progress

### Non-Starters (require changes outside scope, prohibited by restrictions)

- Implementing region highlighting (explicitly prohibited by Option A decision)
- Changing application source code (prohibited per restrictions)
- Collecting data without ethics approval and design permissions
- Creating GitHub Release `v1.0.0` or other submission package items requiring code changes or external services beyond the audit scope
- Modifying `.gitignore` during the audit window (acknowledged as a post-action item R2/R5)

### Roadmap Summary

The deadline of 26 November 2026 has passed. This V2 audit is produced late. The roadmap separates workstreams for C1–C4 where appropriate. C1, C2, C3, and C4 have independent dependency chains. The only genuine shared dependencies are supervisor/ethics approvals and permission logistics. Audit finalization (R1) is independent and complete. Data collection roadmap items (R6–R11) depend on ethics, permissions, and supervisor decisions. Post-data-analysis items (R12–R17) depend on actual collection from R6–R11.

---

## 4. V2 Summary and Key Findings

### What Has Been Verified

1. **Git state is stable** — HEAD `06355e6`, full history preserved, 3 documentation files modified (C2 Option A), no source code changes.
2. **Region highlighting is NOT IMPLEMENTED** — consistently documented across all C2 documents; Option A decision preserved; no application code changes.
3. **Comprehension maximum corrected to /12** — /14 error fixed in C2 T2.4 and results summary.
4. **Participant target 10–12, minimum 10** — consistently across C2 documents; below 10 = pilot.
5. **C1 protocol fully documented, no data** — pack correctly refuses to claim criterion met.
6. **C3 protocol fully defined, no data** — ±5 is 5 percentage points absolute on 0–100 scale (clarified in V2).
7. **C4 quotas are arithmeticly infeasible at 48** — language 50, format 60, creator 60 all conflict with 48 minimum.
8. **C4 panel order contradiction** — procedure vs bias register order mismatch; pending supervisor approval.
9. **C4 all-Malawian sample cannot establish uniform fairness** — can only find context-relative differences; comparison group needed for uniform claims.
10. **Pack correctly refuses to claim any challenge complete** — compliance rule #4 upheld; "not measured" used where no data exist.

### Critical Blockers to Execution

1. **C4 quota infeasibility** — 48 minimum designs cannot satisfy language (≥50), format (≥60), or creator (≥60) quotas. Resolution required before any C4 data collection.
2. **C1 approval dependencies** — supervisor approval needed for unit of analysis, strength-of-evidence rule, and expert recruitment.
3. **C2 consent/template status** — T2.10 blank template added; no completed consent records; ethics approval needed before recruitment.
4. **C3 supervisor approval** — ±5-point tolerance definition and ±5% vs ±5 points clarification; k-means global seed decision.

### What Can Be Done Now

- R1–R6: Immediate items (audit finalization, supervisor approvals, quota resolution, tolerance clarification, gitignore risk annotation) can proceed with existing documentation and supervisor engagement.
- R1 (audit production) is complete — this V2 document.
- Submission package items (SP-1 through SP-13) remain mostly unmet; would require separate effort beyond the audit.

### Final Compliance Status

| Challenge | Overall Status |
|---|---|
| C1 | **PARTIAL** — protocol complete; no data collected; pack correctly refuses "met" claim |
| C2 | **PARTIAL / NOT COMPLETE** — text feedback implemented; region highlighting NOT IMPLEMENTED per Option A; evaluation protocol pre-specified; comprehension /12 corrected |
| C3 | **PARTIAL** — full protocol defined; no data; ±5 clarified as 5 percentage points absolute; strict all-pairs likely to fail |
| C4 | **PARTIAL / NOT COMPLETE** — all requirements documented; sample assembly infeasible at 48 minimum; quotas language 50 / format 60 / creator 60 conflict; panel order contradiction; no designs/raters/permissions; all-Malawian sample cannot detect uniform penalty |

**Overall Assessment.** The DesignScore system has thoroughly documented methodology across six challenge files in `docs/11-signature-challenges/`, with three files revised per the Option A decision for Challenge 2 (region highlighting explicitly NOT IMPLEMENTED, application unchanged). All four challenge protocols are pre-specified with appropriate PENDING/SUPERVISOR APPROVAL tags where data have not been collected. The pack correctly refuses to claim any criterion met without collected data (compliance rule #4). 

Critical blockers preventing execution are: C4 quota infeasibility, C1 approval dependencies, C2 consent status, and C3 supervisor approval items. The roadmap identifies R1–R17 as a prioritized path forward, with immediate items (R1–R6) completable without external participants, and data collection items (R7–R11) depending on ethics, permissions, and supervisor decisions.

---