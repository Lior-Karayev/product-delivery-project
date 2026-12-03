# Study Planner — Presentation Plan

**Course:** Product & Project Management · **Submission:** Thursday, December 3, 2026
**Format:** 10-minute talk · 4 presenters (Presenter 1–4, about 2.5 minutes each) · English · 16:9 slides
**Status of the content:** proposed academic baseline v2. This is a planning exercise, not a production commitment.

---

## 1. Goal and message

**Goal:** show the lecturer that our planning documents are complete, consistent and connected.

**Main message, in one sentence:**
> Every requirement in the Study Planner plan can be traced to an acceptance test, to backlog tasks and to a scheduled work package, inside an 8-week plan with an MVP at the end of Week 5.

**Scope of the talk:** only five topics:

1. Functional Requirements Document (FRD)
2. Acceptance Matrix
3. Detailed Product Backlog
4. Constraints & Resources
5. Project Scheduling & Dependencies: Product Roadmap, Gantt Chart and Dependency Map

Stakeholders, KPIs, PRD, scope, MVP definition and business model were presented earlier, so they get no section of their own. The MVP appears only as a schedule gate (end of Week 5).

---

## 2. Source files (latest versions only)

| File | Used for | Key values taken |
|---|---|---|
| `01_FRD.xlsx` | Slide 3 | 12 FRs: 8 Must (MVP), 3 Should (Post-MVP), 1 Could (Deferred); FRD wording for FR-01, FR-04, FR-07, FR-10 |
| `02_Acceptance_Matrix.xlsx` | Slide 4 | 15 tests AT-01–AT-15, all *Not Tested*; MVP gate rule; AT-02, AT-06, AT-07, AT-10 |
| `03_Backlog_Detailed.xlsx` | Slides 5–6 | 18 work packages, 66 child tasks, 158 SP (94 SP before breakdown); SP by discipline; B-06 children |
| `04_Constraints_and_Resources.xlsx` | Slides 7–8 | C-01–C-08 and their responses; R-01–R-08 roles and resources |
| `Study_Planner_Gantt_Chart.xlsx` (baseline v2) | Slides 8–12, Roadmap | Phases, half-week windows, 3 buffers (2.0 weeks), 17 of 19 critical items, milestones M1–M7, planned hours per member and per week, assumptions A01 and A11, 46 dependency links, Traceability sheet |
| `Study_Planner_Gantt_Chart.pdf` | Slide 10 | Page 1 (Gantt grid), used as an image |
| `Study_Planner_Dependency_Map.png` | Slide 11 | Full network plus a zoom on the MVP gate, used as images |

`03_Backlog.xlsx` (the parent-level backlog with 94 SP) and `_previous_baseline_v1/` are **not** used for values. They appear only as the "94 SP before the breakdown" comparison, which the Detailed Backlog itself reports.

---

## 3. Slide count and timing

**Decision: 12 slides, 3 per presenter, about 50 seconds per slide.**

- 10 minutes ÷ 12 slides ≈ 50 seconds. That is enough to explain one visual per slide without rushing.
- Three slides per presenter keeps speaking time and slide load the same for everyone (Section 4).
- The roadmap, Gantt and dependency map each get a **full slide**, because they are the main visual evidence of the scheduling topic.
- Title and closing slides are dark (navy). Content slides are white. This makes the start and the end of the talk easy to see.

---

## 4. Flow and presenter split

```
P1  Title → Planning chain (overview + traceability thread) → FRD
P2  Acceptance Matrix → Detailed Backlog → B-06 decomposition example
P3  Constraints → Resources (+ estimation assumption) → Product Roadmap
P4  Gantt Chart → Dependency Map → Traceability end-to-end + Q&A
```

The talk follows the **planning chain**. Each document answers the question that the previous one raises: *what* → *how do we prove it* → *what work* → *what limits us* → *when and in what order*. One example, **FR-04 Academic Import**, is followed through all topics so the audience can see traceability, not only hear about it.

