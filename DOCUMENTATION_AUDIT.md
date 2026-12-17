# Documentation Audit & Reconciliation — Study Planner (Lesson 5)

**Version:** 2 (reconciliation) · **Date:** 2026-12-03 · **Planning baseline:** v3 · **Product baseline:** `KPIS & PRD.docx` (PRD v1.1: simulated-auth correction, see §7)
**Previous audit:** [`_previous_audit_v1/DOCUMENTATION_AUDIT.md`](_previous_audit_v1/DOCUMENTATION_AUDIT.md) (findings D-01–D-32) and [`_previous_audit_v1/PROJECT_QUESTIONS.md`](_previous_audit_v1/PROJECT_QUESTIONS.md) (Q-01–Q-29, superseded)
**Open product questions:** [`MVP_QUESTIONS.md`](MVP_QUESTIONS.md) (8 questions, Hebrew)

This version follows the PM direction on PR #2:

- Synchronise all current documents now, with the PRD as the primary baseline.
- Do not block on the 29 questions.
- Resolve gaps with documented assumptions.
- Keep the archives.
- Regenerate every derived file.
- Ask only real MVP product questions.

All numbers below are planning estimates, not measured results.

---

## 1. Summary

| | Before (baseline v2) | After (baseline v3) |
|---|---|---|
| Product baseline | FRD v2 (12 FRs) defined the scope; PRD not used | **PRD is primary** (DEC-01); FRD = 22 child requirements FR-0n.m under PRD FR-01–FR-07 + 6 NFRs |
| MVP scope | 8 Must FRs, differed from PRD §8 | **PRD §8**: 13 Must/MVP requirements (adds log-out, password reset, sections, analytics) (DEC-02) |
| Acceptance tests | 15 (11 MVP gate) | **25** (MVP gate **AT-01–AT-18**, incl. registration and privacy) |
| Backlog | 18 WPs / 66 tasks / 158 SP; `03_Backlog.xlsx` contradicted it (94 SP) | **18 WPs / 67 tasks / 157 SP**; `03_Backlog.xlsx` is a generated roll-up (DEC-12) |
| Effort basis | 1.5 h/SP (unrealistic) | **2.0 h/SP**, 15 h/member/week (A-01, A-02) |
| Schedule | Hand-drawn Gantt, proposed owners, placeholder dates | **Generated**, resource-levelled schedule; all owners set; weeks only (DEC-13, DEC-11, DEC-14) |
| MVP release | "end of W5" | **week 4.8** (buffer 0.2 wk) |
| Final delivery | "end of W8" | **week 7.47** (buffer 0.53 wk), 145 committed SP; reminders (B-14) = stretch |
| Open questions | 29 (Q-01–Q-29) | **8 MVP product questions**; everything else resolved by an assumption or a decision |

**Separation of concerns:**

- The **product** (Study Planner, defined by the PRD) is kept apart from the **academic project** (this 8-week course plan).
- Product decisions are in `MVP_QUESTIONS.md`.
- Planning and delivery decisions (course name, capacity, dates, approver, owners, buffers) are assumptions or decisions in `04_Constraints_and_Resources.xlsx`.
- The PRD itself is not edited.

---

## 2. Inventory: current vs archived

### Current (baseline v3)

| File | What it is | Produced by |
|---|---|---|
| `KPIS & PRD.docx` | PRD v1.1: product goals, KPI-01–07, FR-01–07, NFRs, MVP scope. **Primary baseline**. v1.1 amends only FR-01 and the §8 auth items (§7) | external (team); v1.1 amendment by python-docx |
| `01_FRD.xlsx` | FRD (22 FRs with PRD parent, MoSCoW, release, KPIs), NFR, KPIs, PRD MVP scope map | `_planning_generation/build_planning.py` |
| `02_Acceptance_Matrix.xlsx` | AT-01–AT-25 with gate (MVP / Final / Should / Pilot) | same |
| `03_Backlog_Detailed.xlsx` | 67 child tasks (discipline, DoD, SP, owner, predecessors, tests) + work-package sheet with SUMIF formulas | same |
| `03_Backlog.xlsx` | Work-package roll-up (parent SP = sum of child SP) | same |
| `04_Constraints_and_Resources.xlsx` | Constraints C-01–08, resources R-01–08, assumptions A-01–16, decisions DEC-01–21 | same |
| `Study_Planner_Gantt_Chart.xlsx` / `.pdf` | Gantt (half-week slots, buffers, deadlines), task register, schedule, milestones + checkpoints, dependencies, resources, traceability, validation, sensitivity, change log | same |
| `Study_Planner_Dependency_Map.svg` / `.png` | Time-scaled work-package network, critical chain, buffers | `_planning_generation/make_dependency_map.py` |
| `Study_Planner_Roadmap.svg` / `.png` | Single-axis roadmap from the computed milestones (no dates) | `_presentation_generation/make_roadmap.py` |
| `study-planner-lesson-5.pptx` / `.pdf` | 5-slide, 6-minute deck; numbers read from `planning_summary.json` | `_presentation_generation/build_deck.js` |
| `Study_Planner_Presentation_Script.md`, `…_Plan.md` | Script (speaker notes source) and plan | by hand |
| `Presenter_1_HE` … `Presenter_4_HE` (`.md` + `.pdf`) | Hebrew presenter guides | `_presentation_generation/make_presenter_guides.py` |
| `MVP_QUESTIONS.md` | 8 MVP product decisions, now **decided** (PM: option A; Q3 replaced by simulated auth) | by hand |
| `DOCUMENTATION_AUDIT.md` | This file | by hand |

