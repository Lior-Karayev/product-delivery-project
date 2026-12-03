#!/usr/bin/env bash
# Rebuild every presentation deliverable in Lesson5 from the current planning files.
# Requirements: python3 + Pillow, poppler (pdftoppm), google-chrome, node + pptxgenjs
# (run `npm install` in this folder once), LibreOffice (soffice) for the PDF export.
set -euo pipefail
cd "$(dirname "$0")"
python3 make_roadmap.py ..              # Study_Planner_Roadmap.svg / .png
python3 prepare_assets.py               # slide crops of Roadmap, Gantt PDF p.1, Dependency Map -> assets/
node build_deck.js                      # Study_Planner_Presentation.pptx (notes read from the script .md)
soffice --headless --convert-to pdf --outdir .. ../Study_Planner_Presentation.pptx   # Study_Planner_Presentation.pdf
python3 make_presenter_guides.py        # Presenter_1_HE.md ... Presenter_4_HE.md
echo "All deliverables rebuilt."
