# Presentation generation scripts

Scripts that reproduce the Study Planner presentation deliverables in `Lesson5/`.
They only **read** the planning files (FRD, Acceptance Matrix, Detailed Backlog,
Constraints & Resources, Gantt Chart, Dependency Map); none of those files is modified.

| Script | Produces | Notes |
|---|---|---|
| `make_roadmap.py` | `Study_Planner_Roadmap.svg`, `Study_Planner_Roadmap.png` (5760 × 2520) | Phase windows and milestones from Gantt baseline v2; PNG rendered with headless Chrome at 3× |
| `prepare_assets.py` | `assets/*.png` | Slide crops: roadmap without title, Gantt PDF page 1 grid, Dependency Map full view + MVP-gate zoom |
| `build_deck.js` | `Study_Planner_Presentation.pptx` | pptxgenjs, 16:9, theme + layouts; speaker notes are parsed from `Study_Planner_Presentation_Script.md` (lines starting with `>` under each `#### Slide N` heading) |
| `apply_theme.js` | (post-processing) | Writes the theme colours into the .pptx after `build_deck.js` writes it |
| `make_presenter_guides.py` | `Presenter_1_HE.md` … `Presenter_4_HE.md` | Hebrew guide + the presenter's English text copied from the script |
| `build_all.sh` | everything above + `Study_Planner_Presentation.pdf` | One-command rebuild |

## Setup

```bash
cd _presentation_generation
npm install          # installs pptxgenjs (see package.json)
./build_all.sh
```

If you edit the speaking text, edit **only** `Study_Planner_Presentation_Script.md`, then rerun
`node build_deck.js` and `python3 make_presenter_guides.py` so the notes and guides follow.

`Study_Planner_Presentation_Plan.md` and `Study_Planner_Presentation_Script.md` are written by hand.
