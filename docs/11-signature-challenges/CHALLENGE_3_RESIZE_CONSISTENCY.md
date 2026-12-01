# Challenge 3 — Resize and Recompression Consistency

**Project:** An AI-Based Graphic Design Quality Assessment and Feedback System for Improving Digital Creative Skills in Malawi  
**System:** DesignScore  
**Assignment token:** CB21-G3PN-TG26  
**Document status:** PROPOSED METHODOLOGY — NO TRANSFORMATION RUN, NO RESULT  
**Parent document:** [Evaluation pack README](README.md)

---

## 1. Status and evidence rule

**Current position: NOT MEASURED.**

| Element | Status |
|---|---|
| A single combined score per upload | IMPLEMENTED |
| Preprocessing to a 1000 px longest side | IMPLEMENTED |
| Transformation test set | NOT CREATED |
| Paired original/transformed scoring | NOT RUN |
| ±5-point consistency result | NOT CALCULATED |
| Consistency claim | NONE |

The assignment requires consistency within ±5 points. Nothing in this document demonstrates that the requirement is met. The report says "met" only when the computed differences support it, and it reports the full distribution even then.

---

## 2. The criterion and its wording

**PENDING SUPERVISOR APPROVAL — definition of the tolerance.**

The assignment states consistency "within ±5 points". The project's earlier [gap analysis](../00-baseline/SIGNATURE_CHALLENGE_GAP_ANALYSIS.md) records the same criterion as "within ±5%". Because the DesignScore scale runs from 0 to 100, five percentage points of the full scale equals five points. A percentage could nevertheless be read as a proportion of the score itself (5% of 40 is 2 points), and near the bottom of the scale the two readings diverge sharply. The word "points" is therefore adopted because it is unambiguous and because the combined score is already expressed on a 0–100 point scale.

The criterion is defined as follows: **a transformed copy is consistent with its original when the absolute difference between their combined scores is at most 5.00 points on the 0–100 scale.**

The rule is applied to the **combined score**, because that is the number an ordinary user acts on. Component and principle scores are analysed for diagnosis and reported alongside.

**Integer rounding.** The stored combined score is an integer. A difference of 1 point can therefore arise from rounding alone. This does not change the criterion, but it matters when interpreting a difference of exactly 5 or 6.

---

## 3. What the system implements today

### 3.1 The image path

| Stage | Behaviour | Consequence for this challenge |
|---|---|---|
| Upload | Accepts PNG, JPG, JPEG, WEBP, BMP, GIF; maximum 10 MB | Format conversion is part of the real workflow |
| Storage | Saves the file under a generated name; the stored original is not modified | The scoring run cannot alter the master |
| Preprocessing | Converts to RGB; downsizes so the longest side is at most **1000 px**; keeps aspect ratio | Large images are reduced before analysis, so some resizes are absorbed |
| Palette | K-means on up to 40,000 sampled pixels, sample seed fixed at 42, cluster initialisation `KMEANS_PP_CENTERS` with three attempts and no explicit global seed | Cluster centres can shift slightly between runs |
| Principle scoring | Deterministic rules on the preprocessed image: contrast, colour harmony, white space, alignment, typography, readability, layout, visual hierarchy | Compression and scaling can move edge, text and palette features |
| CLIP | Pretrained model, internal resize to its own input size, one antonym pair | Relatively insensitive to additional downscaling above its input size |
| NIMA | Pretrained AVA/VGG-16, internal resize, native 0–10 expected rating | A 0.1 change on the native scale becomes 1 point after multiplication by 10 |
| Combination | 0.50 CV / 0.25 CLIP / 0.25 NIMA, normalised; missing components removed and weights renormalised | If one model fails on a variant but not the original, the difference mixes two effects |
| Suitability | Uses pixel dimensions, aspect ratio, format and the quality score | Suitability may legitimately change after resizing; this is **not** a score inconsistency |

### 3.2 The 1000 px cap is central to the design

If an original is 3000 px wide and is resized to 75% (2250 px), preprocessing still reduces both to 1000 px. The analysis may therefore be identical by construction, which would make the test look better than the system is for images near the cap.

The protocol handles this by splitting the sample:

| Group | Original longest side | What the condition tests |
|---|---|---|
| A — below the cap | 700–1000 px | Resizing changes what the analyser actually sees |
| B — above the cap | 1500–3000 px | Tests the cap itself and the buffering effect of downscaling |

Results are reported separately for A and B. Averaging them would hide the difference.

### 3.3 Known sources of variation (hypotheses, not findings)

