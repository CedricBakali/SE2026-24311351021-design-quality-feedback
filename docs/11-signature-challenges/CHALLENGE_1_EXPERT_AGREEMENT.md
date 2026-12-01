# Challenge 1 — Expert Agreement and Scoring Trustworthiness

**Project:** An AI-Based Graphic Design Quality Assessment and Feedback System for Improving Digital Creative Skills in Malawi  
**System:** DesignScore  
**Assignment token:** CB21-G3PN-TG26  
**Document status:** PROPOSED METHODOLOGY — NO EXPERT, RATING OR RESULT EXISTS  
**Parent document:** [Evaluation pack README](README.md)

---

## 1. Status and evidence rule

**Current position: NOT MEASURED.**

The application produces a combined 0–100 score. No expert has rated any design for this project, no expert identity is known, and no correlation has been calculated. This document does not contain a correlation value, a target that has been met, or a claim that DesignScore agrees with professional judgement.

| Element | Status |
|---|---|
| Combined scoring pipeline | IMPLEMENTED and covered by software tests |
| Expert panel | NOT RECRUITED |
| 100-design sample | NOT ASSEMBLED |
| Ratings | NOT COLLECTED |
| Spearman correlation | NOT CALCULATED |
| Agreement claim | NONE |

A Spearman coefficient produced from fabricated or simulated ratings would be worthless and is prohibited. If the study cannot be completed, the thesis reports the criterion as not measured and states why.

---

## 2. Definitions and decision summary

| Term | Definition used in this protocol |
|---|---|
| Expert | A person with a design qualification or at least three years of documented graphic-design practice, independent of the student, who assesses designs under this protocol |
| Design | One static, two-dimensional graphic artwork supplied as a single image file |
| Expert rating | The expert's holistic overall-quality judgement, recorded before any eight-principle prompts are shown; 0–100 and not calculated from the principles |
| DesignScore result | The stored `combined_score` for that design, 0–100, produced by the frozen build |
| Agreement | Monotonic association between expert ratings and DesignScore results, measured by Spearman's rank correlation coefficient (rho) |
| Target | rho ≥ 0.60 on the primary analysis |
| Unit of analysis | One design; the mean of its three independent overall ratings is paired with its one stored `combined_score` |
| Primary analysis | Spearman rho between the expert mean and combined score, with 95% confidence interval; target sample n = 100 designs |
| Inter-rater reliability | ICC(2,1) and ICC(2,3), absolute-agreement model, with 95% confidence intervals |
| Secondary analyses | Per-expert rho; expert mean versus CV overall, CLIP and NIMA separately; sensitivity analyses |

The assignment's **point-estimate target remains rho ≥ 0.60**. Report the estimate and 95% confidence interval. A point estimate at or above 0.60 is an observed sample result, not proof that the population association is at least 0.60. Inferential support for that stronger statement requires the lower bound of the 95% interval to be at least 0.60. Do not lower the target if that condition is not met.

Keep study completion separate from statistical success:

- **Study complete:** 100 unique included designs each have one valid frozen-build system result and one overall rating from each of the same three experts (100 design-level pairs; 300 expert-design rating records). Any shortfall is reported; missing values are not imputed to make the sample appear complete.
- **Observed target reached:** the sample estimate is rho ≥ 0.60. The confidence interval must accompany it; if its lower bound is below 0.60, evidence that the underlying association reaches the target remains inconclusive.
- **Proposed inter-rater reliability criterion, pending supervisor/statistical approval:** ICC(2,3) point estimate ≥ 0.75 and lower 95% confidence bound ≥ 0.50. Report ICC(2,1) as well. If the criterion is not met, do not treat the panel mean as a sufficiently stable reference. These are planned decision rules, not results.
- **No scientific-validation claim:** even if the above criteria are met, this purposive one-sample agreement study does not scientifically validate DesignScore or establish accuracy, calibration, causation or generalisability.

The unit of analysis is the design, not the expert. Treating 300 expert-design records as 300 independent pairs would overstate precision.

---

## 3. What the system implements today

This section is verified against the repository and is included so that the protocol compares the right numbers.

### 3.1 The two kinds of score

| Score | Range | How it is produced | Shown to |
|---|---|---|---|
| Principle scores (8) | 0–100 each | Deterministic rules: WCAG contrast ratio; colour-wheel harmony; edge-density white space and quadrant balance; alignment edge profiles; MSER text-height tiers; readability as a weighted blend; rule-of-thirds layout balance; focal-dominance hierarchy | Ordinary user in the detailed assessment; administrator with technical detail |
| CV overall | 0–100 | Arithmetic mean of the eight principle scores, rounded | Administrator technical view |
| CLIP estimate | 0–100 | Pretrained CLIP, one antonym prompt pair ("a high quality, well designed graphic poster" versus "a low quality, badly designed graphic poster"), softmax probability scaled to 0–100. Inference only; no training or fine-tuning | Administrator technical view |
| NIMA estimate | 0–10 native | Pretrained NIMA AVA/VGG-16 checkpoint, expected mean opinion score | Administrator technical view |
| **Combined score** | **0–100** | Default weights 0.50 CV, 0.25 CLIP, 0.25 NIMA, normalised; unavailable components removed and remaining weights renormalised; NIMA multiplied by 10 exactly once; `None` if no component is available | **Ordinary user, prominently** |

The combined score also maps to a fixed quality band: 85–100 Excellent, 70–84 Very good, 55–69 Good, 45–54 Fair, below 45 Needs improvement.

### 3.2 Why the combined score is the object of the challenge

The assignment asks whether DesignScore's assessment agrees with expert judgement. The assessment an ordinary user receives is the combined score and its band, not the CV mean and not CLIP in isolation. Challenge 1 therefore tests the combined score as the primary object.

Component correlations are planned secondary analyses, not substitutes for the primary comparison. They can describe which component is associated with expert ratings, but do not validate the combined score or establish that a component is an appropriate measure of design quality.

### 3.3 What the existing validation scaffold can and cannot do

`scripts/validate_clip.py`:

