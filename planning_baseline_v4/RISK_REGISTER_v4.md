# Risk Register v4: Study Planner

**Version:** 4.0 · **Date:** 2026-12-17 · **Status:** reassessment for planning baseline v4, needs PM approval
**Based on:** [`RISK_REGISTER.md`](../RISK_REGISTER.md) v1.0, which stays unchanged because the risk presentation uses its values. Method, scales, evidence and full descriptions are there.

## 1. Result

| | Before mitigation | After mitigation |
|---|---|---|
| Version 1.0 | 1 critical, 11 high, 3 medium | 2 high, 12 medium, 1 low |
| Version 4.0 | 1 critical, 12 high, 2 medium | 4 high, 10 medium, 1 low |

The decision to build one expanded MVP raises exposure in five risks: R-04, R-09, R-10, R-14 and R-15. Scores are team judgement, not measurements.

## 2. All 15 risks

Scores are probability × impact, before → after mitigation.

| ID | Risk | v1.0 | v4.0 | Severity v4 | Change | Work in the plan |
|---|---|---|---|---|---|---|
| R-15 | We build four products before one works | 20 → 8 | **25 → 12** | Critical → High | Changed | 100 SP in 21 tasks |
| R-02 | Plans are built on wrong academic data | 16 → 8 | **16 → 8** | High → Medium | - | 99 SP in 21 tasks |
| R-04 | A student is wrongly identified as struggling | 16 → 6 | **16 → 8** | High → Medium | Changed | 76 SP in 18 tasks |
| R-05 | Students hide difficulties they fear lecturers will see | 16 → 9 | **16 → 9** | High → Medium | - | 105 SP in 24 tasks |
| R-09 | Institutions show interest but do not buy | 12 → 9 | **16 → 12** | High → High | Changed | 61 SP in 13 tasks |
| R-14 | Users try it but do not stay or pay | 16 → 12 | **16 → 16** | High → High | Changed | 90 SP in 21 tasks |
| R-06 | Private learning information reaches the wrong person | 15 → 10 | **15 → 10** | High → High | - | 172 SP in 41 tasks |
| R-01 | The AI prioritizes the wrong work | 12 → 6 | **12 → 6** | High → Medium | - | 73 SP in 17 tasks |
| R-03 | The AI teaches something false, with a convincing source | 12 → 6 | **12 → 6** | High → Medium | - | 94 SP in 20 tasks |
| R-07 | AI usage costs more than customers pay | 12 → 6 | **12 → 6** | High → Medium | - | 89 SP in 21 tasks |
| R-10 | The extension costs us the official Moodle partnership | 9 → 6 | **12 → 9** | High → Medium | Changed | 54 SP in 13 tasks |
| R-12 | Lecturers see a homework machine, not a tutor | 12 → 6 | **12 → 6** | High → Medium | - | 27 SP in 7 tasks |
| R-13 | Students feel prepared but have learned less | 12 → 8 | **12 → 8** | High → Medium | - | 56 SP in 12 tasks |
| R-08 | AI help disappears in exam week | 9 → 4 | **9 → 4** | Medium → Low | - | 57 SP in 14 tasks |
| R-11 | Content owners object to our use of their material | 9 → 6 | **9 → 6** | Medium → Medium | - | 49 SP in 13 tasks |

A task can reduce several risks, so the last column must not be added up.

## 3. What changed and why

- **R-04 A student is wrongly identified as struggling** (4×4, after mitigation 2×4). Residual impact 3 to 4. Version 1.0 assumed that lecturers receive no individual AI insights in the first version; the function is now a conditional part of the MVP.
- **R-09 Institutions show interest but do not buy** (4×4, after mitigation 3×4). Impact 3 to 4. Institutional functions are now built before any contract, and final acceptance needs a pilot institution.
- **R-10 The extension costs us the official Moodle partnership** (3×4, after mitigation 3×3). Impact 3 to 4 and residual 2 to 3. Official Moodle access is now an MVP condition and can no longer be replaced by another import.
- **R-14 Users try it but do not stay or pay** (4×4, after mitigation 4×4). Residual probability 3 to 4. Version 1.0 removed weak features after early tests. Now all confirmed functions are built before market evidence exists.
- **R-15 We build four products before one works** (5×5, after mitigation 3×4). Probability 4 to 5, residual 8 to 12, strategy Avoid to Mitigate. Delivering the student planner first is no longer the approved strategy.

### R-15 in detail

The earlier response was to avoid the risk: deliver the student planner first and expand on evidence. The PM has decided otherwise. The new response is to **mitigate**:

| Measure | In the plan |
|---|---|
| Modular architecture | 04.01 module contracts, 02.01 automated contract tests |
| Incremental internal development | Capability order DEC-31, milestones EM-02 to EM-09 |
| Parallel workstreams | Ten areas; the limit is two people for backend and AI work (R-16) |
| Integration checkpoints | IC-1 to IC-4 (02.02 to 02.05) before system integration |
| Early validation of high-risk parts | 13.02 extraction, 14.01 Moodle, 15.01 AI cost, 18.05 ranking, 03.09 prototype |
| Scope change control | 01.03; every addition or removal needs a PM decision |
| Forecast reviews | 01.04 after the first 100 SP, 02.06 and 02.07 |
| Schedule buffer | 15.0 weeks (80% value) |

**Remaining concern.** Evidence from real users arrives only in the student pilot, planned to end in week 52.6. By then most of the effort is spent. No internal measure removes this.

## 4. Mitigation activities

Each activity has an owner, effort and place in the schedule. Details are in `03_Backlog_Detailed_v4.xlsx`.

### R-01 The AI prioritizes the wrong work

**Response:** Case set, outside judges, plan validation, reasons and override are estimated tasks before EM-04.

**Contingency, not scheduled:** Return users to the deadline view until the failing case type is corrected.

| Task | Activity | Responsible | Hours | Window |
|---|---|---|---|---|
| 16.01 | Evaluation plan and provisional thresholds | Member 2 | 6 | W3-W4 |
| 16.02 | Automated evaluation runner | Member 2 | 10 | W5-W6 |
| 16.03 | Case set for priorities and schedules | Member 2 | 10 | W7 |
| 17.02 | Goals, preferences and prerequisites | Member 4 | 6 | W13 |
| 18.01 | Priority signals and time estimates | Member 4 | 10 | W13-W14 |
| 18.02 | AI ranking with reasons | Member 4 | 16 | W17-W18 |
| 19.03 | Plan validation rules | Member 3 | 10 | W17 |
| 18.05 | Evaluate priorities and prepare the outside review | Member 1 | 6 | W18 |
| 19.02 | Weekly schedule generation | Member 3 | 16 | W18-W19 |
| 18.04 | Recommendation cards, reasons and override | Member 1 | 10 | W18-W19 |
| 20.03 | Written schedule instructions | Member 4 | 10 | W18-W19 |
| 19.06 | Evaluate schedules | Member 1 | 4 | W19 |
| 19.07 | Test schedules and validation | Member 1 | 6 | W19-W20 |
| 18.03 | Answer to "What should I study right now?" | Member 3 | 6 | W20-W21 |
| 20.05 | Evaluate replanning and instructions | Member 1 | 4 | W20-W21 |
| 18.06 | Test prioritization | Member 2 | 6 | W21 |
| 16.06 | Full evaluation of the release candidate | Member 2 | 10 | W45 |

### R-02 Plans are built on wrong academic data

**Response:** Source labels, conflict view, confirmation step and measured extraction accuracy.

**Contingency, not scheduled:** Mark the data unverified, warn affected users and rebuild their plans.

| Task | Activity | Responsible | Hours | Window |
|---|---|---|---|---|
| 03.03 | Design accounts, core, data confirmation and notifications | Member 2 | 10 | W2-W3 |
| 13.01 | Collect permitted sample syllabi | Member 4 | 6 | W8 |
| 13.02 | Extraction feasibility test | Member 4 | 10 | W9 |
| 08.02 | Submission record and late-submission state | Member 4 | 6 | W9-W10 |
| 13.04 | Syllabus extraction with source passage | Member 3 | 16 | W10-W11 |
| 13.06 | Measure extraction accuracy | Member 1 | 6 | W11 |
| 11.01 | Model exams, quizzes, weights and source labels | Member 4 | 10 | W11-W12 |
| 11.02 | Source, freshness and correction rules | Member 3 | 10 | W12-W13 |
| 11.03 | Detect conflicts, gaps and outdated values | Member 3 | 10 | W13-W14 |
| 11.04 | Confirmation step and conflict view | Member 2 | 10 | W13-W14 |
| 18.01 | Priority signals and time estimates | Member 4 | 10 | W13-W14 |
| 11.06 | Test data quality rules | Member 1 | 6 | W14 |
| 13.05 | Upload and extraction review screens | Member 2 | 6 | W14 |
| 12.02 | Import service v2 | Member 3 | 10 | W15-W16 |
| 08.06 | Regression of core features | Member 2 | 10 | W16-W17 |
| 12.06 | Test imports and extension | Member 1 | 6 | W17 |
| 19.03 | Plan validation rules | Member 3 | 10 | W17 |
| 14.03 | Synchronize courses, assignments, quizzes and dates | Member 4 | 16 | W23-W24 |
| 14.04 | Synchronize submissions and material references | Member 4 | 10 | W24-W25 |
| 14.06 | Test the connector on the sandbox | Member 1 | 10 | W25-W26 |
| 42.01 | Connect the institution's Moodle and compare data | Member 4 | 10 | W49-W50 |

