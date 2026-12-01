# DesignScore v0.7-asbuilt Signature Challenge Gap Analysis

## 1. Purpose and evidence rule

This analysis compares the inspected DesignScore implementation with the four Signature Challenge properties. It uses the source-based [as-built audit](../../documentation/AS_BUILT_SYSTEM_AUDIT.md), the [baseline test report](../../documentation/BASELINE_TEST_REPORT.md), and the recorded assessment metrics.

An implemented feature, a test scaffold or a passing test is not evidence that a challenge threshold has been met. No property below is marked as passed without direct results supporting its stated acceptance criterion.

## 2. Summary

| Property | Required outcome | Baseline conclusion |
|---|---|---|
| Agreement | Spearman correlation of at least 0.6 against ratings from at least three human experts on 100 designs | **NOT DEMONSTRATED** |
| Actionable feedback | Specific contrast, alignment, typography and hierarchy feedback with highlighted regions | **PARTIALLY IMPLEMENTED; REGION HIGHLIGHTING NOT EVIDENCED** |
| Consistency | Resized or recompressed copies score within ±5% of the original | **NOT MEASURED** |
| Cultural fairness | Audit Malawian designs for systematic penalties or document mitigation | **NOT MEASURED** |

## 3. Property-by-property assessment

### 3.1 Agreement with human experts

**Acceptance criterion:** Spearman correlation of at least 0.6 against ratings from at least three human experts on 100 designs.

**What exists:** DesignScore implements computer-vision scoring and separate CLIP/NIMA inference. [scripts/validate_clip.py](../../scripts/validate_clip.py) is a scaffold that can calculate Spearman correlation from supplied human ratings and stored CLIP scores. It explicitly states that no human ratings dataset or correlation results are included. Its documented input is keyed by design/analysis with a rating value, and its minimum pairing constant is five; this is not evidence of the required 100-design, three-expert study.

**What is missing:** A dataset covering at least 100 designs with ratings from at least three experts; a documented rating protocol; handling of multiple raters; and a measured Spearman result demonstrating the required threshold. No CLIP or NIMA accuracy claim should be inferred from real-inference tests.

**Next work:** Define the expert-rating protocol and sampling plan, collect the required ratings, preserve the per-expert observations, run the analysis, and report the correlation with its uncertainty and exclusions. Do not report the criterion as passed until the evidence exists.

**Status: NOT DEMONSTRATED.**

### 3.2 Actionable feedback and highlighted regions

**Acceptance criterion:** Specific feedback for contrast, alignment, typography and hierarchy, with relevant image regions highlighted.

**What exists:** Rule-based assessment modules return category scores, summaries and suggestions. Feedback classifies strengths and weaknesses and orders recommendations; the plain-language service presents assessment results in user-oriented language. The audited features include contrast guidance such as changing the brightness relationship between text and background.

**What is missing:** The inspected evidence does not establish localization of feedback to highlighted regions in the submitted image. Text advice alone does not satisfy the region-highlighting requirement. The existence of principle-level heuristics also does not establish that the feedback is accurate for every design.

**Next work:** Define what qualifies as a specific, actionable observation in each required category; associate observations with image coordinates or regions; render those regions in the result interface; and test both content and localization against representative designs.

**Status: PARTIALLY IMPLEMENTED; REGION HIGHLIGHTING NOT EVIDENCED.**

### 3.3 Consistency under image transformations

**Acceptance criterion:** Resized or recompressed copies score within ±5% of the original.

**What exists:** The image pipeline converts images to RGB and downsizes large images to a maximum longest side. Some existing tests examine component behavior or repeatability, but those tests do not establish the specified tolerance across resized and recompressed copies.

**What is missing:** No transformation test set or measured score differences meeting the ±5% criterion were identified. The CV analysis uses OpenCV k-means without explicitly setting its RNG seed, so the source does not establish bit-for-bit repeatability for that computation.

**Next work:** Specify a reproducible set of resize and recompression transformations, score original/transformed pairs, report the difference metric and proportion within tolerance, and investigate sources of variance. Keep preprocessing changes separate from test-only normalization assumptions.

**Status: NOT MEASURED.**

### 3.4 Cultural fairness for Malawian designs

**Acceptance criterion:** Audit Malawian designs for systematic penalties or document mitigation.

**What exists:** The system assesses generic visual heuristics and produces general recommendations. No Malawian-design evaluation results or documented mitigation study were identified in the inspected baseline evidence.

**What is missing:** A documented, appropriately sourced evaluation set; a defined method for identifying systematic score penalties; results by relevant design context; and a mitigation or limitations statement informed by those results.

**Next work:** Establish ethical and representative data collection, define fairness questions and comparison methods before analysis, review results with relevant stakeholders, and document mitigations and residual uncertainty. Do not infer fairness from overall test success or from the absence of known complaints.

**Status: NOT MEASURED.**

## 4. Cross-cutting evidence limitations

- The historical preserved output records 286 passed in 324.44 seconds; its exit code and separate failed/skipped counts were not preserved. The full verbose output for the latest run lists all 295 tests as passed and ends with the 377.78-second summary; the launching shell separately recorded exit code 0. Both summaries were followed by a non-fatal cleanup `PermissionError`. Claims of 218.85 s, 258.04 s, 222.95 s and 322.55 s have no preserved output and are not reported as verified. Coverage was **NOT MEASURED**, and test results do not establish any Signature Challenge threshold.
- No expert agreement, resize/recompression tolerance or cultural fairness results were available.
- CLIP and NIMA inference ran in the previously recorded test environment with local weights. This establishes neither agreement with human experts nor fitness for graphic-design assessment.
- The application has a feedback text-generation path, but region-level visual feedback is not evidenced.
- No property should be described as “passed” until the corresponding acceptance criterion has been tested and its results documented.

## 5. Recommended sequence

1. Define measurable protocols and acceptance calculations for all four properties before collecting results.
2. Prioritize expert ratings and transformation consistency as explicit quantitative evaluations.
3. Plan the Malawian-design audit with appropriate data governance and stakeholder involvement.
4. Extend feedback from category-level text to tested, region-associated recommendations.
5. Record datasets, exclusions, software/model versions and analysis procedures so results can be reproduced.
