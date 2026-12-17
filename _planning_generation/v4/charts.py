#!/usr/bin/env python3
"""Draw the v4 Gantt chart (SVG, PNG, PDF with task pages) and the product roadmap from planning_summary.json."""
import math
import os
import sys

import draw as D
from common import MS, N, OUT, P, TASKS, W, WPS, K, short, w1

AREA = {a["key"]: a for a in P["areas"]}
WEEKS = int(math.ceil(P["commitment"])) + 1
FIN, ENG = MS[W.FINAL], MS[W.ENGINEERING]


def gantt_page(title, sub, rows, wk=19, x0=500, rh=23):
    """rows: dicts(style, id, name, info, segs, colour, crit, idle, at, p80)"""
    X = lambda v: x0 + v * wk
    top, Wd = 120, x0 + WEEKS * wk + 80
    bottom = top + len(rows) * rh
    o = [D.t(20, 38, title, 26, D.NAVY, True), D.t(20, 64, sub, 14, D.MUTED)]
    for w in range(0, WEEKS, 5):
        n = min(5, WEEKS - w)
        o.append(D.rect(X(w) + 1, 84, n * wk - 2, 24, D.NAVY if w < P["duration"] else "#B07A4A", "none", 0, 3))
        o.append(D.t(X(w) + n * wk / 2, 101, f"{w + 1}-{w + n}" if n > 1 else f"{w + 1}", 13, "#FFFFFF", True, "middle"))
    o.append(D.t(x0 - 10, 101, "Project week", 13, D.NAVY, True, "end"))
    for i, r in enumerate(rows):
        y = top + i * rh
        if r["style"] == "area":
            o.append(D.rect(16, y + 1, Wd - 32, rh - 2, r["colour"], "none", 0, 3) + D.t(26, y + 16, r["name"], 14, "#FFFFFF", True))
        elif i % 2:
            o.append(D.rect(16, y, Wd - 32, rh, "#F7F8FA"))
    for w in range(WEEKS + 1):
        o.append(D.line(X(w), 110, X(w), bottom, "#C9D2E0" if w % 5 == 0 else "#EEF1F5", 1))
    for v, c in ((ENG["planned"], D.NAVY), (FIN["planned"], D.NAVY), (FIN["p80"], D.ORANGE)):
        o.append(D.line(X(v), 110, X(v), bottom + 4, c, 2, 'stroke-dasharray="7 4"'))
    for i, r in enumerate(rows):
        y = top + i * rh
        if r["style"] == "area":
            continue
        o.append(D.t(22, y + 16, r["id"], 12.5, D.RED if r.get("crit") else D.INK, True))
        o.append(D.t(76, y + 16, D.wrap(r["name"], 296, 12.5, r["style"] == "wp", 1)[0], 12.5, D.INK, r["style"] == "wp"))
        o.append(D.t(x0 - 10, y + 16, r["info"], 11.5, D.MUTED, False, "end"))
        if r["style"] == "ms":
            o.append(D.rect(X(r["at"]), y + 6, (r["p80"] - r["at"]) * wk, rh - 12, "url(#hatch)", D.ORANGE, 0.8))
            o.append(D.diamond(X(r["at"]), y + rh / 2, 7.5, D.GOLD, D.RED, 1.8))
            o.append(D.t(X(r["p80"]) + 6, y + 16, f"{w1(r['at'])} → {w1(r['p80'])}", 11.5, D.INK))
            continue
        if r.get("idle") and len(r["segs"]) > 1:
            o.append(D.line(X(r["segs"][0][0]), y + rh / 2, X(r["segs"][-1][1]), y + rh / 2, r["colour"], 1.4, 'stroke-dasharray="3 3"'))
        for a, b in r["segs"]:
            o.append(D.rect(X(a), y + 5, max(3, (b - a) * wk), rh - 10, r.get("fill", r["colour"]), D.RED if r.get("crit") else "none", 2, 2))
        o.append(D.rect(X(r["segs"][-1][1]) + 4, y + 5, 28, 13, "#FFFFFF"))
        o.append(D.t(X(r["segs"][-1][1]) + 6, y + 16, w1(r["segs"][-1][1]), 11, D.MUTED))
    y = bottom + 24
    o.append(D.rect(20, y - 11, 30, 13, "#FFFFFF", D.RED, 2, 2) + D.t(58, y, "on the critical sequence", 13))
    o.append(D.rect(240, y - 11, 30, 13, "url(#hatch)", D.ORANGE, 1) + D.t(278, y, "buffer to the 80% value", 13))
    o.append(D.diamond(462, y - 5, 7) + D.t(476, y, "milestone", 13) + D.rect(560, y - 11, 30, 13, "url(#wait)", D.EXTC, 1) + D.t(598, y, "external wait (assumed)", 13))
    o.append(D.t(770, y, f"Dashed lines: engineering-ready {w1(ENG['planned'])}, planned finish {w1(FIN['planned'])}, commitment {w1(FIN['p80'])}. Dotted bar = no work in those weeks.", 13, D.MUTED))
    return Wd, bottom + 42, o