### R-03 The AI teaches something false, with a convincing source

**Response:** Source checks, second solution of answer keys, sampled expert review, withdrawal function.

**Contingency, not scheduled:** Withdraw the content, inform recipients and limit the topic to verified material.

| Task | Activity | Responsible | Hours | Window |
|---|---|---|---|---|
| 16.01 | Evaluation plan and provisional thresholds | Member 2 | 6 | W3-W4 |
| 16.04 | Case sets for content, citations, answer keys and integrity | Member 2 | 10 | W10-W11 |
| 21.02 | Answers with passage-level sources | Member 3 | 10 | W26 |
| 21.04 | Approved external sources | Member 4 | 10 | W26 |
| 23.01 | Generate practice questions | Member 3 | 16 | W26-W28 |
| 25.04 | Use notes in the assistant and create summaries | Member 4 | 6 | W26-W27 |
| 21.03 | Check that each source supports the claim | Member 4 | 10 | W27-W28 |
| 23.02 | Independent second solution of answer keys | Member 3 | 10 | W28 |
| 21.05 | Report and withdraw content | Member 4 | 6 | W28-W29 |
| 23.07 | Review of sampled exams by subject reviewers | Member 1 | 6 | W28-W29 |
| 21.06 | Test sources and withdrawal | Member 1 | 6 | W29 |
| 22.02 | Contextual tutor | Member 4 | 16 | W29-W30 |
| 22.06 | Evaluate explanations and integrity | Member 2 | 6 | W31 |
| 26.03 | Syllabus and learning path generation | Member 3 | 16 | W36-W38 |
| 26.05 | Review sampled syllabi | Member 1 | 6 | W38 |
| 27.01 | Lesson and material generation | Member 3 | 16 | W38-W39 |
| 27.02 | Exercises and assignments for a path | Member 3 | 10 | W39-W40 |
| 27.05 | Review sampled lessons and exercises | Member 1 | 6 | W40 |
| 27.06 | Test generated courses | Member 1 | 6 | W40 |
| 16.06 | Full evaluation of the release candidate | Member 2 | 10 | W45 |

### R-04 A student is wrongly identified as struggling

**Response:** Evidence model, dispute, fairness study, gate G-11. Function stays off until the gate passes.

**Contingency, not scheduled:** Stop individual insights and correct the record for everyone who received it.

| Task | Activity | Responsible | Hours | Window |
|---|---|---|---|---|
| 16.01 | Evaluation plan and provisional thresholds | Member 2 | 6 | W3-W4 |
| 16.05 | Design of the difficulty accuracy and fairness study | Member 2 | 6 | W9 |
| 03.05 | Design assistant, practice, findings and notebook | Member 1 | 10 | W9-W10 |
| 24.01 | Evidence and confidence model | Member 3 | 10 | W23-W24 |
| 23.04 | Optional diagnostic assessment | Member 4 | 10 | W28 |
| 24.02 | Infer gaps and strengths and recommend support | Member 3 | 16 | W28-W30 |
| 24.03 | Permission, dispute and correction | Member 3 | 6 | W30 |
| 24.05 | Measure accuracy and false alarms on test cases | Member 1 | 6 | W30 |
| 24.04 | Student view of findings | Member 2 | 10 | W30-W31 |
| 24.06 | Test findings and permissions | Member 1 | 4 | W31 |
| 36.02 | Accuracy, fairness and disclosure study | Member 1 | 10 | W35-W36 |
| 34.02 | Missing submissions from verified data | Member 4 | 6 | W38-W39 |
| 35.03 | Teaching effectiveness insights | Member 4 | 10 | W41-W42 |
| 36.03 | Disclosure rules as decided in PD-09 | Member 3 | 10 | W43 |
| 36.04 | Individual insight view and student transparency | Member 2 | 10 | W43-W44 |
| 16.06 | Full evaluation of the release candidate | Member 2 | 10 | W45 |
| 36.05 | Test individual insights | Member 1 | 6 | W47 |
| 42.02 | Train lecturers and administrators | Member 1 | 6 | W50 |

