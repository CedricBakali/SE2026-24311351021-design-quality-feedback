# Test Case Register

Execution status values: **EXISTING SOURCE EVIDENCE**, **PROPOSED NOT RUN**, **NOT RUN**. Existing evidence means source tests exist; it does not mean this task reran or passed them.

Priority values: Critical, High, Medium or Low.

| Test ID | Requirement | Technique | Objective | Priority | Preconditions | Test inputs | Execution steps | Expected result | Implementation status | Evidence/execution status |
|---|---|---|---|---|---|---|---|---|---|---|
| TC-AUTH-001 | FR-001 | Equivalence | Valid registration | High | Fresh DB | New username/email/password 12 chars | Submit registration | Account exists with `user` role | BUILT | EXISTING SOURCE EVIDENCE |
| TC-AUTH-002 | FR-001 | Boundary | Minimum password | High | Fresh DB | 7 and 8-character passwords | Submit both | 7 rejected; 8 accepted | BUILT | EXISTING SOURCE EVIDENCE |
| TC-AUTH-003 | FR-001 | Equivalence | Reject duplicate email | High | Existing account | Existing email | Submit registration | Duplicate rejected | BUILT | EXISTING SOURCE EVIDENCE |
| TC-AUTH-004 | FR-001 | Equivalence | Reject malformed email | Medium | Fresh DB | `not-an-email` | Submit registration | Invalid email rejected | BUILT | NOT RUN in source inventory |
| TC-AUTH-005 | FR-002 | Equivalence | Valid login | Critical | Active account | Correct credentials | Submit login | Dashboard redirect and session | BUILT | EXISTING SOURCE EVIDENCE |
| TC-AUTH-006 | FR-002 | Negative | Invalid login | High | Active account | Wrong password/email | Submit login | Login denied | BUILT | EXISTING SOURCE EVIDENCE |
| TC-AUTH-007 | FR-002 | Negative | Disabled login | High | Disabled account | Correct credentials | Submit login | Disabled account rejected | BUILT | EXISTING SOURCE EVIDENCE |
| TC-AUTH-008 | FR-003 | State transition | Logout | High | Signed-in account | GET `/logout` current behavior | Request logout, then protected route | Session clears | BUILT/PARTIAL | EXISTING SOURCE EVIDENCE; POST logout is proposed |
| TC-AUTH-009 | FR-004 | Equivalence | Password change valid | High | Signed in | Correct current, valid new, matching confirm | Submit password form | Password updated | BUILT | PARTIAL source evidence |
| TC-AUTH-010 | FR-004 | Negative | Password change invalid | High | Signed in | Wrong current/mismatched/short new | Submit password form | Password unchanged | BUILT | NOT RUN |
| TC-AUTH-011 | FR-005 | Access control | Protected routes deny anonymous | Critical | Signed out | `/dashboard`, `/history`, `/analyze` | Request all | Login redirect/denial | BUILT | EXISTING SOURCE EVIDENCE |
| TC-AUTH-012 | FR-006 | Negative | Normal user denied admin | Critical | Normal account | `/admin/` | Request route | 403 | BUILT | EXISTING SOURCE EVIDENCE |
| TC-AUTH-013 | FR-006 | Access control | Disabled/demoted admin denied | Critical | Disabled or demoted account | Admin routes | Request routes | Login/403 denial | BUILT | EXISTING SOURCE EVIDENCE |
| TC-UP-001 | FR-008 | Equivalence | Valid PNG upload | High | Signed in | PNG poster | POST `/analyze` | 302 to result | BUILT | EXISTING SOURCE EVIDENCE |
| TC-UP-002 | FR-008 | Equivalence | Valid JPG/WEBP/BMP/GIF upload | Medium | Signed in | One valid file for each format | POST each | Accepted or format-specific documented support | BUILT | PARTIAL source evidence |
| TC-UP-003 | FR-008 | Negative | Missing file | High | Signed in | Empty multipart | POST `/analyze` | Clear error | BUILT | EXISTING SOURCE EVIDENCE |
| TC-UP-004 | FR-009 | Boundary | 10 MiB request | High | Signed in | Valid payload exactly 10 MiB | POST | Expected policy result | PARTIAL | NOT RUN |
| TC-UP-005 | FR-009 | Boundary | Over-10-MiB request | High | Signed in | Valid payload above 10 MiB | POST | 413/clear error | BUILT | SOURCE 413 logic; execution not repeated |
| TC-UP-006 | FR-009 | Equivalence | Unsupported extension | High | Signed in | `.txt`, `.exe`, no extension | POST | Rejected | BUILT/PARTIAL | EXISTING SOURCE EVIDENCE |
| TC-UP-007 | FR-009 | Negative | Corrupt renamed image | Critical | Signed in | Text bytes named `.png` | POST | Rejected before persistence proposed | NEW/PROPOSED | NOT RUN |
| TC-UP-008 | FR-009 | Negative | Image magic/MIME mismatch | Critical | Signed in | MIME mismatch and spoofed signature | POST | Proposed content validation rejects | NEW/PROPOSED | NOT RUN |
| TC-UP-009 | FR-010 | Boundary | Long-side resize | High | Valid 3000 x 2000 image | Large PNG | Analyze | Longest side max 1000 | BUILT | EXISTING unit-style source test |
| TC-UP-010 | FR-010 | Equivalence | RGB conversion | High | Valid JPG/PNG | RGB image | Analyze | Pillow RGB/NumPy array | BUILT | NOT RUN |
| TC-UP-011 | FR-026 | Negative | Decode failure | High | Valid extension/corrupt bytes | Corrupt PNG | POST | User-safe failure; no saved false result | PARTIAL | NOT RUN |
| TC-UP-012 | FR-026 | Recovery | AI component exception | High | Logged in | Stub CLIP/NIMA raises | Analyze | CV result stored and AI unavailable | BUILT | EXISTING SOURCE EVIDENCE |
| TC-CV-001 | FR-011 | Equivalence | Eight category contract | Critical | Valid poster | Synthetic poster | Analyze | Exactly eight 0–100 categories | BUILT | EXISTING SOURCE EVIDENCE |
| TC-CV-002 | FR-011 | Boundary | Category score range | High | Multiple generated images | Very dark/blank/complex | Analyze | Scores remain 0–100 | BUILT | EXISTING SOURCE EVIDENCE |
| TC-CV-003 | FR-012 | Boundary | CV grade thresholds | High | Known overall scores | 90,89,80,79,70,69,60,59 | Calculate grade | Correct fixed band | BUILT | EXISTING SOURCE EVIDENCE |
| TC-CV-004 | FR-012 | Equivalence | CV mean | High | Eight known scores | 40,50,... | Calculate overall | Rounded arithmetic mean | BUILT | EXISTING SOURCE EVIDENCE |
| TC-CV-005 | FR-011 | White-box | Readability blend | Medium | Known contrast/white/typography | Known category scores | Analyze readability | Weighted blend 0.5/0.25/0.25 | BUILT | SOURCE INVENTORY; NOT RUN |
| TC-AI-001 | FR-013 | Equivalence | CLIP available | High | Available/stubbed weight | Valid image | Analyze | 0–100 score and model ID | BUILT | EXISTING SOURCE EVIDENCE |
| TC-AI-002 | FR-013 | Negative | CLIP unavailable | High | Missing/failed weight | Valid image | Analyze | Unavailable; assessment continues | BUILT | EXISTING SOURCE EVIDENCE |
| TC-AI-003 | FR-013 | Repeatability | CLIP same image | Medium | Stubbed stable model | Same image twice | Analyze twice | Same result | BUILT | EXISTING SOURCE EVIDENCE |
| TC-AI-004 | FR-014 | Equivalence | NIMA native scale | High | Stubbed NIMA | 7.2 rating | Analyze/store | Stored as 7.2, not 72 | BUILT | EXISTING SOURCE EVIDENCE |
| TC-AI-005 | FR-014 | Negative | NIMA unavailable | High | Missing checkpoint | Valid image | Analyze | Unavailable; assessment continues | BUILT | EXISTING SOURCE EVIDENCE |
| TC-COMB-001 | FR-015 | Equivalence | Full blend | Critical | Three component scores | 80/60/7.0 | Combine | 72 and 50/25/25 | BUILT | EXISTING SOURCE EVIDENCE |
| TC-COMB-002 | FR-015 | Boundary | Missing NIMA | Critical | CV/CLIP only | 90/30/None | Combine | Renormalize CV/CLIP; score 70 | BUILT | EXISTING SOURCE EVIDENCE |
| TC-COMB-003 | FR-015 | Equivalence | Single component | High | NIMA only | 8.0 | Combine | NIMA weight 1.0; score 80 | BUILT | EXISTING SOURCE EVIDENCE |
| TC-COMB-004 | FR-015 | Negative | No usable component | High | All unavailable/invalid | None/invalid | Combine | No combined score | BUILT | EXISTING SOURCE EVIDENCE |
| TC-COMB-005 | FR-015 | Boundary | NIMA scale/clamp | High | Native values | -3,5.55,12 | Convert | 0,55.5,100 | BUILT | EXISTING SOURCE EVIDENCE |
| TC-COMB-006 | FR-015 | Decision table | Weight availability matrix | Critical | Configured weights | 8 available/missing combinations | Combine | Missing components excluded/renormalized | BUILT | EXISTING SOURCE EVIDENCE |
| TC-FEED-001 | FR-017 | Boundary | Strength threshold | High | Eight category scores | 75 and 74 | Build feedback | 75 strength; 74 not strength | BUILT | EXISTING SOURCE EVIDENCE |
| TC-FEED-002 | FR-017 | Boundary | Weakness threshold | High | Eight category scores | 60 and 59 | Build feedback | Below 60 weakness | BUILT | EXISTING SOURCE EVIDENCE |
| TC-FEED-003 | FR-017 | Equivalence | Weakest-first order | High | Scores 30/50/80 | Three categories | Build feedback | Lowest score first | BUILT | EXISTING SOURCE EVIDENCE |
| TC-FEED-004 | FR-016 | Equivalence | Plain ordinary result | High | Completed assessment | Ordinary session | Open result | Combined score, appearance, main fix, suitability | BUILT | EXISTING SOURCE EVIDENCE |
| TC-SUIT-001 | FR-019 | Equivalence | Four categories | High | Valid properties/quality | 1200 square/80 | Assess | Four fixed categories | BUILT | EXISTING SOURCE EVIDENCE |
| TC-SUIT-002 | FR-019 | Decision table | Quality/resolution outcomes | Critical | Dimensions and quality combinations | Small/large and low/high | Assess | Correct four outcome strings | BUILT | EXISTING SOURCE EVIDENCE |
| TC-SUIT-003 | FR-018 | Boundary | Poor quality guidance | High | Low quality assessment | Score 44/35 | Open result/report | Improvement guidance and caution | BUILT | EXISTING SOURCE EVIDENCE |
| TC-SUIT-004 | FR-019 | Negative | Unknown quality | High | Valid dimensions/no score | None | Assess | Needs technical checking | BUILT | EXISTING SOURCE EVIDENCE |
| TC-SUIT-005 | FR-019 | Equivalence | DPI honest printing | High | Printing properties | 2400x3508 JPEG | Assess | PPI assumptions, no DPI guarantee | BUILT | EXISTING SOURCE EVIDENCE |
| TC-DB-001 | FR-027 | Integration | Save complete assessment | Critical | Temporary DB/logged user | Result + AI + suitability | Analyze/save/get | Row includes owner and stored values | BUILT | EXISTING SOURCE EVIDENCE |
| TC-DB-002 | FR-027 | Migration | Legacy schema upgrade | High | Legacy DB | Existing old row | Initialize DB | Columns added, old row preserved | BUILT | EXISTING SOURCE EVIDENCE |
| TC-DB-003 | FR-021 | Access control | Owner history | Critical | Two users | One analysis each | Open history | Each sees own only | BUILT | EXISTING SOURCE EVIDENCE |
| TC-DB-004 | FR-027 | Negative | Broken JSON tolerance | Medium | Row with malformed JSON | Malformed category/suitability JSON | Read row | No crash; unavailable/unknown | BUILT | EXISTING SOURCE EVIDENCE |
| TC-RPT-001 | FR-022 | Equivalence | Genuine PDF | Critical | Completed assessment | Owner session | Download report | 200, PDF MIME/signature | BUILT | EXISTING SOURCE EVIDENCE |
| TC-RPT-002 | FR-022 | Role/negative | Ordinary PDF privacy | Critical | Ordinary session/technical data | PDF endpoint | Download | Technical model/principle data excluded | BUILT | EXISTING SOURCE EVIDENCE |
| TC-RPT-003 | FR-020 | Role | Administrator technical detail | High | Admin session | Completed assessment | Open result/report/PDF | Technical details visible | BUILT | EXISTING SOURCE EVIDENCE |
| TC-RPT-004 | FR-022 | Access control | Cross-owner PDF denied | Critical | Other user's analysis ID | Ordinary session | Download | 404/denied | BUILT | EXISTING SOURCE EVIDENCE |
| TC-ADM-001 | FR-023 | Equivalence | Administrator dashboard | High | Admin account | `/admin/` | Open | Stats, users and recent activity | BUILT | EXISTING SOURCE EVIDENCE |
| TC-ADM-002 | FR-024 | Integration | Account deletion cascade | Critical | Admin/victim/assessment/file | POST delete | Delete | Account, assessments and file cleanup | BUILT | EXISTING SOURCE EVIDENCE |
| TC-ADM-003 | FR-024 | Negative | Prevent self-delete | Critical | Admin | Own ID | POST delete | Rejected | BUILT | EXISTING SOURCE EVIDENCE |
| TC-ADM-004 | FR-024 | Negative | Unknown/delete method | High | Admin | Unknown ID/GET | Request | 404/405 | BUILT | EXISTING SOURCE EVIDENCE |
| TC-SEC-001 | FR-006 | State transition | Role read from DB | Critical | Normal/promoted/demoted | `/admin/` | Request | Current DB role controls access | BUILT | EXISTING SOURCE EVIDENCE |
| TC-SEC-002 | FR-007 | Negative | Static upload privacy | Critical | Other owner | Upload URL | GET | 404 for ordinary stranger | BUILT | EXISTING SOURCE EVIDENCE |
| TC-SEC-003 | FR-025 | Negative | Missing CSRF | Critical | State-change route | POST without token | Submit | Rejected | BUILT/PARTIAL | EXISTING SOURCE EVIDENCE |
| TC-SEC-004 | FR-025 | Negative | Forged/cross-session CSRF | Critical | Two sessions | Other/malformed token | Submit | Rejected | BUILT/PARTIAL | EXISTING SOURCE EVIDENCE |
| TC-SEC-005 | FR-025 | State transition | Logout HTTP method | High | Signed-in session | GET logout current behavior | Request | Existing behavior; proposed POST gate not implemented | PARTIAL | EXISTING SOURCE EVIDENCE |
| TC-SEC-006 | FR-026 | Negative | Internal exception disclosure | Critical | Corrupt upload/model error | `/analyze` | Submit | No traceback/internal exception text | PARTIAL | NOT RUN |
| TC-SEC-007 | NFR-008 | Performance/security | Login abuse control | High | Repeated failed logins | 100 attempts | Submit | Required throttle/lockout evidence | NOT DONE | NOT RUN |
| TC-NFR-001 | NFR-001 | Performance | p95 feedback time | Critical | 4 GB-RAM/2 Mbps environment | Representative image set | Repeated timed uploads | p95 <=8 seconds | NOT DONE | NOT RUN |
| TC-NFR-002 | NFR-002 | Load | 90 concurrent users | Critical | Load environment | 90 virtual users | Run defined operation mix | 90-user acceptance criteria met | NOT DONE | NOT RUN |
| TC-NFR-003 | NFR-010 | Accessibility | 4.5:1/3:1 contrast | High | Rendered UI | Text and non-text colors | Measure and keyboard review | Required ratios and keyboard operation | NOT DONE | NOT RUN |
| TC-NFR-004 | NFR-017 | Fairness | Malawian design audit | Critical | Approved representative dataset | Malawian and comparison designs | Analyze and review systematic penalties | Mitigation or explicit residual risk | NOT DONE | NOT RUN |
| TC-NFR-005 | NFR-018 | Expert agreement | 100 designs by 3 experts | Critical | Approved human ratings | 100 designs/rater data | Calculate agreement | Spearman >=0.6 | NOT DONE | NOT RUN |
| TC-UAT-001 | FR-016,FR-019 | Acceptance/UAT | Ordinary result understanding | Critical | Real consenting user | Normal result workflow | Complete guided task | ≥90% identify score; ≥80% next action at group level | PROPOSED | NOT RUN |
