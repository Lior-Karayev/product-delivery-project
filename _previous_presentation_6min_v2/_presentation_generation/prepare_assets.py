#!/usr/bin/env python3
"""Prepare slide-ready crops of the EXISTING Dependency Map (baseline v2).

The source file is read only; crops are written to ./assets/.
  - depmap_full.png     : Dependency Map without its title lines (phases + legend kept)
  - depmap_zoom_mvp.png : zoom on the MVP gate (T10 -> BUF2 MVP buffer -> T11 MVP delivery)
The Gantt Chart is intentionally NOT used in the 6-minute presentation.
The roadmap slide image (assets/roadmap_slide.png) is written by make_roadmap.py.
Usage: python3 prepare_assets.py
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
ASSETS = os.path.join(HERE, "assets")
os.makedirs(ASSETS, exist_ok=True)

d = Image.open(os.path.join(SRC, "Study_Planner_Dependency_Map.png")).convert("RGB")
s = d.width / 2576.0                   # crop boxes measured on a 2576-px preview
d.crop((0, int(72 * s), d.width, int(612 * s))).save(os.path.join(ASSETS, "depmap_full.png"))
d.crop((int(1100 * s), int(262 * s), int(1560 * s), int(372 * s))).save(
    os.path.join(ASSETS, "depmap_zoom_mvp.png"))
print("dependency-map crops written to", ASSETS)
