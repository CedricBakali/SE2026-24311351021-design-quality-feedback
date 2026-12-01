# ISO/IEC 25010 Mapping and Quality Gates

This document maps observed evidence and proposed controls to ISO/IEC 25010 quality characteristics. It does not certify conformance or claim ISO assessment.

## Characteristic mapping

| Characteristic | Subcharacteristics in scope | Current evidence | Residual gap |
|---|---|---|---|
| Functional suitability | Completeness, correctness, appropriateness | Eight-category CV, CLIP/NIMA, reports and role flows; historical tests | No expert judgment validation or full UAT |
| Performance efficiency | Time behaviour, resource utilisation, capacity | Source has image downscaling and lazy model loading | No p95, soak, 90-user or capacity evidence |
| Compatibility | Co-installability, interoperability | Flask/Python and document/database components identified | No deployment matrix or interoperability test |
| Usability | Appropriateness, learnability, operability, accessibility | Plain-language presentation and UI tests | Real UAT/SUS/accessibility evidence absent |
| Reliability | Fault tolerance, recoverability, availability, maturity | Optional AI fail-soft and fail tests | No soak, recovery or availability evidence |
| Security | Confidentiality, integrity, authenticity, accountability | Password hashing, role checks, owner scope, CSRF, SQL parameters | Upload signature, logout/cookie/throttle and threat testing partial |
| Maintainability | Modularity, reusability, analysability, modifiability, testability | Modular Flask services; historical preserved output records 286 passed in 324.44 s; latest full verbose output lists all 295 tests as passed and includes the final summary; launching shell recorded exit code 0. | Coverage and standard static complexity evidence absent |
| Portability | Adaptability, installability, replaceability | Windows `.venv` test evidence and configuration | No comparable-host/install matrix |

## Quality gates

| Gate | Required evidence | Status |
|---|---|---|
| G1 Requirements | Approved requirements, resolved scope and traceability | Partial |
| G2 Design | Source/design review and identified unresolved risks | Partial |
| G3 Implemented behavior | Source review plus reproducible tests | Historical baseline only |
| G4 Functional correctness | Passing focused and regression tests; defect disposition | Partial |
| G5 Security | Owner/role tests, upload/path review and security review | Partial |
| G6 Reliability | Repeatability, failure, recovery and soak evidence | Not evidenced |
| G7 Performance | Documented environment and measured targets | Not evidenced |
| G8 Usability/accessibility | Real UAT, accessibility checks and participant evidence | Not evidenced |
| G9 Model validity | Expert-rating study and documented domain limits | Not evidenced |
| G10 Fairness | Representative audit and stakeholder review | Not evidenced |
| G11 Operability | Deployment, backup, monitoring and rollback evidence | Not evidenced |
| G12 Release | Gate owner approval and signed residual-risk acceptance | Not achieved |

## Proposed pass rules

- No unresolved Critical risk affecting the release or characteristic.
- No open High security/data-integrity risk without written exception and compensating control.
- Planned functional and regression suites have executable evidence for the revision under test.
- Measured claims have a report, environment and revision.
- Coverage claims have an executed coverage artifact.
- Model claims identify available validation and cannot imply expert truth.
- Fairness claims require representative evidence and limitations.
- Accessibility claims require an audit or measured user evidence.

## Gate owner records

Release evidence shall record gate, evidence location, owner, date, decision and exceptions. Passing an automated test suite does not by itself pass all gates.
