#!/usr/bin/env python3
"""Generate the Study Planner Product Roadmap (SVG + high-resolution PNG).

Source of every value: Study_Planner_Gantt_Chart.xlsx, baseline v2
(phase windows, buffers, milestones M1-M7, placeholder start Mon 01-Mar-2027).
Visual language copied from the Gantt Chart / Dependency Map
(navy headers, phase colours, gold diamonds, hatched buffers, red deadlines).

Usage:  python3 make_roadmap.py  [output_dir]
PNG rendering uses headless Google Chrome (3x device scale).
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)

# ---- palette (sampled from Study_Planner_Dependency_Map.png) ----
NAVY, INK, MUTED = "#1F3864", "#1F2A3C", "#5B6473"
BLUE, GREEN, ORANGE = "#4E8AC8", "#5FA052", "#E08A3C"
PURPLE, TEAL, GOLD = "#8C74C0", "#2E9C9C", "#F5C342"
RED, BUF, PANEL, GRID = "#C00000", "#FBE5D6", "#F4F6FA", "#D5DAE3"

W, H = 1920, 840
X0, X1 = 150, 1790                      # timeline extent (8 weeks)
WK = (X1 - X0) / 8.0


def x(week_pos):
    """week_pos in weeks from project start (0 .. 8). Half-week = 0.5."""
    return X0 + week_pos * WK


# half-week slot helpers: W1a = 0.0-0.5, W1b = 0.5-1.0 ...
def start(w, half):
    return (w - 1) + (0.0 if half == "a" else 0.5)


def end(w, half):
    return (w - 1) + (0.5 if half == "a" else 1.0)


WEEK_START = ["1 Mar", "8 Mar", "15 Mar", "22 Mar", "29 Mar", "5 Apr", "12 Apr", "19 Apr"]
WEEK_END = ["Fri 5 Mar", "Fri 12 Mar", "Fri 19 Mar", "Fri 26 Mar", "Fri 2 Apr",
            "Fri 9 Apr", "Fri 16 Apr", "Fri 23 Apr"]

# phases: (label, sub-label, colour, start, end, buffer (start,end,label) or None)
PHASES = [
    ("PHASE 1 · Design & Foundation", "UX/UI design · infrastructure · access",
     BLUE, start(1, "a"), end(2, "b"), None),
    ("PHASE 2 · MVP Build & Release", "core features · academic import · dashboard · MVP acceptance",
     GREEN, start(1, "a"), end(5, "b"), (start(5, "a"), end(5, "b"), "MVP buffer")),
    ("PHASE 3 · Pilot & Improvements", "user pilot · pilot fixes · Should features",
     PURPLE, start(5, "b"), end(7, "b"), None),
    ("PHASE 4 · Final Testing & Closure", "final acceptance · documentation · delivery",
     TEAL, start(6, "b"), end(8, "b"), (start(8, "b"), end(8, "b"), "project buffer")),
]

# milestones (id, label line 1, line 2, week, major?)
MILESTONES = [
    ("M1", "Design baseline", "approved", 1, False),
    ("M2", "Infrastructure &", "access ready", 2, False),
    ("M3", "MVP features", "complete", 4, False),
    ("M4", "MVP DELIVERED", "", 5, True),
    ("M5", "User pilot", "completed", 6, False),
    ("M6", "Improvements", "completed", 7, False),
    ("M7", "FINAL DELIVERY", "", 8, True),
]

FONT = "Arial, Helvetica, 'Liberation Sans', sans-serif"


def t(xx, yy, s, size=16, fill=INK, weight="normal", anchor="start", style=""):
    return (f'<text x="{xx:.1f}" y="{yy:.1f}" font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}" text-anchor="{anchor}" {style}>{s}</text>')


def diamond(cx, cy, r, fill, stroke, sw):
    return (f'<polygon points="{cx},{cy - r} {cx + r},{cy} {cx},{cy + r} {cx - r},{cy}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def build_svg():
    o = []
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
             f'viewBox="0 0 {W} {H}" font-family="{FONT}">')
    o.append(f'''<defs>
  <pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <rect width="10" height="10" fill="{BUF}"/>
    <line x1="0" y1="0" x2="0" y2="10" stroke="{ORANGE}" stroke-width="2" stroke-opacity="0.55"/>
  </pattern>
  <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
    <path d="M0,0 L10,5 L0,10 z" fill="{NAVY}"/>
  </marker>
</defs>''')
    o.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>')

    # ---- title block ----
    o.append(t(60, 62, "Study Planner — Product Roadmap · baseline v2", 38, NAVY, "bold"))
    o.append(t(60, 96, "High-level view of the 8-week Gantt baseline v2 · phases and major milestones only · "
               "task-level detail lives in the Gantt Chart and Dependency Map", 17, MUTED))
    # proposed-baseline badge
    o.append(f'<rect x="{W - 400}" y="30" width="340" height="44" rx="22" fill="#FFFFFF" '
             f'stroke="{ORANGE}" stroke-width="2.5"/>')
    o.append(t(W - 230, 59, "PROPOSED BASELINE", 19, ORANGE, "bold", "middle", 'letter-spacing="1.5"'))
    o.append(t(W - 230, 96, "planning estimate · not a delivery commitment", 15, MUTED, "normal", "middle"))

    # ---- release zones header (as in the Gantt header) ----
    zy, zh = 128, 34
    o.append(f'<rect x="{x(0)}" y="{zy}" width="{x(5) - x(0)}" height="{zh}" fill="{GREEN}"/>')
    o.append(t((x(0) + x(5)) / 2, zy + 23, "MVP PHASE  ·  Weeks 1–5  ·  MVP due end of Week 5", 17,
               "#FFFFFF", "bold", "middle"))
    o.append(f'<rect x="{x(5)}" y="{zy}" width="{x(8) - x(5)}" height="{zh}" fill="{PURPLE}"/>')
    o.append(t((x(5) + x(8)) / 2, zy + 23, "POST-MVP  ·  Weeks 6–8", 17, "#FFFFFF", "bold", "middle"))

    # ---- week header ----
    wy, wh = zy + zh, 52
    for i in range(8):
        o.append(f'<rect x="{x(i)}" y="{wy}" width="{WK}" height="{wh}" fill="{NAVY}" '
                 f'stroke="#FFFFFF" stroke-width="1.5"/>')
        o.append(t(x(i) + WK / 2, wy + 24, f"Week {i + 1}", 18, "#FFFFFF", "bold", "middle"))
        o.append(t(x(i) + WK / 2, wy + 44, f"from Mon {WEEK_START[i]}", 13, "#C9D3E6", "normal", "middle"))

    # ---- lanes panel ----
    ly0 = wy + wh + 14
    lane_h, lane_gap = 74, 12
    ly1 = ly0 + 4 * lane_h + 3 * lane_gap + 14
    o.append(f'<rect x="{x(0)}" y="{ly0 - 8}" width="{x(8) - x(0)}" height="{ly1 - ly0 + 8}" fill="{PANEL}"/>')
    for i in range(1, 8):
        o.append(f'<line x1="{x(i)}" y1="{ly0 - 8}" x2="{x(i)}" y2="{ly1}" stroke="{GRID}" stroke-width="1.2"/>')

    # ---- deadline lines (red dashed, as in the Gantt) ----
    for wk, lab in ((5, "MVP deadline"), (8, "Final deadline")):
        o.append(f'<line x1="{x(wk)}" y1="{zy}" x2="{x(wk)}" y2="{ly1 + 56}" stroke="{RED}" '
                 f'stroke-width="2.5" stroke-dasharray="9 6"/>')

    for k, (lab, sub, col, s, e, buf) in enumerate(PHASES):
        y = ly0 + k * (lane_h + lane_gap)
        o.append(t(x(0) - 18, y + lane_h / 2 + 7, f"P{k + 1}", 22, col, "bold", "end"))
        bar_end = buf[0] if buf else e
        o.append(f'<rect x="{x(s)}" y="{y}" width="{x(bar_end) - x(s)}" height="{lane_h}" rx="8" fill="{col}"/>')
        if buf:
            bx0, bx1 = x(buf[0]), x(buf[1])
            o.append(f'<rect x="{bx0 + 3}" y="{y}" width="{bx1 - bx0 - 3}" height="{lane_h}" rx="8" '
                     f'fill="url(#hatch)" stroke="{ORANGE}" stroke-width="2" stroke-dasharray="6 4"/>')
            o.append(t((bx0 + bx1) / 2 + 1, y + lane_h / 2 + 6, buf[2] if buf[2] == "MVP buffer" else "buffer", 15,
                       "#A0521A", "bold", "middle"))
        o.append(t(x(s) + 16, y + 31, lab, 20, "#FFFFFF", "bold"))
        o.append(t(x(s) + 16, y + 56, sub, 15, "#FFFFFF", "normal", style='fill-opacity="0.95"'))

    # ---- main timeline axis ----
    ay = ly1 + 56
    o.append(f'<line x1="{x(0) - 10}" y1="{ay}" x2="{x(8) + 34}" y2="{ay}" stroke="{NAVY}" '
             f'stroke-width="6" marker-end="url(#arrow)"/>')
    o.append(t(x(0) - 18, ay + 7, "Start", 17, NAVY, "bold", "end"))
    for i in (0,):
        o.append(f'<line x1="{x(i)}" y1="{ay - 12}" x2="{x(i)}" y2="{ay + 12}" stroke="{NAVY}" stroke-width="3"/>')

    for mid, l1, l2, wk, major in MILESTONES:
        cx = x(wk)
        if major:
            o.append(diamond(cx, ay, 26, GOLD, RED, 4))
            o.append(f'<rect x="{cx - 104}" y="{ay + 40}" width="208" height="66" rx="10" fill="{RED}"/>')
            o.append(t(cx, ay + 66, f"{mid} · {l1}", 18, "#FFFFFF", "bold", "middle"))
            o.append(t(cx, ay + 92, f"end of Week {wk} · {WEEK_END[wk - 1]}", 14, "#FFFFFF", "normal", "middle"))
        else:
            o.append(diamond(cx, ay, 17, GOLD, "#B8860B", 2.5))
            o.append(t(cx, ay + 50, mid, 17, NAVY, "bold", "middle"))
            o.append(t(cx, ay + 72, l1, 16, INK, "normal", "middle"))
            o.append(t(cx, ay + 92, l2, 16, INK, "normal", "middle"))
            o.append(t(cx, ay + 114, WEEK_END[wk - 1], 13, MUTED, "normal", "middle"))

    # ---- legend + footnote ----
    gy = H - 50
    items = [("rect", BLUE, "Design & foundation"), ("rect", GREEN, "MVP build"),
             ("rect", PURPLE, "Pilot & improvements"), ("rect", TEAL, "Final testing & closure"),
             ("buf", None, "Time buffer (reserve, no planned work)"), ("dia", None, "Milestone (end of week)"),
             ("line", None, "Deadline")]
    gx = 60
    for kind, col, lab in items:
        if kind == "rect":
            o.append(f'<rect x="{gx}" y="{gy - 13}" width="30" height="16" rx="3" fill="{col}"/>')
        elif kind == "buf":
            o.append(f'<rect x="{gx}" y="{gy - 13}" width="30" height="16" rx="3" fill="url(#hatch)" '
                     f'stroke="{ORANGE}" stroke-width="1.5" stroke-dasharray="4 3"/>')
        elif kind == "dia":
            o.append(diamond(gx + 15, gy - 5, 10, GOLD, "#B8860B", 2))
        else:
            o.append(f'<line x1="{gx}" y1="{gy - 5}" x2="{gx + 30}" y2="{gy - 5}" stroke="{RED}" '
                     f'stroke-width="2.5" stroke-dasharray="7 4"/>')
        o.append(t(gx + 40, gy, lab, 15, INK))
        gx += 40 + len(lab) * 8.1 + 34
    o.append(t(60, H - 18, "Source: Study_Planner_Gantt_Chart.xlsx (baseline v2). Dates use the placeholder start "
               "Mon 01-Mar-2027. Durations are planning estimates based on stated assumptions, not measured results.",
               14, MUTED))
    o.append("</svg>")
    return "\n".join(o)


def render_png(svg_text, png_path, scale=3):
    html = ('<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;padding:0;'
            'background:#fff;overflow:hidden}svg{display:block}</style></head><body>' + svg_text + '</body></html>')
    with tempfile.TemporaryDirectory() as td:
        hp = os.path.join(td, "r.html")
        with open(hp, "w") as f:
            f.write(html)
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--hide-scrollbars", f"--force-device-scale-factor={scale}",
                        f"--window-size={W},{H}", f"--screenshot={png_path}", f"file://{hp}"],
                       check=True, capture_output=True)


if __name__ == "__main__":
    svg = build_svg()
    svg_path = os.path.join(OUT, "Study_Planner_Roadmap.svg")
    png_path = os.path.join(OUT, "Study_Planner_Roadmap.png")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg)
    render_png(svg, os.path.abspath(png_path))
    print("wrote", svg_path, png_path)
