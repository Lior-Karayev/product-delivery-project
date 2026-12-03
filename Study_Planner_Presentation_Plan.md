# Study Planner — Presentation Plan (6-minute version)

**Course:** Product & Project Management · **Format:** 6-minute talk · 4 presenters (Presenter 1–4, about 90 seconds each) · English slides and script · 16:9 · **5 slides**
**Content status:** proposed academic baseline v2. Estimates, hours and dates are planning assumptions, not measured results.

The previous 10-minute, 12-slide version is backed up in `_previous_presentation_10min/`.

---

## 1. Goal and message

**Goal:** show, in six minutes, that our planning documents form one connected plan.

> The FRD says what to build, the Acceptance Matrix proves it works, the Backlog defines the work within our constraints and resources, and the Roadmap and Dependency Map plan when and in what order.

The slides support the speakers. They show only large numbers, one example per topic and the two scheduling visuals. The speakers give the explanations.

Out of scope (presented earlier, no slides): Stakeholders, KPIs, PRD, scope, business model. **The Gantt Chart is not shown.**

## 2. Slides, presenters and timing

| # | Presenter · time | Slide title | What is on the slide | Values (source) |
|---|---|---|---|---|
| 1 | P1 · 0:10 | Study Planner — Project Planning | Product name, "Project Planning", course name, Presenter 1–4 placeholders | — |
| 2 | P1 · 1:20 | From requirements to measurable tests | Two stat cards (12 FRs with 8 Must / 3 Should / 1 Could; 15 tests with 11 mandatory MVP tests) + example FR-04 → AT-06 / AT-07 | `01_FRD.xlsx`, `02_Acceptance_Matrix.xlsx` |
| 3 | P2 · 1:30 | From work packages to a realistic plan | 18 work packages · 66 tasks · 158 SP; B-06 Academic Import (21 SP, 6 tasks) → Backend / Frontend / Integration / QA; constraints (time, budget, team availability); resources (4 members, dev tools, cloud); "planning assumptions" note | `03_Backlog_Detailed.xlsx`, `04_Constraints_and_Resources.xlsx` |
| 4 | P3 · 1:30 | Eight weeks: MVP first, then the final product | Product Roadmap image, full width (single 8-week axis, MVP end of Week 5, final delivery end of Week 8, pilot and improvements stage) | `Study_Planner_Roadmap.png` (from Gantt baseline v2 phases and milestones M1–M7) |
| 5 | P4 · 1:30 | What can run together, what must wait | Baseline v2 Dependency Map, full width; zoom of the MVP gate (T10 → BUF2 MVP buffer → T11); three short tiles: Parallel, Critical path, Optional | `Study_Planner_Dependency_Map.png` |

Total: **6:00**. Each presenter speaks about 160–175 words (about 670 in total) at a calm pace. No conclusion or Q&A slide: Presenter 4 concludes orally on slide 5.

## 3. Design

- The existing theme is kept: navy title slide, white content slides, Cambria headings, Calibri body, and the phase colours of the Gantt/Dependency Map (blue design, green MVP, orange testing, purple post-MVP, teal closure, red critical/deadline).
- Large type (titles 32 pt, numbers 44–66 pt, body 15–22 pt); no full tables; one example per topic.
- Each content slide has a "PRESENTER n · time" chip at the top right. The script is in the speaker notes.

## 4. Product Roadmap redesign

The old roadmap had four parallel phase rows, which made it look like a simplified Gantt Chart. The new roadmap is a **single horizontal timeline**:

- Two release bands: MVP release (Weeks 1–5) and final release (Weeks 6–8).
- One bar divided into stages: Design & Foundation (W1–2), Build & Test MVP (W3–4), MVP buffer (W5), Pilot & Improvements (W6–7), Final testing (W8).
- Milestone diamonds M1–M7. **M4 MVP delivered (end of W5)** and **M7 final delivery (end of W8)** are shown as red callouts.
- No task bars, dependencies, story points or owners. A footnote says that phases overlap in the detailed plan and that each stage shows its main focus.

## 5. Dependency example used

T10 MVP Integration & Acceptance Testing → BUF2 MVP Buffer (1 week) → T11 MVP Delivery (Dependencies sheet D26, D27, D29). This one example shows a dependency, the critical path and a buffer. For parallel work, the example is Week 1: T02 design, T03 infrastructure and T07 academic import (Dependency Map sheet, "Parallel streams"). The optional Should features are T14–T16.

## 6. Files

| Deliverable | Produced by |
|---|---|
| `Study_Planner_Roadmap.svg` / `.png` | `_presentation_generation/make_roadmap.py` |
| `study-planner-lesson-5.pptx` | `_presentation_generation/build_deck.js` (notes read from the script) |
| `study-planner-lesson-5.pdf` | LibreOffice export of the .pptx |
| `Presenter_1_HE.md` … `Presenter_4_HE.md` (+ `.pdf`) | `_presentation_generation/make_presenter_guides.py` |
| `Study_Planner_Presentation_Plan.md`, `Study_Planner_Presentation_Script.md` | written by hand |

No planning document (FRD, Acceptance Matrix, Backlog, Constraints & Resources, Gantt Chart, Dependency Map) was changed.
