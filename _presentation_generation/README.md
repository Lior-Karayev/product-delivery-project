# Presentation generation scripts (6-minute, 5-slide version)

These scripts rebuild the Study Planner presentation deliverables in `Lesson5/`.

- Every number comes from `../_planning_generation/planning_summary.json` (planning baseline v3), which `build_planning.py` generates.
- Nothing is typed into the slides by hand.
- Archives:
  - `../_previous_presentation_6min_v2/`: previous 6-minute version, baseline v2, with its scripts.
  - `../_previous_presentation_10min/`: 10-minute version.

| Script | Produces | Notes |
|---|---|---|
| `make_roadmap.py` | `Study_Planner_Roadmap.svg`, `Study_Planner_Roadmap.png`, `assets/roadmap_slide.png` | Single-axis 8-week roadmap. Stages, milestones M1–M7 and buffers come from the computed schedule. Weeks only, no calendar dates. PNG rendered with headless Chrome |
| `prepare_assets.py` | `assets/depmap_full.png`, `assets/depmap_zoom_mvp.png` | Wrapper around `../_planning_generation/make_dependency_map.py` (compact slide view + MVP-gate example). The Gantt Chart is not used |
| `build_deck.js` | `study-planner-lesson-5.pptx` | pptxgenjs, 16:9, 5 slides. Speaker notes come from `Study_Planner_Presentation_Script.md` (the `>` lines and `**Transition:**` lines under each `#### Slide N`) |
| `apply_theme.js` | (post-processing) | Writes the theme colours into the .pptx |
| `make_presenter_guides.py` | `Presenter_1_HE.md` … `Presenter_4_HE.md` and matching `.pdf` files | Short Hebrew guide + the presenter's English text copied from the script. PDFs printed with headless Chrome |
| `build_all.sh` | Planning files, everything above, `study-planner-lesson-5.pdf` | One-command rebuild |

## Setup

```bash
cd _presentation_generation
npm install          # installs pptxgenjs (see package.json)
./build_all.sh
```

If you change the speaking text, edit **only** `Study_Planner_Presentation_Script.md`, then run `./build_all.sh` again.

If you change scope or estimates, edit `../_planning_generation/baseline.py`. The spoken numbers in the script and in the Hebrew guides are written by hand, so check them against `planning_summary.json`.
