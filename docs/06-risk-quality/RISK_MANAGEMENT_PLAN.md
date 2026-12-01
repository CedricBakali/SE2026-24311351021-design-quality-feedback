# Risk Management Plan

**Assignment token:** CB21-G3PN-TG26

## 1. Purpose and scope

This plan governs identification, analysis, treatment, monitoring and escalation of project risks for the DesignScore v0.7-asbuilt baseline. It applies to source, documentation, testing, model use, data handling, operations and delivery. It does not claim that any listed risk has been measured or that any risk score is empirical.

## 2. Governance

| Role | Responsibility |
|---|---|
| Project owner | Approves risk acceptance, resources and exceptions |
| Technical lead | Maintains technical and security risk treatments |
| QA lead | Maintains control evidence and verifies gates |
| Test reviewer | Independently reviews test and defect evidence |
| Supervisor/reviewer | Reviews high-impact proposals and material changes |

The project owner is also the Risk Owner for risks until another named owner is recorded.

## 3. Risk process

1. Identify from source audit, requirements, testing, stakeholder feedback and review findings.
2. Record each risk in `RISK_REGISTER.md`.
3. Assign a preliminary likelihood and impact rating from 1 (low) to 5 (high).
4. Calculate exposure as likelihood x impact for prioritisation only; this is a planning estimate, not a measured probability or loss.
5. Define prevention, mitigation, contingency and a trigger.
6. Review at each planned milestone or when evidence changes.
7. Close only when evidence supports closure and the owner records the reason.
8. Escalate red/high risks to the project owner and defer only with written acceptance.

## 4. Rating scale

**Likelihood:** 1 rare; 2 unlikely; 3 possible; 4 likely; 5 almost certain.

**Impact:** 1 negligible; 2 minor; 3 moderate; 4 major; 5 severe.

**Exposure bands:**

| Exposure | Rating band | Handling |
|---|---:|---|
| Low | 1–4 | Accept or monitor |
| Moderate | 5–9 | Treat and review monthly |
| High | 10–16 | Named owner and active treatment |
| Critical | 17–25 | Owner escalation before affected release |

These bands are used as consistent triage categories and are not statistical estimates.

## 5. Risk categories

- Technical/architecture
- Requirements and scope
- Software quality and testing
- AI/model validity
- Security and privacy
- Data integrity
- Operations and deployment
- Schedule and resources
- Documentation and traceability
- Stakeholder and ethical use

## 6. Triggers and reporting

Triggers include unresolved review findings, failed planned verification, missing owners, changed requirements, deployment changes, unavailability of model weights, privacy findings or new source/audit evidence.

The register will record status, trigger, treatment, evidence, owner and review date. Meeting notes may attach evidence, but the register remains the authoritative list.

## 7. RMMM linkage

Risk Mitigation, Monitoring and Management actions are maintained in the register. `RMMM_TOP_THREE.md` provides focused plans for the highest-priority risks requiring immediate attention. RMMM entries shall not be presented as completed unless evidence exists.

## 8. Quality-gate linkage

Risk review is a required input to ISO/25010 quality gates. A high or critical risk with no approved treatment is a release blocker for the affected quality characteristic.

## 9. Reporting cadence

- Weekly during active implementation or testing
- At requirement/design/test review milestones
- Before release or deployment decisions
- Whenever a trigger is observed
- At project closure

## 10. Two risks proposed for dropping

The following risks are not deleted from the evidence baseline until an owner approves the change. They are candidates to stop active monitoring because the affected scope is explicitly proposed or non-production:

| Candidate risk | Reason to drop/close | Required justification |
|---|---|---|
| Lecturer override workflow risk | The lecturer role and override are not implemented or in the current production scope. | Accept that no override exists and close only as “not applicable to v0.7”; do not claim implementation. |
| VLM assessment availability risk | `vlm_analyzer.py` is an empty placeholder and VLM output is explicitly out of scope. | Mark the risk as rejected/not applicable until VLM work is separately approved. |