- JPEG blocking and ringing change edge density (white space, alignment) and text-region detection (typography).
- Downscaling thins small text, which can reduce detected size tiers.
- Upscaling smooths edges, which can increase perceived quiet space.
- Palette cluster centres move with compression, affecting contrast and colour harmony.
- Integer rounding adds up to 0.5 point of noise per score.
- CLIP and NIMA resize internally, so their sensitivity differs from the CV component.
- Unseeded k-means initialisation can change cluster membership on near-tied pixels.

These are reasons to expect differences. They are not evidence that the differences stay within tolerance.

---

## 4. What the assignment requires

| Requirement | This protocol's response |
|---|---|
| Original image selection | 30 lossless masters with documented selection and diversity |
| Resizing conditions | Four scale factors, including one upscale |
| Recompression conditions | Five JPEG quality levels |
| Image transformation procedure | Reproducible Pillow script with fixed parameters |
| Score comparison | Paired combined scores, signed and absolute differences |
| Consistency target | Every pair reported; proportion within ±5 points calculated |
| Interpretation | Decision rule fixed in advance; diagnosis if the target fails |
| Limitations | Stated, including the cap, rounding and single-encoder issue |

---

## 5. Sample design

### 5.1 Size and rationale

**30 original designs**, each transformed under nine conditions: **270 pairs**. A tenth combined condition is optional, bringing the total to 300.

Thirty originals are chosen for precision, not for statistical power: with 30 pairs per condition, the standard error of a mean difference is roughly one fifth of the difference's standard deviation. If score differences vary with a standard deviation of about 3 points, the 95% interval around a condition mean is about ±1.1 points — precise enough to judge a 5-point tolerance.

The assignment does not prescribe a sample size for this challenge. If the supervisor requires a different size, the protocol scales directly; the analysis is per pair, not per participant.

### 5.2 Composition

| Stratum | Count | Why |
|---|---:|---|
| Text-heavy (posters, flyers, notices) | 10 | Typography and alignment are most exposed to compression |
| Photographic or image-rich | 10 | JPEG artefacts and palette shift |
| Flat vector or minimal | 10 | Large uniform areas; edge and palette behaviour differs |
| **Group A (700–1000 px longest side)** | 15 | Resizing is observable |
| **Group B (1500–3000 px longest side)** | 15 | Tests the 1000 px cap |
| Portrait and landscape | At least 10 each | Aspect handling |
| Variety of palettes | At least 5 monochrome or near-monochrome | Colour harmony edge case |

Designs are drawn from the Challenge 1 sample where permission allows, so that expert ratings exist for interpretation. Designs used only here need the same written permission.

### 5.3 Inclusion and exclusion

Include a design only if:

1. It is a static, single-image design with a known creator and permission.
2. A lossless master can be produced without resizing.
3. It opens correctly and is not corrupt.
4. Its longest side is within one of the two groups above.
5. It contains no personal data that cannot be retained lawfully.

Exclude perspective mock-ups, multi-page files, animations, images with heavy watermarks and near-duplicates.

---

## 6. Transformation conditions

### 6.1 The nine primary conditions

| ID | Transformation | Parameters | Output | Purpose |
|---|---|---|---|---|
| R75 | Downscale to 75% | LANCZOS, aspect preserved | PNG | Moderate resize |
| R50 | Downscale to 50% | LANCZOS | PNG | Strong resize |
| R25 | Downscale to 25% | LANCZOS | PNG | Extreme resize |
| R200 | Upscale to 200% | LANCZOS | PNG | Interpolation effect |
| J95 | Recompress at quality 95 | Baseline JPEG, 4:2:0 | JPG | Near-lossless |
| J85 | Recompress at quality 85 | Baseline JPEG, 4:2:0 | JPG | Typical web export |
| J70 | Recompress at quality 70 | Baseline JPEG, 4:2:0 | JPG | Strong compression |
| J50 | Recompress at quality 50 | Baseline JPEG, 4:2:0 | JPG | Severe compression |
| J30 | Recompress at quality 30 | Baseline JPEG, 4:2:0 | JPG | Extreme compression |

Optional tenth condition:

| X50J70 | Downscale to 50% **and** JPEG quality 70 | Combined | JPG | Real-world messaging path |

### 6.2 Why these parameters

- **LANCZOS** is a high-quality resampling filter, so the test isolates the effect of size rather than of a poor resampler.
- **PNG output for resize conditions** prevents JPEG artefacts from contaminating the resize result.
- **JPEG at the original pixel size** isolates compression from resizing.
- **4:2:0 chroma subsampling at every quality** keeps the encoder behaviour consistent. Real platforms vary, which is a limitation, not a parameter to vary mid-study.
- **Quality 95 to 30** spans near-lossless to obviously degraded output.
- **200% upscale** is included because users occasionally upload enlarged copies, and because interpolation changes edge statistics in the opposite direction to downscaling.

