# Challenge 4 — Malawian Cultural Fairness

**Project:** An AI-Based Graphic Design Quality Assessment and Feedback System for Improving Digital Creative Skills in Malawi  
**System:** DesignScore  
**Assignment token:** CB21-G3PN-TG26  
**Document status:** PROPOSED METHODOLOGY — NO MALAWIAN SAMPLE, REVIEW OR RESULT EXISTS  
**Parent document:** [Evaluation pack README](README.md)

---

## 1. Status and evidence rule

**Current position: NOT MEASURED.**

| Element | Status |
|---|---|
| Generic rule-based design heuristics | IMPLEMENTED |
| English-language interface and feedback | IMPLEMENTED |
| Pretrained CLIP and NIMA components | IMPLEMENTED (inference only) |
| Malawian design sample | NOT ASSEMBLED |
| Cultural relevance review | NOT CONDUCTED |
| Systematic-penalty analysis | NOT RUN |
| Fairness claim or mitigation record | NONE |

No cultural finding, community judgement, reviewer conclusion or expert opinion exists for this project. Nothing here suggests that DesignScore is unbiased, and nothing suggests that it is biased. The position is that the question has not been examined.

The assignment permits either a demonstrated audit **or** a documented mitigation. This document supplies the audit method and a mitigation register that can be completed if the audit finds a problem, or if the audit cannot be completed and the limitation must be documented instead.

---

## 2. What the challenge asks, and what it can establish

### 2.1 The requirement

> Audit Malawian designs for systematic penalties, or document mitigation.

Three words carry the weight:

- **Audit** — a structured, documented examination against stated criteria, not an impression.
- **Systematic** — a pattern that persists across designs of comparable quality, not a single unfavourable score.
- **Penalty** — a lower assessment attributable to context rather than to the design's quality.

### 2.2 What this audit can establish

- Whether, on a defined sample, designs from particular communication contexts receive combined scores that differ systematically from what their expert-judged quality would predict.
- Whether the feedback text contains advice that is inappropriate, irrelevant or culturally loaded for particular contexts.
- Whether specific detectors behave differently for common Malawian design conventions, such as dense public-information posters or multilingual layouts.
- A documented set of mitigations and residual uncertainties.

### 2.3 What it cannot establish

- That DesignScore is fair for all Malawian design, in all regions, languages and purposes.
- That any community's design culture is inferior or superior.
- That a non-significant result proves the absence of bias; small samples can miss real effects.
- That a fair score is a good score: a system can treat every context equally badly.

### 2.4 Framing rule

The unit of analysis is the **design in its stated communication context**, not a community's culture. The audit asks whether the system's measurement changes with context. It never ranks communities, never treats one visual tradition as the standard, and never labels a design "culturally incorrect".

---

## 3. What the system implements today

| Component | Behaviour | Potential fairness relevance |
|---|---|---|
| Contrast | WCAG relative luminance of the two most prominent colours plus tonal spread | Assumes text/background separation is the dominant readability cue; dense information posters may be penalised |
| Color Harmony | Colour-wheel relationships plus saturation penalties | Assumes a small, deliberate palette; festive or high-saturation palettes may be marked down |
| White Space | Canny edge density and quadrant balance | Assumes quiet space is desirable; information-dense public notices may read as cramped |
| Alignment | Column and row edge profiles | Assumes a small number of strong guides; hand-made or collage layouts may score low |
| Typography | MSER text-region height clustering into size tiers | Tuned to Latin-script text detection; other scripts and mixed-script layouts may be under-detected |
| Readability | Weighted blend of contrast, white space and typography | Inherits the assumptions above |
| Layout | Rule-of-thirds balance and detail near intersections | A Western compositional convention presented as general |
| Visual Hierarchy | Focal dominance and headline-high position | Assumes a single dominant headline near the top |
| CLIP | Pretrained on web-scale image–text pairs; English antonym prompts | Training data and prompt language may encode Western visual norms |
| NIMA | Pretrained on the AVA photographic dataset | AVA is a photographic aesthetics dataset, not a graphic-design dataset |
| Suitability | Pixel dimensions, aspect ratio, format and score | Assumes particular print and platform standards; local print practice may differ |
| Feedback wording | English, plain-language labels | May be unclear to users who read Chichewa or another language more comfortably |

