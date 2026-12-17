# Planning Baseline v4: management summary

**Date:** 2026-12-17 · **Status:** draft for PM approval · all values are planning estimates, not results

## 1. Main result

**The complete expanded MVP needs about 60 project weeks with the current team. We recommend committing to 75 weeks.**

- The work is 2,168 hours (1,084 Story Points). The team can plan 51 hours per week.
- The MVP is **engineering-ready in week 48.6** (week 61.9 with buffer). This does not depend on an institution.
- **Final acceptance in week 59.5** does depend on one: it needs Moodle authorization and a pilot institution. Neither exists today.
- A project week is a week in which all four members work. With 40 such weeks per year, 60 weeks take about 18 months and 75 weeks about 22 months.

The chance of finishing by week 60 without using the buffer is low: in the simulation half of the runs end after week 69.9.

## 2. Feasibility

**Technically possible, but high risk for a four-person team working 15 hours a week.**

1. **Two people set the pace.** Backend, data, AI, integration and security work can only be done by Members 3 and 4. They are fully planned until system integration. Members 1 and 2 have free time.
2. **The estimate is probably optimistic.** 2,168 hours for 104 requirements is about 21 hours each, including design, testing, pilots and documents. Two hours per point has never been measured.
3. **Market evidence comes late.** The student pilot ends in week 52.6. The earlier plan tested demand before expanding.
4. **Some conditions are outside the team:** an institution, legal advice, a legal entity for payments, a budget for AI usage and a security test.

The single MVP is kept as decided. If the date matters more than the full scope, that is a PM decision; this plan removes nothing by itself.

## 3. Scope

104 requirements are in scope: 90 confirmed, 13 proposed, 1 conditional. 2 are future opportunities and 2 are replaced or not a system function. All 54 active expansion requirements of the addendum are included.

| Area | Work packages | Tasks | SP | Hours | Weeks |
|---|---|---|---|---|---|
| Product governance and UX | 3 | 22 | 82 | 164 | 0.0-42.8 |
| Core platform | 7 | 37 | 157 | 314 | 0.5-33.1 |
| Academic data | 4 | 25 | 111 | 222 | 0.5-25.4 |
| AI-powered planning | 6 | 36 | 161 | 322 | 0.9-44.9 |
| Personalized learning | 5 | 32 | 143 | 286 | 8.6-31.4 |
| Independent learners | 3 | 16 | 70 | 140 | 24.6-40.9 |
| Commercial | 3 | 17 | 67 | 134 | 9.1-42.5 |
| Institutional | 5 | 26 | 117 | 234 | 2.0-46.6 |
| Privacy and security | 2 | 12 | 45 | 90 | 2.2-48.6 |
| Integration, pilots and delivery | 6 | 28 | 131 | 262 | 13.6-59.5 |

## 4. Baseline v3 and v4

| Topic | v3 (history) | v4 |
|---|---|---|
| Scope | Core planner, simulated accounts, no AI | One expanded MVP: platform, data, planning AI, learning, independent learners, commercial, institutional |
| Functional requirements | 22 (18 in scope, 4 future) | 88 (84 in scope, 2 future, 2 not a system function or replaced) |
| Non-functional requirements | 6 | 20 |
| Acceptance tests | 25 | 102 (77 new, 10 amended) |
| Work packages | 18 (17 committed) | 44 |
| Child tasks | 67 (63 committed) | 251 (3 conditional) |
| Story Points | 157 (145 committed) | 1,084 (13 conditional) |
| Estimated effort | 290 h | 2,168 h |
| Milestones | 7 (M1-M7) | 15 (EM-01 to EM-15) |
| Releases | 2 (MVP, final) | 1 (expanded MVP) |
| External waits and decision gates | Not modelled | 11 waits, 12 gates |
| Planned capacity | 60 h per week | 51 h per week (85% of 60 h) |
| Average utilization of 60 h | 65% | 61% over the whole plan; Members 3 and 4 about 82% until integration |
| Duration | 7.5 weeks planned, 8 weeks due | 60 weeks planned, 75 weeks with buffer |
| Schedule buffer | MVP 0.2 wk, final 0.5 wk | Engineering 13 wk, final 15 wk |
| Critical path | Work packages with critical tasks: B-02, B-04, B-05, B-06, B-07, B-08, B-09, B-11, B-13, B-15, B-16, B-17, B-18 | Logical: legal and privacy pack, Moodle authorization, institutional pilot. With four people: the backend and AI work of Members 3 and 4 |
| Main bottleneck | MVP acceptance with a 0.2-week buffer | Two members for all backend, data, AI and integration work |

## 5. Milestones

Internal checkpoints, not releases. Several areas run in parallel.

