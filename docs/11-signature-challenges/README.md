# DesignScore Signature Challenges — Evaluation Pack

**Project:** An AI-Based Graphic Design Quality Assessment and Feedback System for Improving Digital Creative Skills in Malawi  
**System:** DesignScore (Flask web application)  
**Assignment token:** CB21-G3PN-TG26  
**Pack status:** PROPOSED METHODOLOGY — NO CHALLENGE RESULTS COLLECTED  
**Last updated:** 1 December 2026

---

## 1. Purpose of this pack

This directory contains the methodology, procedures, instruments and analysis templates needed to execute the four Signature Challenges required by the assignment:

| # | Signature Challenge | Assignment target | Document |
|---|---|---|---|
| 1 | Expert agreement and scoring trustworthiness | Sample point-estimate target (assignment target): Spearman rho ≥ 0.60 between the combined score and the mean of three experts' holistic overall ratings across 100 purposively selected designs (70 Malawian-context, 30 international-context designs that do not qualify as Malawian-context); report a 95% CI and inter-rater reliability. Record licence separately from origin/context. | [Challenge 1](CHALLENGE_1_EXPERT_AGREEMENT.md) |
| 2 | Actionable and understandable feedback | Specific feedback for contrast, alignment, typography and hierarchy, with relevant image regions highlighted; usable by ordinary users | [Challenge 2](CHALLENGE_2_ACTIONABLE_FEEDBACK.md) |
| 3 | Resize and recompression consistency | Assessed score within ±5 points of the original after resizing or recompression | [Challenge 3](CHALLENGE_3_RESIZE_CONSISTENCY.md) |
| 4 | Malawian cultural fairness | Audit of Malawian designs for systematic penalties, or documented mitigation | [Challenge 4](CHALLENGE_4_MALAWIAN_CULTURAL_FAIRNESS.md) |

The pack is written so that each challenge can be carried out by the student with a supervisor's approval, using the system that already exists. It deliberately contains **no results**. Every table that would hold evidence is either blank or marked `PENDING`.

Execution scheduling, dependencies, roles and resources are in the [Challenge Execution Plan](CHALLENGE_EXECUTION_PLAN.md).

---

## 2. The evidence rule

Every statement in this pack is classified using the following terms. The terms are used consistently in all five documents.

| Term | Meaning |
|---|---|
| **IMPLEMENTED** | Verified in the current repository source or templates. |
| **REQUIRED** | Stated by the assignment brief. |
| **PROPOSED** | A method, instrument or enhancement designed here but not yet carried out. |
| **TESTED** | Exercised by a recorded automated test or a completed evaluation. TESTED never means "validated against human judgement". |
| **PENDING** | Evidence has not been collected. |
| **NOT MEASURED** | No measurement exists, so no claim of pass or fail is possible. |

Rules that apply to all four challenges:

1. A feature that exists in the code is not evidence that a challenge target has been met.
2. A passing automated test is evidence of specified software behaviour, not of scientific validity, expert agreement, fairness or user comprehension.
3. No participant, expert, rating, response, finding, signature or approval may be invented or estimated.
4. A challenge is reported as **met** only when its own acceptance criterion has been calculated from collected data and recorded in this pack.
5. Where the assignment's wording is ambiguous, the interpretation is stated explicitly and marked **PENDING SUPERVISOR APPROVAL** rather than resolved silently.

---

## 3. Position at the start of execution

The following table separates what the system does today from what the challenges still require. It is the authoritative summary for the pack; each challenge document expands the relevant row.

| Area | IMPLEMENTED today (verified) | REQUIRED by the assignment | Evidence status |
|---|---|---|---|
| Scoring | Eight rule-based principle scores (Contrast, Color Harmony, White Space, Alignment, Typography, Readability, Layout, Visual Hierarchy); overall score is their arithmetic mean; fixed A–E grade bands | Comparison of DesignScore with expert judgement | NOT MEASURED |
| AI components | Pretrained CLIP inference (0–100, one antonym pair); pretrained NIMA AVA/VGG-16 inference (native 0–10); neither model is trained or fine-tuned in this project | Not separately required | NOT MEASURED for agreement |
| Combination | One combined 0–100 score from default weights 0.50 CV / 0.25 CLIP / 0.25 NIMA, normalised; unavailable components removed and remaining weights renormalised; `None` when nothing is available | Trustworthy single score | NOT MEASURED |
| Feedback | Plain-language labels for the eight principles; strengths at ≥ 75, weaknesses at < 60; up to three improvements ordered weakest-first; one headline improvement; four-category suitability text; full report and PDF | Specific contrast, alignment, typography and hierarchy feedback **with highlighted regions** | Text feedback IMPLEMENTED; region highlighting NOT IMPLEMENTED; comprehension NOT MEASURED |
| Preprocessing | RGB conversion; longest side capped at 1000 px before analysis; original upload never modified | Stability under resize and recompression | NOT MEASURED |
| Validation tooling | `scripts/validate_clip.py` computes Spearman and Pearson with a bootstrap confidence interval from a **user-supplied** ratings CSV; exits with an explanation when no ratings exist | Expert agreement study | Scaffold IMPLEMENTED; no ratings dataset exists |
| Documentation | Historical preserved output: 286 passed in 324.44 seconds; exit code not preserved. Latest full output lists all 295 tests as passed and contains the final 295-pass summary; launching-shell exit code 0. A post-summary cleanup exception was not a test failure. Claims of 218.85/258.04/222.95/322.55 seconds are unpreserved and not reported as verified. | Evidence of the four challenge properties | Software-test evidence limited; challenge properties NOT MEASURED |