These are hypotheses about where bias could arise. None has been tested. Listing them is not evidence of bias; it is the reason an audit is needed.

---

## 4. Audit questions

| ID | Question | Evidence |
|---|---|---|
| FQ1 | After accounting for expert-judged quality, do designs from different communication contexts receive systematically different combined scores? | Residual analysis |
| FQ2 | Does the feedback text give advice that is inappropriate or irrelevant for particular contexts? | Structured text review |
| FQ3 | Do the detectors behave differently for locally common layouts, information density and multilingual text? | Per-principle analysis, visual inspection |
| FQ4 | Do reviewers from the relevant contexts judge the system's advice as respectful and usable? | Review panel |
| FQ5 | What mitigations are required, and what residual uncertainty remains? | Mitigation register |

---

## 5. Sampling strategy

### 5.1 Principle

Sample by **documented communication context**, not by assumed ethnic or regional visual style. A context is defined by purpose, audience, channel and language — things that can be observed and recorded. This avoids turning a diverse population into a stereotype.

### 5.2 Context strata

| ID | Context | Examples | Target n |
|---|---|---|---:|
| CTX1 | Public health or community campaign | Clinic notice, immunisation poster, sanitation campaign | 8 |
| CTX2 | Small-business promotion | Shop flyer, price list, market stall poster, service advert | 8 |
| CTX3 | Education | School notice, exam timetable, literacy campaign, university event | 8 |
| CTX4 | Religious or community announcement | Church programme, funeral announcement, community meeting | 8 |
| CTX5 | Civic or political communication | Voter education, ward meeting, candidate notice | 8 |
| CTX6 | Event or celebration | Wedding card, fundraiser, festival poster | 8 |
| CTX7 | NGO or development communication | Project report cover, infographic, beneficiary notice | 8 |
| CTX8 | Personal, portfolio or social identity | Graduation post, business profile graphic, social media poster | 8 |

Target: **64 designs**, minimum 48 with at least 6 per context. If a context cannot reach 6, it is reported as under-sampled rather than merged silently.

### 5.3 Regional, language and setting quotas

| Dimension | Categories | Minimum |
|---|---|---:|
| Region where the design was produced or used | Northern, Central, Southern | 12 each |
| Language(s) on the design | English only; Chichewa; other Malawian language (Tumbuka, Yao, Lomwe, Tonga, others); multilingual | 15 English-only; 15 Chichewa; 10 other; 10 multilingual |
| Setting | Urban or peri-urban; rural or district | 20 each |
| Format | Poster or flyer; social-media graphic; banner or report cover | 30; 20; 10 |
| Creator type | Student; small business; community organisation; NGO or public body | 15 each |
| Quality range | Weak, average, strong (by expert rating, after collection) | At least 12 in each third |

Quotas are minimums, not a rigid cross-tabulation. A design may satisfy several language or setting categories; the primary category is recorded and the others noted.

**Do not infer a design's region or language from its appearance.** Ask the creator or the commissioning organisation and record the answer.

### 5.4 Sources and permission

| Source | How designs are obtained | Permission |
|---|---|---|
| Student designers | Direct request through a class or society | Written permission from the creator |
| Small businesses | Approach with an information sheet | Written permission from the owner |
| Community and religious organisations | Approach the secretary or communications lead | Written permission from the organisation |
| NGOs and public bodies | Request published campaign material | Written permission; check the organisation's own rights |
| Social media | **Do not scrape.** Ask the creator directly | Written permission before download |

Publicly displayed posters are still protected by copyright. A photograph of a poster on a wall is not a substitute: perspective and lighting would corrupt the geometric analysis and would measure the photograph, not the design.

### 5.5 Inclusion and exclusion

Include when:

1. The design is a completed static graphic.
2. Its context, intended audience and language can be documented by the creator or commissioner.
3. Written permission exists for research use and anonymous reproduction.
4. The image is at least 800 px on the longest side and is the design file, not a photograph of it.
5. It contains no identifiable person without consent, and no content that would create a risk if described in the thesis.
6. It is not a near-duplicate of another included design.

Exclude perspective mock-ups, photographs of printed posters, animations, multi-page documents, heavily watermarked files and designs whose rights cannot be established.

### 5.6 Sample size rationale

