#!/usr/bin/env bash
# Rebuild every presentation deliverable in Lesson5 (6-minute, 5-slide version).
# Requirements: python3 + Pillow, google-chrome (roadmap PNG), node + pptxgenjs
# (run `npm install` in this folder once), LibreOffice (soffice) for the PDF export.
set -euo pipefail
cd "$(dirname "$0")"
python3 ../_planning_generation/build_planning.py   # planning files + planning_summary.json (read by every step below)
python3 make_roadmap.py ..              # Study_Planner_Roadmap.svg / .png + assets/roadmap_slide.png
python3 prepare_assets.py               # Dependency Map (full + slide view + MVP-gate example) -> assets/
node build_deck.js                      # study-planner-lesson-5.pptx (notes read from the script .md)
soffice --headless --convert-to pdf --outdir .. ../study-planner-lesson-5.pptx   # study-planner-lesson-5.pdf
python3 make_presenter_guides.py        # Presenter_1_HE.md/.pdf ... Presenter_4_HE.md/.pdf
echo "All deliverables rebuilt."