Consequences that shape the methodology:

- **The combined score is the unit of comparison in Challenges 1 and 3.** It is the number an ordinary user acts on. Component and principle scores are reported alongside it for diagnosis, not substituted for it.
- **`validate_clip.py` alone cannot execute Challenge 1.** It groups all supplied ratings by image key, averages them without enforcing distinct experts or duplicate control, and compares that mean only with stored CLIP (`analyses.ai_score`). It does not compare the combined score, calculate ICC, or establish the C1 primary analysis. A verified 100-design paired dataset and separate, reproducible calculation workflow are required.
- **Region highlighting does not exist.** Challenge 2 therefore evaluates the feedback that exists, and treats region highlighting as a separate, proposed enhancement that must not be described as implemented.
- **Preprocessing caps images at 1000 px**, which means some resizes are absorbed before analysis. Challenge 3 selects originals so that the effect is observable.
- **No Malawian design sample exists.** Challenge 4 must assemble one with permission; publicly displayed posters remain copyrighted.

---

## 4. Files in this pack

| File | Contents |
|---|---|
| [`README.md`](README.md) | This overview, evidence rule, status, conventions, dependencies. |
| [`CHALLENGE_1_EXPERT_AGREEMENT.md`](CHALLENGE_1_EXPERT_AGREEMENT.md) | Expert panel protocol, 100-design sampling plan, blinding, rating rubric, Spearman procedure explained from first principles, analysis and decision rules, threats to validity, templates T1.1–T1.10. |
| [`CHALLENGE_2_ACTIONABLE_FEEDBACK.md`](CHALLENGE_2_ACTIONABLE_FEEDBACK.md) | Usability and comprehension study for ordinary users, task booklet, observation sheet, questionnaire, SUS, coding frame, analysis, region-highlighting gap, templates T2.1–T2.9. |
| [`CHALLENGE_3_RESIZE_CONSISTENCY.md`](CHALLENGE_3_RESIZE_CONSISTENCY.md) | Original selection, nine transformation conditions, generation procedure, scoring export, difference metrics, Bland–Altman reporting, diagnosis guide, templates T3.1–T3.8. |
| [`CHALLENGE_4_MALAWIAN_CULTURAL_FAIRNESS.md`](CHALLENGE_4_MALAWIAN_CULTURAL_FAIRNESS.md) | Context-based sampling across regions, languages and purposes, cultural-relevance rubric, residual audit, review panel, bias register, mitigation register, templates T4.1–T4.9. |
| [`CHALLENGE_EXECUTION_PLAN.md`](CHALLENGE_EXECUTION_PLAN.md) | Work packages, sequence, RACI, resources, risk register, evidence register, quality gates, reporting rules. |

---

## 5. Shared conventions

### 5.1 Identifiers

| Prefix | Meaning | Example |
|---|---|---|
| `D###` | A design in a study sample | `D014` |
| `E#` | An expert rater | `E2` |
| `P##` | An ordinary-user participant | `P07` |
| `R#` | A review-panel member | `R3` |
| `A#####` | A stored `analyses.id` in the application database | `A105` |
| `T#.#` | A template in a challenge document | `T1.4` |
| `WP#` | A work package in the execution plan | `WP3` |
| `C#-F##` | A finding in a results register | `C4-F02` |

Identifiers are assigned at data collection and never reused. Names are stored only in the consent register, separately from the analysis files.

### 5.2 Recorded environment

Every data-collection session must record the following, because scores depend on them:

| Item | How to record |
|---|---|
| Application version | Git commit hash of the working tree used for scoring (`git rev-parse HEAD`), plus a note if the tree was dirty |
| Model availability | `analyses.combined_meta` for each analysis records which components contributed |
| Weights present | Filenames and sizes of the CLIP and NIMA weight files; do not commit them |
| Runtime | Python version, package versions from the active virtual environment |
| Machine | Operating system, processor, memory |
| Date and time | Start and end of each session |
| Configuration | Any `DESIGNSCORE_W_*` environment overrides (none by default) |