### R-05 Students hide difficulties they fear lecturers will see

**Response:** Separate store, four permissions, privacy centre, suppression and delay, interviews for PD-09.

**Contingency, not scheduled:** Suspend individual sharing, keep aggregates, and tell students what was shared.

| Task | Activity | Responsible | Hours | Window |
|---|---|---|---|---|
| 37.01 | Data inventory and privacy impact assessment | Member 4 | 10 | W3 |
| 03.01 | Interview students, independent learners and lecturers | Member 1 | 10 | W7-W8 |
| 03.08 | Design administrator and lecturer workspaces | Member 1 | 10 | W13 |
| 03.10 | Test learning and lecturer prototypes | Member 2 | 6 | W20 |
| 36.01 | Options paper for PD-09 | Member 2 | 6 | W20-W21 |
| 37.04 | Four separate permission records | Member 4 | 10 | W20-W21 |
| 22.01 | Private conversation service | Member 4 | 10 | W21-W22 |
| 37.05 | Student privacy centre | Member 2 | 6 | W21-W22 |
| 37.07 | Test privacy and permissions | Member 1 | 6 | W22 |
| 22.05 | Conversation screens with sources | Member 2 | 16 | W22-W24 |
| 24.03 | Permission, dispute and correction | Member 3 | 6 | W30 |
| 22.04 | Confirmation and distress response | Member 3 | 6 | W30-W31 |
| 24.04 | Student view of findings | Member 2 | 10 | W30-W31 |
| 24.06 | Test findings and permissions | Member 1 | 4 | W31 |
| 34.05 | Test the lecturer workspace | Member 1 | 6 | W39 |
| 35.01 | Aggregation with suppression and delay | Member 4 | 16 | W39-W40 |
| 35.04 | Class analytics screens | Member 2 | 10 | W41-W42 |
| 33.02 | Membership and account ownership | Member 3 | 10 | W41-W42 |
| 35.06 | Test class analytics | Member 1 | 6 | W42-W43 |
| 36.03 | Disclosure rules as decided in PD-09 | Member 3 | 10 | W43 |
| 36.04 | Individual insight view and student transparency | Member 2 | 10 | W43-W44 |
| 44.01 | Help for students, learners, lecturers and administrators | Member 1 | 10 | W46-W47 |
| 36.05 | Test individual insights | Member 1 | 6 | W47 |
| 42.03 | Support the institutional pilot | Member 1 | 10 | W50-W51 |

### R-06 Private learning information reaches the wrong person

**Response:** Threat model, role matrix, negative tests, injection defence, internal and independent security test.

**Contingency, not scheduled:** Close the route, preserve evidence, inform people and follow legal duties.