- reads a CSV keyed by `analysis_id` or `filename` with a `rating` or `score` column;
- groups supplied rows by the chosen image key and takes the arithmetic mean of all supplied rating values for that key; its optional `rater` column is not used to verify rater identities, count unique experts or detect duplicate expert-design ratings;
- joins those per-image means to non-null `analyses.ai_score` values (the stored CLIP estimate), then computes Spearman rho and Pearson r, each with a percentile-bootstrap 95% confidence interval;
- exits with an explanatory error when the file, the column or the pairs are absent;
- requires at least five pairs;
- correlates human ratings with **`analyses.ai_score`**, the CLIP estimate only; when filenames are used, duplicate stored filenames can be ambiguous, so C1 should use `analysis_id`.

The script does mechanically average all supplied rows for an image, but it does not enforce three distinct experts or one rating per expert and design, preserve per-expert comparisons, or produce the protocol's quality-checked expert-mean dataset. It does **not** read or compare `combined_score`, CV `overall`, NIMA `nima_score` or the eight principle scores, and it does not calculate inter-rater reliability. The test file `tests/test_validation_script.py` uses synthetic fixtures to check script behaviour; these are software tests, not expert ratings or study results. No C1 sample, rating file or result is present.

Therefore, `validate_clip.py` can only support a secondary CLIP-versus-supplied-ratings comparison, after checking the supplied data. C1's primary expert-mean-versus-combined-score analysis and ICC require a separate, reproducible calculation workflow over the verified paired dataset.

**Do not report a `validate_clip.py` output as the Challenge 1 result.**

---

## 4. What the assignment requires

| Requirement | This protocol's response |
|---|---|
| At least three experts | Three experts minimum; a fourth reserve expert is recommended in case one withdraws |
| 100 design samples | 100 included designs, stratified by purpose, format and origin, with a documented inclusion and exclusion record |
| Independent expert assessment | Three experts first provide a holistic overall rating for each design before seeing the eight principle prompts; principle ratings follow and cannot change the locked overall rating |
| Compare expert assessments with DesignScore assessments | One paired observation per design: arithmetic mean of the three overall ratings versus stored combined score |
| Spearman rank correlation | Spearman's rho, with a 95% bootstrap confidence interval and a documented tie correction |
| Target at least 0.6 | Keep rho ≥ 0.60 as the sample point-estimate target; report the 95% interval and do not claim the population threshold is established unless its lower bound is also ≥ 0.60 |

Nothing in the assignment requires the experts to use DesignScore's eight principles. The rubric below asks for an overall judgement and records principle-level judgements only to support diagnosis and the secondary analysis.

---

## 5. Research design

**Design:** quantitative, cross-sectional, single-group correlational study.

**Rationale:** the question is whether two measurements order the same designs similarly. A correlational design answers that question directly and does not require a control group, because there is no intervention to compare.

**What the design can show:** the strength and direction of monotonic association between expert judgement and the system's combined score on a defined sample.

**What the design cannot show:** that the score is *correct*, that it would agree with other experts elsewhere, that it causes better design decisions, or that a design scoring 80 is twice as good as one scoring 40. Correlation is not accuracy, calibration or validity in the strong sense.

**Population and sampling frame:** the study focuses on designs relevant to Malawian student, small-business, community, public-information, event and organisational contexts. The proposed sample is purposive and has two mutually exclusive groups: 70 Malawian-context designs and 30 international-context comparison designs. A design created for a Malawian audience or context belongs to the Malawian-context group regardless of its licence. A design belongs to the international group only when its origin/context is international and it does not qualify as Malawian-context. Record origin/context and licence status as separate attributes; an open licence alone does not make a design international. This is not a probability sample of Malawi's design population, and the pooled result cannot be generalised as a national estimate.

**Blinding:** experts rate before they see any DesignScore output. DesignScore is run after the ratings are locked. This removes anchoring and criterion contamination.

**Order control:** each expert receives the 100 designs in an independently randomised order, generated with a recorded seed, in four blocks of 25 with breaks.

---

## 6. Design sample plan

### 6.1 Target and strata

Target: **100 included designs**, plus up to 10 reserves to replace ineligible designs before the rating set is frozen. The required primary analysis has 100 design-level pairs, not 300 independent observations.

| Stratum | Dimension | Target | Rationale |
|---|---|---:|---|
| Format | Poster or flyer | 30 | Most common assessed format |
| Format | Social-media square or story | 30 | Ordinary-user use case |
| Format | Banner or web header | 10 | Wide aspect ratio stress case |
| Format | Logo or mark | 10 | Minimal-text case |
| Format | Card or invitation | 10 | Small-format text case |
| Format | Report cover or infographic | 10 | Dense-information case |
| Purpose | Commercial promotion | 30 | Business use |
| Purpose | Public information or health | 20 | Community use |
| Purpose | Education | 15 | Student and teacher use |
| Purpose | Event or celebration | 15 | Cultural and social use |
| Purpose | Personal or portfolio | 10 | Individual creator use |
| Purpose | Civic or community | 10 | Public communication |
| Origin/context | Malawian student work | 40 | Project's primary audience |
| Origin/context | Malawian business, community or organisation | 30 | Real-world use |
| Origin/context | International-context comparison designs, not qualifying as Malawian-context | 30 | Adds comparison range; record origin/context and licence separately |

Purpose and format are recorded independently; a design may satisfy more than one purpose, in which case the primary purpose stated by its creator is used.

The origin/context strata are mutually exclusive and sum to the 100 included designs. Classify by intended audience/context first: any design created for a Malawian audience or context counts among the 70 Malawian-context designs, regardless of licensing. The 30 comparison designs must have international origin/context and must not qualify as Malawian-context. Record licence status and permission basis separately for every design; an open licence does not determine its origin group. The resulting mixed sample is not nationally representative.

**Range is essential.** If the sample contains only competent designs, the correlation is attenuated by range restriction and the study will understate or overstate agreement for no substantive reason. The sample must include weak, average and strong work. Do not pre-screen for quality using DesignScore.

### 6.2 Inclusion criteria

A design is included only if all of the following hold:

1. It is a completed, static, two-dimensional design, not a photograph, mock-up, screenshot of an interface or animation.
2. The image is at least 800 px on its longest side and is legible at that size.
3. It is a single design per file; no contact sheets or multi-page documents.
4. The creator or rights holder has given written permission to use it for this study.
5. It contains no personal data that cannot be anonymised, and no content that would require special-category consent.
6. It is not a near-duplicate of another included design (perceptual hash or visual check).
7. Its stated purpose is known, so that experts can judge fitness for purpose.

