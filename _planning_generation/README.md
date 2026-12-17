# Planning generation (baseline v3)

> Baseline v4 (one expanded MVP) has its own generators in [`v4/`](v4/README.md). The files below stay as they are for baseline v3.

All current planning documents are generated from one data file, so they cannot disagree with each other.

| File | Role |
|---|---|
| `baseline.py` | **Single source of truth.** It holds:<ul><li>Course facts and capacity</li><li>KPIs and pilot targets (from the PRD)</li><li>FRD (22 FRs under PRD FR-01–FR-07), NFRs and acceptance tests AT-01–AT-25</li><li>Work packages B-01–B-18 and the 67 child tasks (SP, owner, predecessors, tests)</li><li>Constraints, resources, assumptions A-01–A-16 and decisions DEC-01–DEC-20</li></ul> |
| `schedule.py` | Resource-levelled list scheduling: one task at a time per member, 15 h/week, 2.0 h/SP. Computes float, the critical chain, work-package windows (half-week slots), milestones M1–M7, buffers and weekly load |
| `build_planning.py` | Writes the files listed below and `planning_summary.json` (read by the roadmap, the deck and the map) |
| `make_dependency_map.py` | Writes `Study_Planner_Dependency_Map.svg/.png` (full view) and the slide assets `../_presentation_generation/assets/depmap_full.png` (compact) and `depmap_zoom_mvp.png` (MVP-gate example) |

`build_planning.py` writes:

- `01_FRD.xlsx`
- `02_Acceptance_Matrix.xlsx`
- `03_Backlog_Detailed.xlsx`
- `03_Backlog.xlsx`
- `04_Constraints_and_Resources.xlsx`
- `Study_Planner_Gantt_Chart.xlsx` (Gantt, register, schedule, milestones, dependencies, resources, traceability, validation, sensitivity, change log) and its `.pdf`

The PRD (`../KPIS & PRD.docx`) is the product baseline and is not generated or edited.

## Run

```bash
python3 build_planning.py        # needs openpyxl; PDF export needs LibreOffice (soffice)
python3 make_dependency_map.py   # needs google-chrome (headless) for SVG -> PNG
python3 schedule.py              # optional: prints milestones, member load and a quick sensitivity table
```

Or rebuild everything, presentation included, with `../_presentation_generation/build_all.sh`.

## Changing the plan

1. Edit `baseline.py`, for example an owner, SP, a predecessor, `HOURS_PER_SP` or the MoSCoW of a requirement.
2. Run `build_all.sh`.
3. Read the *Validation* sheet of the Gantt workbook. Every check must be PASS. A WARNING must be understood and recorded as a decision.
4. Update the hand-written texts if the numbers changed: the script, the Hebrew guides and `DOCUMENTATION_AUDIT.md`.
