# CPM and PERT Analysis

## 1. Method and assumptions

This is an estimated activity-on-node network for the proposed work in the [WBS](WORK_BREAKDOWN_STRUCTURE.md). Durations are **assumed working days**, not actual elapsed time or recorded labor. PERT expected duration is `te = (optimistic + 4 × most likely + pessimistic) / 6`. CPM uses those expected durations, a finish-to-start relationship, unlimited-resource assumptions, and no holidays/calendars. PERT values and float are approximate; approvals, participant recruitment, or unavailable data can invalidate them.

## 2. Activity network and three-point estimates

| ID | Activity | Predecessor(s) | O (days) | M (days) | P (days) | PERT te (days) |
|---|---|---|---:|---:|---:|---:|
| A | Initiation and baseline confirmation | — | 1 | 2 | 3 | 2.00 |
| B | Scope, requirements trace, and acceptance criteria | A | 2 | 3 | 4 | 3.00 |
| C | Evaluation protocols, consent, and governance gate | B | 3 | 5 | 7 | 5.00 |
| D | Design, prioritization, and test/evaluation approach | B | 3 | 5 | 7 | 5.00 |
| E | Approved upload-handling refinement | D | 3 | 5 | 9 | 5.33 |
| F | Approved feedback/localization refinement | D | 5 | 8 | 13 | 8.33 |
| G | Evaluation harness and reproducibility support | D | 2 | 4 | 6 | 4.00 |
| H | Expert-rating/agreement study (approval-gated) | C, F, G | 6 | 10 | 16 | 10.33 |
| I | Image-transformation consistency evaluation | G | 2 | 4 | 6 | 4.00 |
| J | Malawian-design fairness evaluation (approval-gated) | C, G | 3 | 6 | 9 | 6.00 |
| K | Security and reliability verification | E, G | 3 | 5 | 9 | 5.33 |
| L | Usability and accessibility review (approval-gated) | E, F | 3 | 5 | 9 | 5.33 |
| M | Integrated regression and evidence review | H, I, J, K, L | 3 | 5 | 8 | 5.17 |
| N | Findings triage, approved remediation, and retest | M | 3 | 5 | 9 | 5.33 |
| O | Acceptance decision and handover | N | 2 | 3 | 5 | 3.17 |

Activities E and F are conditional examples of approved change, not authorization or a claim that the features exist. H, J, and L cannot proceed without appropriate approval and participant/data access. If a gate is not met, re-sequence or record the activity as blocked; do not mark it complete.

## 3. Forward pass, backward pass, and total float

Times are measured from project day zero. `ES/EF` are earliest start/finish; `LS/LF` are latest start/finish without moving the estimated project finish. Float is `LS − ES`.

| ID | te | ES | EF | LS | LF | Total float |
|---|---:|---:|---:|---:|---:|---:|
| A | 2.00 | 0.00 | 2.00 | 0.00 | 2.00 | 0.00 |
| B | 3.00 | 2.00 | 5.00 | 2.00 | 5.00 | 0.00 |
| C | 5.00 | 5.00 | 10.00 | 13.33 | 18.33 | 8.33 |
| D | 5.00 | 5.00 | 10.00 | 5.00 | 10.00 | 0.00 |
| E | 5.33 | 10.00 | 15.33 | 18.00 | 23.33 | 8.00 |
| F | 8.33 | 10.00 | 18.33 | 10.00 | 18.33 | 0.00 |
| G | 4.00 | 10.00 | 14.00 | 14.33 | 18.33 | 4.33 |
| H | 10.33 | 18.33 | 28.67 | 18.33 | 28.67 | 0.00 |
| I | 4.00 | 14.00 | 18.00 | 24.67 | 28.67 | 10.67 |
| J | 6.00 | 14.00 | 20.00 | 22.67 | 28.67 | 8.67 |
| K | 5.33 | 15.33 | 20.67 | 23.33 | 28.67 | 8.00 |
| L | 5.33 | 18.33 | 23.67 | 23.33 | 28.67 | 5.00 |
| M | 5.17 | 28.67 | 33.83 | 28.67 | 33.83 | 0.00 |
| N | 5.33 | 33.83 | 39.17 | 33.83 | 39.17 | 0.00 |
| O | 3.17 | 39.17 | 42.33 | 39.17 | 42.33 | 0.00 |

Expected project duration is **42.33 working days**. The critical path is:

`A → B → D → F → H → M → N → O`

Activities on this path have zero calculated float at the stated precision. A delay on the critical path delays the expected finish unless work is re-sequenced or duration is reduced. Dependencies between H/J/L and formal approval are external risks not represented as a separate duration; this makes the schedule conditional rather than a commitment.

## 4. PERT uncertainty and management response

The PERT three-point range does not account for correlated risks, resource contention, holidays, approval latency, or scope change. Under a simplified independent-activity assumption, the critical-path variance is the sum of `((P − O) / 6)²` on the critical activities, approximately 7.17 days²; standard deviation is approximately 2.68 working days. This is a rough uncertainty indicator, not a confidence guarantee. One standard deviation around the expected path is roughly 39.7–45.0 working days, and other paths may become critical.

Review the network if any predecessor changes, a gate is blocked, an activity estimate shifts materially, or constrained staff must work sequentially. Resource leveling may lengthen the duration; this network does not assume that one person can perform concurrent activities.