| ID | Milestone | Planned week | With buffer |
|---|---|---|---|
| EM-01 | Requirements and architecture approved | 2.0 | 2.5 |
| EM-02 | Core infrastructure and authentication ready | 8.3 | 10.5 |
| EM-03 | Academic data integration validated | 17.1 | 21.4 |
| EM-04 | AI prioritization and adaptive planning validated | 21.0 | 26.8 |
| EM-12 | Institutional authorization received | 24.5 | 33.8 |
| EM-05 | Personalized learning assistant validated | 31.4 | 40.3 |
| EM-07 | Commercial capability ready (test mode) | 40.3 | 51.4 |
| EM-06 | Independent course generation validated | 41.4 | 52.7 |
| EM-08 | Institutional capability ready on the sandbox | 41.9 | 53.3 |
| EM-09 | Lecturer analytics and privacy validated | 42.0 | 53.6 |
| EM-10 | Full system integration complete | 45.3 | 57.7 |
| EM-11 | Engineering-ready MVP | 48.6 | 61.9 |
| EM-13 | Student and independent learner pilot complete | 52.6 | 66.5 |
| EM-14 | Institutional pilot complete | 56.4 | 70.8 |
| EM-15 | Final MVP accepted | 59.5 | 74.5 |

## 6. What sets the date

**Logical critical path, 37.3 weeks.** It uses dependencies only, as if people were unlimited:

`01.01 → 04.01 → 04.02 → 37.01 → 32.02 → 32.04 → X-04 → X-08 → 42.02 → X-07 → 42.04 → 43.04 → 43.05 → 44.04 → 44.05`

The longest logical chain is the institutional one: security and privacy pack, API request, 20 weeks of waiting, pilot, fixes, acceptance.

**Critical sequence with four people, 59.5 weeks.** 66 steps. Until week 45.3 it is mostly the work of Members 3 and 4. After that it is integration, security test, institutional pilot and final regression:

`01.01 → 04.01 → 04.03 → 05.01 → 05.02 → 06.01 → 06.02 → 15.02 → 13.01 → 13.02 → 08.02 → 04.07 → 09.01 → 11.01 → 11.02 → 11.03 → 15.03 → 12.01 → 12.03 → 12.05 → 18.02 → 20.02 → 20.03 → 15.05 → 37.03 → 37.04 → 22.01 → 14.02 → 14.03 → 14.05 → 21.01 → 21.02 → 23.01 → 23.04 → 21.05 → 22.02 → 22.04 → 23.05 → 26.02 → 30.01 → 33.01 → 31.02 → 31.03 → 33.03 → 34.01 → 34.03 → 34.02 → 35.01 → 35.02 → 35.03 → 35.05 → 35.06 → 02.05 → 02.07 → 39.02 → 38.03 → X-05 → 38.05 → 42.01 → 42.02 → X-07 → 42.04 → 43.04 → 43.05 → 44.04 → 44.05`

A link in this chain is either a dependency or the same person being busy. The Gantt workbook gives the reason for each step.

**Approval is not on the critical sequence.** It can take 22 weeks longer than assumed before the planned end moves, if the request is filed in week 4.5.

## 7. Utilization and bottlenecks

| Member | Hours | Whole plan | Until integration | Highest week |
|---|---|---|---|---|
| Member 1 | 578 | 65% | 69% | 85% |
| Member 2 | 412 | 46% | 58% | 85% |
| Member 3 | 596 | 67% | 82% | 85% |
| Member 4 | 582 | 65% | 80% | 85% |

Share of 15 hours per week. The target is at most 85%.

## 8. External dependencies

No party has been contacted and no date is confirmed.

| ID | Wait | Assumed weeks (low / base / high) | Planned | Room before the end moves |
|---|---|---|---|---|
| X-01 | Legal, privacy and IP advice | 2 / 4 / 10 | W6-W10 | 10.0 weeks |
| X-02 | AI provider terms review (training, location, retention) | 1 / 2 / 5 | W2-W4 | 2.5 weeks |
| X-03 | Merchant account approval | 2 / 3 / 8 | W12-W15 | 29.3 weeks |
| X-04 | Institution authorizes Moodle API and pilot agreement | 12 / 20 / 39 | W5-W25 | 21.9 weeks |
| X-05 | Independent security test | 2 / 3 / 6 | W45-W48 | 0.0 weeks |
| X-06 | Student pilot: four weeks of use | 4 / 4 / 6 | W48-W52 | 0.8 weeks |
| X-07 | Institutional pilot: six weeks of use | 5 / 6 / 9 | W50-W56 | 0.0 weeks |
| X-08 | Institution confirms pilot courses, lecturers and student information | 2 / 3 / 8 | W25-W28 | 21.9 weeks |
| X-10 | Browser store review of the extension | 0.5 / 1 / 3 | W17-W18 | 30.5 weeks |
| X-11 | Students and lecturers judge the priority cases | 1 / 2 / 4 | W18-W20 | 8.5 weeks |
| X-12 | Volunteer sessions for the difficulty study | 2 / 3 / 6 | W32-W35 | 2.5 weeks |

