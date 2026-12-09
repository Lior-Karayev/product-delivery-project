#!/usr/bin/env python3
"""Draw the baseline v3 Dependency Map from planning_summary.json.

Time-scaled activity-on-node network: each box is a work package placed at its
planned window (x = weeks), arrows are the tightest child-task link between two
work packages (drawn from the predecessor's finish to the successor's start).
Red = critical chain of the levelled schedule. Hatched = buffers up to the deadlines.

Outputs
  ../Study_Planner_Dependency_Map.svg / .png            standalone (with title)
  ../_presentation_generation/assets/depmap_full.png    slide version (no title)
  ../_presentation_generation/assets/depmap_zoom_mvp.png zoom on the MVP gate
"""
import json
import os
import subprocess
import tempfile

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(ROOT, "_presentation_generation", "assets")
D = json.load(open(os.path.join(HERE, "planning_summary.json"), encoding="utf-8"))

NAVY, INK, MUTED, RED, GOLD = "#1F3864", "#1F2A3C", "#5B6473", "#C00000", "#F5C342"
CAT = {"design": "#4E8AC8", "build": "#5FA052", "test": "#E08A3C", "post": "#8C74C0", "close": "#2E9C9C"}
PURPLE, ORANGE, BUF, GRID = "#8C74C0", "#E08A3C", "#FBE5D6", "#E4E8EF"
FONT = "Arial, Helvetica, 'Liberation Sans', sans-serif"

X0, WK = 60, 300                      # x of week 0, px per week
W = int(X0 + 8 * WK + 230)
BAND_Y = 70                           # milestone band
LANE0, LANE_H, BOX_H = 150, 96, 70
MINW = 190


def x(t):
    return X0 + t * WK


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


def reduced_links():
    """Drop a work-package link if another path already implies it (critical links are always kept)."""
    succ = {}
    for L in D["links"]:
        succ.setdefault(L["a"], set()).add(L["b"])

    def reach(a, b, skip):
        stack, seen = [n for n in succ.get(a, ()) if (a, n) != skip], set()
        while stack:
            n = stack.pop()
            if n == b:
                return True
            if n in seen:
                continue
            seen.add(n)
            stack.extend(succ.get(n, ()))
        return False
    return [L for L in D["links"] if L["critical"] or not reach(L["a"], L["b"], (L["a"], L["b"]))]


def active_segments(k):
    segs = sorted((v["start"], v["finish"]) for kk, v in D["tasks"].items() if kk[:4] == k)
    out = []
    for a, b in segs:
        if out and a <= out[-1][1] + 0.5:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


COMPACT = False      # slide view: each box covers only its main (longest) working period


def span(k):
    w = D["wps"][k]
    if not COMPACT:
        return w["start"], w["finish"]
    a, b = max(active_segments(k), key=lambda sg: sg[1] - sg[0])
    return a, b


def layout():
    wps = D["wps"]
    lanes, pos = [], {}
    for k in sorted(wps, key=lambda k: (span(k)[0], k)):
        a, b = span(k)
        x0 = x(a)
        x1 = max(x(b), x0 + MINW)
        for i, end in enumerate(lanes):
            if end + 14 <= x0:
                lanes[i] = x1
                break
        else:
            lanes.append(x1)
            i = len(lanes) - 1
        pos[k] = (x0, x1, LANE0 + i * LANE_H)
    return pos, len(lanes)


def slot_name(s):
    return f"W{(s + 1) // 2}{'a' if s % 2 else 'b'}"


def t(xx, yy, s, size=16, fill=INK, weight="normal", anchor="middle", extra=""):
    return (f'<text x="{xx:.1f}" y="{yy:.1f}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}" {extra}>{esc(s)}</text>')