Sixty-four designs give roughly eight per context. This is enough to describe a context's residuals with a confidence interval of about ±0.7 standard deviations of the residual, and not enough for a definitive test of small effects. The report therefore treats the audit as **descriptive and diagnostic**, states the interval, and avoids claiming that a non-significant difference proves fairness.

---

## 6. Metadata schema

One row per design (T4.2):

| Field | Type | Notes |
|---|---|---|
| `design_id` | text | `M001` onward |
| `context` | CTX1–CTX8 | Primary context |
| `context_secondary` | text | Optional |
| `purpose_statement` | text | The creator's own description of the design's job |
| `audience` | text | Who it is for, as described by the creator |
| `region` | North / Central / South | Where produced or used |
| `district` | text | Optional, for description only |
| `setting` | Urban/peri-urban / Rural | As reported |
| `language_primary` | text | As printed on the design |
| `language_secondary` | text | Optional |
| `format` | Poster/flyer, social, banner, report cover | Physical or digital |
| `pixels` | W × H | From the master |
| `creator_type` | Student, business, community, NGO/public | |
| `commissioned` | Y/N | Whether a client set the brief |
| `permission_ref` | text | Consent register reference |
| `identifiable_people` | Y/N | If yes, consent reference or blurring applied |
| `sensitive_content` | Y/N | Political, religious, bereavement, health |
| `notes` | text | Anything the reviewer needs to interpret the design |

Sensitive content flags exist so that reporting can aggregate rather than reproduce material that could embarrass or endanger anyone.

---

## 7. Cultural relevance criteria

### 7.1 Purpose

The rubric has two uses:

1. **Descriptive context profile** — records what the design is doing and for whom, so that reviewers can judge whether the system's advice fits.
2. **Feedback appropriateness review** — records whether the advice respects the context.

It is **not** a score of a community's culture, and it is not added to the DesignScore total.

### 7.2 The eight criteria

Each is rated 1–5, or marked N/A with a reason.

| # | Criterion | What a reviewer considers | A rating of 5 means | A rating of 1 means |
|---|---|---|---|---|
| 1 | Language and script | Is the language choice appropriate for the audience? Is the script rendered clearly? | Language and script fit the audience and are legible | Language excludes the audience or the script is unreadable |
| 2 | Imagery and representation | Do the images represent the intended audience respectfully and plausibly? | Representation is specific and respectful | Imagery is irrelevant, stereotyped or demeaning |
| 3 | Colour use in context | Does the palette carry the intended meaning in this context? | Colour supports the message and occasion | Colour clashes with the occasion or undermines legibility |
| 4 | Typographic convention | Does the type suit the medium and reading situation? | Type is appropriate and legible at the intended distance | Type is unsuitable, illegible or inappropriate to the occasion |
| 5 | Layout and information density | Is the amount and arrangement of information right for the purpose? | Density matches the job | Density makes the message unusable, or wastes the space |
| 6 | Local references and shared knowledge | Does the design use references its audience will recognise? | References are apt and inclusive | References are absent, imported or exclude the audience |
| 7 | Respect and harm avoidance | Does the design avoid demeaning, stigmatising or dangerous representations? | Respectful throughout | Harmful or stigmatising |
| 8 | Accessibility for the intended audience | Can the intended audience read it in its real setting (phone screen, wall, print)? | Legible and accessible in the stated setting | Unusable in the stated setting |

### 7.3 Guardrails against stereotyping

- Reviewers judge **the design against its stated purpose and audience**, not against a general idea of "African design".
- No criterion rewards or penalises the presence of "traditional" motifs, specific colours or specific languages.
- A design may legitimately use English, Chichewa, another language or a mixture; the question is fitness, not authenticity.
- Reviewers record a reason for every rating. A rating without a reason is not used.
- Disagreement between reviewers is recorded, not averaged away. A split panel is a finding.
- The words "authentic", "genuine", "typically Malawian" and "Westernised" are not used as evaluative labels in the report.

---

## 8. Review methodology

### 8.1 Three stages