## 9. Schedule buffers

| Milestone | Planned | 50% value | 80% value | Buffer |
|---|---|---|---|---|
| EM-04 AI prioritization and adaptive planning validated | 21.0 | 24.9 | 26.8 | 5.8 |
| EM-11 Engineering-ready MVP | 48.6 | 57.8 | 61.9 | 13.2 |
| EM-13 Student and independent learner pilot complete | 52.6 | 62.3 | 66.5 | 13.9 |
| EM-15 Final MVP accepted | 59.5 | 69.9 | 74.5 | 15.0 |

From 6,000 simulation runs with the ranges in A-33 and A-36. The ranges are judgement, so the buffer is as well.

## 10. Example dependency paths

**From data to an adaptive plan**

| From | To | Reason |
|---|---|---|
| 11.01 Model exams, quizzes, weights and source labels | 18.01 Priority signals and time estimates | The ranking needs weights, exams and source labels, so the data model comes first |
| 18.01 Priority signals and time estimates | 18.02 AI ranking with reasons | The AI ranks prepared signals |
| 18.02 AI ranking with reasons | 19.02 Weekly schedule generation | The weekly plan places work in the order of the ranking |
| 19.02 Weekly schedule generation | 20.01 Detect changes and replan | Replanning changes an existing plan |
| 20.01 Detect changes and replan | 20.05 Evaluate replanning and instructions | Evaluation needs the finished function |
| 20.05 Evaluate replanning and instructions | 20.06 Test adaptive planning | The feature test uses the evaluated version |
| 20.06 Test adaptive planning | 02.03 Checkpoint IC-2: planning on imported data | The checkpoint joins planning with imported data |

**From legal advice to account deletion**

| From | To | Reason |
|---|---|---|
| 37.02 Questions for legal, privacy and IP advice | X-01 Legal, privacy and IP advice | The adviser needs prepared questions |
| X-01 Legal, privacy and IP advice | 37.03 Draft policies for PD-15, PD-16, PD-18, PD-19, PD-20 and PD-22 | Policies are drafted from the advice |
| 37.03 Draft policies for PD-15, PD-16, PD-18, PD-19, PD-20 and PD-22 | G-05 Retention, data ownership, distress response and minimum age | The PM decides on the drafts |
| G-05 Retention, data ownership, distress response and minimum age | 06.04 Age rule, data export and account deletion | Deletion rules cannot be coded before the retention decision |
| 06.04 Age rule, data export and account deletion | 06.05 Account settings, export and deletion screens | Screens use the finished service |
| 06.05 Account settings, export and deletion screens | 06.07 Test export and deletion | The test covers the complete flow |

**From institutional request to final acceptance**

| From | To | Reason |
|---|---|---|
| 32.04 Submit the API access request and draft agreement | X-04 Institution authorizes Moodle API and pilot agreement | Authorization starts with a formal request |
| X-04 Institution authorizes Moodle API and pilot agreement | 42.01 Connect the institution's Moodle and compare data | Real Moodle data is not allowed before authorization |
| 42.01 Connect the institution's Moodle and compare data | 42.02 Train lecturers and administrators | Training uses the institution's real courses |
| 42.02 Train lecturers and administrators | X-07 Institutional pilot: six weeks of use | The pilot starts with trained users |
| X-07 Institutional pilot: six weeks of use | 42.04 Analyse the institutional pilot | Analysis needs the full period |
| 42.04 Analyse the institutional pilot | 43.04 Fix institutional findings | Fixes follow the findings |
| 43.04 Fix institutional findings | 43.05 Final regression and evaluation | The final regression tests the fixed version |
| 43.05 Final regression and evaluation | 44.04 Acceptance evidence and project documents | Acceptance evidence records the final results |
| 44.04 Acceptance evidence and project documents | 44.05 Final acceptance review | The review needs the evidence |

**From AI cost to live subscriptions**

