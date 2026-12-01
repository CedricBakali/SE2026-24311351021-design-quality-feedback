# Final Documentation Completeness Audit

**Project:** An AI-Based Graphic Design Quality Assessment and Feedback System for Improving Digital Creative Skills in Malawi  
**Student registration number:** 24311351021  
**Assignment token:** CB21-G3PN-TG26

# 1. Audit scope

This audit compares the repository documentation against the supplied master assignment brief and existing evidence. It does not confirm that evidence not present in the repository exists.

No separate original assignment-brief file was identified. The supplied master task, existing project documents and source evidence were used as available assignment instructions.

# 2. Documentation status table

| Assignment requirement | Relevant document/file | Status | Explanation | Next action |
|---|---|---|---|---|
| Baseline inventory and metrics | `docs/00-baseline/` | COMPLETE WITH LIMITATIONS | Inventory, metrics and gap evidence are documented; coverage/performance/validation gaps remain. | Preserve limitations; add only real future measurements. |
| Signature Challenge gap analysis | `docs/00-baseline/SIGNATURE_CHALLENGE_GAP_ANALYSIS.md` | PENDING REAL EVIDENCE | Agreement, consistency and fairness are not demonstrated. | Execute the four approved challenge evaluations. |
| Process reconstruction/logbook | `docs/01-process/`, `docs/logbook/` | COMPLETE WITH LIMITATIONS | Git evidence and reconstruction are documented; no participant/session claims were added. | Supply real participation logs only if later evidenced. |
| SRS | `docs/02-requirements/SOFTWARE_REQUIREMENTS_SPECIFICATION.md` | COMPLETE WITH EVIDENCE PENDING | 27 FR, 18 NFR and business rules are present. | Complete real elicitation and NFR measurements. |
| Elicitation plan and evidence | `docs/02-requirements/ELICITATION_PLAN_AND_EVIDENCE.md` | PARTIAL | Complete templates exist; no real participant data or signatures are available. | Recruit/consent at least 10 participants and replace pending fields. |
| Traceability matrix | `docs/02-requirements/REQUIREMENTS_TRACEABILITY_MATRIX.md` | COMPLETE WITH LIMITATIONS | FR/NFR, use-case, design, test and stage links are mapped. | Update after actual evidence and test execution. |
| System Design Document | `docs/03-design/SYSTEM_DESIGN_DOCUMENT.md` | COMPLETE | Architecture, database, patterns, security, deployment and ADRs are documented. | Keep proposed items clearly separated. |
| 23 PlantUML sources | `docs/diagrams/` | COMPLETE; RENDERING PENDING | 23 sources exist with token and delimiter checks; no PNG/SVG renderer was available. | Approve and use Java/PlantUML locally. |
| Lecturer override and calibration | Proposed sections/diagrams only | COMPLETE AS PROPOSED | No implementation evidence was found. | Implement only later with roles, audit and study evidence if approved. |
| Testing plan | `docs/04-testing/SOFTWARE_TEST_PLAN.md` | COMPLETE WITH EXECUTION PENDING | Unit to acceptance strategy and all assignment targets are documented. | Execute approved tests and replace pending statuses with real reports. |
| Test-case register | `docs/04-testing/TEST_CASE_REGISTER.md` | COMPLETE WITH EXECUTION PENDING | 75 cases include requirement, technique, priority and status. | Execute, record actual evidence and update statuses. |
| Gherkin acceptance tests | `docs/04-testing/ACCEPTANCE_TESTS.feature` | COMPLETE WITH EXECUTION PENDING | 12 scenarios; existing and proposed behavior are tagged. | Execute existing scenarios with an approved runner/manual mapping. |
| QA and technical review | `docs/04-testing/QUALITY_ASSURANCE_PLAN.md`, `TECHNICAL_REVIEW_CHECKLIST.md` | COMPLETE AS TEMPLATES | IEEE 1028 principles and quality gates are defined. | Conduct and sign a real review. |
| Integration strategy | `docs/04-testing/INTEGRATION_TEST_STRATEGY.md` | COMPLETE AS PROCEDURE | Bottom-up dependencies, stubs and evidence are documented. | Execute integration suites. |
| Defect management | `docs/04-testing/DEFECT_REGISTER.md` | COMPLETE WITH REAL DEFECTS PENDING | Classification and Git bisect procedure exist; no defects are fabricated. | Reproduce, record and verify defects. |
| UAT usability evidence | `docs/04-testing/USER_ACCEPTANCE_TEST_TEMPLATE.md` | PARTIAL | Templates exist; participants, signatures and SUS evidence are blank. | Execute five-user SUS/UAT and complete records. |
| Project Management Plan | `docs/05-project-management/PROJECT_MANAGEMENT_PLAN.md` | COMPLETE AS PLAN | Forward-looking scope, controls and assumption status are stated. | Replace assumptions only with approved real planning data. |
| WBS and estimation | `docs/05-project-management/WORK_BREAKDOWN_STRUCTURE.md`, `FUNCTION_POINT_AND_EFFORT_ESTIMATION.md` | COMPLETE AS ASSUMPTION-BASED ESTIMATE | IFPUG-style sizing and assumed productivity are transparently stated. | Run formal count and obtain approved rates/effort if required. |
| CPM/PERT/Gantt | `docs/05-project-management/CPM_PERT_ANALYSIS.md`, `GANTT_AND_SCHEDULE.md` | COMPLETE AS RELATIVE/ASSUMED PLAN | No actual dates or completion evidence are claimed. | Approve calendar, resource availability and actual status. |
| RACI/budget/NPV | `docs/05-project-management/RACI_AND_BUDGET.md` | COMPLETE AS ASSUMED SCENARIO | MWK ceiling and 20% NPV scenario are explicit; NPV is approximately −MWK 627,000. | Replace assumptions with quotes/approved funding and real benefits. |
| Earned Value Management | `docs/05-project-management/EARNED_VALUE_MANAGEMENT.md` | COMPLETE AS TEMPLATE | PV baseline is proposed; EV/AC are unavailable. | Supply status dates and supported actuals. |
| Risk management | `docs/06-risk-quality/` | COMPLETE AS PRELIMINARY | 20 risks, heat map, RMMM and quality gates are documented. | Validate ratings, assign owners and update triggers. |
| Quality model | `docs/06-risk-quality/ISO_25010_AND_QUALITY_GATES.md` | COMPLETE WITH MEASUREMENTS PENDING | ISO 25010 categories and future gates are defined. | Measure and approve actual quality evidence. |
| CMMI PMC/RSKM | `docs/06-risk-quality/CMMI_PMC_RSKM.md` | COMPLETE | Process monitoring and risk discussions are documented at proposal level. | Use in later project governance; do not claim CMMI maturity. |
| Configuration management | `docs/09-configuration-maintenance/` | COMPLETE WITH FUTURE RELEASE PENDING | SCM, branches, versions, SBOM and change control are defined. | Use and verify in actual releases. |
| Maintenance/reengineering | `docs/09-configuration-maintenance/MAINTENANCE_PLAN_AND_REPORT.md`, `TAUTE_REENGINEERING_STRANGLER.md` | COMPLETE AS PLAN | IEEE 1219/Taute/strangler methods and weakest-module methodology are described. | Execute only after approved changes and evidence. |
| Process theory/case studies | `docs/10-theory-and-case-studies/` | COMPLETE | Waterfall/incremental/spiral/prototyping, patterns, ethics, Lighthouse/Canva/Twitter and Malawi data protection are covered. | Validate legal interpretations against authoritative advice if required. |
| User manual | `docs/07-operations/USER_MANUAL.md` | COMPLETE FOR AS-BUILT | Existing workflows are described; no proposed feature is marked working. | Confirm with manual test screenshots. |
| Administrator manual | `docs/07-operations/ADMINISTRATOR_MANUAL.md` | COMPLETE FOR AS-BUILT | Existing account and dashboard operations are described. | Confirm destructive-operation evidence and role setup. |
| Operations runbook | `docs/07-operations/OPERATIONS_RUNBOOK.md` | COMPLETE AS TEMPLATE | Startup, backup, incident and smoke-test procedures are provided. | Execute in an approved environment and record sign-off. |
| Installation/setup | `docs/07-operations/INSTALLATION_AND_SETUP.md` | COMPLETE AS PROCEDURE | Local setup follows actual requirements and routes. | Verify on a clean approved environment. |
| Presentation | `docs/presentation/PRESENTATION.md`, `SPEAKER_NOTES.md` | COMPLETE AS SUBMISSION DRAFT | 12 slides are present and pending evidence is not claimed. | Review, add actual screenshots/evidence and present. |
| Student reflection | `docs/08-submission/STUDENT_REFLECTION.md` | PENDING STUDENT INPUT | Blank student-authored section is intentional. | Student completes honest reflection. |
| AI-use disclosure | `docs/08-submission/AI_USE_DISCLOSURE.md` | PENDING STUDENT CONFIRMATION | AI/documentation assistance use is not attributed without student confirmation. | Complete tool/scope/review fields. |
| Final index/checklist | `docs/08-submission/` | COMPLETE AS TRACKER | Links and statuses are documented. | Update after remaining evidence and rendering. |
| 25-task WBS | `docs/05-project-management/WORK_BREAKDOWN_STRUCTURE.md` | COMPLETE AS PLAN | 25 leaf tasks are defined as proposed work. | Approve schedule and real completion evidence. |
| Wideband Delphi | `docs/05-project-management/WIDEBAND_DELPHI_ESTIMATION.md` | DOCUMENT COMPLETE; ESTIMATES PENDING | Three estimator roles and a blank register are defined; no estimates were obtained. | Conduct real rounds with participating estimators. |
| Hand-drawn diagram evidence | No repository file identified | PENDING REAL EVIDENCE | No two hand-drawn diagram photographs were found. | Supply and link actual photographs. |
| Rendered diagram evidence | `docs/diagrams/` | PENDING REAL EVIDENCE | 23 editable sources exist; no PNG/SVG or visual inspection evidence exists. | Render locally and inspect all diagrams. |
| Final release/SBOM/checksum | `docs/09-configuration-maintenance/` | PENDING REAL EVIDENCE | Procedures exist; no release artifact, SBOM or checksum was identified. | Build and record the approved release. |
| Demonstration video | No repository file identified | PENDING REAL EVIDENCE | No ten-minute unedited video was identified. | Record and preserve approved demonstration evidence. |