def diamond(cx, cy, r, fill, stroke, sw):
    return (f'<polygon points="{cx:.1f},{cy - r} {cx + r:.1f},{cy} {cx:.1f},{cy + r} {cx - r:.1f},{cy}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def body(pos, nl):
    kd, wps, o = D["key_dates"], D["wps"], []
    h_net = LANE0 + nl * LANE_H + 40
    # week grid + labels
    for i in range(9):
        o.append(f'<line x1="{x(i)}" y1="22" x2="{x(i)}" y2="{h_net}" stroke="{GRID}" stroke-width="2"/>')
    for i in range(8):
        o.append(f'<rect x="{x(i) + 2}" y="6" width="{WK - 4}" height="30" rx="6" fill="{NAVY if i < 5 else "#5B4A8C"}"/>')
        o.append(t(x(i) + WK / 2, 28, f"Week {i + 1}", 18, "#FFFFFF", "bold"))
    # buffers and deadlines in the milestone band
    for a, b, lab in ((kd["M4"], 5, "MVP buffer"), (kd["M7"], 8, "project buffer")):
        if b - a > 0.02:
            o.append(f'<rect x="{x(a)}" y="{BAND_Y - 22}" width="{x(b) - x(a)}" height="44" fill="url(#hatch)" '
                     f'stroke="{ORANGE}" stroke-width="2" stroke-dasharray="6 4"/>')
            o.append(t(x(b) + 8, BAND_Y + 6, f"{lab} {b - a:.1f} wk", 15, "#A0521A", "bold", "start"))
    for wkk, lab in ((5, "MVP due · end W5"), (8, "final due · end W8")):
        o.append(f'<line x1="{x(wkk)}" y1="40" x2="{x(wkk)}" y2="{h_net}" stroke="{RED}" stroke-width="3" stroke-dasharray="10 6"/>')
        o.append(t(x(wkk) + 6, h_net - 8, lab, 15, RED, "bold", "start"))
    for key, lab in (("M4", "M4 MVP release"), ("M7", "M7 final ready")):
        cx = x(kd[key])
        o.append(diamond(cx, BAND_Y, 20, GOLD, RED, 4))
        o.append(t(cx - 26, BAND_Y + 6, lab, 15, NAVY, "bold", "end"))
    # links
    for L in reduced_links():
        a, b = L["a"], L["b"]
        pa, pb = pos[a], pos[b]
        xa = min(max(x(D["tasks"][L["p"]]["finish"]), pa[0] + 8), pa[1] - 8)
        xb = min(max(x(D["tasks"][L["k"]]["start"]), pb[0] + 8), pb[1] - 8)
        if pa[2] == pb[2]:
            ya = yb = pa[2] + BOX_H / 2
            xa, xb = pa[1], pb[0]
            path = f"M{xa},{ya} C{xa + 30},{ya} {xb - 30},{yb} {xb - 6},{yb}"
        else:
            down = pb[2] > pa[2]
            ya = pa[2] + (BOX_H if down else 0)
            yb = pb[2] + (0 if down else BOX_H)
            dy = (yb - ya) * 0.5
            path = f"M{xa},{ya} C{xa},{ya + dy} {xb},{yb - dy} {xb},{yb - (6 if down else -6)}"
        if L["critical"]:
            style, mk = f'stroke="{RED}" stroke-width="3.2"', "arrRed"
        elif L["removable"]:
            style, mk = f'stroke="{PURPLE}" stroke-width="2" stroke-dasharray="7 5"', "arrPurple"
        else:
            style, mk = 'stroke="#8A94A6" stroke-width="1.8" stroke-opacity="0.85"', "arrGrey"
        o.append(f'<path d="{path}" fill="none" {style} marker-end="url(#{mk})"/>')
    # gate links to milestones
    for k, key in (("B-09", "M4"), ("B-17", "M7"), ("B-18", "M7")):
        if k in pos:
            x1, y1 = min(x(kd[key]), pos[k][1] - 8), pos[k][2]
            o.append(f'<path d="M{x1},{y1} L{x(kd[key])},{BAND_Y + 24}" fill="none" stroke="{RED}" '
                     f'stroke-width="3" marker-end="url(#arrRed)"/>')
    # boxes
    for k, (x0, x1, y) in pos.items():
        w = wps[k]
        col = CAT[w["cat"]]
        crit = w["critical"]
        segs = [sg for sg in active_segments(k) if x(sg[1]) > x0 + 1 and x(sg[0]) < x1 - 1]
        idle = (not COMPACT) and (len(segs) > 1 or (x(segs[0][1]) < x1 - 30))
        o.append(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{BOX_H}" rx="8" fill="#FFFFFF" '
                 f'stroke="{RED if crit else col}" stroke-width="{2 if idle else (3.5 if crit else 2.5)}" '
                 f'{"stroke-dasharray=\"8 5\"" if idle else ""}/>')
        if idle:
            for a, b in segs:
                sx0, sx1 = max(x(a), x0), min(max(x(b), x(a) + 8), x1)
                o.append(f'<rect x="{sx0}" y="{y}" width="{sx1 - sx0}" height="24" fill="{col}"/>')
            o.append(f'<rect x="{x0}" y="{y + 24}" width="{x1 - x0}" height="1" fill="{col}"/>')
        else:
            o.append(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="24" rx="8" fill="{col}"/>')
            o.append(f'<rect x="{x0}" y="{y + 14}" width="{x1 - x0}" height="10" fill="{col}"/>')
        hc = "#FFFFFF" if not idle else INK
        o.append(t(x0 + 8, y + 18, k, 15, "#FFFFFF" if not idle or x(segs[0][1]) - x0 > 60 else INK, "bold", "start"))
        o.append(t(x1 - 8, y + 18, f"{w['lead'].replace('Member ', 'M')} · {w['sp']} SP", 13,
                   "#FFFFFF" if not idle or x(segs[-1][1]) >= x1 - 4 and x(segs[-1][0]) < x1 - 110 else INK, "bold", "end"))
        name = w["name"]
        if len(name) * 8.6 > x1 - x0 - 14:
            name = name.split(" and ")[0] if " and " in name else name[: int((x1 - x0 - 14) / 8.6)]
        o.append(t(x0 + 8, y + 44 if BOX_H >= 70 else y + 41, name, 15, INK, "bold", "start"))
        o.append(t(x0 + 8, y + BOX_H - 8, f"{slot_name(w['s_slot'])}-{slot_name(w['f_slot'])}", 13, MUTED, "normal", "start"))
        if w["prio"] == "Should":
            o.append(f'<rect x="{x1 - 70}" y="{y + BOX_H - 21}" width="62" height="17" rx="8" fill="#FFFFFF" stroke="{PURPLE}" stroke-width="1.5"/>')
            o.append(t(x1 - 39, y + BOX_H - 8, "SHOULD", 11, PURPLE, "bold"))
        if crit:
            o.append(f'<rect x="{x1 - 34}" y="{y - 12}" width="30" height="18" rx="9" fill="{RED}"/>')
            o.append(t(x1 - 19, y + 2, "CP", 12, "#FFFFFF", "bold"))
    # stretch package note
    for s in D["stretch"]:
        sx, sy = x(5.6) if not COMPACT else x(5.75), LANE0 + nl * LANE_H - 6
        o.append(f'<rect x="{sx}" y="{sy}" width="{x(7.4) - sx}" height="40" rx="8" fill="#F6F6F6" stroke="#9AA3B2" '
                 f'stroke-width="2" stroke-dasharray="8 5"/>')
        o.append(t(sx + 10, sy + 26, f"{s} {D['stretch_name'][s]} · stretch - only if the buffer ≥ 1 wk at CP-E (end W6)",
                   14, MUTED, "bold", "start"))
    return "\n".join(o), h_net + 30


LEGEND_H = 78


def legend(y0):
    o, xx = [], X0
    items = [(CAT["design"], "Design"), (CAT["build"], "MVP build"), (CAT["test"], "Testing & pilot"),
             (CAT["post"], "Post-MVP"), (CAT["close"], "Closure")]
    for col, lab in items:
        o.append(f'<rect x="{xx}" y="{y0}" width="26" height="16" rx="3" fill="{col}"/>')
        o.append(t(xx + 34, y0 + 14, lab, 15, INK, anchor="start"))
        xx += 60 + len(lab) * 8
    o.append(diamond(xx + 10, y0 + 8, 10, GOLD, RED, 2.5))
    o.append(t(xx + 28, y0 + 14, "Milestone", 15, INK, anchor="start"))
    xx += 120
    o.append(f'<rect x="{xx}" y="{y0}" width="30" height="16" fill="url(#hatch)" stroke="{ORANGE}"/>')
    o.append(t(xx + 38, y0 + 14, "Buffer", 15, INK, anchor="start"))
    y1 = y0 + 34
    o.append(f'<line x1="{X0}" y1="{y1}" x2="{X0 + 44}" y2="{y1}" stroke="{RED}" stroke-width="3.2" marker-end="url(#arrRed)"/>')
    o.append(t(X0 + 54, y1 + 5, "Critical chain (no float in the levelled schedule)", 15, INK, anchor="start"))
    o.append(f'<line x1="{X0 + 470}" y1="{y1}" x2="{X0 + 514}" y2="{y1}" stroke="#8A94A6" stroke-width="2" marker-end="url(#arrGrey)"/>')
    o.append(t(X0 + 524, y1 + 5, "Finish-to-start link (tightest child-task link)", 15, INK, anchor="start"))
    o.append(f'<line x1="{X0 + 920}" y1="{y1}" x2="{X0 + 964}" y2="{y1}" stroke="{PURPLE}" stroke-width="2" stroke-dasharray="7 5" marker-end="url(#arrPurple)"/>')
    o.append(t(X0 + 974, y1 + 5, "Optional: removable if the Should feature is descoped", 15, INK, anchor="start"))
    o.append(t(X0 + 1430, y1 + 5, ("Slide view: box = main working period; label = full window" if COMPACT else
                               "Box = planned window (dashed = idle stretch)") + " · Mn = lead member · SP = child story points", 15, MUTED, anchor="start"))
    return "\n".join(o)


DEFS = f'''<defs>
 <pattern id="hatch" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
  <rect width="12" height="12" fill="{BUF}"/><line x1="0" y1="0" x2="0" y2="12" stroke="{ORANGE}" stroke-width="3" stroke-opacity="0.5"/></pattern>
 <marker id="arrRed" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L10,5 L0,10 z" fill="{RED}"/></marker>
 <marker id="arrGrey" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L9,4.5 L0,9 z" fill="#8A94A6"/></marker>
 <marker id="arrPurple" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L9,4.5 L0,9 z" fill="{PURPLE}"/></marker>
</defs>'''


def svg(with_title, view=None):
    pos, nl = layout()
    b, hb = body(pos, nl)
    top = 96 if with_title else 0
    h = top + hb + LEGEND_H
    o = []
    if with_title:
        o.append(t(X0, 46, "Study Planner — Dependency Map · baseline v3", 34, NAVY, "bold", "start"))
        o.append(t(X0, 80, f"Time-scaled network of the {len(D['wps'])} committed work packages (generated, resource-levelled "
                   f"schedule; {D['hours_per_sp']} h/SP, {D['capacity']} h/week per member) · arrows = tightest child-task link "
                   "(links implied by another path omitted; full list on the Gantt 'Dependencies' sheet) · red = critical chain", 17, MUTED, anchor="start"))
    o.append(f'<g transform="translate(0,{top})">{b}{legend(hb)}</g>')
    vb = view or (0, 0, W, h)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{vb[2]}" height="{vb[3]}" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" '
            f'font-family="{FONT}">{DEFS}<rect x="{vb[0]}" y="{vb[1]}" width="{vb[2]}" height="{vb[3]}" fill="#FFFFFF"/>'
            + "\n".join(o) + "</svg>"), vb[2], vb[3], pos


def render(svg_text, w, h, png, scale=2):
    html = ('<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;padding:0;background:#fff;'
            'overflow:hidden}svg{display:block}</style></head><body>' + svg_text + '</body></html>')
    with tempfile.TemporaryDirectory() as td:
        hp = os.path.join(td, "m.html")
        open(hp, "w", encoding="utf-8").write(html)
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        f"--force-device-scale-factor={scale}", f"--window-size={int(w)},{int(h)}",
                        f"--screenshot={png}", f"file://{hp}"], check=True, capture_output=True)
    Image.open(png).convert("RGB").save(png, optimize=True)