### 6.3 Exclusion criteria

- Perspective mock-ups (design shown on a wall or device at an angle) — the geometric analysis would measure the mock-up, not the design.
- Heavy blur, extreme cropping or watermark obscuring more than 10% of the surface.
- Animated GIFs or multi-frame files.
- Files that fail to open or that are corrupted.
- Designs whose permission cannot be documented.
- Designs already used to tune or demonstrate the system in a way that would bias the sample.

Every exclusion is recorded with its reason in T1.3 and summarised in the thesis.

### 6.4 Assembly procedure

1. Draft the sampling frame as a list of candidate designs with source, permission reference and stated purpose.
2. Assign provisional identifiers `D001`–`D110` (100 plus reserves) before any scoring.
3. Convert each design to a lossless PNG master at its native pixel size, RGB, metadata stripped, without resizing.
4. Record pixel dimensions, aspect ratio, format of the original, language(s) on the design and dominant format.
5. Check duplicates with a perceptual hash and a visual review.
6. Freeze the sample: no design is added or removed after expert rating begins, except by the documented reserve procedure.

Freezing matters. A sample altered after ratings exist invites the accusation that designs were chosen to improve the result.

---

## 7. Expert panel

### 7.1 Composition

| Requirement | Minimum | Preferred |
|---|---|---|
| Number of experts | 3 | 4 (one reserve) |
| Qualification | Design qualification or ≥ 3 years of documented practice | At least one design lecturer and one practising designer |
| Independence | No personal or financial relationship with the student | Also independent of each other's ratings |
| Familiarity with the local context | At least one expert works in Malawi | At least two |
| Availability | About 8 hours across four sessions | Also available for the calibration pilot |

The panel is deliberately mixed: a lecturer brings assessment discipline, a practitioner brings production judgement, and a locally based expert brings context. Section 13 explains how this affects interpretation.

### 7.2 Recruitment and eligibility

Recruitment is documented, not asserted. For each expert record:

- how they were approached and when;
- their qualification and years of practice;
- the organisation type (academic, agency, freelance, in-house);
- a signed independence and confidentiality declaration;
- confirmation that they have not seen DesignScore outputs for the sampled designs.

No expert is named in any analysis file. Names appear only in the consent register held separately.

### 7.3 Calibration pilot

Before the main study, all three experts rate **10 separate calibration designs** that are not part of the 100. For each calibration design, each expert records and locks the holistic overall rating before seeing the eight principle prompts; principle ratings follow. They then meet for up to 45 minutes to compare their use of the rubric. The purpose is to clarify the anchors, not to force agreement.

Rules for the pilot:

- Calibration designs are drawn from the same strata but are never included in the main sample.
- The discussion is minuted; changes to the rubric wording are recorded and applied before the main ratings.
- Expert ratings from the pilot are not pooled with the main ratings.
- If the pilot reveals that the rubric is unworkable, the protocol is revised and the revision is logged before any main rating.

### 7.4 The rating rubric

Each expert rates every design in two deliberately separated stages.

**Stage A — holistic overall assessment (first).** The expert sees only the design identifier, its stated purpose and the design itself. No principle names, scores, DesignScore output or other expert ratings are shown. The expert records one whole-number quality rating from **0 to 100** and confidence from **1 (low) to 5 (high)**. Higher values always mean better overall design quality for the stated purpose.

| Overall score anchor | Meaning |
|---:|---|
| 0 | Unusable for the stated purpose; the message or design cannot function |
| 25 | Poor; major changes are needed before use |
| 50 | Serviceable; communicates at a basic level but needs clear improvement |
| 75 | Strong; effective and suitable, with only limited improvement needed |
| 100 | Exceptional; highly effective and professionally credible for its purpose |

Intermediate integer values are permitted. These anchors guide judgement; they are not separate categories or a conversion formula.

The Stage A response is submitted or signed and locked before Stage B is revealed. A paper procedure uses a separate overall-only sheet first; a digital procedure must hide the principle page until the overall response is saved. The expert cannot revise the overall score after seeing the principles. This order reduces priming by the system's eight named dimensions and reduces construct contamination in the primary criterion.

**Stage B — principle-level diagnostic ratings.** Only after Stage A is locked does the expert see and rate the eight principles. These ratings are secondary diagnostic data and must not be used to calculate the overall score.

| Dimension | Anchor at 20 | Anchor at 50 | Anchor at 80 |
|---|---|---|---|
| Contrast | Text and shapes disappear into the background | Legible but some elements compete | Clear separation throughout; comfortable to read |
| Color Harmony | Clashing or accidental palette | Acceptable but unstructured | Deliberate, coherent palette |
| White Space | Cramped or empty in the wrong places | Adequate but uneven | Purposeful breathing room and balance |
| Alignment | Elements visibly misaligned | Some shared guides | Consistent grid and edges |
| Typography | Illegible or chaotic type | Readable but flat hierarchy | Clear hierarchy and appropriate type |
| Readability | The message is hard to extract | Readable with effort | The message is understood at a glance |
| Layout | Composition works against the message | Functional but ordinary | Composition directs attention well |
| Visual Hierarchy | No clear focal point | A focal point exists but competes | Immediate, intentional order of attention |

Principle ratings use the same 0–100 whole-number range, with the displayed 20/50/80 anchors. The overall judgement is holistic, not an average. Experts must not calculate or revise it from the eight principle scores, because that would import DesignScore's aggregation logic and risk inflating agreement.

The design's stated purpose is shown with each design so that "fit for purpose" has meaning. Experts judge the design against that purpose, not against their personal taste.

### 7.5 Rating conditions

- Individual sessions; experts do not discuss designs during main rating.
- A4 colour prints at a consistent size, or a calibrated screen at 100% zoom for wide formats; the medium is recorded.
- Each session lasts no more than 90 minutes, with a break at 45 minutes.
- Designs are presented in the expert's randomised order, 25 per block.
- The Stage A page contains no principle labels or auto-scores. Stage B is revealed only after the overall response is locked.
- No DesignScore output or other expert's sheet is visible at either stage.
- Confidence (1–5) is recorded with the overall rating; an optional short comment is recorded after Stage B.