| From | To | Reason |
|---|---|---|
| 15.01 Compare AI providers and cost per action | 29.01 Cost model with exam-week peak | The cost model uses measured cost per action |
| 29.01 Cost model with exam-week peak | 29.03 Commercial terms paper for PD-10 to PD-13 | Terms compare price options with cost |
| 29.03 Commercial terms paper for PD-10 to PD-13 | G-03 Free plan, prices, allowances and institutional limits | The PM decides on the options |
| G-03 Free plan, prices, allowances and institutional limits | 30.01 Plans and entitlements | Plan rules implement the decision |
| 30.01 Plans and entitlements | 31.02 Checkout and subscription lifecycle | A subscription buys a defined plan |
| 31.02 Checkout and subscription lifecycle | 31.03 Packages, refunds, cancellation and invoices | Packages and refunds change an existing subscription |
| 31.03 Packages, refunds, cancellation and invoices | 31.06 Test subscriptions and payments | All payment flows are tested together |
| 31.06 Test subscriptions and payments | 31.07 Activate live payments | Live money only after tests pass |

## 11. Sensitivity

Each scenario is planned again from the beginning, without buffer.

| ID | Scenario | Engineering-ready | Final | Change |
|---|---|---|---|---|
| - | Baseline | 48.6 | 59.5 | - |
| S-01 | 12 h per member per week instead of 15 | 60.1 | 72.1 | +12.6 |
| S-02 | 10 h per member per week | 71.5 | 84.8 | +25.3 |
| S-03 | Member 4 gives half the hours from the start | 62.5 | 73.3 | +13.8 |
| S-04 | AI and AI evaluation tasks need 50% more effort | 55.9 | 66.7 | +7.2 |
| S-05 | Moodle approval takes 8 weeks longer (28 weeks) | 48.6 | 59.5 | +0.0 |
| S-06 | Moodle approval takes 26 weeks longer (46 weeks) | 49.4 | 63.3 | +3.8 |
| S-07 | All work needs 25% more effort (2.5 h/SP) | 60.1 | 72.1 | +12.6 |
| S-08 | All work needs 50% more effort (3.0 h/SP) | 71.5 | 84.8 | +25.3 |
| S-09 | Work is faster than planned (1.5 h/SP) | 37.2 | 46.9 | -12.6 |
| S-10 | v3 code cannot be reused: core migration and features cost three times as much | 51.5 | 62.3 | +2.8 |
| S-11 | Conditional work (36.03-36.05) is not built | 48.6 | 59.5 | +0.0 |
| S-12 | Members 1 and 2 are trained to cover AI and data tasks | 42.5 | 53.4 | -6.1 |
| S-13 | A fifth member for backend, AI and integration (hypothetical) | 36.4 | 47.3 | -12.2 |
| S-14 | 12 h per week, 2.5 h/SP and approval after 46 weeks | 74.3 | 87.9 | +28.4 |
| S-15 | No institution joins: final acceptance without the institutional pilot (needs a PM decision) | 48.6 | 56.5 | -3.0 |

**Strongest effects, in order:**

1. **Hours per Story Point.** 3.0 instead of 2.0 adds 25 weeks.
2. **Team availability.** 10 hours per week instead of 15 also adds 25 weeks. The two are equal because both change only the ratio of work to time.
3. **Backend and AI capacity.** Half of Member 4 missing adds 14 weeks. Training Members 1 and 2 saves about 6.
4. **AI complexity.** 50% more AI effort adds 7 weeks.
5. **Approval delay.** 8 more weeks change nothing; 26 more weeks add about 4.

Small differences (under one week) are within the accuracy of the method.

## 12. Risk exposure

R-15 rises from 20 to 25 and stays high after mitigation (12). R-04, R-09, R-10 and R-14 also rise. Four new delivery risks are proposed. See [`RISK_REGISTER_v4.md`](RISK_REGISTER_v4.md).

## 13. Decisions needed from the PM

| Decision | Needed by week | Why |
|---|---|---|
| Approve scope, proposed requirements and DEC-35 (G-01) | 2.0 | Blocks the production data model |
| AI provider and test budget (G-02) | 6.3 | Blocks every AI function |
| Legal advice budget (X-01) | 5.3 | Feeds G-05, G-06, G-07 and G-12 |
| Commercial terms (G-03) | 31.7 | Blocks plans and payments |
| PD-09, with the course instructor (G-10) | 44.3 | Blocks individual insights only |
| Budget for the independent security test (38.04) | 7.7 | Blocks the institutional pilot |
| Legal entity for live payments (A-28) | 11.6 | Blocks live payments and EM-15 |
| What happens if no institution joins (S-15) | 48.6 | EM-15 cannot close without a decision |
| Train Members 1 and 2 on AI and data tasks (S-12) | 2.0 | Cheapest way to shorten the plan |

## 14. Most important assumptions

- 15 hours per member per week, 85% planned (A-01, A-30).
- 2.0 hours per Story Point, kept until measured (A-02). Task 01.04 recalculates the plan after the first 100 SP.
- Members can cover the second skills listed for them (A-29).
- The v3 application can be reused (A-34). If not, the plan grows by about 3 weeks.
- Waiting times are allowances (A-36).