def gantt():
    rows = [dict(style="area", name="Milestones", colour="#5B6473")]
    rows += [dict(style="ms", id=m["id"], name=m["name"], info="", at=m["planned"], p80=m["p80"]) for m in MS.values()]
    rows.append(dict(style="area", name="External waits (assumed length, no team effort)", colour="#5B6473"))
    rows += [dict(style="task", id=k, name=n["name"], info=f"{n['base']:g} wk", segs=[[n["start"], n["finish"]]], colour=D.EXTC, fill="url(#wait)", crit=n["sequence"])
             for k, n in N.items() if n["kind"] == "ext"]
    pages = []
    for a in P["areas"]:
        rows.append(dict(style="area", name=f"{a['key']}  {a['name']}", colour=a["colour"]))
        tr = []
        for w in (w for w in WPS.values() if w["area"] == a["key"]):
            r = dict(style="wp", id=w["id"], name=w["name"], info=f"{'+'.join(short(m) for m in w['owners'])} · {w['sp']} SP", segs=w["segs"], colour=a["colour"], crit=w["sequence"], idle=True)
            rows.append(r)
            tr.append(r)
            tr += [dict(style="task", id=k, name=N[k]["name"], info=f"{short(N[k]['owner'])} · {N[k]['sp']} SP", segs=[[N[k]["start"], N[k]["finish"]]], colour=a["colour"], crit=N[k]["sequence"]) for k in w["tasks"]]
        pages.append((f"Gantt chart v4 | Area {a['key']}: {a['name']}", tr))
    sub = f"{K['wp']} work packages, {K['tasks']} tasks, {K['sp']:,} SP, {K['hours']:,.0f} h. Four members at 12.75 planned h/week. Weeks from kick-off; exams and holidays are extra."
    w, h, body = gantt_page("Study Planner | Gantt chart, baseline v4", sub, rows)
    base = os.path.join(OUT, "Study_Planner_Gantt_Chart_v4")
    D.write(base, w, h, body, 1.6)
    all_p = [(w, h, body)] + [gantt_page(t_, "Same schedule as the workbook. Red outline = critical sequence.", r) for t_, r in pages]
    D.pdf([D.svg(*p) for p in all_p], [(p[0], p[1]) for p in all_p], base + ".pdf")