---

## 8. Expert assessment procedure

| Step | Action | Output |
|---|---|---|
| 1 | Confirm approved consent, independence and confidentiality records, and session conditions | Signed approved forms; T1.5 |
| 2 | Brief the expert on the overall anchors using the calibration pilot; do not show DesignScore values or discuss main-sample designs | Briefing record |
| 3 | Present a randomised block of 25 designs with only identifier, purpose and image; collect overall score and confidence | Locked Stage A ratings |
| 4 | Reveal the eight-principle page only after each corresponding overall rating is locked; collect diagnostic ratings and optional comment | Stage B ratings |
| 5 | Break for at least 15 minutes; repeat until all 100 designs have been rated | Session log; completed T1.4 |
| 6 | Submit sheets; no changes after lock except an auditable correction confirmed by the expert before data freeze | Scanned source sheets; locked raw data |
| 7 | Transcribe with unique rating IDs; second-check all rows or double-enter and reconcile; hash the final file | Verified CSV and audit log |

**Locking:** the paper sheets are scanned and stored; the CSV is hashed. Any later correction is entered in the correction log with the original value retained.

### 8.1 Materials and readiness before recruitment

The repository currently contains a **draft consent-form template (T1.2)** and blank rating/sample templates. It does not contain a verified participant information sheet, approved consent form, expert invitation, eligibility screener, signed independence/confidentiality declaration, real design sample, permissions, expert list or study dataset. These must not be described as completed.

Prepare and obtain approval for the following before inviting experts:

1. Supervisor-approved protocol, data-management plan, retention period and written ethics/clearance decision (including a decision that no formal clearance is required, if applicable).
2. A plain-language expert information sheet and an approved consent form based on T1.2; invitation, eligibility screener, conflict/independence declaration, confidentiality terms, withdrawal/contact details and separate identity register.
3. A frozen candidate set of 100 eligible designs plus up to 10 reserves, with creator/rights-holder permission, source and licence records, origin, purpose, dimensions, format, language, file hash and exclusion log.
4. Final two-stage rating materials: an overall-only page/form, a separate principle page/form revealed only after Stage A is locked, score anchors, expert instructions, and ten separate calibration designs.
5. Expert-specific randomised order lists with a recorded seed, session schedule, break plan, consistent print/screen setup and a session log.
6. A pre-specified data dictionary and a tested, auditable calculation workbook or analysis script for the expert mean, `combined_score`, confidence intervals and ICC. `scripts/validate_clip.py` is not that workflow.
7. An isolated study database, frozen application/version record, secure storage and backup, pseudonymous expert IDs, a separate consent/contact store, and a correction/deviation log.

**Recruitment gate:** do not contact or recruit experts until the supervisor has approved the protocol and the information/consent materials, the required ethics/clearance determination is documented, and the proposed sample and workload can be accurately described to invitees.

### 8.2 Practical execution checklist

- [ ] Confirm supervisor approval and ethics/clearance decision; record approval references and dates.
- [ ] Finalise and version the participant information sheet, consent, invitation, eligibility screen and independence/confidentiality declaration.
- [ ] Assemble and permission-check 100 included designs plus reserves; record mixed-origin composition and freeze the sample.
- [ ] Confirm three eligible experts and a reserve; store names and contact details separately from ratings.
- [ ] Run the 10-design calibration pilot using the same overall-first order; document rubric edits before main ratings.
- [ ] Freeze the build, verify the isolated database and export query, and record versions, model availability and weights.
- [ ] Generate randomised orders and rating forms that conceal the principle prompts until the overall rating is locked.
- [ ] Collect one overall rating and one set of eight diagnostic ratings per expert-design pair; retain source forms and timestamps.
- [ ] Reconcile missing/duplicate records without imputation; preserve every correction and disagreement.
- [ ] Lock and hash raw ratings, system exports and the paired dataset before calculating results.
- [ ] Compute the primary rho and CI, ICC(2,1) and ICC(2,3), secondary analyses and pre-specified decision status; report limitations and deviations.

---

## 9. DesignScore scoring procedure

The system is scored **after** the expert ratings are locked.

### 9.1 Freeze the build

1. Confirm the working tree used for scoring and record `git rev-parse HEAD` plus `git status --porcelain`.
2. Record the Python version and the installed package versions.
3. Record the presence and size of the CLIP and NIMA weight files.
4. Confirm the default combined weights (no `DESIGNSCORE_W_*` overrides) unless a supervisor-approved change is documented.

### 9.2 Create an isolated study account

Register one ordinary account for the study (registration always creates the `user` role; there is no admin account-creation interface). Upload the 100 designs through the normal upload route so that the pipeline runs exactly as an ordinary user experiences it.

Do **not** score using the production database of real users. Use a separate database file for the study, following the documented isolated-database approach used by the test suite. This keeps participants' and real users' data apart.

### 9.3 Run and record

For each design in a fixed order:

1. Upload the frozen master PNG.
2. Open the result page; confirm the combined score is present.
3. Record the analysis ID and the values in T1.6.
4. Do not retry a design to obtain a different score. If a model is unavailable, record it and continue.

### 9.4 Export the stored values

Run this read-only query against the study database (adjust `user_id` to the study account):

```sql
SELECT id,
       filename,
       combined_score,
       combined_level,
       overall,
       ai_score,
       nima_score,
       combined_meta,
       created_at
FROM analyses
WHERE user_id = :study_user_id
ORDER BY id;
```

`combined_meta` is a JSON object recording which components contributed and which were missing. Parse it into three Boolean columns (`used_cv`, `used_clip`, `used_nima`) so that the sensitivity analysis can identify partial assessments.

**Do not use `scripts/validate_clip.py` as the primary calculation.** It reads `ai_score` only.

---

## 10. Data preparation

### 10.1 The paired dataset

Maintain an unmodified raw design register and a long-form expert-rating file. The primary paired analysis is then built as one row per design.

**Design-level fields:** `design_id`, original filename, SHA-256, source reference, origin/context group (`Malawian-context` or `international-context`), source country/context, separate `licence_status` and permission/licence reference, primary and secondary purpose, design format/type, original file format, width, height, file size, aspect ratio, language(s), duplicate-check result, inclusion status and any exclusion reason. Keep creator identity/contact details in a separate restricted register.

