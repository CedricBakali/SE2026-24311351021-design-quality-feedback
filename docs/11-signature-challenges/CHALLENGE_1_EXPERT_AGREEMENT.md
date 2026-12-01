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
| Expert rating | The expert's holistic judgement of overall design quality, 0–100, made after rating eight principles but **not** calculated from them |
| DesignScore result | The stored `combined_score` for that design, 0–100, produced by the frozen build |
| Agreement | Monotonic association between expert ratings and DesignScore results, measured by Spearman's rank correlation coefficient (rho) |
| Target | rho ≥ 0.60 on the primary analysis |
| Primary analysis | Expert mean rating versus combined score, n = 100 designs |
| Secondary analyses | Per-expert rho; expert mean versus CV overall, CLIP, NIMA separately; inter-rater reliability; sensitivity analyses |

**The criterion is met only if the primary rho is at least 0.60 and the full calculation, confidence interval and data are recorded in this pack.**

Two interpretation choices must be confirmed with the supervisor before data collection and are marked accordingly:

- **PENDING SUPERVISOR APPROVAL — unit of analysis.** The design is the unit, not the expert. Each design contributes one paired observation (expert mean, DesignScore). Analysing 300 expert-design pairs as if independent would overstate precision.
- **PENDING SUPERVISOR APPROVAL — strength of evidence.** The primary decision uses the point estimate against 0.60. A robustness rule may additionally require the lower 95% confidence bound to be at least 0.50. The rule must be fixed before analysis and reported either way.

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

Component correlations are still calculated, for two reasons: they show which part of the blend drives agreement, and they prevent a misleading global claim if, for example, the CV component agrees while CLIP does not.

### 3.3 What the existing validation scaffold can and cannot do

`scripts/validate_clip.py`:

- reads a CSV keyed by `analysis_id` or `filename` with a `rating` or `score` column;
- averages multiple ratings for the same image, then computes Spearman and Pearson correlation with a bootstrap percentile confidence interval;
- exits with an explanatory error when the file, the column or the pairs are absent;
- requires at least five pairs;
- correlates human ratings with **`analyses.ai_score`**, the CLIP estimate only.

It cannot calculate the Challenge 1 primary result because it does not read `combined_score`, does not compute an expert mean across raters in the required form, and does not report per-expert coefficients. The scaffold is nevertheless useful: its rank and bootstrap functions define the intended calculation, and it demonstrates the project's no-fabrication stance.

**Do not report a `validate_clip.py` output as the Challenge 1 result.**

---

## 4. What the assignment requires

| Requirement | This protocol's response |
|---|---|
| At least three experts | Three experts minimum; a fourth reserve expert is recommended in case one withdraws |
| 100 design samples | 100 included designs, stratified by purpose and format, with a documented inclusion and exclusion record |
| Compare expert assessments with DesignScore assessments | One paired observation per design: expert mean versus stored combined score |
| Spearman rank correlation | Spearman's rho, with a 95% bootstrap confidence interval and a documented tie correction |
| Target at least 0.6 | Primary decision rule: rho ≥ 0.60 |

Nothing in the assignment requires the experts to use DesignScore's eight principles. The rubric below asks for an overall judgement and records principle-level judgements only to support diagnosis and the secondary analysis.

---

## 5. Research design

**Design:** quantitative, cross-sectional, single-group correlational study.

**Rationale:** the question is whether two measurements order the same designs similarly. A correlational design answers that question directly and does not require a control group, because there is no intervention to compare.

**What the design can show:** the strength and direction of monotonic association between expert judgement and the system's combined score on a defined sample.

**What the design cannot show:** that the score is *correct*, that it would agree with other experts elsewhere, that it causes better design decisions, or that a design scoring 80 is twice as good as one scoring 40. Correlation is not accuracy, calibration or validity in the strong sense.

**Population and sampling frame:** completed static graphic designs in common use in Malawi — student work, small-business promotion, community and public-information material, event material and organisational communication. Designs are sampled purposively within strata (Section 6), not randomly, because no complete sampling frame of Malawian designs exists.

**Blinding:** experts rate before they see any DesignScore output. DesignScore is run after the ratings are locked. This removes anchoring and criterion contamination.

**Order control:** each expert receives the 100 designs in an independently randomised order, generated with a recorded seed, in four blocks of 25 with breaks.

---

## 6. Design sample plan

### 6.1 Target and strata

Target: **100 included designs**, plus up to 10 reserves to replace exclusions discovered after assembly.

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
| Origin | Malawian student work | 40 | Project's primary audience |
| Origin | Malawian business, community or organisation | 30 | Real-world use |
| Origin | International or openly licensed | 30 | Adds quality range and supports Challenge 4 comparison |

Purpose and format are recorded independently; a design may satisfy more than one purpose, in which case the primary purpose stated by its creator is used.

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