def roadmap():
    """One axis, milestones and main focus only. Stages end at computed milestones."""
    Wd, x0, x1 = 2300, 50, 2250
    px = (x1 - x0) / P["commitment"]
    X = lambda v: x0 + v * px
    m = lambda i: MS[i]["planned"]
    stages = [(0, m("EM-02"), "#4E8AC8", "Foundation", "architecture, accounts, roles"), (m("EM-02"), m("EM-03"), "#2E9C9C", "Academic data", "core, imports, syllabi"),
              (m("EM-03"), m("EM-04"), "#8C74C0", "Planning AI", "priority, weekly plan"), (m("EM-04"), m("EM-05"), "#B0619A", "Learning assistant", "Moodle connector on test site, sources, tutor, practice, findings, notebook"),
              (m("EM-05"), m("EM-09"), "#3D6FA3", "Plans, paths, institutions", "payments, courses, lecturers"), (m("EM-09"), m("EM-11"), "#A0522D", "Integrate, test", "system, security, load"),
              (m("EM-11"), m("EM-14"), "#E08A3C", "Pilots", "students, institution"), (m("EM-14"), m("EM-15"), "#5FA052", "Accept", "fixes")]
    o = [D.t(50, 52, "Study Planner | Product roadmap, baseline v4", 38, D.NAVY, True),
         D.t(50, 86, "One expanded MVP, no separate releases. Milestones are internal checkpoints. Coloured stages show the main focus; areas overlap in the detailed plan. Weeks from kick-off, no calendar dates.", 18, D.MUTED)]
    by, bh = 190, 130
    step = 5
    for w in range(0, int(P["commitment"]) + 1, step):
        o.append(D.line(X(w), by - 14, X(w), by, D.GREY, 1.5) + D.t(X(w), by - 22, f"week {w}" if w else "start", 16, D.NAVY, True, "middle" if w else "start"))
    for a, b, c, t1, t2 in stages:
        w = X(b) - X(a)
        o.append(D.rect(X(a) + 1, by, w - 2, bh, c))
        l1 = D.wrap(t1, w - 10, 20, True, 3)
        l2 = D.wrap(t2, w - 12, 14, False, 4)
        y = by + (bh - len(l1) * 23 - len(l2) * 17) / 2 + 18
        for i, l in enumerate(l1):
            o.append(D.t((X(a) + X(b)) / 2, y + i * 23, l, 20, "#FFFFFF", True, "middle"))
        for i, l in enumerate(l2):
            o.append(D.t((X(a) + X(b)) / 2, y + len(l1) * 23 + i * 17, l, 14, "#FFFFFF", False, "middle"))
    o.append(D.rect(X(FIN["planned"]), by, X(FIN["p80"]) - X(FIN["planned"]), bh, "url(#hatch)", D.ORANGE, 2.5, 0, 'stroke-dasharray="9 6"'))
    o.append(D.t((X(FIN["planned"]) + X(FIN["p80"])) / 2, by + 58, "Schedule buffer", 22, "#8A4513", True, "middle") + D.t((X(FIN["planned"]) + X(FIN["p80"])) / 2, by + 86, f"{w1(FIN['buffer'])} weeks", 20, "#8A4513", True, "middle"))
    my = by + bh
    major = {"EM-04", W.ENGINEERING, W.FINAL}
    placed = []                                              # right to left, so that no leader line crosses a label
    for e in sorted((e for e in MS.values() if e["id"] != "EM-12"), key=lambda e: -e["planned"]):
        big = e["id"] in major
        l1 = f"{e['id']} · week {w1(e['planned'])}"
        ls = D.wrap(e["name"], 215, 15, big, 3)
        wdt = max([D.tw(l1, 17, True)] + [D.tw(l, 15, big) for l in ls]) + 14
        cx = X(e["planned"])
        row = max([r + 1 for px_, r in placed if px_ < cx + wdt + 8] or [0])
        placed.append((cx, row))
        yy = my + 58 + row * 76
        o.append(D.line(cx, my, cx, yy + 4 + 18 * len(ls), D.RED if big else D.GREY, 2 if big else 1.2))
        o.append(D.t(cx + 8, yy, l1, 17, D.RED if big else D.NAVY, True))
        for i, l in enumerate(ls):
            o.append(D.t(cx + 8, yy + 20 + i * 18, l, 15, D.INK, big))
        o.append(D.diamond(cx, my, 17 if big else 12, D.GOLD, D.RED if big else "#B8860B", 3.5 if big else 2.2))
    rows = max(r for _, r in placed) + 1
    y = my + 58 + rows * 76 + 10
    o.append(D.t(50, y, "Outside the team's control (assumed lengths, nothing is agreed)", 19, D.EXTC, True))
    y += 16
    for k in ("X-04", "X-05", "X-06", "X-07"):
        n = N[k]
        o.append(D.rect(X(n["start"]), y, X(n["finish"]) - X(n["start"]), 24, "url(#wait)", D.EXTC, 1.5, 3))
        lab = f"{k} {n['name']}" + (f": {n['base']:g} weeks; may take {P['approval_float']:.0f} weeks longer before the planned end moves (EM-12)" if k == "X-04" else f": {n['base']:g} weeks")
        left = X(n["finish"]) + 10 + D.tw(lab, 15) > x1
        o.append(D.t(X(n["start"]) - 10 if left else X(n["finish"]) + 10, y + 17, lab, 15, D.INK, False, "end" if left else "start"))
        y += 32
    o.append(D.t(50, y + 26, f"Plan: {w1(P['duration'])} weeks. Commitment with buffer: {w1(P['commitment'])} weeks. Individual AI-derived insights are conditional on PD-09 and a validation study. Planning estimates, not results.", 17, D.MUTED))
    D.write(os.path.join(OUT, "Study_Planner_Roadmap_v4"), Wd, y + 50, o, 1.8)


if __name__ == "__main__":
    for a in sys.argv[1:] or ["gantt", "roadmap"]:
        dict(gantt=gantt, roadmap=roadmap)[a]()