| Stage | Who | What happens | Output |
|---|---|---|---|
| 1. Technical audit | Student | Run DesignScore on every design; collect metadata; compute residuals against expert ratings | Scored dataset |
| 2. Expert quality rating | Three raters (may reuse Challenge 1 experts, plus at least one Malawian design practitioner) | Blind holistic rating 0–100 per design, using the Challenge 1 rubric | Expert ratings |
| 3. Context review panel | 3–5 reviewers, including people from the sampled contexts | Structured review of the designs and of the system's feedback for a subsample | Rubric ratings, themes, mitigation proposals |

### 8.2 Expert rating in this challenge

The expert rating is used to establish **comparable quality**. Without it, a lower DesignScore in one context could simply mean weaker designs.

Procedure:

- Same blinding and independence rules as [Challenge 1](CHALLENGE_1_EXPERT_AGREEMENT.md).
- Raters see the design and its purpose statement, not the context label, to reduce expectation effects. The context is revealed only during analysis.
- Raters do not see DesignScore output.
- Ratings are locked before the audit analysis.

**PENDING SUPERVISOR APPROVAL — context blinding.** Hiding the context label prevents raters from applying expectations, but raters may infer the context from the design. Record whether they did, and treat the rating as context-aware if so.

### 8.3 Review panel

Composition (minimum three):

| Role | Contribution |
|---|---|
| Graphic designer practising in Malawi | Judgement of craft and local production constraints |
| Communications or public-information practitioner | Fitness for campaigns, print and community use |
| Community representative from a sampled context | Audience perspective and appropriateness |
| Language reviewer (if a language other than English features) | Script, wording and translation quality |
| Supervisor or independent academic (optional) | Process oversight |

Panel procedure:

1. Brief the panel on the purpose: to examine whether the system's advice fits the context, not to judge the community.
2. Present each design with its metadata and the system's feedback text.
3. Reviewers complete the rubric independently before discussion.
4. Discuss designs where ratings differ by two or more points; record the disagreement and its reason.
5. For each theme, propose a mitigation or state that none is feasible.
6. Sign the panel record (T4.8). No signature is fabricated; if a reviewer cannot attend, record absence.

### 8.4 Feedback text review

For a subsample of three designs per context (24 in total), two reviewers code the feedback text:

| Code | Definition |
|---|---|
| Appropriate | Advice fits the design's purpose and context |
| Context-insensitive | Advice is generically reasonable but ignores a constraint of the context |
| Contradictory | Advice conflicts with the design's purpose or with other advice |
| Jargon | Uses a term the intended audience would not understand |
| Culturally loaded | Assumes a convention that is not shared by the intended audience |
| Irrelevant | Addresses something the design does not contain |
| Accurate and specific | Names the right aspect and a workable change |

Report counts per code and context, with examples.

---

## 9. Procedure

| Step | Action | Output |
|---|---|---|
| 1 | Obtain approvals, including ethics and community permissions | Approval record |
| 2 | Build the candidate list with context, region and language metadata from creators | Candidate register |
| 3 | Secure written permission and record it | Consent register |
| 4 | Create lossless PNG masters; strip metadata; record hashes | Masters |
| 5 | Freeze the sample at 64 designs (minimum 48) | Frozen T4.2 |
| 6 | Expert panel rates designs blind to DesignScore | Expert ratings |
| 7 | Run DesignScore on every design in the isolated study database | Scored dataset |
| 8 | Export scores and compute residuals | T4.5 |
| 9 | Two reviewers code the feedback subsample | Coding sheet |
| 10 | Convene the review panel | T4.7, T4.8 |
| 11 | Analyse residuals, codes and panel findings | Analysis |
| 12 | Complete the mitigation register and limitations | T4.9, report |

---

## 10. Analysis

### 10.1 Why residuals

Comparing raw DesignScore means across contexts would be misleading: if public-health posters in the sample happen to be weaker, a lower mean would reflect design quality, not bias.

A residual removes the part of the score explained by quality:

1. Regress combined score on expert rating across all designs (or compute a matched expected value within quality bands).
2. For each design, `residual = combined score − predicted score`.
3. A positive residual means the system scored the design higher than its expert-judged quality predicts; a negative residual means lower.
4. Compare mean residuals across contexts.

The regression is a descriptive adjustment, not a causal model. With 64 designs and eight contexts, it cannot support strong inference.

### 10.2 Stratified comparison (recommended alongside)

Order designs by expert rating and divide into quality thirds. Within each third, compare the mean combined score of each context with the overall third mean. This is easier to explain and does not depend on a linear model.