| Presenter | Slides | Topics | Target time | Script words |
|---|---|---|---|---|
| Presenter 1 | 1–3 | Opening, planning chain, FRD | 2:30 | ~330 |
| Presenter 2 | 4–6 | Acceptance Matrix, Detailed Backlog, decomposition | 2:30 | ~310 |
| Presenter 3 | 7–9 | Constraints, Resources, Product Roadmap | 2:30 | ~330 |
| Presenter 4 | 10–12 | Gantt Chart, Dependency Map, traceability and close | 2:30 | ~315 |

---

## 5. Slide-by-slide plan

| # | Presenter · time | Title | One message | Visual structure | Values shown (source) |
|---|---|---|---|---|---|
| 1 | P1 · 0:20 | Study Planner — From requirements to schedule | This is a planning talk built on a proposed baseline | Dark title; list of the five topics; "Proposed academic baseline v2" pill; 8-week strip with gold diamonds at W5 and W8 | MVP end W5, final end W8 (Gantt) |
| 2 | P1 · 0:55 | Five documents, one planning chain | The documents form one chain linked by IDs | Five numbered cards with arrows (question each document answers + key number); FR-04 → AT-06·AT-07 → B-06 → T07 → M4 chip thread | 12 FRs · 15 ATs · 66 tasks / 18 WPs / 158 SP · 8 constraints / 4 members · 8 weeks |
| 3 | P1 · 1:15 | FRD: what the product must do | 12 testable requirements, prioritised for release | 12 colour-coded FR tiles (Must / Should / Could) + legend; 4 representative FRs in FRD wording with priority pills | FR-01, FR-04, FR-07, FR-10 (FRD) |
| 4 | P2 · 0:55 | Acceptance Matrix: proving each requirement | Every requirement has a pass/fail test; the MVP has a gate | 2×2 test cards (Action / Expected result) with AT and FR chips; navy MVP-gate panel | AT-02, AT-06, AT-07, AT-10; gate AT-01–AT-11 + no critical defects; all *Not Tested* |
| 5 | P2 · 0:45 | Detailed Backlog: from 18 packages to 66 tasks | Breaking down work makes the estimate realistic | Three stat cards + native bar chart "Story points by discipline" | 18 · 66 · 158 SP (94 before); Backend 47, QA 32, Frontend 27, Product 21, Integration 17, UX 5, Development 5, DevOps 4 |
| 6 | P2 · 0:50 | Example: work package B-06 Academic Import | One requirement becomes six ordered tasks across disciplines | Header bar (B-06 · FR-04 · 21 SP · T07 W1a–W3b); flow of 6 task nodes coloured by discipline (Product, Backend ×2, Frontend, Integration, QA) with predecessor arrows; "verifies AT-06 · AT-07" | B-06.01–B-06.06, SP and predecessors (Detailed Backlog); definition of done of B-06.03 |
| 7 | P3 · 0:50 | Constraints: eight limits that shape the plan | Each constraint has a planned response | 2×3 cards: constraint + "plan response"; C-07 and C-08 in one footer line | C-01–C-08 (Constraints & Resources; Gantt resources sheet for the B-06.01-in-W1 link) |
| 8 | P3 · 0:45 | Resources: four roles within capacity | The load fits capacity, based on a stated assumption | Four member rows (role, duties, planned hours) + native column chart of weekly team hours (axis top = 60 h) + assumption box | 55.5 / 54 / 51 / 58.5 h; weekly 45, 42, 34.5, 22.5, 3, 27, 37.5, 7.5 h; A01 = 15 h/week, A11 = 1 SP ≈ 1.5 h |
| 9 | P3 · 0:55 | Product Roadmap: four phases, two gates | The 8-week plan at a glance | Full-width roadmap image; "Proposed baseline" pill | Phases P1–P4, buffers, M1–M7 (Gantt v2) |
| 10 | P4 · 0:50 | Gantt Chart: the detailed schedule | Half-week schedule, mostly critical, protected by buffers | Existing Gantt grid (page 1 of the PDF, cropped) + 4 stat tiles | 17 WPs · 17/19 critical · 2.0 wk buffers in 3 blocks · 7 milestones |
| 11 | P4 · 0:50 | Dependency Map: what must come first | Dependencies explain the schedule; Should work is removable | Full-width existing map + zoom on the MVP gate (T10 → BUF2 → T11) + 3 stat tiles | 46 links (18 FS · 16 SS · 12 FF); red = critical chain; T14–T16 removable |
| 12 | P4 · 0:50 | Traceability: one requirement, end to end | All five topics connect; close and Q&A | Dark slide; 6-node chain FR-04 → AT-06·AT-07 → B-06 → T07 → T10 → M4; constraint link; "Thank you — questions?" | Traceability sheet (Gantt v2) |