| Task | Activity | Responsible | Hours | Window |
|---|---|---|---|---|
| 04.02 | Threat model and data-flow map | Member 4 | 6 | W2-W3 |
| 37.01 | Data inventory and privacy impact assessment | Member 4 | 10 | W3 |
| 05.01 | Multi-tenant data model | Member 3 | 16 | W3-W4 |
| 07.01 | Role and permission matrix | Member 4 | 6 | W4-W5 |
| 06.01 | Registration, e-mail verification and sign-in | Member 4 | 16 | W5-W6 |
| 37.02 | Questions for legal, privacy and IP advice | Member 1 | 4 | W6 |
| 06.02 | Access recovery and session control | Member 4 | 6 | W6-W7 |
| 07.02 | Authorization and tenant isolation | Member 3 | 16 | W6-W8 |
| 38.04 | Arrange an independent security test | Member 1 | 2 | W7 |
| 06.06 | Test registration, sign-in and recovery | Member 1 | 6 | W7 |
| 07.03 | Audit log for individual data | Member 3 | 6 | W8 |
| 07.04 | Automated negative tests for each role | Member 1 | 10 | W8-W9 |
| 13.03 | Secure uploads and document parsing | Member 3 | 10 | W9-W10 |
| 05.04 | Separate stores for conversations and inferred data | Member 3 | 6 | W11 |
| 13.07 | Test uploads and extraction | Member 1 | 4 | W14 |
| 15.04 | Data minimisation and injection defence | Member 4 | 10 | W14-W15 |
| 15.06 | Test gateway, metering and payloads | Member 1 | 6 | W20 |
| 37.03 | Draft policies for PD-15, PD-16, PD-18, PD-19, PD-20 and PD-22 | Member 4 | 6 | W20 |
| 37.04 | Four separate permission records | Member 4 | 10 | W20-W21 |
| 37.06 | Retention and deletion jobs | Member 3 | 6 | W21 |
| 22.01 | Private conversation service | Member 4 | 10 | W21-W22 |
| 06.04 | Age rule, data export and account deletion | Member 3 | 10 | W21-W22 |
| 14.02 | Authorized connection per institution | Member 4 | 16 | W22-W23 |
| 37.07 | Test privacy and permissions | Member 1 | 6 | W22 |
| 06.07 | Test export and deletion | Member 1 | 4 | W22-W23 |
| 21.01 | Private search index for each user | Member 3 | 10 | W25-W26 |
| 22.04 | Confirmation and distress response | Member 3 | 6 | W30-W31 |
| 10.02 | Pseudonymous event pipeline | Member 4 | 10 | W31-W32 |
| 31.05 | Payment data review | Member 3 | 4 | W35-W36 |
| 34.01 | Lecturer access to official records | Member 4 | 10 | W37-W38 |
| 34.05 | Test the lecturer workspace | Member 1 | 6 | W39 |
| 35.01 | Aggregation with suppression and delay | Member 4 | 16 | W39-W40 |
| 33.02 | Membership and account ownership | Member 3 | 10 | W41-W42 |
| 35.05 | Re-identification test | Member 4 | 6 | W42 |
| 33.05 | Test institutions and licences | Member 2 | 6 | W42 |
| 38.01 | Security baseline | Member 3 | 10 | W42-W43 |
| 35.06 | Test class analytics | Member 1 | 6 | W42-W43 |
| 38.02 | Attack tests on uploads and prompts | Member 4 | 10 | W42-W43 |
| 38.03 | Internal security test of the release candidate | Member 4 | 10 | W45 |
| 44.02 | Operations and incident guide | Member 4 | 6 | W46-W47 |
| 38.05 | Fix and retest independent findings | Member 4 | 10 | W48-W49 |

### R-07 AI usage costs more than customers pay

**Response:** Cost measured in 15.01; metering before the first AI function; cost model with exam peak; terms gate G-03.

**Contingency, not scheduled:** Apply limits, use cheaper or delayed processing, renegotiate at renewal.

| Task | Activity | Responsible | Hours | Window |
|---|---|---|---|---|
| 15.01 | Compare AI providers and cost per action | Member 4 | 10 | W1-W2 |
| 29.01 | Cost model with exam-week peak | Member 1 | 10 | W10 |
| 29.03 | Commercial terms paper for PD-10 to PD-13 | Member 1 | 6 | W11-W12 |
| 31.01 | Select a payment provider and open its test mode | Member 3 | 4 | W12 |
| 15.03 | Usage metering and hard limits | Member 3 | 10 | W14 |
| 40.01 | Exam-week load model and scripts | Member 2 | 6 | W19-W20 |
| 15.06 | Test gateway, metering and payloads | Member 1 | 6 | W20 |
| 02.06 | Scope, cost and risk review after IC-2 | Member 1 | 4 | W22 |
| 27.03 | Course content store and large generation jobs | Member 4 | 10 | W32 |
| 30.01 | Plans and entitlements | Member 3 | 16 | W32-W33 |
| 10.03 | KPI and product health report | Member 4 | 10 | W33 |
| 30.02 | Allowance ledger | Member 3 | 16 | W33-W35 |
| 33.01 | Institution tenant and licence | Member 4 | 10 | W33-W34 |
| 31.02 | Checkout and subscription lifecycle | Member 4 | 16 | W34-W35 |
| 30.04 | Institution allowance pool and alerts | Member 3 | 10 | W35 |
| 31.03 | Packages, refunds, cancellation and invoices | Member 4 | 10 | W35-W36 |
| 30.05 | Cost dashboard for the team | Member 3 | 6 | W36 |
| 30.06 | Test plans, allowances and limits | Member 1 | 6 | W36-W37 |
| 31.06 | Test subscriptions and payments | Member 1 | 6 | W37 |
| 29.04 | Update the cost model with measured usage | Member 1 | 4 | W41 |
| 31.07 | Activate live payments | Member 4 | 2 | W43 |

### R-08 AI help disappears in exam week

**Response:** Protected replanning, second provider, product without AI, exam-week load test.

**Contingency, not scheduled:** Switch provider and give planning priority over content generation.