Rebuild everything with `bash _presentation_generation/build_all.sh`. It runs the planning generator first, and every later step reads `_planning_generation/planning_summary.json`.

### Archived (unchanged, for reference)

| Folder | Contents |
|---|---|
| `_previous_baseline_v1/` | Original v1 planning files |
| `_previous_baseline_v2/` | v2 FRD, Acceptance Matrix, both backlogs, Constraints, Gantt (.xlsx/.pdf), Dependency Map, Roadmap |
| `_previous_presentation_10min/` | 12-slide, 10-minute deck |
| `_previous_presentation_6min_v2/` | 6-minute deck, script, plan and guides on baseline v2, with their generator scripts |
| `_previous_audit_v1/` | First audit (D-01–D-32) and the 29-question questionnaire (marked superseded) |
| `_previous_prd_v1.0/` | PRD v1.0 before the simulated-auth amendment |

---

## 3. Main changes and rationale

1. **Requirement IDs (D-24).** The PRD requirements FR-01–FR-07 keep their IDs. The FRD refines each into children FR-0n.m, for example FR-02.3 JSON import under PRD FR-02. Old FRD IDs map to the new ones in the Gantt *Change Log* sheet (FR_V2 table). Work-package IDs B-01–B-18 are used everywhere, including the Gantt and the Dependency Map (DEC-21).
2. **MVP = PRD §8 (D-25).** Added to the MVP:
   - sign-out and password reset (FR-01.2, FR-01.3)
   - sections (FR-02.2)
   - JSON import from the browser extension (FR-02.3)
   - basic analytics / event logging (FR-05.1)

   The PRD §8 → FRD map is on the *PRD MVP scope* sheet of `01_FRD.xlsx` (validation check 14).
3. **Analytics and KPIs (D-26, D-27).**
   - Event logging ships with the MVP, so the pilot collects data from day one.
   - The KPI report (FR-05.2, B-12) is Must for the final release (DEC-08).
   - "Meaningful action" is defined in A-09.
   - The PRD's week-4 retention target (PT-2) cannot finish inside 8 weeks. W8 reports a 2-week indicator, and the full figure follows after the course (DEC-09).
4. **Completed ≠ submitted (D-28).** Completion (FR-03.3, MVP) and the submission record (FR-03.4, Should/Final) are separate requirements with separate tests (AT-14, AT-20), as PRD §7 requires.
5. **FRD items without a PRD source (D-29, D-30).**
   - Reminders and filtering stay as **Should**, linked to PRD objectives (DEC-07).
   - "Progress tracking" is renamed *Completion summary* (FR-04.4), so it is not confused with PRD FR-06 (grades, future).
