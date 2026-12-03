#!/usr/bin/env python3
"""Generate the Study Planner Product Roadmap (SVG + high-resolution PNG).

A genuine single-axis roadmap: ONE horizontal 8-week timeline, high-level stages
and major milestones only (no parallel task bars, dependencies, SP or owners).

Source of every value: ../_planning_generation/planning_summary.json (baseline v3,
generated schedule: milestones M1-M7, MVP release, buffers). Weeks only - no calendar
dates until the course start date is known (DEC-14). Because work packages overlap,
each stage on the axis shows the MAIN focus of that period.

Outputs
  ../Study_Planner_Roadmap.svg / .png   standalone version (with title)
  ./assets/roadmap_slide.png            slide version (no title; the slide carries it)
Usage:  python3 make_roadmap.py  [output_dir]
PNG rendering uses headless Google Chrome (3x device scale).
"""
import os
import subprocess
import sys
import json
import math
import tempfile

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)
ASSETS = os.path.join(HERE, "assets")

# ---- palette (same as the Gantt Chart / Dependency Map / deck theme) ----
NAVY, INK, MUTED = "#1F3864", "#1F2A3C", "#5B6473"
BLUE, GREEN, ORANGE = "#4E8AC8", "#5FA052", "#E08A3C"
PURPLE, TEAL, GOLD = "#8C74C0", "#2E9C9C", "#F5C342"
RED, BUF = "#C00000", "#FBE5D6"

W = 1600
BODY_H = 640                       # slide version height
TITLE_H = 110                      # extra height of the standalone version
X0, X1 = 40, 1480                  # 8-week axis
WK = (X1 - X0) / 8.0
FONT = "Arial, Helvetica, 'Liberation Sans', sans-serif"


def x(week):                       # week position 0..8 (end of week n = n)
    return X0 + week * WK


SUM = json.load(open(os.path.join(os.path.dirname(HERE), "_planning_generation", "planning_summary.json"), encoding="utf-8"))
KD = SUM["key_dates"]


def half(v):                       # round up to the next half-week
    return math.ceil(v * 2 - 1e-6) / 2


S1 = half(SUM["wps"]["B-01"]["finish"])
S2 = half(KD["M3"])
# stages on the single axis: (from week, to week, colour, title, subtitle, hatched?)
STAGES = [
    (0, S1, BLUE, "Design", "UX/UI · setup", False),
    (S1, S2, GREEN, "Build MVP features", "accounts · courses & sections · import · dashboard · analytics", False),
    (S2, KD["M4"], ORANGE, "MVP", "acceptance", False),
    (KD["M4"], KD["M6"], PURPLE, "Pilot & Improvements", "pilot · KPI report · fixes · Should", False),
    (KD["M6"], KD["M7"], TEAL, "Final", "tests", False),
]
BUFFERS = [(KD["M4"], 5, "MVP buffer"), (KD["M7"], 8, "project buffer")]
# minor milestones (id, line 1, line 2, week, label row)
MINOR = [("M1", "Design", "approved", KD["M1"], "middle"), ("M2", "Access", "ready", KD["M2"], "end"),
         ("M3", "MVP features", "complete", KD["M3"], "start"), ("M5", "Pilot", "completed", KD["M5"], "middle"),
         ("M6", "Improvements", "done", KD["M6"], "middle")]
# major milestones (id, label, planned week, deadline week)
MAJOR = [("M4", "MVP RELEASED", KD["M4"], 5), ("M7", "FINAL DELIVERY", KD["M7"], 8)]


def t(xx, yy, s, size=22, fill=INK, weight="normal", anchor="middle", extra=""):
    return (f'<text x="{xx:.1f}" y="{yy:.1f}" font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}" text-anchor="{anchor}" {extra}>{s}</text>')


