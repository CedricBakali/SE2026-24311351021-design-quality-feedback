# Challenge Execution Plan

**Project:** An AI-Based Graphic Design Quality Assessment and Feedback System for Improving Digital Creative Skills in Malawi  
**System:** DesignScore  
**Assignment token:** CB21-G3PN-TG26  
**Document status:** PLAN — NOTHING EXECUTED  
**Parent document:** [Evaluation pack README](README.md)

---

## 1. Purpose

This plan converts the four challenge protocols into a sequence of work packages that can be approved, scheduled, resourced and checked. It records:

- what exists and what is blocked;
- who does what;
- what can run in parallel and what depends on other people;
- which evidence proves that each step happened;
- what must be true before a result may be reported.

No work package below is marked complete. The status column is the single place to update progress.

---

## 2. Readiness

| Challenge | Protocol ready | Instruments ready | Build ready | Blocking dependency | Status |
|---|---|---|---|---|---|
| 1 Expert agreement | Draft — review required | Partial — blank templates only; recruitment and analysis materials not ready | Application exists; study build/database not frozen or prepared | Supervisor approval, ethics/clearance decision, approved participant materials, three experts and 100 permitted designs | NOT STARTED |
| 2 Actionable feedback | Yes | Yes | Yes | 8–12 ordinary users, ethics approval, three test designs | NOT STARTED |
| 3 Resize consistency | Yes | Yes | Yes | Supervisor approval of the ±5-point convention; no participants | NOT STARTED |
| 4 Cultural fairness | Yes | Yes | Partly — the sample does not exist | 64 designs with permissions (minimum 48), expert raters, review panel, ethics approval | NOT STARTED |

**Build readiness note.** The application runs and produces combined scores. Challenge 2 cannot evaluate region highlighting because none exists; that gap is reported as a result, not worked around. No application change is authorised by this plan.

---

## 3. Work packages

| WP | Work package | Output | Owner | Duration | Depends on |
|---|---|---|---:|---:|---|
| WP0 | Approvals, ethics and data-protection check | Signed protocol approval; ethics decision; consent wording approved | Student + supervisor | 1–2 weeks | This pack |
| WP1 | Instrument build and dry run | Printed forms, CSV templates, isolated study database, folder structure | Student | 3 days | WP0 |
| WP2 | **Challenge 3** — masters, variants, scoring, analysis | 30 masters, 270–300 variants, differences table, condition summary, decision record | Student | 2 weeks | WP0, WP1 |
| WP3 | Expert recruitment and eligibility | Three confirmed experts (plus reserve), declarations, consent | Student | 2–3 weeks | WP0 |
| WP4 | Expert calibration pilot | Ten calibration ratings, minutes, final rubric wording | Experts + student | 3 days | WP3, WP1 |
| WP5 | **Challenge 1** — main ratings and scoring | 300 locked holistic overall ratings, 2,400 secondary principle ratings, 100 analyses, paired dataset and results | Experts + student | 3 weeks | WP4, approved materials, sample frozen |
| WP6 | **Challenge 2** — participant sessions | 8–12 session records, transcripts, questionnaires, SUS | Student + participants | 2 weeks | WP0, WP1, three test designs |
| WP7 | **Challenge 4** — sample assembly and permissions | 64 designs (minimum 48) with metadata and consent | Student | 3–4 weeks | WP0; start early |
| WP8 | **Challenge 4** — expert rating and audit scoring | Expert ratings, DesignScore export, residuals | Experts + student | 2 weeks | WP7, WP3 |
| WP9 | **Challenge 4** — review panel | Rubric ratings, panel record, themes, mitigation proposals | Panel + student | 1 week | WP8 |
| WP10 | Analysis and cross-challenge synthesis | Results tables for C1–C4, limitations, synthesis note | Student | 2 weeks | WP2, WP5, WP6, WP9 |
| WP11 | Thesis integration | Results and discussion text, tables and figures, wording review | Student + supervisor | 1–2 weeks | WP10 |
| WP12 | Archival and reproducibility check | Hashed raw data, analysis scripts or spreadsheets, README of the archive | Student | 2 days | WP11 |

**WP1 detail.** The dry run scores three designs end to end and confirms that the export query returns the expected columns, that `combined_meta` parses, and that the study database is separate from any real user data. A failure here invalidates every later step, so it is a gate.

