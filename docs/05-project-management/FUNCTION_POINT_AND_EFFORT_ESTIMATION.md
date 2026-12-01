# Function-Point and Effort Estimation

## 1. Estimate purpose and limitations

This is an indicative **IFPUG-style** functional-size estimate for the inspected DesignScore application boundary and an assumption-based effort conversion. It is not an official certified IFPUG count, audited measurement, historical effort reconstruction, or claim that all requirements are complete. The [system inventory](../00-baseline/SYSTEM_INVENTORY.md), [SRS](../02-requirements/SOFTWARE_REQUIREMENTS_SPECIFICATION.md), [RTM](../02-requirements/REQUIREMENTS_TRACEABILITY_MATRIX.md), and [as-built audit](../../documentation/AS_BUILT_SYSTEM_AUDIT.md) are the available functional evidence.

The count uses conventional IFPUG unadjusted function-point weights and a stated assumed Value Adjustment Factor. The complete system size is separate from the forward-looking verification/refinement plan: **do not use whole-system effort as the remaining-project effort**. No actual hours, cost, or completion are inferred.

## 2. Boundary and counting assumptions

- **Application boundary:** the DesignScore web application and its user-recognizable functions: account access, design upload/assessment, feedback/reports/history, and administrator/training functions.
- A user-recognizable logical transaction is counted once. The result view and its embedded recommendations/suitability are treated as one output; downloading that result as a PDF is a separate output because it is a distinct presentation transaction.
- Logical data groups are the three evidenced application-owned files: users, analyses, and design labels. They are counted as ILFs. No EIF is counted: optional local model weights/dependencies are technical assets, not an evidenced externally maintained logical data group exchanged across the boundary.
- “Low”, “average”, and “high” are assumed complexity classifications based on estimated DET/FTR/RET ranges, not source-code inspection of every data element or a formal count workshop. No high-complexity transaction is assumed.
- Proposed region annotations, lecturer override, VLM, formal study workflows, and unimplemented requirements are excluded from the as-built size.

## 3. Unadjusted function points (UFP)

| Function type | Low count × weight | Average count × weight | High count × weight | Subtotal |
|---|---:|---:|---:|---:|
| External Inputs (EI) | 2 × 3 = 6 | 6 × 4 = 24 | 0 × 6 = 0 | 30 |
| External Outputs (EO) | 2 × 4 = 8 | 4 × 5 = 20 | 0 × 7 = 0 | 28 |
| External Inquiries (EQ) | 3 × 3 = 9 | 4 × 4 = 16 | 0 × 6 = 0 | 25 |
| Internal Logical Files (ILF) | 0 × 7 = 0 | 3 × 10 = 30 | 0 × 15 = 0 | 30 |
| External Interface Files (EIF) | 0 × 5 = 0 | 0 × 7 = 0 | 0 × 10 = 0 | 0 |
| **Total UFP** |  |  |  | **113** |

Illustrative transaction/data-group allocation (function inventory is provisional):

| Type | Assumed functions / files | Basis for classification |
|---|---|---|
| EI, 8 | Registration, sign-in, password change, profile update, upload-and-assess, administrator activation/deactivation, administrator account deletion, design-label submission | 2 low (simple single-file input, no more than 4 DET/1 FTR); 6 average (assumed 5–15 DET and/or 2–3 FTR) |
| EO, 6 | User result/feedback/suitability, PDF report, administrator statistics, administrator user-management view, training summary, history summary | 2 low (simple output, no more than 5 DET/1 FTR); 4 average (assumed 6–19 DET and/or 2–3 FTR). Distinct outputs are counted only where the presentation transaction is separate. |
| EQ, 7 | Account/profile inquiry, assessment history, assessment detail, report view, administrator dashboard inquiry, user detail, label-set inquiry | 3 low and 4 average under the assumed DET/FTR bands; derived scoring is not counted as an inquiry. |
| ILF, 3 | Users, analyses, design labels | Each is assumed to have 2–5 RET and 20–50 DET (average ILF). These ranges require confirmation against a formal logical-data model. |
| EIF, 0 | None identified | No externally maintained logical file crossing the application boundary was evidenced. |

Complexity thresholds are summarized rather than independently verified for every transaction: EI low ≤4 DET and ≤1 FTR; EI average 5–15 DET and/or 2–3 FTR; EO/EQ low ≤5 DET and ≤1 FTR; EO/EQ average 6–19 DET and/or 2–3 FTR. Exact IFPUG decision matrices can classify borderline combinations differently; a formal recount may change the result.

## 4. Value Adjustment Factor (VAF) and adjusted size

Assume all 14 General System Characteristics (GSCs) are rated **3 on the 0–5 scale** solely as a neutral planning placeholder. No measured installation, usage, performance, or operating-condition evidence justifies individual ratings.

| GSC | Assumed rating | GSC | Assumed rating |
|---|---:|---|---:|
| Data communications | 3 | Online data entry | 3 |
| Distributed data processing | 3 | End-user efficiency | 3 |
| Performance | 3 | Online update | 3 |
| Heavily used configuration | 3 | Complex processing | 3 |
| Transaction rate | 3 | Reusability | 3 |
| Installation ease | 3 | Operational ease | 3 |
| Multiple sites | 3 | Facilitate change | 3 |

`Total Degree of Influence (TDI) = 14 × 3 = 42`  
`VAF = 0.65 + (0.01 × TDI) = 1.07`  
`Adjusted FP = UFP × VAF = 113 × 1.07 = 120.91 ≈ 121 AFP`

The VAF calculation is shown for transparency and should not be treated as a calibrated performance factor. A contemporary unadjusted-only reporting convention may prefer UFP; both values are retained to make the assumed adjustment visible.

## 5. Equivalent development effort (scenario, not actual)

For an illustrative whole-system equivalent only, assume a blended productivity of **5 person-hours per adjusted FP**, with a broad planning range of 4–8 hours/AFP:

| Scenario | Calculation | Equivalent effort |
|---|---:|---:|
| Low effort | 120.91 × 4 h/AFP | 484 person-hours |
| Point estimate | 120.91 × 5 h/AFP | 605 person-hours |
| High effort | 120.91 × 8 h/AFP | 967 person-hours |

This conversion is a local planning assumption, not a sourced productivity benchmark. It is highly sensitive to the assumed productivity, complexity counts, exclusions, reuse, and level of polish. It does not mean that 605 hours have been spent or that rebuilding the application is authorized.

For the **forward-looking** WBS, the 605-hour point is reused only as a transparent planning envelope for an approximately 9-week, multi-role completion/evidence programme, apportioned separately across governance, requirements/protocols, design, authorized refinements, verification/evaluation, integration, and closure. Estimate refinement should be done by work package after approval and resource availability are known. Any gap between the full-system IFPUG scenario and remaining WBS work must not be interpreted as historical actual effort.

## 6. Re-estimation triggers

Recount or revise effort if the functional boundary changes, a formal RET/DET inventory is available, a new external interface is introduced, proposed features enter scope, study approvals/participant access alter the work, or an approved increment reveals materially different complexity. Record estimator, date, evidence, count changes, and approval; preserve the prior estimate as a superseded baseline rather than overwriting it.