def diamond(cx, cy, r, fill, stroke, sw):
    return (f'<polygon points="{cx:.1f},{cy - r} {cx + r:.1f},{cy} {cx:.1f},{cy + r} {cx - r:.1f},{cy}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def body():
    o = []
    # release bands
    o.append(f'<rect x="{x(0)}" y="10" width="{x(5) - x(0) - 3}" height="52" rx="8" fill="{GREEN}"/>')
    o.append(t((x(0) + x(5)) / 2, 45, "MVP RELEASE  ·  Weeks 1–5", 26, "#FFFFFF", "bold"))
    o.append(f'<rect x="{x(5) + 3}" y="10" width="{x(8) - x(5) - 3}" height="52" rx="8" fill="{PURPLE}"/>')
    o.append(t((x(5) + x(8)) / 2, 45, "FINAL RELEASE  ·  Weeks 6–8", 26, "#FFFFFF", "bold"))
    # week labels
    for i in range(8):
        o.append(t(x(i) + WK / 2, 100, f"Week {i + 1}", 26, NAVY, "bold"))
    # the single timeline: stage segments on one bar + arrow head
    by, bh = 150, 180
    o.append(f'<polygon points="{x(8)},{by - 14} {x(8) + 60},{by + bh / 2} {x(8)},{by + bh + 14}" fill="{NAVY}"/>')
    for a, b, col, title, sub, hatched in STAGES:
        x0, x1 = x(a) + 2, x(b) - 2
        o.append(f'<rect x="{x0}" y="{by}" width="{x1 - x0}" height="{bh}" fill="{col}"/>')
        vx0 = max([x0] + [x(bb) + 4 for aa, bb, _ in BUFFERS if aa <= a + 1e-6 < bb])   # skip a buffer overlay
        cx = (vx0 + x1) / 2
        if x1 - vx0 < 170:
            o.append(t(cx, by + 80, title, 26, "#FFFFFF", "bold"))
            o.append(t(cx, by + 112, sub, 24, "#FFFFFF", "bold"))
        else:
            o.append(t(cx, by + 80, title, 30 if x1 - vx0 > 380 else 26, "#FFFFFF", "bold"))
            o.append(t(cx, by + 118, sub, 19 if len(sub) > 40 else 22, "#FFFFFF"))
    for a, b, lab in BUFFERS:      # buffers: hatched, from planned release to the deadline
        if b - a > 0.02:
            o.append(f'<rect x="{x(a)}" y="{by}" width="{x(b) - x(a)}" height="{bh}" fill="url(#hatch)" '
                     f'stroke="{ORANGE}" stroke-width="3" stroke-dasharray="9 6"/>')
            o.append(t(x(b) - 6, by - 10, f"{lab} {b - a:.1f} wk", 19, "#A0521A", "bold", "end"))
    # deadlines (red dashed) at end of W5 and W8
    for wk in (5, 8):
        o.append(f'<line x1="{x(wk)}" y1="{by - 10}" x2="{x(wk)}" y2="470" stroke="{RED}" '
                 f'stroke-width="3.5" stroke-dasharray="11 7"/>')
    # minor milestones: diamond on the bar edge + label below (two label rows to avoid overlap)
    my = by + bh
    for mid, l1, l2, wk, anchor in MINOR:
        cx = x(wk)
        o.append(diamond(cx, my, 17, GOLD, "#B8860B", 3))
        lx = cx + (8 if anchor == "start" else -8 if anchor == "end" else 0)
        o.append(t(lx, my + 52, mid, 22, NAVY, "bold", anchor))
        o.append(t(lx, my + 80, l1, 21, INK, anchor=anchor))
        o.append(t(lx, my + 106, l2, 21, INK, anchor=anchor))
    # major milestones: big diamond + red callout
    for mid, lab, wk, due in MAJOR:
        cx = x(wk)
        o.append(diamond(cx, my, 28, GOLD, RED, 5))
        bw = 400
        bx = min(cx - bw / 2, W - 12 - bw)
        o.append(f'<rect x="{bx}" y="470" width="{bw}" height="92" rx="12" fill="{RED}"/>')
        o.append(t(bx + bw / 2, 508, f"{mid} · {lab}", 24, "#FFFFFF", "bold"))
        o.append(t(bx + bw / 2, 543, f"planned week {wk:.1f} · due end of Week {due}", 20, "#FFFFFF"))
    o.append(t(X0, 615, "Work packages overlap in the detailed plan (building starts in Week 1); each stage shows the main "
               "focus of that period. Weeks only, no calendar dates. Planning estimates, not measured results.", 18, MUTED, anchor="start"))
    return "\n".join(o)


DEFS = f'''<defs>
  <pattern id="hatch" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <rect width="14" height="14" fill="{BUF}"/>
    <line x1="0" y1="0" x2="0" y2="14" stroke="{ORANGE}" stroke-width="3" stroke-opacity="0.5"/>
  </pattern>
</defs>'''


def build_svg(with_title):
    h = BODY_H + (TITLE_H if with_title else 0)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" '
         f'font-family="{FONT}">', DEFS, f'<rect width="{W}" height="{h}" fill="#FFFFFF"/>']
    if with_title:
        o.append(t(X0, 56, "Study Planner — Product Roadmap", 40, NAVY, "bold", "start"))
        o.append(t(X0, 92, "8-week plan · baseline v3 · high-level stages and major milestones only "
                   "(task detail lives in the Gantt Chart and Dependency Map)", 20, MUTED, anchor="start"))
        o.append(f'<g transform="translate(0,{TITLE_H})">')
    o.append(body())
    if with_title:
        o.append("</g>")
    o.append("</svg>")
    return "\n".join(o), h


def render_png(svg_text, h, png_path, scale=3):
    html = ('<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;padding:0;'
            'background:#fff;overflow:hidden}svg{display:block}</style></head><body>' + svg_text + '</body></html>')
    with tempfile.TemporaryDirectory() as td:
        hp = os.path.join(td, "r.html")
        with open(hp, "w", encoding="utf-8") as f:
            f.write(html)
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--hide-scrollbars", f"--force-device-scale-factor={scale}",
                        f"--window-size={W},{h}", f"--screenshot={png_path}", f"file://{hp}"],
                       check=True, capture_output=True)
    # re-save without Chrome's colour-profile/gamma chunks (avoids a grey cast in PowerPoint/LibreOffice)
    Image.open(png_path).convert("RGB").save(png_path, optimize=True)


if __name__ == "__main__":
    os.makedirs(ASSETS, exist_ok=True)
    svg, h = build_svg(True)
    svg_path = os.path.join(OUT, "Study_Planner_Roadmap.svg")
    png_path = os.path.abspath(os.path.join(OUT, "Study_Planner_Roadmap.png"))
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg)
    render_png(svg, h, png_path)
    slide_svg, sh = build_svg(False)
    render_png(slide_svg, sh, os.path.join(ASSETS, "roadmap_slide.png"))
    print("wrote", svg_path, png_path, "and assets/roadmap_slide.png")