**Expert-design rating fields:** store one row per expert-design pair in `ratings_E1.csv`, `ratings_E2.csv` and `ratings_E3.csv` (100 rows in each file when complete). Include `rating_id`, `design_id`, pseudonymous `expert_id`, rubric version, session ID, block and presentation order, rating medium, Stage A overall score (integer 0–100), confidence (1–5), Stage A lock time, eight Stage B principle scores, optional comment, Stage B time, missing/duplicate flag and any correction-log reference. Do not put expert names or contact details in these files. There must be exactly one valid Stage A overall rating from each of the same three experts per included design.

The wide paired dataset has one row per design. Required columns:

| Column | Type | Source |
|---|---|---|
| `design_id` | text | T1.3 |
| `analysis_id` | integer | T1.6 |
| `expert_1` | overall score 0–100 | Raw Stage A rating for E1 |
| `expert_2` | overall score 0–100 | Raw Stage A rating for E2 |
| `expert_3` | overall score 0–100 | Raw Stage A rating for E3 |
| `expert_mean` | number | Calculated |
| `expert_sd` | number | Calculated |
| `n_experts` | integer | Calculated |
| `combined_score` | integer | Export |
| `used_cv` | 0/1 | `combined_meta` |
| `used_clip` | 0/1 | `combined_meta` |
| `used_nima` | 0/1 | `combined_meta` |
| `cv_overall` | integer | Export |
| `clip_score` | integer or blank | Export |
| `nima_score` | number or blank | Export |
| `format` | text | T1.3 |
| `purpose` | text | T1.3 |
| `origin` | text | T1.3 |

### 10.2 Preparation rules (fixed before analysis)

1. Use the expert **mean** as the primary human rating. Report the median and per-expert values as sensitivity checks.
2. The primary analysis requires all three pre-specified experts' valid overall ratings for a design. Do not average two ratings and treat them as equivalent to a three-rating mean.
3. If an overall rating is blank, query the expert once before data lock without showing other ratings or any system score. Do not infer or impute a value. If it remains missing, mark the design incomplete for the primary dataset and report the actual usable n; the 100-design study-completion requirement has not been met.
4. Do not exclude a design because scores disagree. Exclusions must follow Section 6.3 or a pre-specified technical/data-quality rule.
5. Do not transform the combined score. It is already 0–100 and discrete; ties are handled by average ranks.
6. Record every exclusion, correction and reason before computing rho.

### 10.2.1 Duplicate ratings and disagreements

- Enforce one unique `(expert_id, design_id)` row containing the locked Stage A score and its associated Stage B ratings. A duplicate row is not a second rating and must never increase that expert's weight.
- Compare a suspected duplicate or transcription error with the signed/locked source form. Preserve the original raw file; make any confirmed correction in a dated correction log with old and new values, reason and verifier.
- Do not average duplicate entries, silently overwrite a score or resolve disagreements by consensus.
- Experts rate independently and do not see one another's scores. Retain all valid ratings, calculate the pre-specified mean and standard deviation, and report inter-rater reliability. A wide spread or low reliability is a finding, not grounds for removing an expert or design.
- If an expert withdraws before the main study begins, a pre-qualified reserve may replace them before any main ratings are collected. Do not swap raters part-way through the main sample without supervisor-approved protocol amendment; if one expert cannot complete the set, report the deviation and that the planned 100 complete triplets were not achieved.

### 10.3 Data integrity checks

| Check | Expected | Action if it fails |
|---|---|---|
| Included designs and paired rows | 100 | Reconcile T1.3 against the paired dataset; a smaller set is incomplete |
| Overall ratings per design | Exactly 3 distinct experts | Query a blank once; no imputation or duplicate counting |
| System analysis rows | Exactly 100, one per design | Investigate the export; do not duplicate a design to fill a row |
| Score ranges | All expert and combined values 0–100; NIMA native score 0–10 | Verify the source record and log any confirmed transcription correction; investigate unexpected system values |
| Pairing key | Unique `design_id` and `analysis_id` mapping | Reconcile against source registers; do not join on filenames because filenames may repeat |
| Partial combined scores | Recorded count | Keep, and report the sensitivity subset |
| Missing CLIP or NIMA | Recorded count | Keep; the combined score is still valid under renormalisation |

---

## 11. Spearman's rank correlation explained

### 11.1 The idea in one sentence

Spearman's rho asks: **when one design is judged better than another, does the system also rank it higher?**

It ignores the size of the gaps. Moving from 40 to 45 and from 80 to 85 are both one place in the order, so a system that gets the *order* right but compresses the *spread* still scores well. That is appropriate here, because the question is whether the system identifies better and worse designs, not whether its numbers are numerically identical to an expert's.

### 11.2 The procedure

1. Sort the designs by expert rating and give ranks 1, 2, 3, …, 100.
2. Sort the same designs by DesignScore and give ranks 1, 2, 3, …, 100.
3. For each design, subtract the second rank from the first to get a difference `d`.
4. Square each `d` and add the squares.
5. With no ties, apply:

   `rho = 1 − (6 × Σd²) / (n × (n² − 1))`

6. With ties, assign the average rank to tied values and compute Pearson's correlation on the two rank columns. This is the method implemented in `scripts/validate_clip.py` and the one required here, because scores are integers and ties are common.

### 11.3 Worked example (illustrative arithmetic, not collected data)

| Design | Expert score | Expert rank | DesignScore | System rank | d | d² |
|---|---:|---:|---:|---:|---:|---:|
| D1 | 88 | 1 | 82 | 1 | 0 | 0 |
| D2 | 74 | 2 | 79 | 2 | 0 | 0 |
| D3 | 65 | 3 | 58 | 4 | −1 | 1 |
| D4 | 55 | 4 | 61 | 3 | 1 | 1 |
| D5 | 40 | 5 | 44 | 5 | 0 | 0 |

Σd² = 2; n = 5; rho = 1 − (6 × 2) / (5 × 24) = 1 − 0.10 = **0.90**.

This demonstrates the arithmetic only. Five pairs produce a very wide confidence interval and support no conclusion.

### 11.4 Reading the value

