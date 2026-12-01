# Testing Gaps and Action Plan

**Assignment token:** CB21-G3PN-TG26

No gap below is described as achieved.

| Gap | Evidence needed | Realistic next action |
|---|---|---|
| Expert agreement across 100 designs rated by three experts | Approved overall-first protocol, three independent holistic ratings per design, exclusions, unique pairing, expert-mean-versus-combined-score Spearman rho and CI, inter-rater reliability | Secure approvals and materials, assemble 100 permitted designs, recruit three experts, collect and preserve ratings, then use a reproducible analysis workflow. `scripts/validate_clip.py` compares supplied ratings with CLIP `ai_score` only and is not the primary C1 calculation. |
| Malawian cultural fairness | Representative sourced Malawian-design set, fairness question and results, stakeholder review | Define sampling/protection plan and audit systematic score differences/penalties |
| Resize/recompression consistency | Original/transformed image pairs, transformation matrix, score differences, ±5% proportion | Add a controlled repeatability test set without modifying CV implementation |
| Eight-hour reliability | Eight-hour soak log, environment, failures, recovery and resource use | Configure an isolated environment and run approved soak test |
| 90-user load testing | Load profile, virtual-user setup, operation mix, error and latency data | Use an approved load tool and production-like server |
| p95 ≤8 seconds per image | 4 GB-RAM laptop, 2 Mbps link or documented proxy, repeated representative image results | Baseline 100+ image measurements and optimize before target claim |
| Usability with five participants | Consent, participant roles, task completion, observations and findings | Conduct approved moderated usability sessions |
| Signed UAT | Signed UAT template, participant IDs, acceptance decisions | Recruit and record real signed UAT |
| Actual defect discovery and resolution | Reproducible defects, severity, fixes, re-test evidence | Perform security/usability/edge-case review; use defect register |
| Branch/line coverage | Executed coverage report and configuration | Add approved coverage tooling and run suite in isolated environment |
| OWASP/security validation | Threat model and test/review evidence | Perform OWASP-oriented review and penetration review |
| IEEE 1028 review | Reviewer list, dated checklist, findings and approval | Schedule a formal technical review |
| 20,000-design storage | Load dataset, query/write latency and retention behavior | Create a separate SQLite/load test before production migration |
| One-year retention | Implemented policy/archive/deletion and audit evidence | Define institutional policy and retention mechanism |
| Region-linked feedback | Region coordinates and user-visible annotations | Refactor to separate detection/annotation components |
| Lecturer override | Approved roles, permissions, rationale/audit requirements | Implement only as proposed future code; do not relabel an ordinary/admin score override |
| At least 60 classified and executed tests | Source snapshot, execution report grouped by test type, pass/fail/error evidence | Execute an approved suite and preserve environment/revision evidence |
| 20 characterisation tests with evidence | Characterisation test list and execution report | Create a characterization run or explicitly preserve current source tests, then evidence execution |
| New-code coverage ≥80% line and ≥70% branch | Executed coverage report for changed/new code | Configure an approved coverage tool and rerun relevant suite |
| Whole-system coverage ≥50% by v1.0.0 | Executed line coverage report for the whole application | Establish baseline, execute broader suite and report real coverage |
| At least five real defects | Reproduction, severity, priority, resolution and retest evidence | Conduct review/test investigation and record only confirmed defects |
| Five-user SUS usability test | Consent, SUS responses and calculated scores | Conduct and report only real, signed/anonymized participant evidence |
| Goel-Okumoto NHPP reliability analysis | Eight-hour failure log and approved statistical input | Run eight-hour test and compute model fit with named tool/procedure |

# Student input required

- Provide signed UAT and participant details.
- Approve or provide an expert-rating protocol and experts.
- Decide institutional retention/consent policy.
- Provide an actual performance/load/reliability environment.
- Supply real defect discoveries only when reproducible.