---

## 6. Traceability — how the documents connect

The ID system is the backbone of the plan and of the talk:

```
FRD (FR-xx) ──► Acceptance Matrix (AT-xx) ──► Detailed Backlog (B-xx → B-xx.yy)
                                                     │
            Constraints & Resources (C-xx, R-xx) ────┤  shape order, owners, buffers
                                                     ▼
              Gantt work package (Txx, half-week window) ──► Milestone (M1–M7) ──► Roadmap phase
                         ▲
              Dependency Map (FS / SS / FF links between Txx)
```

**Representative traces** (from the *Traceability* sheet of `Study_Planner_Gantt_Chart.xlsx`):

| Requirement | Priority | Acceptance tests | Backlog package | Gantt work package | Window | Verified in |
|---|---|---|---|---|---|---|
| FR-01 Account access | Must | AT-01, AT-02 | B-03 (5 tasks, 11 SP) | T04 Authentication | W1b–W2b | T10 (B-14.03) + T17 regression |
| **FR-04 Academic import** | Must | **AT-06, AT-07** | **B-06 (6 tasks, 21 SP)** | **T07 Academic Import** | **W1a–W3b** | **T10 → M4 (end W5)** |
| FR-07 Urgency sorting | Must | AT-10 | B-08 (3 tasks, 5 SP) | T09A Urgency Sorting | W3a–W4a | T10 (B-14.03) + T17 regression |
| FR-10 Deadline reminders | Should | AT-13 | B-11 (4 tasks, 12 SP) | T15 Deadline Reminders | W6b–W7b | T17 (B-17.02), if in scope |

**Why FR-04 is the example:** it is the largest work package (21 SP), it sits on the critical path, it is linked to a constraint (C-04: one import source, so B-06.01 is scheduled in Week 1), and it has both a positive test (AT-06) and a negative test (AT-07).

**Where traceability appears in the deck:** slide 2 (thread introduced) → slide 3 (FR-04) → slide 4 (AT-06, AT-07) → slide 6 (B-06 and T07) → slide 7 (C-04) → slides 9–11 (T07, T10, M4 in the schedule) → slide 12 (full chain).

---

## 7. Visual design

| Element | Decision | Reason |
|---|---|---|
| Format | 16:9 widescreen (13.33 × 7.5 in), editable PowerPoint | Requirement |
| Palette | Navy `1F3864` dominant; phase colours from the Gantt and Dependency Map: blue `4E8AC8`, green `5FA052`, orange `E08A3C`, purple `8C74C0`, teal `2E9C9C`; red `C00000` for critical / deadlines; gold `F5C342` for milestones | Same visual language as the existing schedule documents |
| Colour meaning | FR = navy, AT = orange (testing), B = green (development), C/R = purple, T/M = teal | The ID chips work as a colour key for traceability |
| Typography | Cambria (headings), Calibri (body); titles 32 pt, body 13–17 pt, captions ≥ 11 pt | Academic look, fonts that ship with Office |
| Motif | Rounded ID "chips" (FR-04, AT-06, B-06, T07, M4), as on the Dependency Map nodes | Makes traceability visible on every slide |
| Text | Short labels and numbers; full explanations stay in the speaker notes | Minimal text per slide |
| Tables | No spreadsheet tables pasted; selected rows are redrawn as cards, charts and flows | Readability |
| Charts | Native, editable PowerPoint charts (slides 5 and 8) | Editable, consistent fonts |
| Images | Roadmap (new), Gantt (cropped from PDF page 1), Dependency Map (full + zoom) | Use of existing visual assets; originals not modified |

