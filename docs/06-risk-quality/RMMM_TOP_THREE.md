# RMMM: Top Three Risks

This top-three selection is a planning priority based on exposure, not a measured ranking of actual harm.

## 1. R-01: Unvalidated human agreement for CLIP/NIMA

**Exposure:** 20; **status:** Open

**Mitigation**
- Maintain explicit experimental and non-validated labels.
- Define an expert-rating protocol and ethics/consent approach.
- Collect a consented purposive sample and three independent expert ratings per selected design; classify the 70 Malawian-context and 30 international-context (not Malawian-context) designs as mutually exclusive groups, record licence separately, and do not describe the mix as nationally representative.
- Execute approved statistical analysis and publish limitations.

**Monitoring**
- Review model wording in UI/report/PDF and marketing documents.
- Record dataset, expert count, exclusions and analysis method.
- Track validation status against the model lifecycle.

**Management**
- Project owner decides whether model use is expanded.
- Accuracy, cultural-fairness or production-readiness claims remain blocked until evidence exists.

**Contingency**
- Restrict model output to a clearly labelled second opinion or disable the component.

## 2. R-13: Cultural fairness

**Exposure:** 20; **status:** Open

**Mitigation**
- Define a representative, consented Malawian-design sampling plan.
- Define fairness questions and analyst/stakeholder review.
- Compare score patterns and identify score penalties or systematic differences.
- Document mitigations and residual limitations.

**Monitoring**
- Review new datasets and UI guidance for representation.
- Track stakeholder review, exclusions and repeatability.

**Management**
- Project owner approves fairness scope and use decisions.
- Do not present cultural validity or neutrality until an audit exists.

**Contingency**
- Qualify or suspend affected uses and retain an explicit limitation.

## 3. R-17: Performance and load unmeasured

**Exposure:** 16; **status:** Open

**Mitigation**
- Define a representative image and operation profile.
- Use an isolated, documented environment for benchmark and load testing.
- Record revision, OS, Python, CPU, memory, model state and network conditions.
- Measure latency, errors and resource use; preserve raw evidence.

**Monitoring**
- Track planned p95 or throughput targets separately from achieved values.
- Re-run after changes to analysis, model loading or deployment configuration.

**Management**
- QA owns evidence collection; technical lead owns remediation.
- A claimed performance target requires an actual report and approved interpretation.

**Contingency**
- Limit concurrency, defer model features or prohibit the target deployment.