6. **NFRs (D-31).** NFR-01–NFR-06 are copied from PRD §6. Each one gets a measurable check: AT-18 privacy (MVP gate), AT-24 performance (< 2 s with 200 assignments, A-10), AT-25 pilot usability, or an existing test.
7. **Out of scope now (Won't).** Moodle verification, AI recommendations, grades and partnership administration are kept as FR-03.6, FR-04.5, FR-06.1 and FR-07.1 with release "Future" (DEC-03).
8. **Effort and schedule (D-05, D-04, D-19, D-22).**
   - The v2 plan held only at 1.5 h/SP. v3 uses 2.0 h/SP and a generated, resource-levelled schedule (one task at a time per member, 15 h/week).
   - To make the plan fit at 2.0 h/SP:
     - Owners were balanced by role (DEC-11).
     - Habitual dependencies were relaxed: the APIs need the data model, not the access-control step (DEC-20).
     - JSON import was re-estimated from 21 to 16 SP (DEC-19).
     - Reminders (B-14) became a stretch package (DEC-18).
9. **Should features (D-03, D-15).** They start after MVP approval, not after the pilot analysis (DEC-10). The descoping order is reminders → submission record → completion summary → filtering (DEC-06). Removing them never delays the final release (validation check 18).
10. **Backlogs (D-06, D-07).** Both backlog files are generated from the same data, so they always agree (157 SP).
11. **Dates and names (D-01, D-02, D-10).**
    - Course name: *Product Delivery and Management* (A-16).
    - Weeks only, no calendar dates (DEC-14).
    - Members and presenters stay anonymous (A-13).
12. **PRD document (D-32).** No edit is needed. The KPI and NFR tables are already in §4 and §6; the v1 finding was partly an extraction error. The Hebrew list before the title is the KPI brainstorm and maps one-to-one to KPI-01–KPI-07 (DEC-17).
13. **Presentation.**
    - All numbers are now read from `planning_summary.json`.
    - The example moved from FR-04/AT-06/AT-07 to FR-02.3/AT-09/AT-10.
    - The roadmap shows the computed milestones and hatched buffers, without dates.
    - Slide 5 uses a compact map plus a purpose-drawn MVP-gate chain.
    - The script keeps the 6-minute timing (~690 words).

The full v2 → v3 trace (FR, AT, work packages, D-01–D-32) is in the Gantt workbook, *Change Log* sheet.

---

## 4. Plan validation (generated, baseline v3)

| # | Check | Result |
|---|---|---|
| 1–3 | Predecessors exist; tasks start after predecessors; one task at a time per member | PASS |
| 4–5 | No member above 15 h in any week; highest member average utilisation 68% (≤ 85%) | PASS |
| 6 | MVP released by end of W5 | PASS: week 4.8 |
| 7 | MVP buffer ≥ 0.5 week | **WARNING**: 0.2 wk. The MVP holds up to **2.09 h/SP** |
| 8–9 | Final delivery by end of W8; project buffer ≥ 0.5 wk | PASS: week 7.47, 0.53 wk |
| 10 | Milestones M1–M7 on track | PASS |
| 11–17 | Traceability: every Must/Should FR has a test; every test refers to an FR/NFR; every in-scope FR has a work package; PRD §8 fully covered; every KPI has a measurement route; no TBD owners; MVP gate = AT-01–AT-18 | PASS |
| 18 | Descoping all Should features never delays the final | PASS: Must-only final week 7.2 |
| 19 | Stretch B-14 reminders | INFO: with B-14 the final is week 8.0 (no buffer). Decide at CP-E (end W6) |
| 20 | `03_Backlog` SP = detailed SP | PASS: 157 SP |

**Sensitivity:**

| h/SP | MVP release (week) | Final delivery (week) |
|---|---|---|
| 1.5 | 3.6 | — |
| 2.0 | 4.8 | 7.47 committed |
| 2.5 | 5.8 (late) | Must-only 8.8 (late) |

Break-even points:

| Release | Break-even h/SP |
|---|---|
| MVP | 2.09 |
| Committed final | 2.17 |
| Must-only final | 2.23 |

**Control:** checkpoint **CP-B (end W2)** compares the actual hours per SP with these break-even values. If the team is slower, the MVP fallback in `MVP_QUESTIONS.md` Q8 applies.

The MVP warning is real and is kept visible, not hidden. A 0.2-week buffer is thin; the mitigation is early measurement (CP-B) plus a decided fallback, not optimistic estimates.

---

## 5. MVP-dependent items (decided — see §7)

Each item below is planned on the recommended default. A different answer changes only the listed files and the affected tests.

| MVP question | Current assumption | Affected if the answer differs |
|---|---|---|
| Q1 JSON content and the extension | Courses + sections + assignments; extension built outside the project (A-06) | FR-02.3, B-06 (16 SP), AT-09/AT-10; option ג adds a new work package |
| Q2 Meaning of "section" | Free named group, one per assignment (A-07) | FR-02.2, B-04, AT-08 |
| Q3 Sign-in method | E-mail + password + reset (A-11) | FR-01.1–01.3, B-03, AT-01–AT-05 |
| Q4 Submission record in the MVP | No; Should in the final release | FR-03.4, B-13, AT-20, MVP gate size |
| Q5 Dashboard priority | Deadline urgency (A-08) | FR-04.2, B-07, AT-16 |
| Q6 Meaningful action | A-09 list | FR-05.1, B-08, AT-17, KPI-02/04 |
| Q7 Platform | Responsive web (A-12) | NFR-01, B-01, B-17 test scope |
| Q8 MVP fallback | Sections move to the final release | CP-B action, B-04 split, MVP gate |

Other open points, none of which block the plan:

- The calendar start date (DEC-14): weeks become dates by changing one value.
- Team names (A-13).
- The approver of M4/M7 (A-15).
- The academic deliverables list (D-09): B-18 keeps "all required deliverables".

---

## 6. Old questions Q-01–Q-29: resolution

| Old Q | Topic | Resolution in v3 |
|---|---|---|
| Q-01 | Course name | A-16 *Product Delivery and Management* |
| Q-02 | Real dates or weeks | DEC-14 weeks only |
| Q-03 | Should features in the final | DEC-06 descoping order; DEC-18 reminders stretch |
| Q-04 | Owner allocation | DEC-11 owners set and balanced, no TBD |
| Q-05 | Capacity and h/SP | A-01 15 h/week; A-02 2.0 h/SP; sensitivity + CP-B |
| Q-06 | Status of `03_Backlog.xlsx` | DEC-12 generated roll-up |
| Q-07 | 85 vs 94 SP | Historic text dropped; both backlogs = 157 SP |
| Q-08 | Missing documents | PRD added and used; business model not needed for planning |
| Q-09 | Academic deliverables | Open, non-blocking (B-18) |
| Q-10 | Team members | A-13 placeholders |
| Q-11 | Registration test | DEC-15 AT-01, AT-02 |
| Q-12 | MVP gate | DEC-05 AT-01–AT-18 + critical-defect definition |
| Q-13 | Milestone approver | A-15 course lecturer |
| Q-14 | Import source | C-04, A-06, **MVP Q1** |
| Q-15 | Should after the pilot? | DEC-10 after MVP approval |
| Q-16 | Pilot size | C-06 about 20 users (PRD) |
| Q-17 | PM work item | A-14 capacity reserve |
| Q-18 | B-17.02 predecessor wording | Explicit child IDs in B-17.03 |
| Q-19 | Gantt text errors | Gantt regenerated |
| Q-20 | FR details (sort order, empty deadline) | DEC-16, AT-11, AT-16 |
| Q-21 | 18 vs 17 work packages | 18 = 17 committed + 1 stretch, stated on slide 3 |
| Q-22 | Roadmap simplification | Roadmap generated from the schedule |
| Q-23 | PRD or FRD for MVP scope | DEC-01, DEC-02 PRD |
| Q-24 | ID collision | DEC-01 FR-0n.m |
| Q-25 | Pilot criteria vs schedule | DEC-09 |
| Q-26 | Analytics / meaningful action | DEC-08, A-09, **MVP Q6** |
| Q-27 | Completed vs submitted | FR-03.3 / FR-03.4, **MVP Q4** |
| Q-28 | FRD items without PRD source; "progress" | DEC-07; FR-04.4 renamed |
| Q-29 | NFRs | DEC-04, AT-18, AT-24, AT-25 |

---

## 7. PM decisions and scope correction (issue #3, 2026-12-03)

**Decisions:**

- **DEC-22:** the PM approved option A for all eight questions in `MVP_QUESTIONS.md`. The defaults in §5 are now decisions, not assumptions: A-06–A-09, A-12 and the Q8 fallback.
- **Q8 rule:** sections are the first deferral candidate if the MVP is at risk. They are never cut silently: the reason is documented and the plan updated.
- **DEC-23, simulated authentication (overrides Q3):**
  - No real registration, credentials, e-mail delivery, auth provider, public sign-up or real account provisioning.
  - The MVP uses demo accounts with synthetic names.
  - Recovery is a one-time link shown in an on-screen simulated outbox.
  - Separation of each demo user's data is still enforced and tested.
  - This is **not production security**.

**What changed:**

| Artifact | Change |
|---|---|
| `KPIS & PRD.docx` | v1.1: revision note, FR-01 text and two §8 items (v1.0 archived in `_previous_prd_v1.0/`); DEC-17 updated |
| FRD | FR-01.1 *Simulated registration*, FR-01.2 *Simulated sign-in and sign-out*, FR-01.3 *Simulated access recovery*; NFR-03/NFR-04 checks reworded |
| Acceptance Matrix | AT-01–AT-05 rewritten for simulated auth (same IDs, same MVP gate AT-01–AT-18); AT-18 wording |
| Backlog | B-03.01–B-03.05 renamed with new DoD. **Estimates unchanged**: the freed effort is held as MVP contingency (DEC-23) |
| Constraints & Resources | A-04, A-11, C-08 and R-06 (no auth provider or e-mail service), A-06–A-12 sources marked PM-approved, DEC-22–DEC-24 added |
| Gantt, Dependency Map, Roadmap, deck | Regenerated. The schedule, counts and validation are unchanged (MVP week 4.8, final week 7.47) |
| Implementation | `study-planner-app/`: the MVP itself, with its README, architecture (DEC-24) and acceptance results |

**Follow-up for the final release.** FR-03.5 (reminders, Should/stretch) is written as *e-mail* reminders. That needs a real e-mail address, which conflicts with DEC-23. If reminders are ever built in this project, they should be in-app only. This does not affect the MVP.

---

## 8. Vision expansion and risk register (2026-12-16)

Baseline v3, the PRD v1.1 and all submitted presentations are **unchanged**. Two documents and a presentation were added:

| File | What it is | Status |
|---|---|---|
| [`PRD_ADDENDUM_VISION_EXPANSION.md`](PRD_ADDENDUM_VISION_EXPANSION.md) | Version 2.1: product vision, business model, FR-13–FR-18, NFR-07–NFR-16, KPI-08–KPI-17, data and privacy model, decisions PD-01–PD-27 | Direction confirmed; some decisions provisional, PD-09 intentionally open. Not scheduled |
| [`RISK_REGISTER.md`](RISK_REGISTER.md) | Version 1.0: 15 product risks with 5×5 matrix, responses, residual risk and risk dependencies | Mitigations provisionally approved by the PM |
| [`risk_presentation/`](risk_presentation/README.md) | Interactive risk management presentation, speaker notes and PDF backup | Uses the values of the risk register |

**Found during the review, not changed** (they need a decision or a regeneration of the baseline):

| ID | Finding | Where | Suggested action |
|---|---|---|---|
| D-33 | AT-01–AT-18 show "Not Tested" and the MVP work packages "Not Started", although the MVP is implemented and its tests pass | `02_Acceptance_Matrix.xlsx`, `03_Backlog*.xlsx`, Gantt | Update the status in `baseline.py` and regenerate, if the files should show progress and not only the plan |
| D-34 | The FRD subtitle still says it refines PRD v1.0 | `01_FRD.xlsx`, `baseline.py` | Change to v1.1 at the next regeneration |
| D-35 | Test counts differ: 44 + 10 in the handoff, 47 + 22 in the latest results | `TECHNICAL_HANDOFF.md`, `ACCEPTANCE_RESULTS.md` | Update the handoff |
| D-36 | Reminders are specified as e-mail, against DEC-23 | FR-03.5, AT-21 | PD-08 |
| D-37 | The pilot needs real, lasting use; DEC-23 and the free hosting plan do not allow it | B-10, PT-1, PT-2 | PD-03 |
| D-38 | `R-01`–`R-08` mean resources in the constraints workbook and risks in the risk register | `04_Constraints_and_Resources.xlsx` | Keep both; the register explains the difference |
| D-39 | The stakeholder analysis and business model presented earlier are not in the repository | — | Add the originals if they exist; the addendum §4 and §5 do not replace them |

---

## 9. Planning baseline v4 (2026-12-17)

The PM decided to plan **one expanded MVP** with all confirmed expansions. The result is in [`planning_baseline_v4/`](planning_baseline_v4/README.md). It is a draft for PM approval.

| Topic | Rule |
|---|---|
| Baseline v3 | Unchanged. It stays the record of the submitted eight-week MVP |
| Location | v4 has its own folder, because the v3 presentation, the risk presentation and the application read the v3 files (DEC-26) |
| Risk scores | [`RISK_REGISTER.md`](RISK_REGISTER.md) v1.0 is unchanged and matches the risk presentation. The reassessment is in `RISK_REGISTER_v4.md`. **The two differ for R-04, R-09, R-10, R-14 and R-15** |
| PD-02 and the release order in the addendum | Replaced by the single MVP (DEC-25) |
| PD-09 | Still intentionally open |

Findings of section 8 in v4: D-34 and D-36 are resolved (new FRD; notification channels are gate G-04). D-37 is resolved by real accounts and persistent hosting. D-38 is resolved: resources are now `RS-`. D-33, D-35 and D-39 concern existing files and stay open.
