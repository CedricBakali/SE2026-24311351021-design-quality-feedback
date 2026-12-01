# Challenge 2 — Actionable and Understandable Feedback

**Project:** An AI-Based Graphic Design Quality Assessment and Feedback System for Improving Digital Creative Skills in Malawi  
**System:** DesignScore  
**Assignment token:** CB21-G3PN-TG26  
**Document status:** PROPOSED METHODOLOGY — NO PARTICIPANT, RESPONSE OR RESULT EXISTS  
**Parent document:** [Evaluation pack README](README.md)

---

## 1. Status and evidence rule

**Current position: TEXT FEEDBACK IMPLEMENTED; REGION HIGHLIGHTING NOT IMPLEMENTED; COMPREHENSION NOT MEASURED.**

| Element | Status |
|---|---|
| Text feedback for eight principles | IMPLEMENTED |
| Plain-language labels and explanations | IMPLEMENTED |
| Top-three improvements ordered weakest-first | IMPLEMENTED |
| One headline improvement | IMPLEMENTED |
| Four-category suitability text | IMPLEMENTED |
| Full report and PDF | IMPLEMENTED |
| **Region highlighting on the uploaded image** | **NOT IMPLEMENTED** |
| Evaluation with ordinary users | NOT CONDUCTED |
| Comprehension, actionability, SUS | NOT MEASURED |

The assignment asks for two things that must not be conflated: feedback that is **specific and actionable** for contrast, alignment, typography and hierarchy, with **relevant image regions highlighted**; and feedback that ordinary users can understand.

DesignScore currently provides **text-based feedback only**: plain-language labels and explanations for the eight principles, up to three improvement suggestions, one headline improvement and four-category suitability text. It does **not** visually identify or highlight the exact areas of a design that need improvement. Region highlighting is **MISSING / NOT IMPLEMENTED** and is recorded below as an unmet requirement, not as something ready for evaluation.

This document therefore evaluates the clarity, usefulness and actionability of the **text** feedback that exists, and specifies the missing capability separately as future work. It never reports a proposed overlay as if it were on screen, and it never claims the unmet region-highlighting requirement has passed validation.

---

## 2. What the application implements today

Verified against the repository and the requirements specification (FR-016 to FR-020, FR-022).

### 2.1 The ordinary-user result page

| Element | What the user sees | Behaviour |
|---|---|---|
| Overall Design Score | One combined 0–100 number with `/100` | Absent when no component is available; the page then shows a note instead of a number |
| Quality label | Excellent / Very good / Good / Fair / Needs improvement | Fixed thresholds |
| Appearance comment | One or two sentences built from the strongest and weakest principles | Varies with the actual analysis |
| The one improvement that matters most | A single action sentence | Taken from the weakest principle |
| Suitability | Four categories: social media, printing, professional use, general digital sharing | Each with an outcome and short reason |
| Detailed assessment | Collapsible panel | Eight areas, each scored out of 100, with plain-language text; no CV/CLIP/NIMA numbers or model names |
| Reports | Full report page and downloadable PDF | Same context as the result page, role-gated |

### 2.2 The feedback wording

- Each of the eight principles has a plain label, a meaning sentence, three band sentences and one imperative action.
- Plain labels deliberately avoid jargon: for example "How easy things are to see" rather than "Contrast".
- Strengths are principles scoring at least 75; weaknesses are below 60; improvements are ordered weakest-first and capped at three.
- The wording is generated from stored scores. It does not invent a score, and it does not name the AI models in the ordinary view.
- A `PRINT_DISCLAIMER` travels with printing outcomes, stating that the system cannot confirm DPI.

### 2.3 What is missing for this challenge

| Requirement | Position |
|---|---|
| Feedback specifically about contrast | Present as a principle band sentence and action, but not tied to a location |
| Feedback specifically about alignment | Present at principle level only |
| Feedback specifically about typography | Present at principle level only |
| Feedback specifically about hierarchy | Present at principle level only |
| **Relevant image regions highlighted** | **Absent. No coordinates, overlays or annotations are produced or stored.** |
| Evidence that ordinary users understand and can act on the feedback | Absent |

The existing gap analysis reaches the same conclusion: text advice alone does not satisfy the region-highlighting requirement.