---

## 4. Relative schedule

Weeks are planning-relative, not calendar dates. WP0 covers protocol preparation and approval decisions. The WP3 bar shows the earliest planned recruitment window only if the required approvals are documented by then; it is not an approval date or a claim that approval exists. Durations are planning estimates, not commitments.

| Week | WP0 | WP1 | WP2 | WP3 | WP4 | WP5 | WP6 | WP7 | WP8 | WP9 | WP10 | WP11 | WP12 |
|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| 0 | ██ | | | | | | | | | | | | |
| 1 | ██ | ██ | ██ | | | | | ██ | | | | | |
| 2 | | ██ | ██ | ██ | | | | ██ | | | | | |
| 3 | | | ██ | ██ | | | ██ | ██ | | | | | |
| 4 | | | | ██ | | | ██ | ██ | | | | | |
| 5 | | | | | ██ | | ██ | ██ | | | | | |
| 6 | | | | | | ██ | ██ | ██ | ██ | | | | |
| 7 | | | | | | ██ | | ██ | ██ | | | | |
| 8 | | | | | | ██ | | ██ | ██ | ██ | | | |
| 9 | | | | | | | | | | ██ | ██ | | |
| 10 | | | | | | | | | | | ██ | ██ | |
| 11 | | | | | | | | | | | ██ | ██ | ██ |
| 12 | | | | | | | | | | | | ██ | ██ |

Rules:

- WP3 recruitment may begin only after the required supervisor approval, participant-material approval and ethics/clearance decision are documented. The Week 2 start is an earliest planning window, not an approval date or a claim that approval exists. If any approval is delayed, shift recruitment and dependent work rather than beginning early. Candidate identification and desk preparation may proceed while approvals are pending, without contacting or recruiting experts.
- WP7 (Malawian sample and permissions) also starts early; obtaining written permission for 64 designs takes longer than scoring them.
- No analysis begins until the corresponding data collection is complete and the completeness check (Section 8) has passed.

---

## 5. Roles and responsibilities (RACI)

R = responsible, A = accountable, C = consulted, I = informed.

| Activity | Student | Supervisor | Experts | Participants | Review panel | Second coder |
|---|---|---|---|---|---|---|
| Protocol approval | R | A | I | — | I | — |
| Ethics and consent wording | R | A | C | — | C | — |
| Design permissions | R | A | — | — | C | — |
| Challenge 3 transformations and scoring | R/A | I | — | — | — | — |
| Expert recruitment | R | C | I | — | — | — |
| Calibration pilot | R | I | A | — | — | — |
| Challenge 1 ratings | R | I | A | — | — | — |
| Challenge 2 sessions | R/A | I | — | C | — | — |
| Challenge 2 transcription and coding | R | I | — | — | — | A (20%) |
| Challenge 4 sample | R/A | C | — | — | C | — |
| Challenge 4 expert rating | R | I | A | — | — | — |
| Challenge 4 panel | R | C | — | — | A | — |
| Analysis | R/A | C | I | — | I | C |
| Thesis wording | R | A | I | I | I | — |
| Archival | R/A | I | — | — | — | — |

“Accountable” means the person who must sign the record, not the person who does the work.

---

## 6. Resources

### 6.1 People

| Role | Number | Commitment | Notes |
|---|---:|---|---|
| Student researcher | 1 | Full time across the plan | Owns every record |
| Supervisor | 1 | 3–4 review meetings | Approves protocols, sample, wording and results |
| Design experts | 3 (+1 reserve) | About 8 hours each | Challenge 1, and Challenge 4 if willing |
| Ordinary users | 8–12 | 1 hour each | Challenge 2 |
| Review panel | 3–5 | 3 hours each, plus preparation | Challenge 4 |
| Moderator | 1 | About 12 hours | May be the student; must follow the script |
| Second coder | 1 | About 6 hours | Challenge 2 and Challenge 4 |

### 6.2 Materials and facilities

| Item | Quantity | Notes |
|---|---:|---|
| A4 colour prints of 110 designs for expert rating | 330 sheets | 100 main, 10 calibration, spares |
| Printed task booklets, information sheets and consent forms | Per participant | Challenge 2 |
| Quiet room | 1 | Challenge 2 sessions and the review panel |
| Laptop with the frozen build | 1 | All scoring; one device for consistency |
| Backup drive | 1 | Encrypted |
| Recording device | 1 | With consent only |