### 6.3 What is deliberately not varied

| Not varied | Reason |
|---|---|
| Colour profile | The application converts to RGB; introducing profiles would confound colour handling |
| EXIF orientation | Masters are normalised before transformation; orientation is a separate defect class |
| Format beyond JPEG/PNG | WEBP and BMP are accepted but add conditions without answering the assignment's question; can be a follow-on study |
| Screenshot or camera capture | Not a resize or recompression of the same pixels |

---

## 7. Procedure

### 7.1 Prepare masters

1. Obtain the original file and the permission record.
2. Open it, convert to RGB, apply EXIF orientation, and save as PNG without resizing.
3. Strip metadata.
4. Record the master's pixel dimensions and SHA-256 hash in T3.1.
5. Confirm the master opens and is visually identical to the source at 100% zoom.

### 7.2 Generate variants

Use one script, one Pillow version, one machine. The parameters below must be fixed in the script and echoed into the run log.

```
For each master:
  For each of R75, R50, R25, R200:
      new_size = round(width * f), round(height * f)
      resize with Image.LANCZOS
      save as PNG, no metadata
  For each of J95, J85, J70, J50, J30:
      save as JPEG at the original size,
      quality = q, subsampling = 2 (4:2:0), progressive = False
  Optional X50J70:
      50% LANCZOS resize, then JPEG quality 70
  Record SHA-256 and pixel dimensions for every output
```

Rules:

- Derive every JPEG condition from the PNG master, never from another JPEG. This prevents generation loss from accumulating and keeps conditions independent.
- Never overwrite a variant. Regenerate into a new dated folder if a parameter changes.
- Name files `{design_id}__{condition}.{ext}`.
- Keep the script and its output log with the data.

### 7.3 Score each file

1. Use the frozen build and the isolated study database described in [Challenge 1](CHALLENGE_1_EXPERT_AGREEMENT.md), Section 9.
2. Upload the master first and record its analysis ID.
3. Upload each variant and record its analysis ID.
4. Do not retry a file to obtain a different score. If a model is unavailable, record it.
5. Complete one design's full set before moving to the next, so that environmental conditions are similar.
6. Export the stored values with the read-only query in Challenge 1, Section 9.4, and add the variant identifier.

### 7.4 Optional repeatability sub-study

Repeatability is not the same as consistency across transformations, but it bounds what consistency is achievable.

- Select 10 masters.
- Score each three times, uploading the same file each time.
- Compute the within-design standard deviation of the combined score.
- Report it. If repeated scoring of an identical file already varies by 3 points, a 5-point tolerance across transformations is close to the noise floor.

This sub-study requires 30 extra uploads and is strongly recommended.

---

## 8. Data preparation

### 8.1 The differences table

One row per design × condition.

| Column | Definition |
|---|---|
| `design_id` | Master identifier |
| `group` | A (≤ 1000 px) or B (> 1000 px) |
| `condition` | R75 … J30 (and X50J70 if run) |
| `base_score` | Combined score of the master |
| `variant_score` | Combined score of the variant |
| `delta` | `variant_score − base_score` |
| `abs_delta` | `abs(delta)` |
| `within_5` | 1 if `abs_delta ≤ 5`, else 0 |
| `used_cv`, `used_clip`, `used_nima` (base) | From `combined_meta` |
| `used_cv`, `used_clip`, `used_nima` (variant) | From `combined_meta` |
| `availability_changed` | 1 if the component set differs between base and variant |
| `cv_delta`, `clip_delta`, `nima_delta` | Component differences where both exist |
| `suitability_changed` | 1 if any of the four suitability outcomes changed |

### 8.2 Exclusions

A pair is excluded only if:

- the master or variant failed to upload or produced no combined score (report as a technical failure, not as a small difference);
- the variant file is corrupt;
- the wrong file was uploaded, proven by hash mismatch.

Excluded pairs are counted and reported. Never drop a pair because its difference is large.

---

## 9. Analysis

### 9.1 Per-condition metrics

For each condition, and separately for Group A and Group B:

| Metric | Definition | Why it is reported |
|---|---|---|
| n | Pairs analysed | Transparency |
| Mean delta | Mean signed difference | Detects systematic drift (bias) |
| SD of delta | Standard deviation | Spread |
| Mean absolute difference | Mean of `abs_delta` | Typical error size, insensitive to sign |
| Median absolute difference | Median of `abs_delta` | Robust to one large outlier |
| Maximum absolute difference | Worst pair | Shows the tail, which an average hides |
| 95% CI of mean delta | Mean ± t × SD / √n | Precision of the bias estimate |
| Proportion within ±5 | `sum(within_5) / n` | The assignment criterion |
| Bland–Altman limits of agreement | Mean delta ± 1.96 × SD | Range in which most differences fall |

Report n, not just percentages. "90% within tolerance" means something different at n = 30 and n = 3.

### 9.2 Overall metrics

- Proportion within ±5 across all pairs, and separately by condition and group.
- Worst condition by mean absolute difference.
- Worst single pair, with its design and condition identified.
- Number and direction of pairs outside tolerance (higher or lower).

### 9.3 Per-principle and per-component analysis

For diagnosis only:

| Analysis | Question |
|---|---|
| Mean absolute change per principle | Which of the eight rules is most sensitive? |
| CV overall delta | Does the rule-based score move independently of the models? |
| CLIP delta | Is the aesthetic estimate stable? |
| NIMA delta | Does the 0–10 scale amplify small changes? |
| Availability changes | Did a model fail on variants but not on the master? |

A pair whose availability changed is reported separately, because its difference reflects renormalisation as well as image quality.

### 9.4 Worked calculation (illustrative arithmetic, not collected data)

Suppose four pairs produced these combined scores:

| Design | Condition | Base | Variant | Delta | abs Delta | Within ±5? |
|---|---|---:|---:|---:|---:|---|
| D01 | R50 | 72 | 70 | −2 | 2 | Yes |
| D02 | J70 | 64 | 58 | −6 | 6 | No |
| D03 | R25 | 81 | 79 | −2 | 2 | Yes |
| D04 | J30 | 55 | 54 | −1 | 1 | Yes |

- Mean delta = (−2 − 6 − 2 − 1) / 4 = **−2.75** (a downward bias in this illustration).
- Mean absolute difference = (2 + 6 + 2 + 1) / 4 = **2.75**.
- Proportion within ±5 = 3 / 4 = **75%**.

This shows the arithmetic only. Four pairs support no conclusion, and the numbers are not measurements of DesignScore.

### 9.5 Decision convention

Fixed before data collection; **PENDING SUPERVISOR APPROVAL**.

| Outcome | Rule |
|---|---|
| **Met (strict)** | Every analysed pair has `abs_delta ≤ 5` |
| **Substantially met** | At least 95% of pairs are within ±5, **and** no condition has a mean absolute difference above 2 points, **and** no condition's 95% limits of agreement extend beyond ±7 |
| **Not met** | Anything else |

The strict reading is the literal one. The graded band exists because a single outlier among 270 pairs would otherwise decide the whole challenge, which is not a useful description of system behaviour. Both the strict and graded results are reported; the thesis does not choose the flattering one.

### 9.6 Suitability changes are reported separately

Resizing changes pixel dimensions, and the suitability service deliberately reasons from pixel dimensions. A 25% resize may therefore move a design from "Suitable" to "Needs technical checking" for printing. That is correct behaviour, not score instability.

Report:

- the number of designs whose suitability outcome changed, by category;
- whether the change is consistent with the new pixel dimensions;
- a statement that the ±5-point criterion applies to the quality score, not to suitability.

Conflating the two would either hide a genuine effect or wrongly count correct behaviour as a failure.

---

## 10. Diagnosis if the criterion is not met

| Observation | Likely cause | Check |
|---|---|---|
| Large differences at J30 only | JPEG artefacts dominate edge and text features | Compare per-principle deltas; inspect a variant visually |
| Systematic downward drift with smaller size | Small text is no longer detected, lowering typography and hierarchy | Compare Group A against Group B |
| Differences concentrated in Group B | The 1000 px cap absorbs the transformation | Report that the system is stable above the cap but not below it |
| Large differences in monochrome designs | Palette clustering is unstable with few distinct colours | Repeat the same file to measure run-to-run variance |
| Availability changes | A model failed on a variant | Exclude from the primary score comparison and report separately |
| Deltas of 1–2 points everywhere | Integer rounding and near-tied features | Report as the noise floor; compare with the repeatability sub-study |
| CV stable, CLIP/NIMA unstable | The pretrained models are sensitive to degradation | Report per component; do not attribute the result to the rule-based score |

---

## 11. Limitations

