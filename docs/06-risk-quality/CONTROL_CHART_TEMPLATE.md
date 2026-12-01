# Control Chart Template

Use this template with actual, chronological observations. Blank fields are not assumed values. Do not draw a chart or claim statistical control without sufficient observations and an agreed measure.

## 1. Chart purpose

| Field | Value |
|---|---|
| Process/measure | [e.g., test pass rate, score repeatability, analysis latency] |
| Unit | [e.g., percent, seconds, score difference] |
| Revision/scope | [fill from run] |
| Environment | [fill from run] |
| Sampling interval | [e.g., per build or per test window] |
| Chart type | [e.g., p-chart, X-bar/R, individual/moving-range] |
| Start/end date | [fill] |
| Chart owner | [fill] |

## 2. Data table

| Observation | Date/time | Revision | Sample size | Value | Defects/failures | Target/limit | Notes/evidence |
|---:|---|---|---:|---:|---:|---|---|
| 1 |  |  |  |  |  |  |  |
| 2 |  |  |  |  |  |  |  |
| 3 |  |  |  |  |  |  |  |
| 4 |  |  |  |  |  |  |  |
| 5 |  |  |  |  |  |  |  |
| 6 |  |  |  |  |  |  |  |
| 7 |  |  |  |  |  |  |  |
| 8 |  |  |  |  |  |  |  |

Add observations rather than inventing data.

## 3. Limit worksheet

| Measure | Formula or calculation | Result |
|---|---|---|
| Baseline mean | [approved formula] |  |
| Upper control limit | [approved formula] |  |
| Lower control limit | [approved formula] |  |
| Target | [approved requirement] |  |
| Upper specification limit | [if applicable] |  |
| Lower specification limit | [if applicable] |  |

Control limits describe observed process variation. Specification limits describe approved requirements. The two sets of limits must not be substituted for one another.

## 4. ASCII template

```text
Upper specification/control line:
------------------------------------------------------------------------
|
|  o       o
|o   o  o       o
|       o   o
|------------------------------------------------------------------------
|
Lower specification/control line:
------------------------------------------------------------------------
```

Replace with the actual chart produced by an approved tool only after data are available.

## 5. Signals and interpretation

| Signal | Action |
|---|---|
| Point beyond control limit | Create a finding and verify measurement/environment |
| Sustained trend | Investigate process/change event |
| Shift in mean | Compare revisions and configuration |
| Pattern inside limits | Investigate only with an agreed rule set |
| Specification breach | Open defect/risk treatment and record gate impact |

## 6. Review record

| Date | Reviewer | Observations | Action | Evidence |
|---|---|---|---|---|
|  |  |  |  |  |