### 6.3 Software and data

| Item | Purpose | Constraint |
|---|---|---|
| Existing application and virtual environment | Scoring | No source changes during data collection |
| Isolated study database | Separates study data from real users | Must be verified in WP1 |
| Pillow | Transformations | Version recorded in the log |
| Spreadsheet or Python | Correlation, residuals, summaries | Analysis file retained with the data |
| SQLite read-only query | Export | No writes to production data |
| SHA-256 hashing tool | File integrity | Record for every master and variant |

### 6.4 Budget

No cost is estimated here, because a figure without a quotation would be invented. The table records what must be costed and approved.

| Item | Quantity | Unit cost | Total | Status |
|---|---:|---|---|---|
| Printing, colour, A4 | About 400 sheets | PENDING QUOTATION | PENDING | Not approved |
| Participant tokens of appreciation | 8–12 | PENDING QUOTATION | PENDING | Not approved |
| Expert honorarium or refreshment | 3–4 | PENDING QUOTATION | PENDING | Not approved |
| Transport for sample collection | PENDING | PENDING QUOTATION | PENDING | Not approved |
| Panel refreshment | 3–5 | PENDING QUOTATION | PENDING | Not approved |
| Storage media | 1 | PENDING QUOTATION | PENDING | Not approved |

---

## 7. Dependencies and critical path

### 7.1 Hard dependencies

| Dependency | Blocks | Why |
|---|---|---|
| Supervisor approval | Everything | Protocols, thresholds and consent wording are not authorised |
| Ethics or clearance decision | Any collection involving people | Cannot recruit or record before approval |
| Written design permissions | C1, C3, C4 scoring | Copyright and consent |
| Three confirmed experts | C1 pilot and ratings | The design requires three |
| Frozen sample | C1 scoring | Adding designs after ratings invalidates the comparison |
| Ratings locked | C1 scoring | Blinding requires ratings before outputs |
| Frozen build | All scoring | A moving build makes results unreproducible |
| Verified export procedure | All analyses | Wrong columns would propagate silently |

### 7.2 Critical path

```
Approval → ethics → expert recruitment → pilot → main ratings → export → analysis → writing
```

Challenge 3 sits outside this path and should be completed first, because it validates the export and transformation procedure at low cost and produces early evidence.

### 7.3 Lead times that usually slip

| Item | Typical lead time | Start |
|---|---|---|
| Expert confirmation | 2–3 weeks | After required approvals are documented |
| Design permissions (64 designs) | 3–4 weeks | Week 0 |
| Participant scheduling | 1–2 weeks | Week 1 |
| Panel scheduling | 1–2 weeks | Before WP8 ends |

### 7.4 Activities that need no external people

These can proceed while approvals and recruitment are in progress, provided ethics clearance covers them where a design's creator is involved:

| Activity | Why it is independent | Constraint |
|---|---|---|
| Instrument design and printing | No participants involved | Printing must be costed and approved |
| Transformation script and 270–300 variants | Pure image processing | Requires the 30 permitted masters |
| Export and analysis procedure dry run | Uses existing analyses | Must use the isolated database |
| Analysis templates and spreadsheets | Desk work | No real data until collection ends |
| Archival structure and hash manifest | Desk work | — |
| Writing the method sections of the thesis | Based on this pack | Must not describe results |

### 7.5 Activities that cannot proceed without other people

| Activity | Who is required | Cannot be replaced by |
|---|---|---|
| Challenge 1 pilot and ratings | Three independent experts | The student's own judgement |
| Challenge 2 sessions | 8–12 ordinary users and, ideally, an independent moderator | Inspection by the student |
| Challenge 2 second coding | An independent coder | The student re-reading their own codes |
| Challenge 4 expert ratings | Three raters, at least one practising in Malawi | The student's own scores |
| Challenge 4 panel | 3–5 reviewers from the sampled contexts | A literature review |
| Ethics approval | The approving body | Self-declaration |
| Supervisor sign-off on results | The supervisor | — |

---

## 8. Data management

### 8.1 Structure

```
validation/
  _admin/                 approvals, consent register, deviation logs
  challenge_1/            designs, ratings, exports, analysis
  challenge_2/            materials, sessions, transcripts, analysis
  challenge_3/            masters, variants, exports, analysis
  challenge_4/            designs, metadata, consent, panel, analysis
  _archive/               frozen copy with hashes at submission
```