Before the main study, all three experts rate **10 separate calibration designs** that are not part of the 100. They then meet for up to 45 minutes to compare their use of the rubric. The purpose is to align the meaning of the anchors (what a 40, a 60 and an 80 look like), not to force agreement.

Rules for the pilot:

- Calibration designs are drawn from the same strata but are never included in the main sample.
- The discussion is minuted; changes to the rubric wording are recorded and applied before the main ratings.
- Expert ratings from the pilot are not pooled with the main ratings.
- If the pilot reveals that the rubric is unworkable, the protocol is revised and the revision is logged before any main rating.

### 7.4 The rating rubric

Each expert rates every design on nine dimensions. Eight are principle-level and one is the overall judgement.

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
| **Overall quality (0–100)** | Not usable for its stated purpose | Serviceable; would benefit from revision | Strong, fit for purpose, professionally credible |

**Overall is a holistic judgement, not an average.** Experts must not calculate it from the eight principle scores, because doing so would import DesignScore's own aggregation logic and inflate agreement. The sheet states this instruction.

The design's stated purpose is shown with each design so that "fit for purpose" has meaning. Experts judge the design against that purpose, not against their personal taste.

### 7.5 Rating conditions

- Individual sessions; experts do not discuss designs during main rating.
- A4 colour prints at a consistent size, or a calibrated screen at 100% zoom for wide formats; the medium is recorded.
- Each session lasts no more than 90 minutes, with a break at 45 minutes.
- Designs are presented in the expert's randomised order, 25 per block.
- No DesignScore output, no principle auto-scores and no other expert's sheet is visible.
- Confidence (1–5) and an optional short comment are recorded per design.

---

## 8. Expert assessment procedure

| Step | Action | Output |
|---|---|---|
| 1 | Confirm consent, independence declaration and session conditions | Signed T1.2, T1.5 |
| 2 | Brief the expert on the rubric using the pilot anchors; do not discuss specific main-sample designs | Briefing note |
| 3 | Rate 25 designs; record nine scores, confidence and comment | T1.4 |
| 4 | Break for at least 15 minutes | Session log |
| 5 | Repeat until all 100 are rated across four sessions | Completed T1.4 |
| 6 | Submit sheets to the student; no changes permitted afterwards | Locked rating file |
| 7 | Student transcribes into `ratings_E#.csv` and double-checks 10% against the paper sheet | Verified CSV |

**Locking:** the paper sheets are scanned and stored; the CSV is hashed. Any later correction is entered in the correction log with the original value retained.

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

One row per design. Required columns:

| Column | Type | Source |
|---|---|---|
| `design_id` | text | T1.3 |
| `analysis_id` | integer | T1.6 |
| `expert_1` | number or blank | `ratings_E1.csv` |
| `expert_2` | number or blank | `ratings_E2.csv` |
| `expert_3` | number or blank | `ratings_E3.csv` |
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
2. A design with fewer than two expert ratings is excluded from the primary analysis and reported.
3. Do not exclude a design because its scores disagree. Exclusions must follow Section 6.3 or a pre-specified data-quality rule.
4. Do not transform the combined score. It is already 0–100 and discrete; ties are handled by average ranks.
5. Record every exclusion, with reason, before computing rho.

### 10.3 Data integrity checks

| Check | Expected | Action if it fails |
|---|---|---|
| Designs in sample | 100 | Reconcile T1.3 against the paired dataset |
| Expert rows per design | 3 | Investigate missing sheet entries |
| Analysis rows | 100 | Re-run only the missing upload; never duplicate |
| Score ranges | 0–100; NIMA 0–10 | Correct transcription error |
| Duplicate filenames | 0 | Re-upload with the design identifier |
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

With n = 100 and a point estimate of 0.60, the approximate 95% confidence interval is about **0.46 to 0.71**. The point estimate meets the target, but the interval shows that the true agreement could be materially lower.

Therefore:

- report rho to three decimal places with its interval;
- never report "rho = 0.6, therefore 60% accurate" — rho is not a percentage of accuracy;
- state the sample size and the number of pairs actually used;
- report the bootstrap seed and the number of resamples so the interval is reproducible.

### 11.6 What significance does and does not mean

With n = 100, a rho of 0.60 is far from zero and would be statistically significant at conventional levels. Significance answers "is there an association?" The assignment asks "is the association at least 0.60?" Those are different questions, and only the second is the decision rule.

---

## 12. Analysis plan

### 12.1 Primary analysis

1. Compute expert mean per design.
2. Compute Spearman's rho between `expert_mean` and `combined_score` across 100 designs.
3. Compute a 95% percentile bootstrap confidence interval: 10,000 resamples, seed recorded, pairs resampled.
4. Report n, rho, interval, and the number of tied pairs.

### 12.2 Secondary analyses

