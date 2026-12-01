# Software Engineering Theory and Case Studies

**Project:** An AI-Based Graphic Design Quality Assessment and Feedback System for Improving Digital Creative Skills in Malawi  
**Assignment token:** CB21-G3PN-TG26

# 1. Process models

## Waterfall

Waterfall uses sequential requirements, design, implementation, testing and maintenance phases. It is understandable and supports stable specifications, but poor external feedback is costly. DesignScore did not establish formal sign-offs or a complete sequential plan.

## Incremental development

The repository is feature-oriented: authentication, dashboard, CV principles, feedback, administration, CLIP, NIMA and reporting were added in increments. This is strongly supported by Git history.

## Spiral

Spiral emphasizes risk analysis and iteration. Some risk-reducing work is visible—security hardening and a validation scaffold—but no formal repeated risk-plan/evaluation cycle is evidenced.

## Evolutionary prototyping

Evolutionary prototyping is recommended for remaining work. The dashboard revert and UI refinements show evolution, but external-user evaluation is not evidenced. Proposed iterations should use acceptance criteria, prototypes, participant evidence and regression tests.

# 2. Pipe-and-filter architecture

DesignScore resembles pipe-and-filter in `RGB -> CV features -> eight principles -> CV overall -> optional CLIP -> optional NIMA -> combination -> feedback/suitability -> persistence/presentation`.

It is not a complete pipe-and-filter implementation because `/analyze` orchestrates stages directly, data contracts are heterogeneous and filesystem/database/presentation concerns are interleaved. The realistic proposal is a modular-monolith pipeline with typed stage interfaces, not a microservice split.

# 3. Design patterns

## Strategy

The eight `score_*` functions are separate algorithms but are not formal Strategy objects. A future `PrincipleStrategy` interface and concrete strategies would make rules interchangeable.

## Composite

Feedback currently uses separate dictionaries/lists. A future `ReportComponent`/`FeedbackComposite` could assemble summary, strengths, weaknesses, recommendations and suitability for HTML/PDF consistently.

## Decorator

Region annotations are not implemented. A future `ImageAnnotation` interface could be wrapped by Region, Arrow and Label decorators while preserving the original upload.

# 4. Canva accessibility/design-check case study

Canva-type design tools expose automated contrast, alignment and content checks. The relevant lesson for DesignScore is to present brief, actionable guidance and distinguish heuristic checks from professional judgment. DesignScore already separates a combined score from technical details; region highlighting remains proposed.

# 5. Google Lighthouse architecture/design case study

Lighthouse uses category scores, diagnostics and actionable recommendations. DesignScore can apply the same principle: headline outcome, short explanation, weakest-first actions and detailed evidence. It should not imply that Lighthouse-style output is scientifically validated for graphic design. Future accessibility, performance and SEO-like checks should be measurable.

# 6. Twitter image-cropping crisis 2020–2021

Twitter's automated image-crop controversy showed that model behavior can amplify cultural and demographic bias. It is a cautionary example for DesignScore:

- source: 2020–2021 public controversy and Twitter engineering reports;
- hazard: systematic cropping preference could disadvantage people/groups;
- existing DesignScore control gap: no Malawian-design fairness audit;
- required control: representative data, differential analysis, human review, documented limits and mitigation.

## Fishbone analysis

- **Data:** nonrepresentative image/sample data.
- **Model:** pretrained CLIP/NIMA domains may not represent Malawi.
- **Process:** no expert-rating or fairness gate.
- **People:** no documented stakeholder review.
- **Environment:** variable resolution/connectivity/cultural context.
- **Measurement:** no correlation, consistency or subgroup outcomes.

# 7. ACM/IEEE-CS AI-only grading ethics

An AI-only grade must not replace human review where consequences are educational or professional. Human reviewers must see limitations and can challenge or override a recommendation. In DesignScore, no lecturer override or expert calibration exists; any future override shall preserve the original score and rationale.

# 8. Malawi Data Protection Act, 2024

DesignScore stores names, email addresses, passwords and uploaded designs. A future compliance review shall address lawful basis, notice, purpose limitation, data minimization, retention, security, subject rights, data transfer and breach response. The Act is relevant, but no legal determination is made here.

# 9. Debugging approaches

## Brute-force logging

Use focused structured events and sanitized values. Do not log passwords or full sensitive paths.

## Program slicing

Trace only relevant `/analyze` variables/branches: file validation, decode, category, CLIP, NIMA, combination and suitability.

## Git bisect

After a reproducible regression, bisect against a known-good commit. Record the first bad commit and retest evidence.

# 10. TDD and static analysis

Test-driven development should begin with a failing acceptance/unit test, implement the smallest change and rerun focused plus characterisation tests. Static analysis requires an approved Python tool; no configured linter or baseline result is evidenced.

# 11. OWASP Top 10 considerations

The security audit already identifies password hashing, authorization, CSRF and upload privacy, while noting logout GET, cookie settings, brute-force controls and content-signature gaps. A future OWASP review shall test broken access control, cryptographic failure, injection, insecure design, misconfiguration, vulnerable dependencies, authentication failure, integrity failure, logging and SSRF/file-path risks.