def zoom_svg():
    """MVP gate example drawn at child-task level: feature QA -> integration -> acceptance -> approval -> M4 -> buffer."""
    kd, T = D["key_dates"], D["tasks"]
    qa_end = max(T[k]["finish"] for k in ("B-03.05", "B-04.04", "B-05.04", "B-06.06", "B-07.05", "B-08.04"))
    steps = [("Feature QA done", "B-03 ... B-08", qa_end, CAT["build"]),
             ("Integrate MVP", "B-09.02", T["B-09.02"]["finish"], CAT["test"]),
             ("Acceptance tests", "B-09.03 · AT-01-AT-18", T["B-09.03"]["finish"], CAT["test"]),
             ("Approve release", "B-09.04 · gate", T["B-09.04"]["finish"], CAT["test"])]
    Wz, Hz, o = 1700, 250, []
    bw, gap, y = 250, 46, 70
    for i, (a, b, when, col) in enumerate(steps):
        bx = 20 + i * (bw + gap)
        o.append(f'<rect x="{bx}" y="{y}" width="{bw}" height="110" rx="10" fill="#FFFFFF" stroke="{RED}" stroke-width="4"/>')
        o.append(f'<rect x="{bx}" y="{y}" width="{bw}" height="34" rx="10" fill="{col}"/><rect x="{bx}" y="{y + 20}" width="{bw}" height="14" fill="{col}"/>')
        o.append(t(bx + bw / 2, y + 25, a, 22, "#FFFFFF", "bold"))
        o.append(t(bx + bw / 2, y + 68, b, 20, INK, "bold"))
        o.append(t(bx + bw / 2, y + 96, f"ends week {when:.1f}", 18, MUTED))
        o.append(f'<path d="M{bx + bw + 4},{y + 55} L{bx + bw + gap - 8},{y + 55}" stroke="{RED}" stroke-width="5" marker-end="url(#arrRed)"/>')
    mx = 20 + 4 * (bw + gap) + 30
    o.append(diamond(mx, y + 55, 34, GOLD, RED, 5))
    o.append(t(mx, y + 130, "M4 MVP release", 21, NAVY, "bold"))
    o.append(t(mx, y + 156, f"week {kd['M4']:.1f}", 19, NAVY))
    bx0, bx1 = mx + 50, mx + 50 + 150
    o.append(f'<rect x="{bx0}" y="{y + 20}" width="{bx1 - bx0}" height="70" fill="url(#hatch)" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="8 5"/>')
    o.append(t((bx0 + bx1) / 2, y + 50, "MVP buffer", 20, "#A0521A", "bold"))
    o.append(t((bx0 + bx1) / 2, y + 75, f"{kd['mvp_buffer']:.1f} wk", 20, "#A0521A", "bold"))
    o.append(f'<line x1="{bx1 + 6}" y1="{y - 20}" x2="{bx1 + 6}" y2="{y + 150}" stroke="{RED}" stroke-width="5" stroke-dasharray="12 7"/>')
    o.append(t(bx1 + 14, y + 140, "end W5", 21, RED, "bold", "start"))
    o.append(t(20, 36, "Example (critical chain): MVP acceptance must finish before the MVP release", 24, NAVY, "bold", "start"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wz}" height="{Hz}" viewBox="0 0 {Wz} {Hz}" font-family="{FONT}">'
            f'{DEFS}<rect width="{Wz}" height="{Hz}" fill="#FFFFFF"/>' + "\n".join(o) + "</svg>"), Wz, Hz


if __name__ == "__main__":
    os.makedirs(ASSETS, exist_ok=True)
    s, w, h, pos = svg(True)
    open(os.path.join(ROOT, "Study_Planner_Dependency_Map.svg"), "w", encoding="utf-8").write(s)
    render(s, w, h, os.path.abspath(os.path.join(ROOT, "Study_Planner_Dependency_Map.png")))
    COMPACT = True
    LANE_H, BOX_H = 84, 64
    s, w, h, pos = svg(False)
    render(s, w, h, os.path.join(ASSETS, "depmap_full.png"))
    s, w, h = zoom_svg()
    render(s, w, h, os.path.join(ASSETS, "depmap_zoom_mvp.png"), scale=2)
    print("wrote Study_Planner_Dependency_Map.svg/.png and assets/depmap_full.png, depmap_zoom_mvp.png")