| Analysis | Purpose | Reporting |
|---|---|---|
| Per-expert rho (E1, E2, E3 separately) | Detects one expert driving the result | Three coefficients with intervals |
| Expert mean versus `cv_overall` | Is the rule-based component the source of agreement? | Coefficient with interval |
| Expert mean versus `ai_score` (CLIP) | Independent AI aesthetic agreement | Coefficient with interval and n where non-null |
| Expert mean versus `nima_score` | Second AI opinion | Coefficient with interval and n |
| Inter-rater reliability among experts | Was there a shared standard to agree with? | ICC(2,k) or Kendall's W with interpretation |
| Pairwise expert rho | Identifies a divergent rater | 3 × 3 matrix |
| Band agreement | Do the quality bands correspond to expert bands? | Cross-tabulation and simple agreement percentage |
| Sensitivity: complete cases only | Removes renormalisation effects | rho on designs where all three components contributed |
| Sensitivity: expert median | Robust to one outlier rater | Coefficient |
| Sensitivity: excluding one expert at a time | Leave-one-rater-out stability | Three coefficients |

Inter-rater reliability is not optional. If the experts do not agree with each other, a correlation with their mean is difficult to interpret, and the thesis must say so rather than presenting a single favourable number.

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
| Experts see the eight principle names | Construct | Principle labels may prime a DesignScore-like decomposition | Present the rubric as quality dimensions without showing system scores |
| Range restriction | Statistical conclusion | Homogeneous quality weakens rho | Sample weak, average and strong designs across strata |
| Ties in integer scores | Statistical conclusion | The simple formula misstates rho under ties | Average ranks and Pearson-on-ranks |
| Fatigue and drift | Internal | Later designs rated differently | Four blocks, 90-minute cap, randomised order, comment field |
| Anchoring on the first designs | Internal | Early impressions set a standard | Randomised order per expert; calibration on separate designs |
| Halo effect | Construct | One salient feature drives all eight ratings | Independent rating of dimensions; confidence field; pilot discussion |
| Criterion contamination | Construct | Experts may have used DesignScore before | Independence declaration; rating before scoring; no outputs shown |
| Sample not representative of Malawi | External | Results generalise only to the sample | Describe the sample precisely; avoid national claims; Challenge 4 widens context coverage |
| Single scoring environment | External | Model versions and hardware differ elsewhere | Record commit, weights, runtime; state the environment in every table |
| Model availability drift | Internal | Some designs scored with two components | Record `combined_meta`; report complete-case sensitivity |
| Researcher transcription error | Internal | A mistyped score changes a rank | Double entry of 10%; hash the CSV; keep paper sheets |
| Publication bias in reporting | Reporting | Only favourable coefficients reported | Pre-specify all analyses here; report all |

---

## 14. Ethics and data protection

- Experts sign an informed consent form covering purpose, voluntariness, withdrawal, confidentiality, storage and reporting.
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
| Expert recruitment | Student | 2–3 weeks | Approval; start early |
| Calibration pilot | 3 experts, student | 1 day plus 45-minute meeting | Experts confirmed; sample frozen |
| Main ratings | 3 experts | 2 weeks (about 8 hours each) | Pilot complete; sheets printed |
| DesignScore scoring | Student | 3 days | Ratings locked |
| Export and preparation | Student | 2 days | Scoring complete |
| Analysis | Student | 3 days | Paired dataset |
| Reporting | Student | 1 week | Analysis |

Total elapsed time is dominated by recruitment and ethics, not by analysis. Start WP3 (recruitment) on the first day.

---

## 16. Limitations of the eventual claim

Even a result above 0.60 supports a narrower claim than "DesignScore is trustworthy". The report must state:

1. **Agreement is with three experts on 100 purposively sampled designs**, not with experts in general.
2. **Spearman measures ordering, not accuracy or calibration.** A system can rank correctly while its absolute scores are systematically too high or too low.
3. **The AI components are pretrained and unmodified.** No fine-tuning was performed, and agreement does not establish fitness for graphic-design assessment.
4. **The sample is Malawian and purposive**, so generalisation beyond the described contexts is not supported.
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

- I am being asked to rate 100 graphic designs, plus 10 calibration designs, on overall quality and eight design principles.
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

| Design ID | File name | Original format | Pixels (W×H) | Aspect | Primary purpose | Secondary purpose | Origin category | Language(s) on design | Source reference | Permission reference | Duplicate check | Included (Y/N) | Exclusion reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D001 | | | | | | | | | | | | | |
| D002 | | | | | | | | | | | | | |
| … | | | | | | | | | | | | | |
| D100 | | | | | | | | | | | | | |

### T1.4 Expert rating sheet (one per expert per design block)

Expert ID: ______  Block: ______  Date: ______  Medium: print / screen

| Design ID | Contrast | Color Harmony | White Space | Alignment | Typography | Readability | Layout | Visual Hierarchy | Overall 0–100 | Confidence 1–5 | Fit to stated purpose 1–5 | Comment (optional) | Start time | End time |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| | | | | | | | | | | | | | | |

Instruction printed on every sheet: *Rate each dimension independently. The overall score is your holistic judgement; do not calculate it as an average of the eight dimensions.*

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