The consent register in `_admin/` is the only file that links identifiers to names. It is not copied into the analysis folders.

### 8.2 Naming

`{study}_{design_id}__{condition or rater}.{ext}` — for example `C1_D014__E2.csv`, `C3_D014__J70.jpg`, `C2_P07__T4.md`.

### 8.3 Backup

- Two copies on separate media, one off the main device.
- A hash manifest for every master, variant and raw export.
- A backup before each analysis step, so that a mistake can be traced.

### 8.4 Retention

| Data | Retention | Then |
|---|---|---|
| Consent records | PENDING — approved period | Secure destruction |
| Identifiable recordings | Until transcription is verified, then deleted | Destruction |
| Transcripts with identifiers removed | Until submission plus the approved period | Archive or destroy |
| Raw scores and exports | Until submission plus the approved period | Archive |
| Derived analysis files | Same as raw scores | Archive |

### 8.5 Access

Only the student and supervisor access the raw data. The second coder receives anonymised extracts. Reviewers receive only the material for the designs they review.

---

## 9. Quality gates

| Gate | Question | Evidence required | Who signs |
|---|---|---|---|
| G0 Protocol approval | Are the method, thresholds and instruments approved? | Signed approval sheet | Supervisor |
| G1 Ethics and consent | Is collection authorised and is consent wording approved? | Ethics decision; approved forms | Supervisor |
| G2 Pilot | Have three experts completed the 10-design, overall-first calibration using the draft rubric, and has the supervisor approved any necessary wording changes before main ratings? This is a procedural gate, not evidence that the experts agree. | Pilot record, rubric version/change log, minutes and supervisor decision | Student + supervisor |
| G3 Data completeness | Are there exactly 100 eligible design-level pairs, each with a frozen-build result and one valid overall rating from each of the same three experts; are the separate principle ratings reconciled, missingness and duplicates logged, and source files hashed? | Completeness check, paired dataset, raw rating files, correction/exclusion log and hashes | Student |
| G4 Analysis reproducibility | Can a second person recompute the headline result from the raw files? | Recalculation by the supervisor or peer; script or spreadsheet | Supervisor |
| G5 Wording and claims | Does every claim match its evidence and its limitation? | Wording checklist; signed decision records | Supervisor |

No gate may be passed by assertion. Each requires a dated record.

### 9.1 Data completeness checks

| Dataset | Check |
|---|---|
| C1 ratings | 100 designs × 3 distinct experts; one locked holistic overall rating per expert-design before Stage B; one separate set of eight principle ratings per expert-design; no duplicate expert-design pair |
| C1 analyses | 100 rows; every design has one frozen-build analysis; `combined_meta` parsed |
| C2 sessions | 8–12 records; consent for each; questionnaire and SUS for each |
| C3 variants | 9 (or 10) per master; hash matches; no missing upload |
| C4 sample | ≥ 48 designs; ≥ 6 per context; permission for each |
| C4 ratings | Three raters per design or a documented missingness rule |
| All | Environment record for every scoring batch |

---

## 10. Risk register for execution

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|---|
| R1 | Experts withdraw or are unavailable | Medium | High | Recruit a reserve; confirm dates in writing; keep the pilot short | Student |
| R2 | Ethics approval delayed | Medium | High | Submit early; prepare instruments while waiting; do not collect before approval | Student |
| R3 | Design permissions refused | Medium | Medium | Build a reserve list; approach multiple sources; never use unlicensed work | Student |
| R4 | Participants do not attend | Medium | Medium | Over-recruit by two; offer flexible times; confirm the day before | Student |
| R5 | Build changes during collection | Low | High | Freeze the build; record the commit; no edits until data collection ends | Student |
| R6 | Data loss or corruption | Low | High | Two backups; hash manifest; verify before analysis | Student |
| R7 | Expert fatigue lowers rating quality | Medium | Medium | Four sessions of 90 minutes; breaks; comment field to detect drift | Student |
| R8 | Results contradict the project's claims | Medium | Medium | Report honestly; the protocol exists to find this out; no threshold shopping | Student + supervisor |
| R9 | Small sample weakens conclusions | High | Medium | State limits; report intervals; avoid population claims | Student |
| R10 | Cultural audit interpreted as ranking communities | Low | High | Framing rules; panel review of wording; aggregate reporting | Student |
| R11 | Sensitive content in a sampled design | Medium | Medium | Metadata flags; permission; aggregate description; right of reply | Student |
| R12 | Analysis cannot be reproduced | Low | High | Keep raw files, scripts and seeds; supervisor recalculation at G4 | Student |

