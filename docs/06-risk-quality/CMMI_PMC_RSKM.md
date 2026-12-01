# CMMI PMC and RSKM Mapping

This document maps project-management and risk activities to CMMI-style Project Monitoring and Control (PMC) and Risk Management (RSKM) practices. It is a process mapping, not a CMMI appraisal or maturity rating.

## 1. Project Monitoring and Control

| Practice | Project implementation | Evidence |
|---|---|---|
| Monitor project planning parameters | Review scope, revision, test and risk status | Baseline, RTM and status meetings |
| Monitor commitments | Track requirement, review and evidence commitments | Risk register, QA plan, defect register |
| Monitor project risks | Review exposure, triggers and treatment | `RISK_REGISTER.md` and `RMMM_TOP_THREE.md` |
| Monitor data management | Track database, upload and evidence handling | Database audit, privacy controls |
| Conduct progress reviews | Scheduled milestone reviews | Dated review records |
| Conduct milestone reviews | Gate evidence and exception decisions | `ISO_25010_AND_QUALITY_GATES.md` |
| Manage corrective actions | Assign action, owner, due date and verification | Defect/risk review records |

## 2. Risk Management

| Practice | Project implementation | Evidence |
|---|---|---|
| Determine risk sources/categories | Technical, AI, security, data, testing, operations and ethics categories | `RISK_MANAGEMENT_PLAN.md` |
| Identify risks | Source/baseline audit and requirements review | 20-entry risk register |
| Evaluate, classify and prioritize risks | Likelihood x impact planning exposure | Heat map and exposure bands |
| Develop risk handling strategies | Mitigation, monitoring, management and contingency | Register/RMMM |
| Monitor risk parameters | Trigger, status and evidence review | Review cadence |
| Implement mitigation plans | Named owner and specific actions | Register and top-three RMMM |

## 3. PMC/RSKM operating rhythm

| Event | Input | Output |
|---|---|---|
| Weekly status | Open risks, defects, test and change status | Corrective action and review decisions |
| Milestone review | Requirements/design/test/gate evidence | Approved gate or exception |
| Risk review | Triggers and register changes | Updated owners/status/treatment |
| Release review | Quality gates and residual risks | Release decision or hold |
| Closure | Final evidence and open-risk disposition | Accepted residual-risk record |

## 4. Corrective-action record template

| Field | Entry |
|---|---|
| Issue/risk ID |  |
| Variance or trigger |  |
| Root-cause status | Confirmed / unconfirmed |
| Corrective action |  |
| Owner |  |
| Due date |  |
| Evidence required |  |
| Verification result |  |
| Closure approval |  |

## 5. Responsibility assignment

| Responsibility | Suggested role |
|---|---|
| Planning and scope decisions | Project owner |
| Technical remediation | Technical lead |
| QA evidence and gate review | QA lead |
| Security/data review | Security reviewer |
| Independent challenge | Supervisor/reviewer |

## 6. Evidence rules

- Preserve revision, command, environment and raw evidence for measured claims.
- Mark no-result and not-measured conditions explicitly.
- Do not convert a passing historical test run into a claim of production readiness.
- Close a risk only after evidence supports closure and a responsible owner records the decision.