**The existing validation scaffold does not apply to this challenge.** `scripts/validate_clip.py` averages repeated human ratings for the same image and correlates them with `analyses.ai_score` (the CLIP estimate only). It measures nothing about feedback clarity, usefulness, actionability or region highlighting, and must never be presented as validating Challenge 2.

---

## 3. What the assignment requires

| Requirement | Interpretation used here |
|---|---|
| Feedback is specific | It identifies a named design aspect and says what is wrong or right, rather than offering generic praise |
| Feedback is actionable | A reader can state a concrete change they could make |
| Covers contrast, alignment, typography and hierarchy | Each of the four must be addressed where the design has a relevant weakness |
| Relevant regions highlighted | The area of the design the advice refers to is visually indicated on the image |
| Understandable to ordinary users | Users with little or no design training can interpret the score and the advice without help |

**DECISION (Option A) — visual region highlighting is not built.** The project owner has decided to keep the application unchanged: no coordinates, masks, bounding boxes, overlays or visual annotations will be added. Reading (a) — the interface drawing overlays on the uploaded image — is therefore **MISSING / NOT IMPLEMENTED** and cannot be met by the evaluated build.

This protocol evaluates the text feedback that exists. Task 6 records whether the text helps a reader locate the area in words. That localisation proxy is a descriptive observation only; it does **not** satisfy reading (a), it is not a pass/fail measure, and it is never reported as evidence that region highlighting passed validation. Region highlighting remains a documented future improvement (Section 14).

---

## 4. Evaluation questions

| ID | Question | Evidence used |
|---|---|---|
| EQ1 | Can an ordinary user find and interpret the overall score and its quality label? | Task 1–2, comprehension items |
| EQ2 | Can an ordinary user state what the design does well? | Task 3 |
| EQ3 | Can an ordinary user identify the single most important improvement and describe how to make it? | Tasks 4–5, actionability rubric |
| EQ4 | Does the text feedback help an ordinary user locate the part of the design it concerns? (Visual region highlighting is NOT IMPLEMENTED and is not evaluated as met.) | Task 6, reported descriptively |
| EQ5 | Can an ordinary user interpret the suitability outcomes without over-trusting them? | Task 7, critical-misunderstanding count |
| EQ6 | Is the wording free of unexplained jargon, and does the detailed view remain discoverable without overwhelming the default view? | Task 8, questionnaire, observation |
| EQ7 | Where does the feedback fail to be specific or actionable? | Think-aloud themes, failure log |

---

## 5. Research design

**Design:** mixed-methods, task-based usability evaluation with a concurrent think-aloud, followed by a structured questionnaire.

**Rationale:**

- Task performance shows whether users can *do* something, not merely whether they say they like it.
- Think-aloud explains *why* a task failed, which a questionnaire cannot.
- A short comprehension quiz produces a comparable accuracy score across participants.
- SUS provides a standard, benchmarkable usability measure.

**Sample:** 10–12 ordinary users is the target. The achieved number is whatever actually completes the protocol, and it is reported as a raw count with its denominator. Below 10 completions the study is reported as a pilot and no criterion is declared met. This is a small, purposive sample, appropriate for formative usability evaluation; it supports description and diagnosis, not population inference, and no percentage computed on 10–12 participants is treated as strong statistical evidence. The report must say so.

**Comparison:** each **participant is the sampling unit**. Design strength (strong, typical, weak) is a repeated condition measured **within** each participant, and every task is administered on every design in a counterbalanced order (Section 8). It is not a controlled experiment and no causal claim is made.

**Setting:** a quiet room, one participant at a time, on the participant's own or a provided laptop, with the application running locally.

---

## 6. Participants

### 6.1 Inclusion criteria

1. Aged 18 or over.
2. Little or no formal graphic-design training (no design qualification and no professional design role).
3. Comfortable using a web browser.
4. Able to read English, since the interface is English-only.
5. Has not previously used DesignScore.
6. Gives written informed consent.

### 6.2 Proposed mix

| Participant group | Target | Purpose |
|---|---:|---|
| Students outside design disciplines | 4 | The core ordinary-user group |
| Small-business owners or entrepreneurs | 2 | Social-media and printing use |
| Teachers or education students | 2 | Classroom and learner communication |
| Administrators or office staff | 2 | Professional documents and reports |
| Community or church communication volunteers | 2 | Public information material |