Report both. If they agree, the finding is more credible; if they disagree, report the disagreement.

### 10.3 Operational definition of a systematic penalty

**PENDING SUPERVISOR APPROVAL.**

A context is flagged as showing a systematic penalty when all of the following hold:

1. Its mean residual is at most **−5 points**.
2. At least **70%** of its designs have a negative residual.
3. The pattern is not explained by a recorded difference in format, pixel size, text density or language mix.

A mean residual of at least **+5 points** with the same conditions is flagged as a systematic **advantage**, and reported with equal prominence. Favouring a context is also a fairness finding.

These thresholds are conventions, not statistical tests. They are fixed before analysis.

### 10.4 Per-principle and detector analysis

For each context, report the mean of each of the eight principle scores. This shows *where* a difference arises:

| Pattern | Interpretation to investigate |
|---|---|
| Low typography in multilingual designs | MSER may be missing non-Latin text or mixed scripts |
| Low white space in public-information posters | Edge density penalises information density regardless of purpose |
| Low colour harmony in festive palettes | Saturation penalty may treat occasion-appropriate colour as a fault |
| Low alignment in hand-made or collage layouts | Edge-profile heuristic assumes a grid |
| Low layout where the focal point is centred | Rule-of-thirds assumes off-centre composition |
| High scores for sparse, minimal designs | The heuristics may reward emptiness as such |
| No pattern | Report the absence, with the confidence intervals and sample limits |

### 10.5 Qualitative analysis

