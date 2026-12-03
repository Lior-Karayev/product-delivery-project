# Study Planner — Presentation Plan (6-minute version)

**Course:** Product Delivery and Management · **Format:** 6-minute talk · 4 presenters (Presenter 1–4, about 90 seconds each) · English slides and script · 16:9 · **5 slides**
**Content status:** academic planning baseline v3 (2026-12-03), reconciled with the PRD `KPIS & PRD.docx`. Every number on the slides is read from `_planning_generation/planning_summary.json`. Estimates, hours and weeks are planning assumptions, not measured results.

The previous 6-minute version (baseline v2) is archived in `_previous_presentation_6min_v2/`.

---

## 1. Goal and message

**Goal:** show, in six minutes, that our planning documents form one connected plan.

> The PRD sets the goals, the FRD says what to build, the Acceptance Matrix proves it works, the Backlog defines the work within our constraints and resources, and the Roadmap and Dependency Map plan when and in what order.

The slides support the speakers. They show only large numbers, one example per topic and the two scheduling visuals. The speakers give the explanations.

Out of scope (presented earlier, no slides): Stakeholders, KPIs, the PRD in detail, scope, business model. **The Gantt Chart is not shown.**

## 2. Slides, presenters and timing

| # | Presenter · time | Slide title | What is on the slide | Values (source) |
|---|---|---|---|---|
| 1 | P1 · 0:10 | Study Planner — Project Planning | Product name, "Project Planning", course name, Presenter 1–4 placeholders | — |
| 2 | P1 · 1:20 | From requirements to measurable tests | Two stat cards (22 FRs under PRD FR-01–FR-07: 14 Must, 13 of them MVP / 4 Should / 4 Won't now; 25 tests with 18 mandatory MVP tests) + example FR-02.3 JSON import → AT-09 / AT-10 | `01_FRD.xlsx`, `02_Acceptance_Matrix.xlsx` |
| 3 | P2 · 1:30 | From work packages to a realistic plan | 18 work packages (1 stretch) · 67 tasks · 157 SP; B-06 JSON Import (16 SP, 6 tasks) → Backend / Frontend / Integration / QA; constraints (time, budget, team availability); resources (4 members, dev tools, cloud); "planning assumptions, about 2 h per SP" note | `03_Backlog_Detailed.xlsx`, `04_Constraints_and_Resources.xlsx` |
| 4 | P3 · 1:30 | Eight weeks: MVP first, then the final product | Product Roadmap image, full width (single 8-week axis, MVP release week 4.8 before the end-of-W5 deadline, final ready week 7.5 before the end-of-W8 deadline, hatched buffers, no calendar dates) | `Study_Planner_Roadmap.png` (from the generated schedule, milestones M1–M7) |
| 5 | P4 · 1:30 | What can run together, what must wait | Baseline v3 Dependency Map (compact slide view), full width; MVP-gate example (feature QA → B-09.02 → B-09.03 AT-01–AT-18 → B-09.04 → M4 → MVP buffer); three short tiles: Parallel, Critical path, Optional | `assets/depmap_full.png`, `assets/depmap_zoom_mvp.png` (from `make_dependency_map.py`) |

Total: **6:00**. Each presenter speaks about 155–185 words (about 690 in total) at a calm pace. No conclusion or Q&A slide: Presenter 4 concludes orally on slide 5.

## 3. Design

- The existing theme is kept: navy title slide, white content slides, Cambria headings, Calibri body, and the phase colours of the Gantt/Dependency Map (blue design, green MVP, orange testing, purple post-MVP, teal closure, red critical/deadline).
- Large type (titles 32 pt, numbers 44–66 pt, body 15–22 pt); no full tables; one example per topic.
- Each content slide has a "PRESENTER n · time" chip at the top right. The script is in the speaker notes.

## 4. Product Roadmap redesign

The old roadmap had four parallel phase rows, which made it look like a simplified Gantt Chart. The new roadmap is a **single horizontal timeline**:

- Two release bands: MVP release (Weeks 1–5) and final release (Weeks 6–8).
- One bar divided into stages computed from the schedule: Design, Build MVP features, MVP acceptance, Pilot & Improvements, Final tests. The MVP buffer (0.2 wk) and the project buffer (0.5 wk) are hatched up to the red deadline lines.
- Milestone diamonds M1–M7. **M4 MVP released (planned week 4.8, due end of W5)** and **M7 final delivery (planned week 7.5, due end of W8)** are red callouts. Weeks only: no calendar dates until the course start date is known (DEC-14).
- No task bars, dependencies, story points or owners. A footnote says that phases overlap in the detailed plan and that each stage shows its main focus.

## 5. Dependency example used

Feature QA → B-09.02 integrate MVP → B-09.03 acceptance tests AT-01–AT-18 → B-09.04 approve → ◆ M4 (week 4.8) → MVP buffer 0.2 wk → end of W5 (Gantt Chart, Dependencies sheet). This one example shows a dependency, the critical chain and a buffer. For parallel work, the example is Week 1: B-01 UX/UI design, B-02 infrastructure and B-06.01 import format start together. The optional Should features are B-13, B-15 and B-16; B-14 reminders is a stretch package (DEC-18).

## 6. Files

| Deliverable | Produced by |
|---|---|
| `Study_Planner_Roadmap.svg` / `.png` | `_presentation_generation/make_roadmap.py` |
| `assets/depmap_full.png`, `assets/depmap_zoom_mvp.png`, `Study_Planner_Dependency_Map.*` | `_planning_generation/make_dependency_map.py` |
| `study-planner-lesson-5.pptx` | `_presentation_generation/build_deck.js` (numbers from `planning_summary.json`, notes from the script) |
| `study-planner-lesson-5.pdf` | LibreOffice export of the .pptx |
| `Presenter_1_HE.md` … `Presenter_4_HE.md` (+ `.pdf`) | `_presentation_generation/make_presenter_guides.py` |
| `Study_Planner_Presentation_Plan.md`, `Study_Planner_Presentation_Script.md` | written by hand |

The planning documents themselves are generated by `_planning_generation/build_planning.py`; see `DOCUMENTATION_AUDIT.md` for the v2 → v3 changes.