### 5.3 Data files and naming

```
validation/
  challenge_1/
    designs/            D001.png ... D100.png
    ratings/            ratings_E1.csv, ratings_E2.csv, ratings_E3.csv (100 expert-design rows each)
    exports/            designscore_export.csv, paired_dataset.csv
    analysis/           results.md, results.csv
  challenge_2/
    designs/            test designs T2-D1 ... T2-D3
    sessions/           P01/ ... P12/
    transcripts/        P01.md ...
  challenge_3/
    masters/            D001_master.png ...
    variants/           D001__R50.png, D001__J70.jpg ...
    exports/            designscore_export.csv, differences.csv
  challenge_4/
    designs/            M001.png ...
    metadata/           sample_register.csv, consent/
    exports/            designscore_export.csv, residuals.csv
```

File names use ASCII characters, no spaces, and the design identifier first. Every raw export is retained unedited; derived tables are written to separate files so that any calculation can be recomputed.

### 5.4 Versioning and immutability

- Freeze the application build before scoring begins and record the commit hash.
- Never re-run an analysis and overwrite an earlier export; append a new export with the date.
- Never edit a rating sheet after submission. Corrections go in a dated correction log with the original value retained.
- Any deviation from a protocol is recorded in that challenge's deviation log and summarised in the thesis.

### 5.5 Language and style

Documents use British spelling in prose (colour, organisation), except where an identifier or a quoted interface label uses another spelling — for example the application's principle label **Color Harmony**. Quotations from the interface keep their exact wording.

---

## 6. Execution order and dependencies

The four challenges are not equally expensive. Challenge 3 is internal and can start as soon as the build is frozen. Challenges 1, 2 and 4 require other people, ethics approval and lead time.

```
WP0  Approvals and ethics  ──┬── WP3  Expert recruitment ── WP4 pilot ── WP5 main ratings ─┐
                             │                                                            │
                             ├── WP2  Challenge 3 (internal, no participants) ─────────────┤
                             │                                                            ├── WP10 Analysis
                             ├── WP6  Challenge 2 (ordinary users) ────────────────────────┤
                             │                                                            │
                             └── WP7  Challenge 4 sample ── WP8 audit ── WP9 panel ─────────┘
                                                                                          │
                                                                            WP11 Reporting ┴ WP12 Archive
```

| Order | Work | Why this order |
|---|---|---|
| 1 | WP0 approvals, consent wording, data-protection check | Nothing involving people may start before approval. |
| 2 | WP2 Challenge 3 | Needs no participants; produces early, low-risk evidence and validates the export procedure used by the other challenges. |
| 3 | WP3 expert recruitment, after documented approvals | Longest lead time; candidate identification and desk preparation may happen early, but do not contact/recruit experts, seek consent or collect data until supervisor approval, participant-material approval and the ethics/clearance decision are documented. |
| 4 | WP6 Challenge 2 | Scheduling around participants; independent of expert availability. |
| 5 | WP4–WP5 Challenge 1 | Requires the frozen build and confirmed experts. |
| 6 | WP7–WP9 Challenge 4 | Reuses the design sample, expert raters and export procedure. |
| 7 | WP10–WP12 | Analysis, writing and archival after all raw data exist. |

**Critical path:** documented supervisor and participant-material approvals plus ethics/clearance decision → expert recruitment → Challenge 1 calibration and ratings → analysis. Desk preparation can proceed while approvals are pending; expert contact, recruitment, consent and data collection may not start before all required decisions are documented.

**Independent of other people:** Challenge 3, all instrument preparation, the SQL export procedure, the analysis templates and the archival check.

**Requires external people:** Challenge 1 (three experts), Challenge 2 (eight to twelve ordinary users, one moderator, one second coder), Challenge 4 (three raters and a review panel).

---

## 7. Resources required

| Resource | Quantity | Used by | Notes |
|---|---|---|---|
| Design experts | 3 minimum | C1, C4 | Documented design qualification or at least three years of practice; independent of the student |
| Ordinary users | 8–12 | C2 | Little or no formal design training |
| Cultural review panel | 3–5 | C4 | Designer, communications practitioner, community representative, language reviewer |
| Moderator | 1 | C2 | May be the student; must read the script verbatim |
| Second coder | 1 | C2, C4 | Independent coding of a 20% sample |
| Supervisor | 1 | All | Approves protocols, samples and wording |
| Design corpus | 100 (C1), 30 (C3), 64 (C4; minimum 48) | All | Permission required for every design |
| Time | Approximately 9–12 weeks | All | See the execution plan for work-package durations |
| Storage | About 2–3 GB | All | Masters, variants, exports, recordings; encrypted and backed up |