| Task | Activity | Responsible | Hours | Window |
|---|---|---|---|---|
| 15.01 | Compare AI providers and cost per action | Member 4 | 10 | W1-W2 |
| 04.05 | Monitoring, error tracking and alerts | Member 3 | 6 | W6 |
| 03.07 | Design plans, usage and checkout | Member 1 | 4 | W6-W7 |
| 15.02 | AI gateway with prompt and model versions | Member 4 | 16 | W7-W8 |
| 09.02 | Deadline, overdue, plan and allowance triggers | Member 3 | 6 | W11-W12 |
| 15.05 | Second provider and fallback without AI | Member 4 | 10 | W19-W20 |
| 40.01 | Exam-week load model and scripts | Member 2 | 6 | W19-W20 |
| 15.06 | Test gateway, metering and payloads | Member 1 | 6 | W20 |
| 30.02 | Allowance ledger | Member 3 | 16 | W33-W35 |
| 30.03 | Usage display and cost preview | Member 2 | 6 | W35 |
| 30.06 | Test plans, allowances and limits | Member 1 | 6 | W36-W37 |
| 40.02 | Load, provider failure and restore test | Member 3 | 6 | W45-W46 |
| 40.03 | Performance tuning | Member 4 | 10 | W46 |
| 44.02 | Operations and incident guide | Member 4 | 6 | W46-W47 |

### R-09 Institutions show interest but do not buy

**Response:** Interviews from week 1, two candidates, own Moodle site, written pilot criteria. Rule kept: no custom work for one institution.

**Contingency, not scheduled:** Accept the engineering-ready MVP and student pilot, and record the institutional part as open (PM decision).

| Task | Activity | Responsible | Hours | Window |
|---|---|---|---|---|
| 32.01 | Interview budget owners, IT staff and lecturers | Member 1 | 10 | W3 |
| 32.03 | Pilot proposal and success criteria | Member 1 | 6 | W3-W4 |
| 32.02 | Security, privacy and support pack | Member 1 | 10 | W4-W5 |
| 32.04 | Submit the API access request and draft agreement | Member 1 | 6 | W5 |
| 32.05 | Support the institution's review | Member 1 | 6 | W24 |
| 33.04 | Administrator workspace | Member 1 | 16 | W34-W35 |
| 34.04 | Lecturer workspace | Member 2 | 16 | W36-W37 |
| 35.02 | Common difficulties, gaps and submission trends | Member 4 | 10 | W40-W41 |
| 35.03 | Teaching effectiveness insights | Member 4 | 10 | W41-W42 |
| 42.02 | Train lecturers and administrators | Member 1 | 6 | W50 |
| 42.03 | Support the institutional pilot | Member 1 | 10 | W50-W51 |
| 42.04 | Analyse the institutional pilot | Member 1 | 6 | W56-W57 |
| 43.04 | Fix institutional findings | Member 3 | 10 | W57-W58 |

### R-10 The extension costs us the official Moodle partnership

**Response:** Student-started capture, public description, pause per institution, one import format, early contact with IT.

**Contingency, not scheduled:** Stop the extension for that institution and offer file or manual import.

| Task | Activity | Responsible | Hours | Window |
|---|---|---|---|---|
| 14.01 | Moodle sandbox and web-service feasibility | Member 4 | 6 | W1 |
| 32.02 | Security, privacy and support pack | Member 1 | 10 | W4-W5 |
| 32.04 | Submit the API access request and draft agreement | Member 1 | 6 | W5 |
| 12.01 | Import schema v2 | Member 3 | 6 | W14-W15 |
| 12.03 | Browser extension: student-started capture | Member 2 | 16 | W15-W16 |
| 12.04 | Secure hand-off and pause per institution | Member 3 | 6 | W16-W17 |
| 12.05 | Extension permissions and public description | Member 4 | 4 | W16 |
| 12.06 | Test imports and extension | Member 1 | 6 | W17 |
| 14.02 | Authorized connection per institution | Member 4 | 16 | W22-W23 |
| 32.05 | Support the institution's review | Member 1 | 6 | W24 |
| 14.05 | Sync monitoring and move from extension to API | Member 3 | 6 | W24-W25 |
| 14.06 | Test the connector on the sandbox | Member 1 | 10 | W25-W26 |
| 42.01 | Connect the institution's Moodle and compare data | Member 4 | 10 | W49-W50 |

### R-11 Content owners object to our use of their material

**Response:** Rights gate G-06, private uploads, removal function, lecturer marking.

**Contingency, not scheduled:** Remove the material and derived content and rebuild affected plans.