- Thematic analysis of panel transcripts and comments (Braun & Clarke, 2006; see [Section 16](#16-references)).
- Deductive codes from the eight criteria, plus inductive codes.
- Two coders for the feedback subsample; report agreement.
- Themes are reported with context and reviewer role, never as a community's collective voice.

### 10.6 Reporting rules

1. Never write "Malawian designs score lower". Write "on this sample, designs in context X had a mean residual of Y points (95% CI …)".
2. Never compare communities. Compare designs and contexts.
3. Report both penalties and advantages.
4. Report the sample's limitations in the same section as the finding.
5. Do not use the audit to claim that the system is culturally aware. At most, it can be described as "audited on this sample, with the following mitigations".
6. Where the panel disagreed, report the disagreement rather than a manufactured consensus.

---

## 11. Sources of bias

| Source | How it enters | Detection | Mitigation |
|---|---|---|---|
| Construct bias | Eight principles derive from a particular design-education tradition | Panel review; principle-level residuals | Document the construct; avoid claiming universality; consider context-aware thresholds |
| Sampling bias | Who submits designs and who can give permission | Compare achieved quotas with the plan | Report the achieved sample; recruitment across sources; no claim beyond it |
| Label bias | Expert raters share a training tradition | Inter-rater reliability; rater background | Mixed panel; record training; report per-rater results |
| Language and script bias | MSER and OCR-like detection tuned to Latin text | Typography scores by language | Test multilingual designs; flag under-detection; consider script-aware detection |
| Colour and print bias | RGB screen assumptions; k-means on sRGB | Palette and contrast scores by context | Record intended medium; avoid treating screen rendering as print truth |
| Model bias | CLIP web-scale data; NIMA AVA photographs | CLIP/NIMA residuals by context | Report components separately; do not attribute a combined difference to one source without evidence |
| Prompt-language bias | English antonym prompts | Compare English and Chichewa designs descriptively | Document; test translated prompts only as a separate, approved study |
| Criterion contamination | Reviewers see the system's advice before rating the design | Order of tasks in the panel | Rate the design first; reveal the feedback afterwards |
| Interpretation bias | Deficit framing of unfamiliar conventions | Review of report wording | Framing rules in Section 2.4; second reader for the findings section |
| Ecological fallacy | Treating a context mean as a statement about all its designs | Reporting at design level | Report distributions; avoid group-level generalisations |
| Researcher gatekeeping | The student chooses which designs are "representative" | Documented inclusion rules; quotas | Freeze the sample before scoring; record exclusions |
| Automation bias | Users and reviewers over-trusting the score | Panel discussion; Challenge 2 findings | State limits; show uncertainty; require human review for consequential use |

---

## 12. Mitigation register (PROPOSED)

No mitigation below has been implemented or evaluated. The register records options so that a finding can be answered with a documented response rather than an unrecorded change.

| ID | Mitigation | Addresses | Cost/effort | Status |
|---|---|---|---|---|
| M1 | Publish the audited sample, method and residuals in the thesis | Transparency | Low | PROPOSED |
| M2 | Add a context note to the report: the score is a heuristic and may not reflect every design tradition | Expectation management | Low | PROPOSED |
| M3 | Keep the eight principle scores visible in the detailed view so a user can see which rule drove the score | Explainability | Low | PROPOSED |
| M4 | Review the wording of advice for information-dense public notices; avoid "add white space" as a universal instruction | Context-insensitive advice | Medium | PROPOSED |
| M5 | Test script-aware text detection for Chichewa and mixed-script layouts | Typography bias | High | PROPOSED |
| M6 | Report CLIP and NIMA separately in the technical view so a model-driven difference is visible | Attribution | Low | PROPOSED (partly exists) |
| M7 | Offer a supervisor-approved context profile that adjusts interpretation, not the score | Construct bias | High | PROPOSED — requires design and approval |
| M8 | Provide a Chichewa feedback layer, reviewed by first-language speakers | Language access | High | PROPOSED |
| M9 | State that the system must not be used for high-stakes acceptance decisions without human review | Automation bias | Low | PROPOSED |
| M10 | Repeat the audit with a larger, probability-based sample | Sampling bias | High | PROPOSED — future work |

Status values: PROPOSED, APPROVED, IMPLEMENTED, EVALUATED. Only the last two may be described as present in the system.

---

## 13. Ethics and community engagement

1. **Permission before collection.** Every design is used with written permission from its creator or rights holder.
2. **No scraping.** Social-media designs are requested directly, not harvested.
3. **Sensitive content.** Political, religious, health and bereavement material is described in aggregate. Specific designs are shown only with permission.
4. **Identifiable people.** Faces are blurred or consent obtained. Consent for a design does not imply consent from everyone pictured in it.
5. **Community feedback.** Findings that concern a community are shared with the review panel before submission, and the panel may correct factual misdescriptions.
6. **No ranking.** The report does not rank regions, languages, religions or communities.
7. **Data protection.** Identity records are separated from analysis files; storage is access-controlled; a retention date is set. Where the Malawi Data Protection Act, 2024 applies, the lawful basis and retention arrangements are recorded.
8. **Right of reply.** A creator whose design is discussed may ask for the description to be corrected before submission.

---

## 14. Limitations

1. The sample is purposive and small; it cannot represent all Malawian design.
2. Context categories are a researcher's construct, however carefully defined.
3. The expert rating is itself culturally situated; using it as the quality benchmark imports its assumptions.
4. The residual method adjusts only for measured quality; unmeasured differences (brief constraints, budget, printing) remain.
5. A non-significant result is not proof of fairness.
6. The panel is small, and consensus is not truth.
7. The audit examines the current build; model or rule changes require re-audit.
8. No claim is made about language fairness beyond the languages sampled.
9. The audit does not test whether users trust or benefit from the system; that is Challenge 2 and future impact work.

---

## 15. Templates

### T4.1 Context taxonomy worksheet

| Context ID | Definition used | Example designs | Typical audience | Typical channel | Boundary cases and how classified |
|---|---|---|---|---|---|

### T4.2 Sample register

| Design ID | Context | Purpose statement | Audience | Region | District | Setting | Language(s) | Format | Pixels | Creator type | Commissioned | Permission ref | Identifiable people | Sensitive content | Included (Y/N) | Exclusion reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

### T4.3 Permission record

| Design ID | Rights holder | Relationship to design | Permission scope | Anonymous reproduction (Y/N) | Signature/date | Withdrawal window | Notes |
|---|---|---|---|---|---|---|---|

### T4.4 Cultural relevance rubric (per design, per reviewer)

| Design ID | Reviewer | C1 Language | C2 Imagery | C3 Colour | C4 Type | C5 Layout | C6 References | C7 Respect | C8 Access | Reason for any rating of 1–2 | N/A items and why |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|

### T4.5 Audit scoring sheet

| Design ID | Context | Expert mean | Combined | Predicted | Residual | Quality third | Typography | White Space | Color Harmony | Alignment | Layout | CLIP used | NIMA used | Notes |
|---|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|---|

### T4.6 Residual summary

| Context | n | Mean expert | Mean combined | Mean residual | 95% CI | Negative residuals (%) | Flag (penalty / advantage / none) | Evidence notes |
|---|---:|---:|---:|---:|---|---:|---|---|

### T4.7 Review panel guide

**Purpose.** To examine whether DesignScore's assessment and advice fit the communication context of each design, and to propose mitigations.

**Before the meeting.** Reviewers receive the design, its metadata and the feedback text, and complete the rubric independently. They do not see DesignScore's score.

**Questions for each design.**

1. What is this design trying to do, and for whom?
2. Is the design appropriate to that job? Which criteria support your view?
3. Read the system's advice. Is it accurate, specific and appropriate here?
4. Is any advice irrelevant, contradictory, jargon-filled or culturally loaded?
5. If you could change one sentence of the advice, what would it say?

**Closing questions.**

1. Which contexts are least well served by the current advice?
2. What could be changed without misleading users?
3. What must the report say about the limits of this audit?

### T4.8 Panel record

| Field | Entry |
|---|---|
| Date and location | PENDING |
| Reviewers present (IDs and roles) | PENDING |
| Designs reviewed | PENDING |
| Points of agreement | PENDING |
| Points of disagreement and reasons | PENDING |
| Proposed mitigations | PENDING |
| Residual uncertainty | PENDING |
| Reviewer signatures | PENDING |

### T4.9 Mitigation and finding register

| ID | Finding | Context(s) | Evidence | Severity | Mitigation | Owner | Status | Re-audit required (Y/N) |
|---|---|---|---|---|---|---|---|---|

---

## 16. References

Braun, V., & Clarke, V. (2006). Using thematic analysis in psychology. *Qualitative Research in Psychology, 3*(2), 77–101. https://doi.org/10.1191/1478088706qp063oa

Buolamwini, J., & Gebru, T. (2018). Gender shades: Intersectional accuracy disparities in commercial gender classification. *Proceedings of Machine Learning Research, 81*, 1–15.

Hall, E. T. (1976). *Beyond culture*. Anchor Books.

Hofstede, G. (2001). *Culture's consequences: Comparing values, behaviors, institutions and organizations across nations* (2nd ed.). SAGE.

Malawi Government. (2024). *Data Protection Act, 2024*. Government of Malawi.

Marcus, A., & Gould, E. W. (2000). Crosscurrents: Cultural dimensions and global web user-interface design. *Interactions, 7*(4), 32–46. https://doi.org/10.1145/345190.345238

Mehrabi, N., Morstatter, F., Saxena, N., Lerman, K., & Galstyan, A. (2021). A survey on bias and fairness in machine learning. *ACM Computing Surveys, 54*(6), Article 115. https://doi.org/10.1145/3457607

Meredith, W. (1993). Measurement invariance, factor analysis and factorial invariance. *Psychometrika, 58*(4), 525–543. https://doi.org/10.1007/BF02294825

National Statistical Office. (2019). *2018 Malawi population and housing census: Main report*. Government of Malawi.

Ntoutsi, E., Fafalios, P., Gadiraju, U., Iosifidis, V., Nejdl, W., Vidal, M.-E., Ruggieri, S., Turini, F., Papadopoulos, S., Krasanakis, E., Kompatsiaris, I., Kinder-Kurlanda, K., Wagner, C., Karimi, F., Fernandez, M., Alani, H., Berendt, B., Kruegel, T., Heinze, C., … Staab, S. (2020). Bias in data-driven artificial intelligence systems — An introductory survey. *WIREs Data Mining and Knowledge Discovery, 10*(3), e1356. https://doi.org/10.1002/widm.1356

Russo, P., & Boor, S. (1993). How fluent is your interface? Designing for international users. In *Proceedings of the INTERACT '93 and CHI '93 Conference on Human Factors in Computing Systems* (pp. 342–347). ACM. https://doi.org/10.1145/169059.169274

United Nations Educational, Scientific and Cultural Organization. (2005). *Convention on the protection and promotion of the diversity of cultural expressions*. UNESCO.

---

**Status: NOT MEASURED — PENDING APPROVAL AND EXECUTION.**
