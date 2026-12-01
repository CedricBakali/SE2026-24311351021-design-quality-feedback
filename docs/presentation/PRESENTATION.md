# DesignScore Assignment Presentation

**Project:** An AI-Based Graphic Design Quality Assessment and Feedback System for Improving Digital Creative Skills in Malawi  
**Student registration number:** 24311351021  
**Assignment token:** CB21-G3PN-TG26

## Slide 1 — Problem and motivation

- Ordinary users often lack affordable, accessible graphic-design feedback.
- Poor designs may be shared or printed without understanding visible weaknesses.
- Target users include students, small-business owners, teachers and entrepreneurs.

**Speaker note:** State that the project supplements rather than replaces professional designers.

## Slide 2 — Approved project aim

To design, develop and evaluate a web-based AI-assisted graphic design quality assessment and feedback system that supports digital creative skills among ordinary users in Malawi.

**Speaker note:** Explain that Malawi relevance and ordinary-user language guide the scope.

## Slide 3 — Requirements and elicitation

- 27 functional requirements.
- 18 non-functional requirements.
- Three use cases and five Volere shells.
- Elicitation is planned; real participants, consent and findings remain pending.

**Speaker note:** Do not claim interviews occurred.

## Slide 4 — System architecture

- Flask modular monolith.
- Jinja browser UI.
- SQLite persistence.
- Local upload storage.
- CV and optional AI services.
- ReportLab PDF output.

**Speaker note:** Explain that this is a local/as-built architecture, not a claimed production deployment.

## Slide 5 — Main implemented modules

- Authentication and role guards.
- Upload and eight-principle CV assessment.
- CLIP and NIMA opinions.
- Combined scoring.
- Plain-language feedback and suitability.
- History and PDF reports.
- Administrator dashboard and account management.

## Slide 6 — AI assessment pipeline

1. Upload and validate.
2. RGB/downscale.
3. Eight CV principles.
4. Optional CLIP.
5. Optional NIMA.
6. 50/25/25 renormalised combination.
7. Feedback and suitability.
8. Persistence and presentation.

**Speaker note:** Explain that no missing component is treated as zero.

## Slide 7 — Design and database

- Three implemented tables: users, analyses and design_labels.
- Proposed submission, component, feedback, suitability, model, review and consent entities.
- Seven ADRs.
- 23 editable PlantUML sources.

**Speaker note:** Lecturer override and region annotation are proposed only.

## Slide 8 — Testing strategy

- Unit, integration, system and acceptance testing.
- Equivalence, boundary and decision-table methods.
- White-box CFG and basis-path work.
- Security and privacy review.
- Test evidence: the preserved verbose output lists all 295 tests as passed, with the final summary of 295 passed in 377.78 seconds; the launching shell separately recorded exit code 0. A cleanup `PermissionError` followed the summary and was not a test failure. Historical preserved output records 286 passed in 324.44 seconds; its exit code and separate failed/skipped counts were not preserved. Claims of 218.85/258.04/222.95/322.55 seconds have no preserved output and are not reported.

**Speaker note:** Distinguish the historical preserved output from the separately shell-verified latest run; do not treat passing tests as coverage evidence.

## Slide 9 — Verified and pending Signature Challenges

- Expert agreement: pending.
- Region/actionable feedback: text feedback exists; highlighted regions pending.
- Resize/recompression ±5% consistency: not measured.
- Malawian fairness: not evaluated.

**Speaker note:** State that none is passed until actual evidence exists.

## Slide 10 — Limitations

- No content-signature upload validation.
- Logout remains GET.
- NIMA and CLIP not project-human-validated.
- Coverage not measured.
- No production load/reliability evidence.
- No signed UAT or elicitation evidence.

## Slide 11 — Project management and quality

- Development reconstruction resembles incremental/evolutionary prototyping.
- Proposed plans cover WBS, estimation, budget, risk, SCM and maintenance.
- Measured evidence is separated from assumptions.

## Slide 12 — Conclusion and tomorrow

Focus next:

1. Expert human-rating protocol.
2. Region feedback experiment.
3. Resize/recompression test.
4. Malawian fairness audit.
5. Collect participant evidence.

**Speaker note:** Close honestly: documentation is complete to the extent that evidence exists; the four Signature Challenges remain future work.