Twelve is the ceiling for scheduling; ten is the minimum target. If fewer than ten complete the protocol, the study is reported as a pilot and no criterion is declared met. The achieved count for each group is reported exactly as collected; the group mix is a recruitment plan, not a result.

### 6.3 Recruitment and consent

- Recruit by approach, not by coercion; students of the researcher are excluded.
- Provide the participant information sheet (T2.10) at least 24 hours before the session where possible.
- Obtain written informed consent using T2.10 **before** any task begins. Consent covers participation, audio recording, anonymised quotation, data retention and withdrawal.
- T2.10 is a blank template. No consent form, signature, participant record or completed response exists yet, and none may be pre-filled or recorded in this pack in advance of an actual session.
- Explain that the evaluation is of the system, not of the participant, and that a design may receive a low score.
- Explain that DesignScore gives software guidance, not professional certification, and that its AI components are not scientifically validated.
- Explain that the system does not highlight regions on the image, so the study is about the clarity and usefulness of the written advice.
- Participants may stop at any time and may ask for their data to be withdrawn before analysis.

---

## 7. Test materials

### 7.1 Test designs

Three designs per participant, chosen so that the feedback differs meaningfully:

| Design | Intended profile | Why it is included |
|---|---|---|
| T2-D1 | Strong | Tests whether the system recognises strengths and whether users can say what works |
| T2-D2 | Typical, mixed | The common case; some strengths, at least one clear weakness |
| T2-D3 | Weak with a specific, visible defect | Tests whether the improvement advice is actionable and locatable |

**Selection rules:**

