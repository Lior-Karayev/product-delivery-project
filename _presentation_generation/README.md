# Presentation generation scripts (6-minute, 5-slide version)

Scripts that rebuild the Study Planner presentation deliverables in `Lesson5/`.
They only **read** the planning files (FRD, Acceptance Matrix, Detailed Backlog,
Constraints & Resources, Gantt baseline v2 values, Dependency Map). None of those files is changed.
The previous 10-minute version (deliverables + scripts) is in `../_previous_presentation_10min/`.

| Script | Produces | Notes |
|---|---|---|
| `make_roadmap.py` | `Study_Planner_Roadmap.svg`, `Study_Planner_Roadmap.png`, `assets/roadmap_slide.png` | Single-axis 8-week roadmap: stages + milestones M1–M7 from Gantt baseline v2; PNG rendered with headless Chrome at 3× |
| `prepare_assets.py` | `assets/depmap_full.png`, `assets/depmap_zoom_mvp.png` | Crops of the existing Dependency Map (full view + MVP-gate zoom). The Gantt Chart is not used |
| `build_deck.js` | `study-planner-lesson-5.pptx` | pptxgenjs, 16:9, 5 slides; speaker notes come from `Study_Planner_Presentation_Script.md` (`>` lines and `**Transition:**` lines under each `#### Slide N`) |
| `apply_theme.js` | (post-processing) | Writes the theme colours into the .pptx |
| `make_presenter_guides.py` | `Presenter_1_HE.md` … `Presenter_4_HE.md` and matching `.pdf` files | Short Hebrew guide + the presenter's English text copied from the script; PDFs printed with headless Chrome (A4, right-to-left Hebrew) |
| `build_all.sh` | everything above + `study-planner-lesson-5.pdf` | One-command rebuild |

## Setup

```bash
cd _presentation_generation
npm install          # installs pptxgenjs (see package.json)
./build_all.sh
```

If you change the speaking text, edit **only** `Study_Planner_Presentation_Script.md`. Then run
`node build_deck.js` and `python3 make_presenter_guides.py` again so the notes and guides follow.