Costs are not estimated here. Any printing, transport, refreshment or token-of-appreciation cost must be quoted and approved; inventing a budget figure would misrepresent the plan.

---

## 8. Ethics and data protection

All four challenges involve people or their creative work. Before any collection:

1. Obtain supervisor approval for each protocol and instrument in this pack.
2. Confirm whether institutional or National Commission for Science and Technology clearance is required for the planned data collection, and obtain it if so.
3. Use written, informed consent for every expert, participant and design contributor. Consent forms are templates in each challenge document and must not be signed until approved.
4. Separate identity records from analysis records. Analysis files use identifiers only.
5. Collect no more personal data than the challenge needs. Challenge 2 does not need names in transcripts; Challenge 4 does not need the identity of people shown in designs unless permission is given.
6. State the limits of the system in the participant information: DesignScore gives software-generated guidance, not professional certification, and its AI components are not scientifically validated.
7. Store data on an access-controlled device, back it up, and record a retention and deletion date.
8. Where the Malawi Data Protection Act, 2024 applies, record the lawful basis, purpose limitation, retention and subject-rights arrangements in the data-management section of the execution plan. This pack makes no legal determination.

---

## 9. How the results will be reported

| Challenge | Primary result | Reported in |
|---|---|---|
| 1 | Spearman rho between the expert mean rating and the combined score, with a 95% confidence interval, n, and sensitivity analyses | Results chapter; replaces the "not demonstrated" entry in the [gap analysis](../00-baseline/SIGNATURE_CHALLENGE_GAP_ANALYSIS.md) only when real data exist |
| 2 | Task success, comprehension accuracy, actionability ratings and SUS, plus themes from think-aloud data | Results chapter and discussion; region highlighting reported as not implemented unless it is later built and tested |
| 3 | Signed and absolute differences per transformation, proportion within ±5 points, limits of agreement | Results chapter; supports or refutes the stability claim |
| 4 | Residual differences by context with confidence intervals, qualitative review themes, mitigation register | Results chapter and limitations; no community is ranked as inferior |

Wording discipline for the thesis:

- Write "the criterion was met" only with the computed value beside it.
- Write "not measured" where no data exist. Do not write "partially validated".
- Do not describe a proposed enhancement as a feature of the system.
- Do not convert a correlation into an accuracy claim. Spearman agreement measures rank ordering, not correctness.
- Report adverse results. A correlation below 0.6 is a finding, not a failure to be hidden or re-run until it improves.

---

## 10. Related documents

| Document | Why it matters here |
|---|---|
| [Signature Challenge gap analysis](../00-baseline/SIGNATURE_CHALLENGE_GAP_ANALYSIS.md) | Baseline statement that none of the four properties is demonstrated. |
| [Baseline metrics](../00-baseline/BASELINE_METRICS.md) | Recorded test counts and system measurements. |
| [System inventory](../00-baseline/SYSTEM_INVENTORY.md) | Verified description of modules and routes. |
| [Software requirements specification](../02-requirements/SOFTWARE_REQUIREMENTS_SPECIFICATION.md) | FR-015 to FR-022 define the behaviour evaluated in Challenge 2. |
| [Software test plan](../04-testing/SOFTWARE_TEST_PLAN.md) | Existing software-testing evidence, distinct from challenge evidence. |
| [User acceptance test template](../04-testing/USER_ACCEPTANCE_TEST_TEMPLATE.md) | Related participant instrument; Challenge 2 extends it with comprehension measurement. |
| [Final documentation audit](../FINAL_DOCUMENTATION_COMPLETENESS_AUDIT.md) | Tracks the same pending evidence at project level. |
| [Validation scaffold](../../scripts/validate_clip.py) | Existing correlation tool; its capabilities and limits are stated in Challenge 1. |

---

## 11. Pack status summary

| Challenge | Protocol | Instruments | Data collected | Analysis | Verdict available |
|---|---|---|---|---|---|
| 1 Expert agreement | Draft — requires supervisor/statistical review | Blank templates only; approval and additional materials pending | PENDING | PENDING | No |
| 2 Actionable feedback | Complete | Complete | PENDING | PENDING | No |
| 3 Resize consistency | Complete | Complete | PENDING | PENDING | No |
| 4 Cultural fairness | Complete | Complete | PENDING | PENDING | No |

**No challenge in this pack is complete. Challenge 1 is not execution-ready:** its protocol and blank templates require supervisor review, ethics/clearance determination, and preparation of the missing recruitment, consent, design-sample, rating and analysis materials listed in its methodology. Do not recruit experts or report results until those prerequisites are met.

| Version | Date | Change | Author |
|---|---|---|---|
| 0.1 | 2026-12-01 | Initial methodology pack created; no results collected | PENDING — STUDENT CONFIRMATION |