- Designs come from the Challenge 1 sample (with the creator's permission) or are created for the test with written permission.
- The three designs must have different weakest principles, so that participants see different advice. At least one must be weak in contrast, one in alignment or typography, and one in hierarchy or white space.
- The design's stated purpose is recorded and shown to the participant, because suitability guidance depends on purpose.
- Designs must not contain personal data or offensive content.
- The expected weakest principle is recorded from the system's own detailed assessment **before** the sessions, for comparison with what participants identify. This is a check on the feedback, not a substitute for expert judgement.
- The order in which the three designs are shown is **counterbalanced** across participants: the six possible orders of T2-D1, T2-D2 and T2-D3 are assigned as evenly as the achieved sample allows, and the order used is recorded in T2.6. Design strength is therefore not confounded with task order or with fatigue.

### 7.2 Other materials

| Item | Purpose |
|---|---|
| Laptop with the application and an isolated study database | Runs the session |
| Three prepared assessments, one per test design, in the study account | Avoids upload time during tasks; the upload task is tested once, separately |
| Task booklet (T2.2) | Standard instructions |
| Observation sheet (T2.6) | Records behaviour and quotes |
| Comprehension quiz (T2.4) | Measures understanding |
| Post-session questionnaire and SUS (T2.5) | Measures perceived usability |
| Audio recorder or note-taker | Captures think-aloud, with consent |
| Printed PDF of one report | Tests the downloaded report |
| Timer | Time on task |

---

## 8. Session protocol

Total: 50–60 minutes.

| Phase | Duration | Activity | Notes |
|---|---:|---|---|
| 1. Welcome and consent | 5 min | Information sheet, questions, signature | No task hints |
| 2. Warm-up | 3 min | Show the dashboard; ask the participant to describe what they think it is for | Not scored |
| 3. Upload task | 5 min | Participant uploads one prepared design and reaches the result | Tests the end-to-end path once |
| 4. Design block 1 | 10 min | Tasks 1–7 on the first design; think aloud | Design order counterbalanced; moderator silent except neutral prompts |
| 5. Design block 2 | 10 min | Tasks 1–7 on the second design; think aloud | Same tasks, different design |
| 6. Design block 3 | 10 min | Tasks 1–7 on the third design; think aloud | Same tasks; the weak design shows a clear defect |
| 7. Detailed view and PDF | 5 min | Task 8 | Completed once; discovery of the collapsible panel |
| 8. Questionnaire and SUS | 8 min | Self-completed | No discussion of answers |
| 9. Debrief | 3 min | Clarify misunderstandings, thank, explain use of data | Critical misunderstandings are recorded **before** this phase and **after** it, separately (Section 10.4) |

**Why every task runs on every design.** Assigning Tasks 1–4 only to the strong and typical designs and Tasks 5–7 only to the weak design would confound the task with the design. Tasks 1–7 are therefore read once per design (21 task instances per participant); Task 8 is completed once. Design order is counterbalanced as described in Section 7.1.

### 8.1 Moderator rules

- Read the task wording from the booklet verbatim.
- Use only neutral prompts: "What are you thinking?", "What would you do next?", "Can you say more about that?"
- Do not name the principle, point at the screen area, or confirm an answer during a task.
- If a participant is stuck for 60 seconds, offer one generic hint ("Try looking at the main result area") and record it.
- Do not defend the system or explain the score during the task.
- At the end, correct any misunderstanding that matters (especially about printing guarantees).

---

## 9. Tasks

Tasks are written in plain language and avoid design jargon. Tasks 1–7 are read once per design, so each participant completes them three times; Task 8 is completed once. Success is judged per task instance and reported as counts with the denominator stated.

| ID | Task (read aloud) | Success criterion | Measures |
|---|---|---|---|
| T1 | "Find the score this design was given and tell me what it is." | States the correct number within 60 s | Success, time |
| T2 | "In your own words, what does that score tell you about the design?" | Interpretation consistent with the quality label and the system's explanation | Comprehension C2 |
| T3 | "Tell me one thing the design does well, according to the page." | Names a stated strength, or correctly says none is listed | Comprehension C3 |
| T4 | "What is the single most important thing the page says to improve?" | Identifies the headline improvement accurately; on a design with no listed weakness, "the page lists no improvement" is the correct answer | Comprehension C4, success |
| T5 | "What would you actually change to make that improvement?" | Gives a concrete change consistent with the advice | Actionability |
| T6 | "Point to the part of the design that advice is about." | Descriptive only: indicates the area, or explains why the text does not say where. Not scored as pass/fail and never reported as region highlighting being met | Localisation observation |
| T7 | "Would this design be suitable for printing? What about social media? Why?" | Matches the stated outcomes and gives a reason; does not claim a guarantee | Comprehension C7, critical misunderstanding |
| T8 | "Open the more detailed view and tell me one area's score. Then download the report and find the same advice in it." | Finds the collapsible panel and the PDF section unaided | Discoverability, success |

Task 6 deserves emphasis. DesignScore does not visually identify or highlight the area that needs improvement — region highlighting is **NOT IMPLEMENTED** (Section 14). Task 6 is therefore the closest available observation of how users cope with advice that names a principle but not a location, and it will often fail for that reason. A failure here is evidence for the gap, not evidence that the participant is inattentive, and it is never counted as the region-highlighting requirement being met.

---

## 10. Measures and scoring

### 10.1 Task performance

| Measure | Definition | Scale |
|---|---|---|
| Success | Completes the task to criterion without help | Unaided / aided / failed |
| Time on task | Seconds from task start to answer | Continuous; capped at 120 s |
| Errors | Wrong answer, wrong area, or contradictory statement | Count |
| Help | Number of moderator hints | Count |

### 10.2 Comprehension accuracy

Each comprehension item is scored:

| Score | Meaning |
|---:|---|
| 2 | Correct and complete |
| 1 | Partially correct, vague, or correct but missing the key qualifier |
| 0 | Incorrect, blank, or contradicts the page |

Items: C2 (score meaning), C3 (strength), C4 (headline improvement), C5 (concrete change), C6 (location), C7 (suitability for two destinations).

**Maximum total = 12** (six items × 2 points). There is no seventh comprehension item; a total of 14 is a documentation error and must not be used in T2.4 or in any analysis.

### 10.3 Actionability rubric

Applied to the participant's answer to Task 5, and separately to the system's own advice by two raters.

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Specific | Vague or absent | Names an aspect but not what to change | Names the aspect and the change |
| Localised | No indication of where | General area named | Specific element or region identified |
| Justified | No reason given | Reason implied | Reason tied to the design or the stated score |
| Feasible | Not possible in the tool or workflow | Possible with effort | Directly achievable by an ordinary user |

Report the four dimensions separately. Do not sum them into a single "actionability score" without also showing the components.

**Rater calibration and agreement.** Before rating the material, the two raters independently score the same three advice texts (about 10% of the material), compare their scores, and agree a written anchor for each 0/1/2 level; disagreements are resolved and the anchor sheet is retained. All remaining advice texts are then rated independently, without discussion. Agreement is reported as Cohen's kappa per dimension (with raw agreement), and the adjudicated values are used only after both original values have been stored. If kappa cannot be computed because of a degenerate distribution, raw agreement and the disagreement count are reported instead.

### 10.4 Critical misunderstandings

Count and describe any statement that would cause harm if acted on, for example:

- "The system guarantees this will print well."
- "This score means a professional designer approved it."
- "A low score means the design is worthless."
- "The AI looked at my design and knows it is bad."

A critical misunderstanding is recorded even if the task was otherwise completed.

**Record pre-debrief and post-debrief separately.** Each critical misunderstanding is logged at the moment it is observed (pre-debrief) and again after the debrief (post-debrief). The two counts are reported side by side: the pre-debrief count shows what the interface produced, the post-debrief count shows what remained after clarification. The debrief never erases a pre-debrief record, and a post-debrief count of zero does not erase a pre-debrief event.

### 10.5 Perceived usability

- Ten Likert items (1 = strongly disagree, 5 = strongly agree).
- Standard SUS, scored 0–100.
- Three open questions.

---

## 11. Success criteria

These thresholds are **proposed** and require supervisor approval before the study. They are stated in advance so that the result cannot be chosen after seeing the data.

| Criterion | Proposed threshold | Rationale |
|---|---|---|
| Task 1 success | ≥ 90% unaided | Finding the headline score is the minimum function |
| Task 4 success | ≥ 80% unaided | Identifying the main improvement is the core promise |
| Mean comprehension (C2–C5) | ≥ 1.5 of 2 | Most users understand most of the feedback |
| Actionability: specific | ≥ 80% of participants give a specific change | The advice must lead to an action |
| Localisation (Task 6) | Report only; no pass threshold | Region highlighting is absent, so a threshold would judge users for a system gap |
| SUS | ≥ 68 | Widely used "above average" benchmark |
| Critical misunderstandings | 0 after debrief | No participant should leave believing the system guarantees print quality |
| Jargon | No unexplained technical term in the ordinary view | Interface inspection plus participant questions |

**PENDING SUPERVISOR APPROVAL — the SUS benchmark.** 68 is the conventional average across many systems, not a target derived from this project. If the supervisor prefers a different benchmark, it must be fixed before data collection.

---

## 12. Questionnaire instruments

### 12.1 Post-task Likert items

1. The main score was easy to find.
2. I understood what the main score meant.
3. The page told me clearly what the design does well.
4. The page told me clearly what to improve first.
5. I would know what change to make next.
6. The advice was specific rather than general.
7. I could tell which part of the design the advice was about.
8. The suitability guidance was clear.
9. The detailed view was easy to find when I wanted it.
10. I would use this system again on my own designs.

### 12.2 Open questions

1. What was the most useful thing on the page?
2. What was confusing or missing?
3. If you could change one thing about the feedback, what would it be?

### 12.3 Standard SUS

Administered verbatim with "the system" replaced by "DesignScore". Scoring: odd items contribute (response − 1), even items contribute (5 − response); sum, multiply by 2.5.

---

## 13. Analysis procedure

### 13.1 Quantitative

1. Tabulate task success by task and design.
2. Report median and range of time on task; mean is sensitive to one slow participant.
3. Compute comprehension scores per item and overall; report the distribution, not only the mean.
4. Compute SUS per participant and the median across participants.
5. Count critical misunderstandings by type.
6. **Do not run inferential tests.** With 8–12 participants and three designs, a p-value would imply precision the design does not have. Report descriptive statistics and individual variation.

### 13.2 Qualitative

1. Transcribe the think-aloud and moderator notes.
2. Read all transcripts before coding.
3. Apply a deductive frame drawn from the feedback properties (specific, localised, justified, feasible, jargon-free), then add inductive codes for anything unanticipated.
4. Code in two passes, at least one week apart, to reduce drift.
5. Have a second coder independently code 20% of the material; report simple agreement and resolve disagreements by discussion.
6. Build themes with representative quotations, each tied to a participant ID and task.

### 13.3 Triangulation

For each theme, ask:

- Does the observation data support it (behaviour)?
- Does the questionnaire support it (self-report)?
- Does the comprehension score support it (performance)?

Where the three disagree, report the disagreement. Self-reported ease often coexists with task failure, and that combination is a finding.

### 13.4 Failure analysis

For every failed task, record:

| Field | Content |
|---|---|
| Task and design | T4 / T2-D2 |
| What the participant did | Looked at the suitability panel, then stopped |
| What the feedback said | The headline improvement text |
| Why it failed | Advice named a principle but not a location |
| Design implication | Add a location cue or an annotated region |
| Status | IMPLEMENTED FIX / PROPOSED / NOT ADDRESSED |

This table is the most useful output of the study, because it converts failures into specified improvements.

---

## 14. The region-highlighting gap

### 14.1 Current position

No region coordinates are computed, stored or rendered. The detailed assessment shows principle names and scores, not locations. Any statement that DesignScore "highlights problem areas" would be false.

### 14.2 What would be required (PROPOSED — not implemented, not evaluated)

| Component | Requirement | Notes |
|---|---|---|
| Region source | Derive candidate regions from existing detectors: MSER text regions for typography, edge profiles for alignment, quadrant density for white space, focal mass for hierarchy | The detectors already compute features; coordinates are not retained |
| Data model | Store regions as normalised coordinates with the principle and a short label | Must survive report and PDF rendering |
| Rendering | Draw non-destructive overlays on a copy of the upload; never modify the stored original | Accessibility: do not rely on colour alone; add labels and a list equivalent |
| Explanation | Each overlay carries the sentence it explains | Avoid decorative boxes that imply precision the heuristic does not have |
| Honesty | Label overlays as heuristic indications, not measurements | A box around "text" may be wrong; say so |
| Testing | Automated tests for coordinate validity, role visibility and PDF parity; usability retest with the same protocol | Not currently covered |

### 14.3 How the gap is reported

- In the results: "region highlighting was not implemented, so the assignment's localisation requirement is not met by the evaluated build."
- In the discussion: Task 6 results describe the practical consequence for users.
- In future work: the specification above, with the caveat that it must be evaluated, not merely built.

---

## 15. Threats to validity

| Threat | Type | Mitigation |
|---|---|---|
| Moderator leading the participant | Internal | Scripted prompts; no principle names; audio review of 20% of sessions |
| Small sample | External | Report as formative; no population claim |
| Participants are students | External | Recruit across five groups; describe the achieved mix |
| Novelty and politeness | Construct | Behavioural tasks, not only opinions; anonymised responses; emphasise that criticism is useful |
| Learning across three designs | Internal | Fixed order strong → typical → weak; note the order effect; do not compare designs statistically |
| Design difficulty confounding | Internal | Report per design; choose designs with different weakest principles |
| English-only interface | External | Record participants' first language; report comprehension differences descriptively |
| Screen size and device differences | Internal | Use one provided device for all sessions |
| Recording distortion | Internal | Field notes alongside audio; member-check the summary with two participants |
| Researcher coding bias | Construct | Second coder on 20%; keep the codebook; report disagreements |
| Social desirability in SUS | Construct | Self-completed, anonymous sheet; separate from the moderator |
| Over-generalising to "all ordinary users" | Reporting | State the sample precisely in every claim |

---

## 16. Resources

| Resource | Quantity | Time |
|---|---|---|
| Participants | 8–12 | 1 hour each |
| Moderator | 1 | About 12 hours plus analysis |
| Second coder | 1 | 4 hours |
| Room | 1 quiet space | 2 weeks of sessions |
| Laptop with the application | 1 | Provided |
| Printing (information sheets, consent, task booklets) | Per participant | — |
| Recording device | 1 | With consent |
| Tokens of appreciation | Per participant | Cost to be quoted and approved |

---

## 17. Templates

### T2.1 Participant register

| Participant ID | Group | Age band | First language | Design training (Y/N) | Device used | Session date | Consent ref | Recording consent | Completed (Y/N) |
|---|---|---|---|---|---|---|---|---|---|

### T2.2 Task booklet (participant copy)

> **DesignScore feedback study — participant tasks**
>
> You will look at three designs that have already been assessed. For each one, I will read a short task. Please say what you are thinking as you work. There are no wrong answers about you; we are checking whether the feedback is clear.
>
> 1. Find the score this design was given and tell me what it is.
> 2. In your own words, what does that score tell you about the design?
> 3. Tell me one thing the design does well, according to the page.
> 4. What is the single most important thing the page says to improve?
> 5. What would you actually change to make that improvement?
> 6. Point to the part of the design that advice is about.
> 7. Would this design be suitable for printing? What about social media? Why?
> 8. Open the more detailed view and tell me one area's score. Then download the report and find the same advice in it.

### T2.3 Design selection record

| Test design | Source / permission | Stated purpose | Pixels | Expected weakest principle (from system) | Expected strength | Why selected |
|---|---|---|---|---|---|---|

### T2.4 Comprehension scoring sheet

| Participant | Design | C2 score meaning (0–2) | C3 strength (0–2) | C4 main improvement (0–2) | C5 concrete change (0–2) | C6 location (0–2) | C7 suitability (0–2) | Total /14 | Notes |
|---|---|---|---|---|---|---|---|---|---|

### T2.5 Post-session questionnaire

Participant ID: ______  Date: ______

**Part A — Likert (1 = strongly disagree, 5 = strongly agree)**

| # | Statement | 1 | 2 | 3 | 4 | 5 |
|---|---|---:|---:|---:|---:|---:|
| 1 | The main score was easy to find. | | | | | |
| 2 | I understood what the main score meant. | | | | | |
| 3 | The page told me clearly what the design does well. | | | | | |
| 4 | The page told me clearly what to improve first. | | | | | |
| 5 | I would know what change to make next. | | | | | |
| 6 | The advice was specific rather than general. | | | | | |
| 7 | I could tell which part of the design the advice was about. | | | | | |
| 8 | The suitability guidance was clear. | | | | | |
| 9 | The detailed view was easy to find when I wanted it. | | | | | |
| 10 | I would use DesignScore again on my own designs. | | | | | |

**Part B — Open questions**

1. What was the most useful thing on the page?
2. What was confusing or missing?
3. If you could change one thing about the feedback, what would it be?

**Part C — SUS** (administered on a separate sheet, scored separately)

### T2.6 Observation sheet

| Time | Task | Design | What the participant did | Success (U/A/F) | Errors | Hints | Quote | Observer note |
|---|---|---|---:|---|---:|---:|---|---|

### T2.7 Actionability rating sheet (system advice, rated independently)

| Design | Principle | Advice text | Specific (0–2) | Localised (0–2) | Justified (0–2) | Feasible (0–2) | Rater | Comment |
|---|---|---|---|---|---|---|---|---|

### T2.8 Failure-to-requirement log

| # | Task | Design | Feedback shown | Failure observed | Cause | Design implication | Status |
|---|---|---|---|---|---|---|---|

### T2.9 Results summary

| Measure | Target | Result | Met? |
|---|---|---:|---|
| Task 1 success | ≥ 90% | PENDING | PENDING |
| Task 4 success | ≥ 80% | PENDING | PENDING |
| Mean comprehension C2–C5 | ≥ 1.5 / 2 | PENDING | PENDING |
| Specific action stated | ≥ 80% | PENDING | PENDING |
| SUS median | ≥ 68 | PENDING | PENDING |
| Critical misunderstandings | 0 | PENDING | PENDING |
| Region highlighting | Required | NOT IMPLEMENTED | No |

---

## 18. References

Brooke, J. (1996). SUS: A "quick and dirty" usability scale. In P. W. Jordan, B. Thomas, B. A. Weerdmeester, & I. L. McClelland (Eds.), *Usability evaluation in industry* (pp. 189–194). Taylor & Francis.

Braun, V., & Clarke, V. (2006). Using thematic analysis in psychology. *Qualitative Research in Psychology, 3*(2), 77–101. https://doi.org/10.1191/1478088706qp063oa

International Organization for Standardization. (2018). *ISO 9241-11:2018 Ergonomics of human-system interaction — Part 11: Usability: Definitions and concepts*.

Krug, S. (2014). *Don't make me think, revisited: A common sense approach to web usability* (3rd ed.). New Riders.

Nielsen, J. (1993). *Usability engineering*. Academic Press.

Sauro, J., & Lewis, J. R. (2016). *Quantifying the user experience: Practical statistics for user research* (2nd ed.). Morgan Kaufmann.

Shneiderman, B., Plaisant, C., Cohen, M., Jacobs, S., Elmqvist, N., & Diakopoulos, N. (2016). *Designing the user interface: Strategies for effective human-computer interaction* (6th ed.). Pearson.

---

**Status: PARTIALLY IMPLEMENTED; COMPREHENSION NOT MEASURED — PENDING APPROVAL AND EXECUTION.**