| rho | Plain meaning | Caution |
|---|---|---|
| 0.90 to 1.00 | Near-identical ordering | Still not proof of correctness; a shared bias affects both sides |
| 0.70 to 0.89 | Strong agreement | The assignment target is met with margin |
| 0.60 to 0.69 | Moderate-to-strong agreement | Target met at the lower end; report the interval |
| 0.40 to 0.59 | Moderate agreement | Target not met |
| 0.20 to 0.39 | Weak agreement | The score should be presented as a rough guide |
| −0.19 to 0.19 | Little or no monotonic association | The score does not track expert judgement |
| Below −0.19 | Systematic disagreement | Investigate before any use |

Negative values are possible and must be reported. A negative rho means the system tends to rank designs in the opposite order to the experts.

### 11.5 Why the confidence interval matters

For illustration, with n = 100 and an observed correlation near 0.60, a Fisher-z approximation gives an approximate 95% interval of **0.46 to 0.71**. This is not a result from this project, is not an exact Spearman interval with ties, and is not the final interval method; the pre-specified analysis uses a bootstrap. It illustrates that a point estimate at the assignment threshold can still be compatible with a materially lower population association.

Therefore:

- report rho to three decimal places with its interval;
- never report "rho = 0.6, therefore 60% accurate" — rho is not a percentage of accuracy;
- state the sample size and the number of pairs actually used;
- report the bootstrap seed and the number of resamples so the interval is reproducible.
- treat 100 designs as the assignment sample target, not proof of adequate statistical power or precision. No formal power calculation has established that n=100 can demonstrate a population rho of at least 0.60.
- distinguish an observed sample estimate `rho ≥ 0.60` from inferential support: if the 95% interval's lower bound is below 0.60, the population-threshold claim remains inconclusive. To claim inferential support for rho ≥ 0.60, require the lower bound to be at least 0.60.
- if a confirmatory claim is required, conduct a formal sample-size/power analysis before recruitment using a stated alternative effect, alpha and desired power, and revise the sample plan with supervisor approval if feasible. If the assignment fixes n=100, retain that sample and report the uncertainty; do not lower the target after observing results.

### 11.6 What significance does and does not mean

A conventional significance test against rho = 0 is not a test of the assignment threshold rho = 0.60. A small p-value against zero would indicate evidence of some association, not that the association reaches 0.60. Report the estimate and its confidence interval against the pre-specified 0.60 target; do not use statistical significance as a substitute for the target decision.

---

## 12. Analysis plan

### 12.1 Primary analysis

1. Compute expert mean per design.
2. Compute Spearman's rho between `expert_mean` and `combined_score` across 100 designs.
3. Compute a 95% percentile bootstrap confidence interval: 10,000 resamples, seed recorded, resample the 100 design-level expert-mean/combined-score pairs (not the 300 expert-design ratings).
4. Report n, rho, interval, and the number of tied pairs.

### 12.2 Secondary analyses

| Analysis | Purpose | Reporting |
|---|---|---|
| Per-expert rho (E1, E2, E3 separately) | Detects one expert driving the result | Three coefficients with intervals |
| Expert mean versus `cv_overall` | Is the rule-based component the source of agreement? | Coefficient with interval |
| Expert mean versus `ai_score` (CLIP) | Independent AI aesthetic agreement | Coefficient with interval and n where non-null |
| Expert mean versus `nima_score` | Second AI opinion | Coefficient with interval and n |
| Inter-rater reliability among experts | Was there a shared standard to agree with? | ICC(2,1) and ICC(2,3), two-way random effects, absolute agreement, with 95% CIs |
| Pairwise expert rho | Identifies a divergent rater | 3 × 3 matrix |
| Band agreement | Do the quality bands correspond to expert bands? | Cross-tabulation and simple agreement percentage |
| Sensitivity: complete cases only | Removes renormalisation effects | rho on designs where all three components contributed |
| Sensitivity: expert median | Robust to one outlier rater | Coefficient |
| Sensitivity: excluding one expert at a time | Leave-one-rater-out stability | Three coefficients |

Inter-rater reliability is not optional. For the continuous 0–100 ratings, use the two-way random-effects, absolute-agreement ICC: report single-measure ICC(2,1) and average-measure ICC(2,3), each with a 95% confidence interval. The **proposed** acceptance criterion for the three-expert mean is ICC(2,3) ≥ 0.75 and lower 95% bound ≥ 0.50, subject to supervisor/statistical approval before collection. The 0.75 point estimate is the conventional boundary for good average-measure reliability (Koo & Li, 2016). The 0.50 lower-bound threshold is permissive: it can rule out reliability below the cited poor range, but it does not establish that the true reliability is good. A result meeting these proposed cut-offs must not be described as established or completed evidence of good reliability. If either condition fails, mark panel reliability NOT ACCEPTABLE/UNCERTAIN and do not treat the expert mean as a sufficiently stable reference. With only three experts, reliability precision and generalisation to the wider expert population remain limited. These criteria are proposed study rules, not results.

The primary decision is not a single correlation value alone:

1. **Study completion:** 100 complete design-level pairs from the same three experts and 100 stored combined scores.
2. **Point-estimate target:** observed primary rho ≥ 0.60. If below, the assignment target is not met.
3. **Uncertainty:** report the 95% interval. If its lower limit is below 0.60, state that evidence for a population association at least 0.60 is inconclusive, even when the point estimate is at or above 0.60.
4. **Rater reliability:** apply the ICC(2,3) acceptance rule above. If it fails, do not claim the expert mean provides an adequate reference.
5. **Claim boundary:** no outcome from this one purposive sample alone constitutes scientific validation of DesignScore.

### 12.3 Pre-specified reporting rules

- All four (or more) coefficients are reported, not only the best.
- No design is removed after seeing the correlation unless it meets a pre-specified exclusion rule.
- If the primary criterion fails, the failure is reported with the same prominence as a success would have received.
- No subgroup analysis is reported as a finding if the subgroup has fewer than 20 designs; it is described as exploratory.

### 12.4 Interpreting disagreement

If rho is below 0.60, the analysis should identify where the ordering differs before concluding anything:

