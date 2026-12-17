# Planning Baseline v4

The plan for one expanded MVP. Baseline v3 stays unchanged in the repository root.

**60 project weeks planned, 75 with buffer** · 104 requirements · 102 tests · 44 work packages · 251 tasks · 1,084 SP · 2,168 hours · 15 milestones

| Document | File |
|---|---|
| Management summary | [PLANNING_SUMMARY_v4.md](PLANNING_SUMMARY_v4.md) |
| Executive dependency map | [Study_Planner_Dependency_Map_v4_Executive.png](dependency_maps/Study_Planner_Dependency_Map_v4_Executive.png) |
| Complete technical network | [Study_Planner_Dependency_Map_v4_Technical_Network.svg](dependency_maps/Study_Planner_Dependency_Map_v4_Technical_Network.svg) |
| Gantt chart | [Study_Planner_Gantt_Chart_v4.png](Study_Planner_Gantt_Chart_v4.png) |
| Gantt workbook: schedule, buffers, sensitivity | [Study_Planner_Gantt_Chart_v4.xlsx](Study_Planner_Gantt_Chart_v4.xlsx) |
| Product roadmap | [Study_Planner_Roadmap_v4.png](Study_Planner_Roadmap_v4.png) |
| PRD | [PRD_v4.md](PRD_v4.md) |
| PRD, Word | [PRD_v4.docx](PRD_v4.docx) |
| FRD | [01_FRD_v4.xlsx](01_FRD_v4.xlsx) |
| Acceptance matrix | [02_Acceptance_Matrix_v4.xlsx](02_Acceptance_Matrix_v4.xlsx) |
| Product backlog | [03_Backlog_v4.xlsx](03_Backlog_v4.xlsx) |
| Detailed backlog, WBS, gates, dependencies | [03_Backlog_Detailed_v4.xlsx](03_Backlog_Detailed_v4.xlsx) |
| Constraints, resources, assumptions, decisions | [04_Constraints_and_Resources_v4.xlsx](04_Constraints_and_Resources_v4.xlsx) |
| Milestones | [05_Milestones_v4.xlsx](05_Milestones_v4.xlsx) |
| Risk register | [RISK_REGISTER_v4.md](RISK_REGISTER_v4.md) |
| Validation report | [VALIDATION_REPORT_v4.md](VALIDATION_REPORT_v4.md) |
| Computed plan (data) | [planning_summary.json](planning_summary.json) |

## Dependency maps by area

| Area | Map |
|---|---|
| A Product governance and UX | [PNG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_A.png) · [SVG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_A.svg) · [PDF](dependency_maps/Study_Planner_Dependency_Map_v4_Area_A.pdf) |
| B Core platform | [PNG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_B.png) · [SVG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_B.svg) · [PDF](dependency_maps/Study_Planner_Dependency_Map_v4_Area_B.pdf) |
| C Academic data | [PNG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_C.png) · [SVG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_C.svg) · [PDF](dependency_maps/Study_Planner_Dependency_Map_v4_Area_C.pdf) |
| D AI-powered planning | [PNG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_D.png) · [SVG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_D.svg) · [PDF](dependency_maps/Study_Planner_Dependency_Map_v4_Area_D.pdf) |
| E Personalized learning | [PNG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_E.png) · [SVG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_E.svg) · [PDF](dependency_maps/Study_Planner_Dependency_Map_v4_Area_E.pdf) |
| F Independent learners | [PNG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_F.png) · [SVG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_F.svg) · [PDF](dependency_maps/Study_Planner_Dependency_Map_v4_Area_F.pdf) |
| G Commercial | [PNG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_G.png) · [SVG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_G.svg) · [PDF](dependency_maps/Study_Planner_Dependency_Map_v4_Area_G.pdf) |
| H Institutional | [PNG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_H.png) · [SVG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_H.svg) · [PDF](dependency_maps/Study_Planner_Dependency_Map_v4_Area_H.pdf) |
| I Privacy and security | [PNG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_I.png) · [SVG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_I.svg) · [PDF](dependency_maps/Study_Planner_Dependency_Map_v4_Area_I.pdf) |
| J Integration, pilots and delivery | [PNG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_J.png) · [SVG](dependency_maps/Study_Planner_Dependency_Map_v4_Area_J.svg) · [PDF](dependency_maps/Study_Planner_Dependency_Map_v4_Area_J.pdf) |

## How to read the maps

- **Executive map:** all work packages on the time axis, with milestones, gates, waits and buffer. It shows selected links only and says which.
- **Area maps:** every task and every link inside one area. Links to other areas are listed in the task box.
- **Technical network:** every task, gate, wait and link.
- Red is the critical sequence: the chain that sets the end date with four people. It is longer than the logical critical path, which ignores people. Both are in the Gantt workbook.

Do not edit these files by hand. Change the data in [`_planning_generation/v4/`](../_planning_generation/v4/README.md) and run `bash build_all.sh`.