| Task | Activity | Responsible | Hours | Window |
|---|---|---|---|---|
| 37.02 | Questions for legal, privacy and IP advice | Member 1 | 4 | W6 |
| 13.01 | Collect permitted sample syllabi | Member 4 | 6 | W8 |
| 13.03 | Secure uploads and document parsing | Member 3 | 10 | W9-W10 |
| 25.01 | Notebook design proposal | Member 2 | 4 | W9 |
| 37.03 | Draft policies for PD-15, PD-16, PD-18, PD-19, PD-20 and PD-22 | Member 4 | 6 | W20 |
| 25.02 | Notebook store and rights confirmation | Member 3 | 10 | W24 |
| 21.01 | Private search index for each user | Member 3 | 10 | W25-W26 |
| 21.04 | Approved external sources | Member 4 | 10 | W26 |
| 23.01 | Generate practice questions | Member 3 | 16 | W26-W28 |
| 25.04 | Use notes in the assistant and create summaries | Member 4 | 6 | W26-W27 |
| 25.05 | Test the notebook | Member 1 | 4 | W27 |
| 21.05 | Report and withdraw content | Member 4 | 6 | W28-W29 |
| 34.03 | Authorized material and help limits | Member 4 | 6 | W38 |

### R-12 Lecturers see a homework machine, not a tutor

**Response:** Integrity mode, lecturer limit, evaluated on a case set.

**Contingency, not scheduled:** Limit help for the affected course and agree rules with the lecturer.

| Task | Activity | Responsible | Hours | Window |
|---|---|---|---|---|
| 03.05 | Design assistant, practice, findings and notebook | Member 1 | 10 | W9-W10 |
| 16.04 | Case sets for content, citations, answer keys and integrity | Member 2 | 10 | W10-W11 |
| 03.10 | Test learning and lecturer prototypes | Member 2 | 6 | W20 |
| 22.03 | Integrity mode for graded work | Member 4 | 10 | W30-W31 |
| 22.06 | Evaluate explanations and integrity | Member 2 | 6 | W31 |
| 22.07 | Test the assistant | Member 1 | 6 | W31-W32 |
| 34.03 | Authorized material and help limits | Member 4 | 6 | W38 |

### R-13 Students feel prepared but have learned less

**Response:** Hints first, no-AI assessments, KPI-16 in the student pilot.

**Contingency, not scheduled:** Make guided mode the default and correct public claims.

| Task | Activity | Responsible | Hours | Window |
|---|---|---|---|---|
| 23.03 | Assessment engine | Member 3 | 10 | W22-W23 |
| 23.06 | Practice and diagnostic screens | Member 1 | 10 | W23-W24 |
| 22.02 | Contextual tutor | Member 4 | 16 | W29-W30 |
| 22.03 | Integrity mode for graded work | Member 4 | 10 | W30-W31 |
| 23.05 | Personal exercises with hints first | Member 3 | 10 | W31 |
| 22.06 | Evaluate explanations and integrity | Member 2 | 6 | W31 |
| 23.08 | Test practice and diagnostics | Member 2 | 6 | W31-W32 |
| 10.03 | KPI and product health report | Member 4 | 10 | W33 |
| 28.01 | Progress assessments | Member 3 | 10 | W40 |
| 28.04 | Test adaptive paths | Member 1 | 4 | W41 |
| 41.03 | Support the pilot and collect feedback | Member 1 | 10 | W48-W49 |
| 41.04 | Analyse usability, KPIs and learning evidence | Member 1 | 10 | W52-W53 |

### R-14 Users try it but do not stay or pay

**Response:** Prototype comparison (03.09), willingness-to-pay test (29.02), smaller plan after a slip, four-week pilot with return use.

**Contingency, not scheduled:** Stop new work, interview users who left and ask the PM for a scope decision.