| Pattern | Possible explanation |
|---|---|
| Disagreement concentrated in text-heavy designs | MSER typography detection and edge-based alignment are sensitive to type size and density |
| Disagreement concentrated in minimal designs | Contrast and white-space heuristics assume substantial content |
| Disagreement where CLIP or NIMA is missing | Renormalisation changes the blend; check the complete-case subset |
| One expert diverges | Rubric interpretation differs; report per-expert values and the calibration discussion |
| Agreement high but bands differ | The score is monotonic but compressed; check the band boundaries |
| Agreement low across the board | The eight principles and the experts may weight quality differently; this is a substantive finding about construct validity |

---

## 13. Threats to validity

| Threat | Type | Why it matters | Mitigation |
|---|---|---|---|
| Small expert panel (3) | Statistical conclusion | A single idiosyncratic rater moves the mean | Report per-expert values; recruit a fourth reserve; report inter-rater reliability |
| Experts share the student's design education | Construct | Shared assumptions inflate agreement | Recruit at least one practitioner outside the institution; document training |
| Experts see the eight principle names | Construct | Seeing dimensions before the primary judgement could prime a DesignScore-like decomposition | Lock the holistic Stage A judgement before displaying any principle names; keep principle ratings secondary |
| Range restriction | Statistical conclusion | Homogeneous quality weakens rho | Sample weak, average and strong designs across strata |
| Ties in integer scores | Statistical conclusion | The simple formula misstates rho under ties | Average ranks and Pearson-on-ranks |
| Fatigue and drift | Internal | Later designs rated differently | Four blocks, 90-minute cap, randomised order, comment field |
| Anchoring on the first designs | Internal | Early impressions set a standard | Randomised order per expert; calibration on separate designs |
| Halo effect | Construct | One salient feature drives all eight ratings | Independent rating of dimensions; confidence field; pilot discussion |
| Criterion contamination | Construct | Experts may have used DesignScore before | Independence declaration; rating before scoring; no outputs shown |
| Mixed purposive sample | External | The proposed set has 70 Malawian-context designs and 30 international-context designs that do not qualify as Malawian-context; licence does not determine group | Record mutually exclusive origin/context group and separate licence status; describe the pooled result as applying only to this sample and avoid national claims |
| Single scoring environment | External | Model versions and hardware differ elsewhere | Record commit, weights, runtime; state the environment in every table |
| Model availability drift | Internal | Some designs scored with two components | Record `combined_meta`; report complete-case sensitivity |
| Researcher transcription error | Internal | A mistyped score changes a rank | Double entry of 10%; hash the CSV; keep paper sheets |
| Publication bias in reporting | Reporting | Only favourable coefficients reported | Pre-specify all analyses here; report all |

---

## 14. Ethics and data protection

- Before recruitment, obtain supervisor approval and document the required ethics/clearance decision. Experts then receive the approved information sheet and consent form and participate only after informed consent. T1.2 is currently a draft template, not an approved or signed form.
- Experts are identified in analysis files by `E1`, `E2`, `E3` only.
- Design creators give written permission for their work to be used. Permission covers storage, analysis and anonymous reproduction in the thesis; it does not transfer copyright.
- Designs showing identifiable people require either consent from those people or anonymisation (blurring) before use.
- Design content that is political, religious or otherwise sensitive is used only with the creator's permission and is described in aggregate.
- Ratings and consent records are stored separately. Access is limited to the student and supervisor.
- A retention date is set at the start; data are deleted or archived according to the approved policy.
- The study is described honestly to experts: they are evaluating designs, not the student, and a low correlation is a legitimate result.

---

## 15. Resources and timeline

| Activity | Who | Duration | Depends on |
|---|---|---|---|
| Protocol approval | Student, supervisor | 1 week | This document |
| Ethics and clearance check | Student | 1–2 weeks | Supervisor approval |
| Sample assembly and permissions | Student | 3 weeks | Approval |
| Expert recruitment | Student | 2–3 weeks | Begin only after supervisor approval, participant-material approval and ethics/clearance decision are documented; identify potential candidates and prepare desk materials while approval is pending |
| Calibration pilot | 3 experts, student | 1 day plus 45-minute meeting | Experts confirmed; sample frozen |
| Main ratings | 3 experts | 2 weeks (about 8 hours each) | Pilot complete; sheets printed |
| DesignScore scoring | Student | 3 days | Ratings locked |
| Export and preparation | Student | 2 days | Scoring complete |
| Analysis | Student | 3 days | Paired dataset |
| Reporting | Student | 1 week | Analysis |

Total elapsed time is dominated by approvals and recruitment, not by analysis. Candidate identification and desk preparation may proceed while approvals are pending. Actual expert contact, recruitment, consent and data collection must begin only after supervisor approval, participant-material approval and the required ethics/clearance decision are documented. Do not infer or assume approval dates.

---

## 16. Limitations of the eventual claim

Even a result above 0.60 supports a narrower claim than "DesignScore is trustworthy". The report must state:

1. **Agreement is with three experts on 100 purposively sampled designs**, not with experts in general.
2. **Spearman measures ordering, not accuracy or calibration.** A system can rank correctly while its absolute scores are systematically too high or too low.
3. **The AI components are pretrained and unmodified.** No fine-tuning was performed, and agreement does not establish fitness for graphic-design assessment.
4. **The sample is mixed and purposive:** 70 Malawian-context designs and 30 international-context designs that do not qualify as Malawian-context. Licence status is recorded separately and does not determine group membership. It is not representative of Malawi or of graphic design generally.
5. **One build, one environment, one period.** Model or configuration changes may produce different results.
6. **Correlation does not establish that the feedback improves designs.** That is a separate question, addressed by Challenge 2 and by future impact work.

---

## 17. Templates

All templates are blank. No row may be completed with invented information.

### T1.1 Expert eligibility and recruitment register

| Expert ID | Qualification | Years of practice | Organisation type | Based in Malawi (Y/N) | Independence declared (Y/N) | Consent reference | Contact held separately (Y/N) | Eligible (Y/N) |
|---|---|---|---:|---|---|---|---|---|
| E1 | PENDING | | | | | | | |
| E2 | PENDING | | | | | | | |
| E3 | PENDING | | | | | | | |
| E4 (reserve) | PENDING | | | | | | | |

### T1.2 Expert consent form (template — do not sign before approval)