1. **One encoder.** Pillow's JPEG encoder is not identical to a browser's, a phone camera's or a messaging application's. Results describe this pipeline, not every recompression path.
2. **One resampling filter.** LANCZOS is high quality; a nearest-neighbour resize would behave differently.
3. **The 1000 px cap masks some effects.** Group A exists for this reason, but a user's real 4000 px poster is treated by the system as a 1000 px image.
4. **Integer scores.** A 5-point tolerance is coarse at the level of single principles, which are integers too.
5. **Single build and environment.** Model versions, weights and hardware are recorded, but results may not transfer.
6. **Model availability.** A missing CLIP or NIMA changes the blend; this is reported, not eliminated.
7. **No perceptual judgement.** The study measures score stability, not whether a compressed design still looks acceptable to a person.
8. **Not a validation of correctness.** Stability under transformation is necessary for trust, not sufficient. A consistently wrong score would pass this test.

---

## 12. Resources and timeline

| Step | Who | Duration |
|---|---|---|
| Approve protocol and decision convention | Student, supervisor | 1 week |
| Select and prepare 30 masters | Student | 3 days |
| Write and verify the transformation script | Student | 2 days |
| Generate and hash 270–300 variants | Student | 1 day |
| Score all files | Student | 3–4 days |
| Repeatability sub-study | Student | 1 day |
| Export and analysis | Student | 2 days |
| Reporting | Student | 3 days |

No participants are required. This challenge can run in parallel with expert recruitment and is the recommended first challenge to complete.

---

## 13. Templates

### T3.1 Original register

| Design ID | Source / permission ref | Original format | Master pixels | Longest side | Group (A/B) | Visual type | Text density | Palette type | SHA-256 | Included (Y/N) | Exclusion reason |
|---|---|---|---|---|---|---|---|---|---|---|---|

### T3.2 Transformation register

| Design ID | Condition | Output file | Output pixels | Output bytes | SHA-256 | Generated by | Date/time | Notes |
|---|---|---|---|---:|---|---|---|---|

### T3.3 Scoring run log

| Design ID | Condition | Analysis ID | Date/time | Combined | Band | CV overall | CLIP | NIMA | Components used | Availability changed | Notes |
|---|---|---|---:|---|---:|---|---:|---:|---:|---|---|

### T3.4 Differences table

| Design ID | Group | Condition | Base | Variant | Delta | abs Delta | Within ±5 | Suitability changed | Notes |
|---|---|---:|---:|---:|---:|---:|---|---|---|

### T3.5 Condition summary

| Condition | Group | n | Mean delta | SD delta | Mean abs delta | Median abs delta | Max abs delta | 95% CI of mean delta | Within ±5 (%) | LoA low | LoA high |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|

### T3.6 Per-principle drift

| Principle | n pairs | Mean delta | Mean abs delta | Max abs delta | Comment |
|---|---:|---:|---:|---:|---|

### T3.7 Decision record

| Field | Entry |
|---|---|
| Strict result: all pairs within ±5? | PENDING |
| Proportion within ±5, all pairs | PENDING |
| Worst condition | PENDING |
| Worst single pair | PENDING |
| Graded result (met / substantially met / not met) | PENDING |
| Repeatability SD | PENDING |
| Suitability changes | PENDING |
| Interpretation and limitations | PENDING |
| Student name and date | PENDING |
| Supervisor review and date | PENDING |

### T3.8 Failure and deviation log

| # | Design | Condition | What happened | Cause | Data affected | Action | Reported (Y/N) |
|---|---|---|---|---|---|---|---|

---

## 14. References

Bradski, G. (2000). The OpenCV library. *Dr. Dobb's Journal of Software Tools, 25*(11), 120–125.

Clark, A. (2015). *Pillow (PIL Fork) documentation*. Python Imaging Library.

International Telecommunication Union. (1992). *Recommendation T.81: Information technology — Digital compression and coding of continuous-tone still images*. ITU.

Wallace, G. K. (1991). The JPEG still picture compression standard. *Communications of the ACM, 34*(4), 30–44. https://doi.org/10.1145/103085.103089

Wang, Z., Bovik, A. C., Sheikh, H. R., & Simoncelli, E. P. (2004). Image quality assessment: From error visibility to structural similarity. *IEEE Transactions on Image Processing, 13*(4), 600–612. https://doi.org/10.1109/TIP.2003.819861

Zhang, R., Isola, P., Efros, A. A., Shechtman, E., & Wang, O. (2018). The unreasonable effectiveness of deep features as a perceptual metric. In *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition* (pp. 586–595). https://doi.org/10.1109/CVPR.2018.00068

---

**Status: NOT MEASURED — PENDING APPROVAL AND EXECUTION.**