# 3. Missing evidence and real work remaining

## Signature Challenges

1. **Expert agreement/trustworthy scoring:** collect approved 100-design, three-expert ratings and calculate/document Spearman agreement.
2. **Actionable feedback/region highlighting:** implement or test region-associated feedback only if approved; text-only feedback is partial.
3. **Resize/recompression consistency:** create transformation pairs and verify the ±5% criterion.
4. **Malawian fairness:** collect/approve representative evidence and audit systematic penalties or document mitigation.

## Other outstanding evidence

- at least 10 completed elicitation sessions and consent evidence;
- signed UAT and a five-user SUS study;
- 60+ appropriately classified/executed tests;
- at least 20 evidenced characterisation tests;
- 80% line/70% branch new-code coverage and 50% whole-system v1.0.0 coverage;
- at least five confirmed defects and resolution evidence;
- 90-concurrent-user test and p95 at or below eight seconds;
- eight-hour reliability and Goel-Okumoto NHPP analysis;
- WCAG 4.5:1/3:1 and keyboard evidence;
- 20,000-design storage evidence and one-year retention policy;
- diagram rendering and visual review;
- release/signed technical review and operation evidence;
- screenshots, demo/video evidence and student presentation finalization.

# 4. Diagram and release status

The repository has exactly 23 `.puml` sources. No PNG/SVG render exists in the verified environment. Java, PlantUML CLI and Graphviz were unavailable. Rendering and visual review remain pending.

