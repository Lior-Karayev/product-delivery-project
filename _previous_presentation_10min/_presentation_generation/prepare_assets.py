#!/usr/bin/env python3
"""Prepare slide-ready crops of the EXISTING Gantt Chart and Dependency Map.

The source files are read only; crops are written to ./assets/.
  - gantt_crop.png  : page 1 of Study_Planner_Gantt_Chart.pdf (task grid incl. header,
                      without the page title / KPI strip / milestone table / legend)
  - depmap_full.png : Dependency Map without its title lines (phases + legend kept)
  - depmap_zoom_mvp.png : zoom on the MVP gate (T10 -> BUF2 -> T11)
Usage: python3 prepare_assets.py
"""
import os
import subprocess
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
ASSETS = os.path.join(HERE, "assets")
os.makedirs(ASSETS, exist_ok=True)

# ---- Gantt: render page 1 at 300 dpi ----
DPI = 300
base = os.path.join(ASSETS, "gantt_p1")
subprocess.run(["pdftoppm", "-png", "-r", str(DPI), "-f", "1", "-l", "1", "-singlefile",
                os.path.join(SRC, "Study_Planner_Gantt_Chart.pdf"), base], check=True)
g = Image.open(base + ".png").convert("RGB")
k = DPI / 80.0                         # crop box measured on an 80-dpi preview
box = (30, 98, 750, 427)               # header row .. T19 row, columns ID .. Wk 10
g.crop(tuple(int(v * k) for v in box)).save(os.path.join(ASSETS, "gantt_crop.png"))
os.remove(base + ".png")

# ---- Dependency Map ----
d = Image.open(os.path.join(SRC, "Study_Planner_Dependency_Map.png")).convert("RGB")
s = d.width / 2576.0                   # crop boxes measured on a 2576-px preview
d.crop((0, int(72 * s), d.width, int(612 * s))).save(os.path.join(ASSETS, "depmap_full.png"))
d.crop((int(1100 * s), int(262 * s), int(1560 * s), int(372 * s))).save(
    os.path.join(ASSETS, "depmap_zoom_mvp.png"))
print("assets written to", ASSETS)

# ---- Roadmap: slide variant without its own title block (slide carries the title) ----
r = Image.open(os.path.join(SRC, "Study_Planner_Roadmap.png")).convert("RGB")
rs = r.width / 1920.0
r.crop((0, int(112 * rs), r.width, r.height)).save(os.path.join(ASSETS, "roadmap_slide.png"))
print("roadmap slide crop written")