---

## 11. Evidence register

Each row names the artefact that proves the step happened. A step without an artefact did not happen.

| WP | Evidence | Location |
|---|---|---|
| WP0 | Signed approval sheet; ethics decision; approved consent forms | `validation/_admin/approvals/` |
| WP1 | Dry-run log; export sample; folder manifest | `validation/_admin/setup/` |
| WP2 | Masters, variants, hashes, run log, differences table, decision record | `validation/challenge_3/` |
| WP3 | Eligibility register; independence declarations; consent | `validation/_admin/experts/` |
| WP4 | Pilot sheets; minutes; final rubric version | `validation/challenge_1/pilot/` |
| WP5 | 300 rating sheets (scanned); rating CSVs; analyses export; paired dataset; results | `validation/challenge_1/` |
| WP6 | Consent; session notes; recordings or transcripts; questionnaires; SUS; codebook | `validation/challenge_2/` |
| WP7 | Sample register; permission records; masters | `validation/challenge_4/` |
| WP8 | Expert ratings; analyses export; residuals | `validation/challenge_4/` |
| WP9 | Rubric sheets; panel record; thematic coding; mitigation proposals | `validation/challenge_4/panel/` |
| WP10 | Results tables; analysis files; synthesis note | `validation/analysis/` |
| WP11 | Thesis sections; tables and figures; wording checklist | Thesis and `validation/analysis/` |
| WP12 | Hash manifest; archive README; reproducibility check | `validation/_archive/` |

---

## 12. Status tracker

Update this table as work proceeds. Do not mark a row complete without its evidence.

| WP | Status | Start | End | Evidence link | Notes |
|---|---|---|---|---|---|
| WP0 Approvals | NOT STARTED | | | | |
| WP1 Instruments | NOT STARTED | | | | |
| WP2 Challenge 3 | NOT STARTED | | | | |
| WP3 Expert recruitment | NOT STARTED | | | | |
| WP4 Pilot | NOT STARTED | | | | |
| WP5 Challenge 1 | NOT STARTED | | | | |
| WP6 Challenge 2 | NOT STARTED | | | | |
| WP7 Challenge 4 sample | NOT STARTED | | | | |
| WP8 Challenge 4 audit | NOT STARTED | | | | |
| WP9 Panel | NOT STARTED | | | | |
| WP10 Analysis | NOT STARTED | | | | |
| WP11 Reporting | NOT STARTED | | | | |
| WP12 Archive | NOT STARTED | | | | |

### 12.1 Milestones

| Milestone | Definition of done | Date | Signed |
|---|---|---|---|
| M0 Approved to collect | G0 and G1 passed | PENDING | PENDING |
| M1 First challenge complete | C3 decision record signed | PENDING | PENDING |
| M2 Expert data complete | 300 overall ratings and 2,400 secondary principle ratings locked; 100 paired analysis rows reconciled and hashed | PENDING | PENDING |
| M3 User data complete | 8+ sessions and questionnaires filed | PENDING | PENDING |
| M4 Fairness data complete | Sample, ratings, panel record filed | PENDING | PENDING |
| M5 Results agreed | G4 passed; headline numbers checked | PENDING | PENDING |
| M6 Thesis ready | G5 passed; wording matches evidence | PENDING | PENDING |

---

## 13. Go/no-go criteria

### 13.1 Per challenge

| Challenge | Go to collection when | No-go / report as not measured when |
|---|---|---|
| 1 | Supervisor-approved protocol and rating forms; documented participant-material approval and ethics/clearance decision; 100 permitted designs plus reserves frozen in mutually exclusive groups (70 Malawian-context, 30 international-context designs that do not qualify as Malawian-context); three eligible independent experts confirmed; overall-first workflow and analysis plan prepared; isolated database and build-freeze procedure verified | Any approval or required participant material is missing; fewer than 100 eligible permitted designs can be frozen; fewer than three eligible experts; overall scores cannot be locked before principle prompts; scoring/data procedures are not reproducible |
| 2 | 8+ participants scheduled, consent approved, three test designs ready | Fewer than 8 completed sessions; no consent; no test designs |
| 3 | 30 masters ready, build frozen, export verified | Fewer than 20 usable masters; build changing |
| 4 | 48+ designs permitted, three raters, panel confirmed | Fewer than 48 designs; panel cannot be convened; permissions incomplete |