# 5. Overall completeness conclusion

**Status:** DOCUMENTATION COMPLETE WITH EVIDENCE PENDING

The repository now has the major assignment documentation categories. The historical preserved test output records 286 passed in 324.44 seconds; the full verbose output for the latest run lists all 295 tests as passed and ends with the 295-pass summary, while the launching shell separately recorded exit code 0. Real elicitation, model evaluation, fairness, performance, reliability, UAT and demonstration evidence remain pending. No pending item is presented as complete.

# 6. Cross-document inconsistencies found and corrected

- The README previously stated that CV and AI outputs were never combined, showed a stale 128-test command, and described the 295-case run as collection-only. It has been reconciled to describe the implemented ordinary-user combined score, the historical preserved output (286 passed) and the separately shell-verified latest full run (295 passed).
- Two configuration-maintenance documents contained a typographical full-hash variant. Both now use the same full commit value recorded in the baseline/process documents.
- The Gantt and Git diagrams no longer claim actual calendar dates or undocumented merge/commit events.
- Ordinary-user technical detail is now consistently described as plain-language principle detail with optional numerical principle scores, while CLIP/NIMA technical component details remain administrator-facing.
- Lecturer override, region annotation and expert calibration are consistently labelled proposed rather than implemented.
- The final index/checklist now tracks hand-drawn evidence, diagram rendering, release/SBOM/checksum, video and student evidence explicitly.

# 7. Mathematical and factual uncertainties

- The IFPUG 113-UFP/121-AFP estimate is assumption-based and is not an audited count.
- The 605-person-hour and 9-week project estimates are planning scenarios, not historical effort.
- The MWK 8.5 million ceiling and MWK 8 million BAC are planning assumptions, not spend or approved funding.
- The 20% NPV scenario assumes MWK 3.5 million net benefit for three years and yields approximately −MWK 627,000. It is not a forecast.
- PERT durations, CPM critical path and 42.33-working-day estimate are relative assumptions, not earned or elapsed time.
- The full verbose output for the latest execution lists all 295 tests as passed and ends with the 295-pass summary; the launching shell separately recorded exit code 0. Historical preserved output records 286 passed in 324.44 seconds without a preserved exit code or separate failed/skipped counts. A cleanup exception followed both summaries and was not a test failure. Claims of 218.85 s, 258.04 s, 222.95 s and 322.55 s have no preserved output and are not reported as verified. Test results are not coverage evidence.
- Java/PlantUML/Graphviz availability and final PNG/SVG rendering remain pending.