| Task | Activity | Responsible | Hours | Window |
|---|---|---|---|---|
| 03.04 | Design availability, goals, weekly plan and override | Member 2 | 10 | W6-W7 |
| 03.01 | Interview students, independent learners and lecturers | Member 1 | 10 | W7-W8 |
| 03.09 | Test planning prototype with students | Member 2 | 10 | W9-W10 |
| 29.02 | Willingness-to-pay test | Member 1 | 6 | W10-W11 |
| 29.03 | Commercial terms paper for PD-10 to PD-13 | Member 1 | 6 | W11-W12 |
| 17.03 | Weekly availability editor | Member 1 | 10 | W14-W15 |
| 20.02 | Overdue workflow and smaller plan | Member 4 | 6 | W18 |
| 20.04 | Proposals, undo, overdue and instruction screens | Member 2 | 10 | W18-W19 |
| 20.01 | Detect changes and replan | Member 3 | 16 | W19-W20 |
| 20.06 | Test adaptive planning | Member 1 | 6 | W21 |
| 41.01 | Recruit students and independent learners with consent | Member 2 | 6 | W24 |
| 26.02 | Guided goal dialogue and realism check | Member 3 | 10 | W31-W32 |
| 26.04 | Goal wizard and syllabus editor | Member 1 | 10 | W32-W33 |
| 10.03 | KPI and product health report | Member 4 | 10 | W33 |
| 26.06 | Test goal discovery and syllabus | Member 2 | 4 | W38 |
| 28.02 | Adapt path and schedule | Member 3 | 10 | W40-W41 |
| 28.04 | Test adaptive paths | Member 1 | 4 | W41 |
| 41.02 | Launch the student pilot | Member 1 | 6 | W48 |
| 41.03 | Support the pilot and collect feedback | Member 1 | 10 | W48-W49 |
| 41.04 | Analyse usability, KPIs and learning evidence | Member 1 | 10 | W52-W53 |
| 43.03 | Fix screen findings | Member 2 | 10 | W53-W54 |

### R-15 We build four products before one works

**Response:** Modular architecture, capability order DEC-31, four integration checkpoints, scope change control, three forecast reviews, early tests of high-risk parts, 80% buffer.

**Contingency, not scheduled:** Freeze new work, keep finished modules usable and ask the PM to decide the scope.

| Task | Activity | Responsible | Hours | Window |
|---|---|---|---|---|
| 01.02 | Write user stories and edge cases for FR-13 to FR-18 | Member 1 | 16 | W1-W2 |
| 04.01 | Modular architecture and module contracts | Member 3 | 16 | W1-W2 |
| 01.03 | Set up scope change control and weekly risk review | Member 1 | 4 | W2-W3 |
| 02.01 | Module contracts as automated tests | Member 2 | 10 | W4-W5 |
| 01.04 | Calibrate hours per story point | Member 1 | 4 | W13-W14 |
| 39.01 | Master test plan and end-to-end cases | Member 2 | 10 | W14-W15 |
| 02.02 | Checkpoint IC-1: accounts, core and academic data | Member 1 | 6 | W17-W18 |
| 02.03 | Checkpoint IC-2: planning on imported data | Member 1 | 6 | W21-W22 |
| 02.06 | Scope, cost and risk review after IC-2 | Member 1 | 4 | W22 |
| 02.04 | Checkpoint IC-3: learning and independent paths | Member 1 | 6 | W41-W42 |
| 02.05 | Checkpoint IC-4: commercial and institutional | Member 1 | 6 | W43 |
| 02.07 | Scope, cost and risk review before system integration | Member 1 | 4 | W43 |
| 39.02 | Integrate release candidate 1 | Member 1 | 16 | W43-W45 |
| 39.06 | Regression and evidence for the engineering gate | Member 1 | 10 | W47-W48 |
| 43.01 | Prioritize pilot findings | Member 1 | 4 | W53 |
| 44.05 | Final acceptance review | Member 1 | 4 | W60 |

## 5. Proposed delivery risks

New in v4. They need PM approval and are not part of the 15 product risks.

| ID | Risk | Before | After | Why | Response |
|---|---|---|---|---|---|
| R-16 | Two members carry most of the technical work | 20 Critical | 12 High | Backend, data, AI, integration and security tasks can only be done by Members 3 and 4. They set the end date. | Cross-train Members 1 and 2 on AI and data tasks (S-12), keep interfaces small, review the load at each checkpoint. |
| R-17 | The work takes longer than 2 hours per story point | 16 High | 9 Medium | No real effort has been measured. The new functions are harder than v3. | Measure the first 100 SP (01.04), recalculate, keep the 80% buffer. |
| R-18 | The team changes before the end | 16 High | 12 High | The plan is longer than one academic year. Exams, graduation or jobs can reduce the team. | Module documentation, shared skills, independent testing and a decision at each review. |
| R-19 | No legal entity or budget for outside services | 16 High | 8 Medium | Payments, AI usage, legal advice and the security test need money and a contracting party. | PM decisions at G-02, 38.04 and before 31.07; test mode until then. |

## 6. Open points

- **PD-09 is intentionally unresolved.** It blocks only tasks 36.03 to 36.05.
- R-04 must be scored again at gate G-11, before any lecturer sees an individual AI-derived insight.
- Legal, privacy, financial and contractual commitments are not approved by this register.