**Study:** Expert agreement evaluation of DesignScore  
**Researcher:** PENDING — STUDENT NAME  
**Supervisor:** PENDING — SUPERVISOR NAME

I understand that:

- I am being asked to rate 100 graphic designs, plus 10 calibration designs. For each design, I will lock a holistic overall rating before seeing the separate eight-principle rating page.
- My participation is voluntary and I may withdraw before the ratings are analysed.
- My identity will be replaced by an expert identifier in all analysis and reporting.
- My ratings will be compared with scores produced by a software system; the comparison is of the system, not of me.
- A low or high correlation is a legitimate research result and will be reported honestly.
- I will not discuss the designs or my ratings with the other experts during the main rating.
- My signed form and contact details will be stored separately from the ratings.
- Data will be retained until PENDING — RETENTION DATE and then destroyed or archived as approved.

| Field | Entry |
|---|---|
| Expert name | PENDING |
| Signature | PENDING |
| Date | PENDING |
| Researcher name and signature | PENDING |

### T1.3 Design sample register

| Design ID | File name | Original format | Pixels (W×H) | Aspect | Primary purpose | Secondary purpose | Origin/context group | Source country/context | Licence status | Language(s) on design | Source reference | Permission reference | Duplicate check | Included (Y/N) | Exclusion reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D001 | | | | | | | | | | | | | | | |
| D002 | | | | | | | | | | | | | | | |
| … | | | | | | | | | | | | | | | |
| D100 | | | | | | | | | | | | | | | |

### T1.4A Stage A holistic overall rating sheet (one per expert per design block)

Expert ID: ______  Block: ______  Date: ______  Medium: print / screen

| Design ID | Stated purpose | Overall quality 0–100 | Confidence 1–5 | Stage A lock time | Expert initials/confirmation |
|---|---|---:|---:|---|---|
| | | | | | |

This page must not show the eight principle names, scores, DesignScore output or another expert's ratings. Instruction: *Judge the complete design for its stated purpose. Record your holistic overall score before seeing the separate principle-rating page. Do not calculate it as an average of design dimensions. Once submitted, this overall score is locked.*

### T1.4B Stage B principle-rating sheet

Expert ID: ______  Block: ______  Date: ______  Medium: print / screen

| Design ID | Contrast | Color Harmony | White Space | Alignment | Typography | Readability | Layout | Visual Hierarchy | Comment (optional) | Stage B time |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| | | | | | | | | | |

Instruction: *Complete this page only after the corresponding Stage A overall score is locked. Rate each principle independently. Do not revise the Stage A score.*

### T1.5 Expert session log

| Session | Expert ID | Date | Start | End | Block(s) | Breaks | Medium | Disturbances | Sheets returned | Notes |
|---|---|---|---|---|---:|---|---|---|---|---|

### T1.6 DesignScore run log

| Design ID | Analysis ID | Date/time | Combined score | Quality band | CV overall | CLIP score | NIMA score | Components used | Components missing | Upload order | Notes |
|---|---|---:|---|---|---:|---:|---:|---|---|---:|---|

### T1.7 Paired dataset and export schema

See Section 10.1 for the required columns. The export query is in Section 9.4.

### T1.8 Results summary

| Analysis | n | rho | 95% CI low | 95% CI high | Notes |
|---|---:|---:|---:|---:|---|
| **Primary: expert mean vs combined** | | | | | |
| Expert E1 vs combined | | | | | |
| Expert E2 vs combined | | | | | |
| Expert E3 vs combined | | | | | |
| Expert mean vs CV overall | | | | | |
| Expert mean vs CLIP | | | | | |
| Expert mean vs NIMA | | | | | |
| Complete-case subset | | | | | |
| Expert median vs combined | | | | | |

### T1.9 Decision record

| Field | Entry |
|---|---|
| Was the target met? | PENDING |
| Primary rho | PENDING |
| 95% CI | PENDING |
| n used | PENDING |
| Exclusions and reasons | PENDING |
| Inter-rater reliability | PENDING |
| Interpretation | PENDING |
| Limitations of the claim | PENDING |
| Student name and date | PENDING |
| Supervisor review and date | PENDING |

### T1.10 Deviation log

| Date | Planned procedure | What happened | Reason | Effect on data | Action | Reported in thesis (Y/N) |
|---|---|---|---|---|---|---|

---

## 18. References

Bland, J. M., & Altman, D. G. (1986). Statistical methods for assessing agreement between two methods of clinical measurement. *The Lancet, 327*(8476), 307–310. https://doi.org/10.1016/S0140-6736(86)90837-8

Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum Associates.

Efron, B., & Tibshirani, R. J. (1993). *An introduction to the bootstrap*. Chapman & Hall.

Field, A. (2018). *Discovering statistics using IBM SPSS Statistics* (5th ed.). SAGE.

Koo, T. K., & Li, M. Y. (2016). A guideline of selecting and reporting intraclass correlation coefficients for reliability research. *Journal of Chiropractic Medicine, 15*(2), 155–163. https://doi.org/10.1016/j.jcm.2016.02.012

Landis, J. R., & Koch, G. G. (1977). The measurement of observer agreement for categorical data. *Biometrics, 33*(1), 159–174. https://doi.org/10.2307/2529310

Radford, A., Kim, J. W., Hallacy, C., Ramesh, A., Goh, G., Agarwal, S., Sastry, G., Askell, A., Mishkin, P., Clark, J., Krueger, G., & Sutskever, I. (2021). Learning transferable visual models from natural language supervision. In *Proceedings of the 38th International Conference on Machine Learning* (pp. 8748–8763). PMLR.

Spearman, C. (1904). The proof and measurement of association between two things. *The American Journal of Psychology, 15*(1), 72–101. https://doi.org/10.2307/1412159

Talebi, H., & Milanfar, P. (2018). NIMA: Neural image assessment. *IEEE Transactions on Image Processing, 27*(8), 3998–4011. https://doi.org/10.1109/TIP.2018.2831899

Wang, J., Chan, K. C. K., & Loy, C. C. (2023). Exploring CLIP for assessing the look and feel of images. *Proceedings of the AAAI Conference on Artificial Intelligence, 37*(2), 2555–2563.

---

**Status: NOT MEASURED — PENDING APPROVAL AND EXECUTION.**