### 13.2 C1 completion and statistical decisions (separate gates)

- **Study completion:** 100 unique designs, each with one stored combined score and one valid Stage A overall rating from each of the same three experts (100 paired design observations and 300 holistic ratings). The 2,400 Stage B principle ratings are secondary. If fewer than 100 complete pairs remain, report the actual n and that the planned study is incomplete; do not impute values or describe the 100-design study as complete.
- **Observed statistical target:** the primary expert-mean-versus-combined-score Spearman estimate is at least 0.60. A point estimate below 0.60 does not meet the assignment target, irrespective of statistical significance against zero.
- **Uncertainty:** report the design-level bootstrap 95% confidence interval. If its lower limit is below 0.60, the claim that the population association is at least 0.60 remains inconclusive, even if the sample estimate meets the point target.
- **Reference reliability:** report ICC(2,1) and ICC(2,3) with intervals. The proposed average-measure criterion, pending supervisor/statistical approval, is ICC(2,3) ≥ 0.75 with lower 95% bound ≥ 0.50. The 0.50 lower bound is permissive and does not establish good reliability. Failure means the expert mean is not accepted as a sufficiently stable reference.
- **Interpretation:** completion, the correlation target and inter-rater reliability are distinct outcomes. Passing one does not imply passing the others or scientifically validating DesignScore.

### 13.3 Stopping rules

Stop and consult the supervisor if:

- a participant or expert withdraws consent after data collection;
- a design's permission is disputed;
- the build must change mid-collection;
- a data-loss event affects raw records;
- a result would identify an individual or a small organisation;
- the analysis would require a claim the evidence cannot support.

---

## 14. Reporting the results in the thesis

Chapter numbering follows the current thesis. The evaluation chapter reports the challenge results; the conclusion chapter reports what may and may not be claimed.

| Result | Where it belongs | Wording rule |
|---|---|---|
| Challenge 3 outcome | Evaluation chapter, before the participant studies | State the proportion within ±5, the worst condition, and the sample |
| Challenge 2 outcome | Evaluation chapter, usability section | Separate comprehension from preference; report failures as design findings |
| Challenge 1 outcome | Evaluation chapter, agreement section | Report rho with interval; state that agreement is not accuracy |
| Challenge 4 outcome | Evaluation chapter, fairness section | Report residuals by context; never rank communities |
| Synthesis | Discussion and conclusion | One sentence per challenge; no stronger than the evidence |
| Limitations | Conclusion | Include the four challenge limits explicitly |

### 14.1 Wording checklist

Before submission, check every challenge sentence against this list:

- [ ] Does it say whether the activity was implemented, tested or only proposed?
- [ ] Does it give the sample size when it gives a result?
- [ ] Does it avoid "validated", "accurate" and "fair" unless the specific evidence supports those words?
- [ ] Does it report the interval or distribution, not only a point estimate?
- [ ] Does it state the environment and build?
- [ ] Does it acknowledge what the method cannot show?
- [ ] Is any PENDING placeholder removed or clearly marked as pending?

---

## 15. Approval and sign-off

This plan is not authorised until the following are signed.

| Field | Entry |
|---|---|
| Student name | PENDING |
| Student signature and date | PENDING |
| Supervisor name | PENDING |
| Supervisor signature and date | PENDING |
| Protocols approved (C1 / C2 / C3 / C4) | PENDING |
| Ethics or clearance reference | PENDING |
| Data-protection review completed | PENDING |
| Retention period approved | PENDING |

---

## 16. References

International Organization for Standardization. (2018). *ISO 9241-11:2018 Ergonomics of human-system interaction — Part 11: Usability: Definitions and concepts*.

Project Management Institute. (2021). *A guide to the project management body of knowledge (PMBOK guide)* (7th ed.). PMI.

Sommerville, I. (2015). *Software engineering* (10th ed.). Pearson.

---

**Status: PLAN — NOTHING EXECUTED. PENDING APPROVAL.**