### Product Roadmap (Task 1)

- `Study_Planner_Roadmap.svg` (vector) and `Study_Planner_Roadmap.png` (5760 × 2520 px)
- One horizontal timeline, 8 weeks, 4 phase bars, 7 milestones; **M4 MVP delivered (end of Week 5)** and **M7 final delivery (end of Week 8)** highlighted in red with dashed deadline lines
- No tasks, dependency arrows, owners or story points
- Labelled **"PROPOSED BASELINE · planning estimate, not a delivery commitment"**; dates use the Gantt's placeholder start (Mon 01-Mar-2027)
- Phase windows from Gantt v2: P1 W1a–W2b · P2 W1a–W5b (MVP buffer W5a–W5b) · P3 W5b–W7b · P4 W6b–W8b (project buffer W8b). The feeding buffer (W7b) runs alongside the Should features inside Phase 3, so it is not drawn as a separate block.

---

## 8. Estimates and assumptions

- Story points, hours and dates are **planning estimates**. No slide shows them as measured results.
- All acceptance tests are shown as **Not Tested**.
- The effort assumption is mentioned **once** (slide 8 box and script): 15 h per member per week (A01) and **1 SP ≈ 1.5 h (A11)**, to be checked after Weeks 1–2. It is not a separate topic.
- Owner allocation and resource figures are labelled **proposed / needs team confirmation** (C-02, DEC-09).

---

## 9. Minor existing inconsistencies (noted, not changed)

The plan is not revised for these. They are listed so presenters can answer questions about them.

1. **Owners:** the Gantt (v2) uses a *proposed* re-allocation (e.g., T09B Completion Status → TM 1; resolved TBD owners), while the Detailed Backlog still lists the original owners (DEC-09, A12). The deck shows roles and the Gantt's planned hours as *proposed*.
2. **Work-package count:** the backlog has 18 packages, but the Gantt schedules 17, because B-13 (FR-12, Could) is deferred.
3. **Scheduled SP:** 158 SP in the Detailed Backlog vs 146 SP scheduled in the Gantt (B-13's 12 SP not scheduled).
4. **Naming:** "Member 1–4" (backlog, constraints) = "Team Member / TM 1–4" (Gantt).
5. **Dates:** the Gantt uses a placeholder start date (Mon 01-Mar-2027, A03); the talk refers to weeks, not calendar dates.

---

## 10. Deliverables

| File | Description |
|---|---|
| `Study_Planner_Roadmap.png` / `.svg` | Product Roadmap (Task 1) |
| `Study_Planner_Presentation_Plan.md` | This plan (Task 2) |
| `Study_Planner_Presentation_Script.md` | Full 10-minute script with transitions and Hebrew explanations (Task 3) |
| `Study_Planner_Presentation.pptx` / `.pdf` | 12-slide deck with speaker notes, and its PDF export (Task 4) |
| `Presenter_1_HE.md` … `Presenter_4_HE.md` | Hebrew rehearsal guide for each presenter |
| `_presentation_generation/` | Generation scripts (see its `README.md`) |

**Rehearsal checklist:** run the full talk once with a timer; each presenter stays within 2:15–2:45; practise the three transitions; make sure the PDF opens on the presentation computer as a backup.
