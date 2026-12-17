#!/usr/bin/env python3
"""Draw the v4 dependency maps from planning_summary.json. Nothing is drawn that is not in the computed network.

  executive   all work packages on the project time axis
  area-A ...  task network of one development area
  technical   complete network: every task, gate, external wait and link
Canvas sizes, lanes and columns follow the data.
"""
import math
import os
import sys
from collections import defaultdict

import draw as D
from common import MS, N, OUT, P, TASKS, W, WPS, K, short, w1, win

DIR = os.path.join(OUT, "dependency_maps")
AREA = {a["key"]: a for a in P["areas"]}
SEQ = {k for k, _ in P["critical_sequence"]}
SEQ_LINKS = {(a[0], b[0]) for a, b in zip(P["critical_sequence"], P["critical_sequence"][1:])}
LIGHT = {"A": "#F1F6FB", "B": "#F1F8EF", "C": "#EEF8F8", "D": "#F5F2FA", "E": "#FAF1F7", "F": "#FCF6EA", "G": "#F6F8EE", "H": "#EFF4F9", "I": "#FAF2EC", "J": "#FDF4EB"}


def legend(x, y, items):
    o = []
    for kind, lab in items:
        if kind in D.STYLE:
            o.append(D.path(f"M{x},{y - 5} L{x + 42},{y - 5}", kind))
            x += 52
        elif kind == "ms":
            o.append(D.diamond(x + 9, y - 5, 9))
            x += 26
        elif kind == "gate":
            o.append(D.hexagon(x, y - 14, 34, 18))
            x += 44
        elif kind in ("hatch", "wait"):
            o.append(D.rect(x, y - 14, 34, 18, f"url(#{kind})", D.ORANGE if kind == "hatch" else D.EXTC))
            x += 44
        elif kind == "crit":
            o.append(D.rect(x, y - 14, 34, 18, "#FFFFFF", D.RED, 3, 4))
            x += 44
        elif kind == "cond":
            o.append(D.rect(x, y - 14, 34, 18, "#FFFFFF", D.PURPLE, 2, 4, 'stroke-dasharray="6 4"'))
            x += 44
        elif kind == "idle":
            o.append(D.rect(x, y - 14, 34, 18, "#FFFFFF", D.GREY, 1.5, 4) + D.rect(x, y - 14, 12, 7, D.GREY) + D.rect(x + 24, y - 14, 10, 7, D.GREY))
            x += 44
        o.append(D.t(x, y, lab, 15))
        x += D.tw(lab, 15) + 30
    return o


# --------------------------------------------------------------------------------------------- executive
def executive():
    wk, x0, top = 41, 200, 112
    weeks = int(math.ceil(P["commitment"])) + 1
    X = lambda v: x0 + v * wk
    o, BH, RH = [], 62, 75
    o.append(D.t(30, 50, "Study Planner | Executive dependency map, baseline v4", 34, D.NAVY, True))
    o.append(D.t(30, 84, f"One expanded MVP · {K['wp']} work packages · {K['tasks']} tasks · {K['sp']:,} SP = {K['hours']:,.0f} h · 4 members × 12.75 planned h/week · planned finish week {w1(P['duration'])}, "
                 f"with buffer week {w1(P['commitment'])} · weeks from kick-off, no calendar dates", 18, D.MUTED))
    body, boxes, pos = [], [], {}
    # milestone band
    y = top + 46
    lab_rows = [[], [], [], []]
    msy = y + 24
    for m in sorted(MS.values(), key=lambda m: m["planned"]):
        text = f"{m['id']} {m['short']} {w1(m['planned'])}"
        wdt = D.tw(text, 15, True)
        for r, row in enumerate(lab_rows):
            lx = X(m["planned"]) - wdt / 2
            if all(lx > b + 12 or lx + wdt < a - 12 for a, b in row):
                row.append((lx, lx + wdt))
                break
        boxes.append(D.line(X(m["planned"]), msy + 14, X(m["planned"]), msy + 26 + r * 22, D.GREY, 1))
        boxes.append(D.diamond(X(m["planned"]), msy, 13))
        boxes.append(D.t(X(m["planned"]), msy + 42 + r * 22, text, 15, D.NAVY, True, "middle", 'paint-order="stroke" stroke="#FFFFFF" stroke-width="5"'))
    fin, eng = MS[W.FINAL], MS[W.ENGINEERING]
    band = [D.rect(X(fin["planned"]), msy - 18, (fin["p80"] - fin["planned"]) * wk, 36, "url(#hatch)", D.ORANGE, 2, 0, 'stroke-dasharray="6 4"'),
            D.t(X((fin["planned"] + fin["p80"]) / 2), msy + 6, f"project buffer {w1(fin['buffer'])} weeks", 17, "#8A4513", True, "middle", 'paint-order="stroke" stroke="#FBE5D6" stroke-width="6"')]
    y = msy + 42 + 4 * 22 + 6
    # external + gate lane
    lanes = []

    def pack(items, width):
        rows = []
        for it in items:
            a, b = width(it)
            for i, e in enumerate(rows):
                if e + 14 <= a:
                    rows[i] = b
                    yield it, a, b, i
                    break
            else:
                rows.append(b)
                yield it, a, b, len(rows) - 1

    xg = sorted((k for k in N if N[k]["kind"] != "task"), key=lambda k: N[k]["start"])
    gname = {"G-01": "Scope approved", "G-02": "AI provider", "G-03": "Commercial terms", "G-04": "Channels", "G-05": "Retention, age", "G-06": "Content rights", "G-07": "Group size",
             "G-08": "Notebook", "G-09": "Languages", "G-10": "PD-09 sharing", "G-11": "Validation", "G-12": "Pilot design",
             "X-01": "Legal and privacy advice", "X-02": "AI terms", "X-03": "Merchant account", "X-04": "Institution authorizes Moodle API and pilot", "X-05": "Independent security test",
             "X-06": "Student pilot use", "X-07": "Institutional pilot use", "X-08": "Pilot courses confirmed", "X-10": "Store review", "X-11": "Case reviewers", "X-12": "Volunteer study"}

    def gw(k):
        n, txt = N[k], f"{k} {gname.get(k, N[k]['name'])}"
        a = X(n["start"]) - (10 if n["kind"] == "gate" else 0)
        return a, max(X(n["finish"]), a + D.tw(txt, 14, True) + (34 if n["kind"] == "gate" else 16))
    used = 0
    for k, a, b, i in list(pack(xg, gw)):
        n, yy = N[k], y + 8 + i * 38
        used = max(used, i + 1)
        pos[k] = (a, b, yy, 28)
        txt = f"{k} {gname.get(k, n['name'])}"
        if n["kind"] == "gate":
            boxes.append(D.hexagon(a, yy, b - a, 28, "#FFF4CC", D.RED if k in SEQ else "#B8860B", 2))
            boxes.append(D.t((a + b) / 2, yy + 19, txt, 14, D.INK, True, "middle"))
        else:
            boxes.append(D.rect(a, yy, b - a, 28, "#FFFFFF", "none"))
            boxes.append(D.rect(X(n["start"]), yy, X(n["finish"]) - X(n["start"]), 28, "url(#wait)", D.RED if k in SEQ else D.EXTC, 2.5 if k in SEQ else 1.5))
            boxes.append(D.t(a + 8, yy + 19, txt, 14, D.INK, True, extra='paint-order="stroke" stroke="#FFFFFF" stroke-width="4"'))
    lanes.append(("External waits and decision gates", "#5B6473", y, used * 38 + 12))
    y += used * 38 + 16
    for ar in P["areas"]:
        ws = sorted((w for w in WPS.values() if w["area"] == ar["key"]), key=lambda w: (w["start"], w["finish"]))

        def ww(w):
            need = max(D.tw(f"{w['id']}  {'+'.join(short(m) for m in w['owners'])} · {w['sp']} SP", 13, True), 150) + 24
            return X(w["start"]), max(X(w["finish"]), X(w["start"]) + max(need, D.tw(w["name"], 13, True) + 22))
        used = 0
        for w, a, b, i in list(pack(ws, ww)):
            yy = y + 14 + i * RH
            used = max(used, i + 1)
            pos[w["id"]] = (a, b, yy, BH)
            col = ar["colour"]
            boxes.append(D.rect(a, yy, b - a, BH, "#FFFFFF", D.RED if w["sequence"] else col, 3.2 if w["sequence"] else 1.8, 5,
                                'stroke-dasharray="8 5"' if w["conditional"] else ""))
            for s, f in w["segs"]:
                boxes.append(D.rect(X(s), yy, max(5, X(f) - X(s)), 7, col))
            boxes.append(D.t(a + 8, yy + 23, w["id"], 14, col if col != "#E08A3C" else "#B5651D", True))
            boxes.append(D.t(a + 12 + D.tw(w["id"], 14, True), yy + 23, f"{'+'.join(short(m) for m in w['owners'])} · {w['sp']} SP", 13, D.MUTED, False))
            nm = D.wrap(w["name"], b - a - 14, 15, True, 1)[0]
            if nm.endswith("…"):
                nm2 = D.wrap(w["name"], b - a - 14, 13, True, 1)[0]
                boxes.append(D.t(a + 8, yy + 41, nm2, 13, D.INK, True))
            else:
                boxes.append(D.t(a + 8, yy + 41, nm, 15, D.INK, True))
            boxes.append(D.t(a + 8, yy + 56, f"{win(w)} · {w['hours']:.0f} h" + (" · part conditional" if w["conditional"] else ""), 12, D.MUTED))
            if w["sequence"]:
                boxes.append(D.rect(b - 30, yy - 9, 26, 17, D.RED, "none", 0, 8) + D.t(b - 17, yy + 4, "CS", 11, "#FFFFFF", True, "middle"))
        h = used * RH + 12
        lanes.append((f"{ar['key']}  {ar['name']}", ar["colour"], y, h))
        y += h + 4
    bottom = y + 26
    Wd = X(weeks) + 30
    bg = []
    for name, col, yy, h in lanes:
        key = name[0] if name[1:3] == "  " else None
        bg.append(D.rect(x0 - 6, yy, Wd - x0 - 10, h, LIGHT.get(key, "#F5F6F8")))
        bg.append(D.rect(20, yy, x0 - 30, h, col, "none", 0, 6))
        for i, l in enumerate(D.wrap(name, x0 - 56, 18, True, 4)):
            bg.append(D.t(34, yy + 28 + i * 23, l, 18, "#FFFFFF", True))
    for w in range(weeks + 1):
        bg.append(D.line(X(w), top + 28, X(w), bottom, "#C9D2E0" if w % 5 == 0 else "#E9EDF3", 1.4 if w % 5 == 0 else 0.8))
    for w in range(0, weeks, 5):
        bg.append(D.rect(X(w) + 1, top, min(5, weeks - w) * wk - 2, 26, D.NAVY if w < P["duration"] else "#B07A4A", "none", 0, 4))
        bg.append(D.t(X(w) + min(5, weeks - w) * wk / 2, top + 19, f"Weeks {w + 1}-{min(weeks, w + 5)}" if weeks - w > 2 else str(w + 1), 16, "#FFFFFF", True, "middle"))
    for m, lab in ((eng, "engineering-ready"), (fin, "planned finish")):
        bg.append(D.line(X(m["planned"]), msy, X(m["planned"]), bottom, D.NAVY, 2.4, 'stroke-dasharray="10 6"'))
    bg.append(D.line(X(fin["p80"]), msy - 18, X(fin["p80"]), bottom, D.ORANGE, 2.8, 'stroke-dasharray="10 6"'))
    bg.append(D.t(X(fin["p80"]) - 8, bottom - 10, f"commitment week {w1(fin['p80'])}", 16, "#8A4513", True, "end"))
    bg.append(D.t(X(eng["planned"]) - 8, bottom - 10, f"engineering-ready week {w1(eng['planned'])}", 16, D.NAVY, True, "end"))
    bg.append(D.t(X(fin["planned"]) + 8, bottom - 10, f"planned finish week {w1(fin['planned'])}", 16, D.NAVY, True))
    # links: critical sequence + the binding link of each package + external and gate links that are not implied by others
    by = defaultdict(list)
    for l in P["links"]:
        by[l["b"]].append(l)
    chosen = {}
    for b, ls in by.items():
        for l in ls:
            if l["critical"]:
                chosen[(l["a"], b)] = l
        m = [l for l in ls if l["a"].startswith("WP")]
        if m:
            l = min(m, key=lambda l: (l["slack"], not l["essential"], l["a"]))
            chosen[(l["a"], b)] = l
        for l in ls:
            if (l["a"][0] in "XG" or b[0] in "XG") and l["essential"]:
                chosen[(l["a"], b)] = l
    crit_l, norm, lane = [], [], defaultdict(int)
    for (a, b), l in sorted(chosen.items()):
        pa, pb = pos[a], pos[b]
        ss = any(s[0] == l["p"] and s[1] == l["k"] and s[2] == "SS" for s in l["support"])
        xa = min(max(X(N[l["p"]]["start" if ss else "finish"]), pa[0] + 10), pa[1] - 6)
        xb = min(max(X(N[l["k"]]["start"]), pb[0] + 10), pb[1] - 10)
        kind = "critical" if l["critical"] else l["cls"]
        if pa[2] == pb[2]:
            d = f"M{pa[1]:.1f},{pa[2] + pa[3] / 2:.1f} L{pb[0]:.1f},{pb[2] + pb[3] / 2:.1f}"
        else:
            down = pb[2] > pa[2]
            g = 1 if down else -1
            ya, yb = pa[2] + (pa[3] if down else 0), pb[2] + (0 if down else pb[3])
            dx = xb - xa
            if abs(dx) < 70:
                k = min(40, abs(yb - ya) * 0.5)
                d = f"M{xa:.1f},{ya:.1f} C{xa:.1f},{ya + g * k:.1f} {xb:.1f},{yb - g * k:.1f} {xb:.1f},{yb:.1f}"
            else:                                            # run in the gap next to the source, then straight to the target
                h, q = 1 if dx > 0 else -1, 8
                lane[(pa[2], g)] += 1
                yr = ya + g * (3 + 2.5 * (lane[(pa[2], g)] % 4))
                d = (f"M{xa:.1f},{ya:.1f} L{xa:.1f},{yr:.1f} L{xb - h * q:.1f},{yr:.1f} Q{xb:.1f},{yr:.1f} {xb:.1f},{yr + g * q:.1f} L{xb:.1f},{yb:.1f}")
        (crit_l if kind == "critical" else norm).append(D.path(d, kind, 1 if kind != "Mandatory" else 0.9))
    foot = legend(30, bottom + 40, [("critical", "Critical sequence (sets the end date with four members)"), ("Mandatory", "Mandatory dependency"), ("External", "External dependency"), ("Decision gate", "Decision dependency"), ("Conditional", "Optional or conditional")])
    foot += legend(30, bottom + 72, [("crit", "Package on the critical sequence (CS)"), ("idle", "Top strip = weeks with work; gap = no work"), ("cond", "Partly conditional (PD-09)"), ("ms", "Milestone with planned week"), ("gate", "Decision gate"), ("wait", "External wait (assumed length)"), ("hatch", "Schedule buffer")])
    foot.append(D.t(30, bottom + 104, f"Shown: {len(chosen)} of {len(P['links'])} links between packages, gates and waits: all critical links, the tightest link into each package, and external or decision links not already implied by another path. "
                    "Every link: technical network and workbook 03 (sheet Dependencies). Mn = member, SP = story points (2 h).", 15, D.MUTED))
    D.write(os.path.join(DIR, "Study_Planner_Dependency_Map_v4_Executive"), Wd, bottom + 124, o + bg + band + norm + crit_l + boxes + foot)


# --------------------------------------------------------------------------------------------- one area
def node_box(k, x, y, w, h, outside=True):
    n, o = N[k], []
    crit = k in SEQ
    if n["kind"] == "gate":
        o.append(D.hexagon(x, y, w, h, "#FFF4CC", D.RED if crit else "#B8860B", 3 if crit else 2))
        o.append(D.t(x + w / 2, y + 20, f"{k} · decision · {n['pd']}" if D.tw(f"{k} · decision · {n['pd']}", 13, True) < w - 34 else f"{k} · decision", 13, "#7A5B00", True, "middle"))
        for i, l in enumerate(D.wrap(n["name"], w - 34, 13, True, 3)):
            o.append(D.t(x + w / 2, y + 36 + i * 15, l, 13, D.INK, True, "middle"))
        o.append(D.t(x + w / 2, y + h - 9, f"planned W{w1(n['finish'])} · latest W{w1(n['finish'] + n['float'])}", 12, D.MUTED, False, "middle"))
        return o
    if n["kind"] == "ext":
        o.append(D.rect(x, y, w, h, "url(#wait)", D.RED if crit else D.EXTC, 3 if crit else 2, 4))
        o.append(D.rect(x + 5, y + 5, w - 10, h - 10, "#FFFFFF", "none", 0, 3, 'fill-opacity="0.88"'))
        o.append(D.t(x + 12, y + 22, f"{k} · external wait · {n['base']:g} week{'' if n['base'] == 1 else 's'} assumed", 13, D.EXTC, True))
        for i, l in enumerate(D.wrap(n["name"], w - 24, 14, True, 2)):
            o.append(D.t(x + 12, y + 41 + i * 17, l, 14, D.INK, True))
        o.append(D.t(x + 12, y + h - 10, win(n), 12, D.MUTED))
        return o
    col = AREA[WPS[n["wp"]]["area"]]["colour"]
    o.append(D.rect(x, y, w, h, "#FFFFFF", D.RED if crit else D.PURPLE if n["conditional"] else col, 3 if crit else 1.8, 5, 'stroke-dasharray="7 4"' if n["conditional"] else ""))
    o.append(D.rect(x + 2, y + 2, w - 4, 20, "#FBE9E9" if crit else LIGHT[WPS[n["wp"]]["area"]], "none", 0, 3))
    o.append(D.t(x + 9, y + 17, k, 14, D.RED if crit else D.INK, True))
    o.append(D.t(x + w - 9, y + 17, f"{short(n['owner'])} · {n['sp']} SP · {n['hours']:.0f} h · {win(n)}", 12.5, D.INK, False, "end"))
    for i, l in enumerate(D.wrap(n["name"], w - 18, 14, True, 2)):
        o.append(D.t(x + 9, y + 39 + i * 17, l, 14, D.INK, True))
    return o


def layers(ids, weight=None):
    """Column = longest path inside the drawn set."""
    s, memo = set(ids), {}

    def dep(k):
        if k not in memo:
            memo[k] = max([dep(p["id"]) + 1 for p in N[k]["preds"] if p["id"] in s] or [0])
        return memo[k]
    return {k: dep(k) for k in ids}


def area(key):
    ar = AREA[key]
    own = [k for w in WPS.values() if w["area"] == key for k in w["tasks"]]
    pulled = []
    for k in own:                                            # gates and waits that touch this area
        pulled += [p["id"] for p in N[k]["preds"] if p["id"][0] in "GX"] + [s for s in N[k]["succs"] if s[0] in "GX"]
    pulled = sorted(set(pulled))
    ids = own + pulled
    lay = layers(ids)
    inset = set(ids)
    for k in sorted(pulled, key=lambda k: -lay[k]):          # place a gate just before the first task that needs it
        nxt = [lay[s] for s in N[k]["succs"] if s in inset]
        if nxt and not any(p["id"] in inset for p in N[k]["preds"]):
            lay[k] = max(0, min(nxt) - 1)
    ncol = max(lay.values()) + 1
    BW, GX, x0, top, GAP = 300, 74, 190, 132, 14
    groups = [w["id"] for w in WPS.values() if w["area"] == key]
    if pulled:
        groups.append("gx")
    pos, y, bands = {}, top, []
    outside = lambda k: sorted({p["id"] for p in N[k]["preds"] if p["id"] not in inset})
    feeds = lambda k: sorted({s for s in N[k]["succs"] if s not in inset and s in TASKS})
    notes = {}
    for k in own:
        a, b = outside(k), feeds(k)
        notes[k] = [(l, D.NAVY if a else D.MUTED) for l in D.wrap("needs from other areas: " + (", ".join(a) or "none"), BW - 18, 12, False, 9)]
        notes[k] += [(l, D.MUTED) for l in D.wrap("feeds other areas: " + (", ".join(b) or "none"), BW - 18, 12, False, 9)]
    H = {k: (80 + 16 * len(notes[k]) if N[k]["kind"] == "task" else 92) for k in ids}
    for g in groups:
        mem = [k for k in ids if (g == "gx" and k in pulled) or (g != "gx" and k in TASKS and N[k]["wp"] == g)]
        cols = defaultdict(list)
        for k in sorted(mem, key=lambda k: (N[k]["start"], k)):
            cols[lay[k]].append(k)
        hh = max(sum(H[k] + GAP for k in v) for v in cols.values()) + 12
        for c, v in cols.items():
            yy = y + 12
            for k in v:
                pos[k] = (x0 + 16 + c * (BW + GX), yy)
                yy += H[k] + GAP
        bands.append((g, y, hh))
        y += hh + 6
    Wd, bottom = x0 + 16 + ncol * (BW + GX) - GX + 30, y
    o, links, crit = [], [], []
    tasks = [TASKS[k] for k in own]
    Wd = max(Wd, 1500)
    o.append(D.t(24, 44, f"Study Planner | Area {key}: {ar['name']}", 30, ar["colour"] if key != "J" else "#B5651D", True))
    o.append(D.t(24, 74, f"Baseline v4 · {len(groups) - bool(pulled)} work packages · {len(own)} tasks · {sum(t['sp'] for t in tasks)} SP · {sum(t['hours'] for t in tasks):.0f} h · weeks {w1(min(t['start'] for t in tasks))}-{w1(max(t['finish'] for t in tasks))} of {w1(P['duration'])}. "
                 "Left to right = logical order, not time scale. A red box without a red arrow waits for the same member, not for a task.", 17, D.MUTED))
    o += legend(24, 108, [("critical", "Critical sequence"), ("Mandatory", "Mandatory"), ("External", "External"), ("Decision gate", "Decision"), ("Conditional", "Optional / conditional"), ("gate", "Gate"), ("wait", "External wait")])
    for g, yy, hh in bands:
        o.append(D.rect(x0, yy, Wd - x0 - 16, hh, LIGHT[key] if g != "gx" else "#F5F6F8", "none", 0, 6))
        o.append(D.rect(20, yy, x0 - 28, hh, ar["colour"] if g != "gx" else "#5B6473", "none", 0, 6))
        ls = D.wrap(WPS[g]["name"] if g != "gx" else "Decision gates and external waits", x0 - 50, 15, True, 5)
        if g != "gx":
            o.append(D.t(32, yy + 26, g, 17, "#FFFFFF", True))
        for i, l in enumerate(ls):
            o.append(D.t(32, yy + (48 if g != "gx" else 26) + i * 19, l, 15, "#FFFFFF", True))
        if g != "gx":
            o.append(D.t(32, yy + 48 + len(ls) * 19 + 4, f"{WPS[g]['sp']} SP · {win(WPS[g])}", 13, "#FFFFFF"))
    n_in = defaultdict(int)
    inc, outg = defaultdict(list), defaultdict(list)
    for k in ids:
        for p in N[k]["preds"]:
            if p["id"] in inset:
                inc[k].append(p)
                outg[p["id"]].append(k)
    for k in ids:
        ps = sorted(inc[k], key=lambda p: pos[p["id"]][1])
        for i, p in enumerate(ps):
            xa, ya = pos[p["id"]][0] + BW, pos[p["id"]][1] + 30 + 12 * (sorted(outg[p["id"]], key=lambda s: pos[s][1]).index(k) % 5)
            xb, yb = pos[k][0], pos[k][1] + 24 + (i + 0.5) * (H[k] - 48) / len(ps) if len(ps) > 1 else pos[k][1] + H[k] / 2 - 10
            kind = "critical" if (p["id"], k) in SEQ_LINKS else p["cls"]
            c = min(60, max(30, (xb - xa) * 0.5))
            span = round((xb - xa - GX) / (BW + GX))
            if span <= 0:
                d = f"M{xa:.1f},{ya:.1f} C{xa + c:.1f},{ya:.1f} {xb - c:.1f},{yb:.1f} {xb:.1f},{yb:.1f}"
            else:                                            # long link: run in the gap above the target row
                yr = pos[k][1] - 7
                x1, x2 = xa + 26, xb - 26
                d = (f"M{xa:.1f},{ya:.1f} C{x1 + 8:.1f},{ya:.1f} {x1 - 4:.1f},{yr:.1f} {x1 + 24:.1f},{yr:.1f} L{x2 - 14:.1f},{yr:.1f} "
                     f"C{x2 + 8:.1f},{yr:.1f} {x2 - 6:.1f},{yb:.1f} {xb:.1f},{yb:.1f}")
            (crit if kind == "critical" else links).append(D.path(d, kind, 1 if kind == "critical" else 0.9))
            n_in[kind] += 1
    boxes = []
    for k in ids:
        x, yy = pos[k]
        boxes += node_box(k, x, yy, BW, H[k])
        if N[k]["kind"] == "task":
            boxes.append(D.line(x + 8, yy + 68, x + BW - 8, yy + 68, "#E4E8EF", 1))
            for i, (l, c) in enumerate(notes[k]):
                boxes.append(D.t(x + 9, yy + 84 + i * 16, l, 12, c))
    D.write(os.path.join(DIR, f"Study_Planner_Dependency_Map_v4_Area_{key}"), Wd, bottom + 16, o + links + crit + boxes, 1.4)


# --------------------------------------------------------------------------------------------- complete network
def technical():
    ids = list(N)
    lay = layers(ids)
    succ = defaultdict(list)
    for k in ids:
        for p in N[k]["preds"]:
            succ[p["id"]].append(k)
    cols = defaultdict(list)
    akey = lambda k: "ABCDEFGHIJ".index(WPS[N[k]["wp"]]["area"]) if k in TASKS else 11
    for k in ids:
        cols[lay[k]].append(k)
    order = {}
    for c in sorted(cols):
        cols[c].sort(key=lambda k: (akey(k), k))
        for i, k in enumerate(cols[c]):
            order[k] = i / len(cols[c])
    for it in range(12):                                     # barycentre ordering to reduce crossings
        for c in (sorted(cols) if it % 2 == 0 else sorted(cols, reverse=True)):
            def bc(k):
                nb = [order[p["id"]] for p in N[k]["preds"]] if it % 2 == 0 else [order[s] for s in succ[k]]
                return sum(nb) / len(nb) if nb else order[k]
            cols[c].sort(key=lambda k: (bc(k), k))
            for i, k in enumerate(cols[c]):
                order[k] = (i + 0.5) / len(cols[c])
    BW, BH, GX, GY, x0, top = 236, 58, 120, 16, 30, 150
    tall = max(len(v) for v in cols.values())
    HH = tall * (BH + GY)
    pos = {}
    for c, v in cols.items():
        gap = min(HH / len(v), (BH + GY) * 2.2)
        y = top + (HH - gap * len(v)) / 2
        for k in v:
            pos[k] = (x0 + c * (BW + GX), y)
            y += gap
    Wd = x0 + (max(cols) + 1) * (BW + GX) - GX + 30
    n_links = sum(len(N[k]["preds"]) for k in ids)
    o = [D.t(30, 52, "Study Planner | Complete technical dependency network, baseline v4", 38, D.NAVY, True),
         D.t(30, 88, f"{len(TASKS)} tasks, {K['gates']} decision gates, {K['externals']} external waits and all {n_links} links. Left to right = logical order, not time scale. Box colour = development area. "
             "Start-to-start links are marked SS. Print on A0 or open the SVG or PDF.", 20, D.MUTED)]
    o += legend(30, 124, [("critical", "Critical sequence"), ("Mandatory", "Mandatory"), ("External", "External"), ("Decision gate", "Decision"), ("Conditional", "Optional / conditional")])
    xx = 1080
    for a in P["areas"]:
        o.append(D.rect(xx, 110, 24, 16, a["colour"]) + D.t(xx + 32, 124, a["name"], 15))
        xx += 62 + D.tw(a["name"], 15)
    links, crit, boxes = [], [], []
    for k in ids:
        ps = sorted(N[k]["preds"], key=lambda p: pos[p["id"]][1])
        for i, p in enumerate(ps):
            xa, ya = pos[p["id"]][0] + BW, pos[p["id"]][1] + BH / 2
            xb, yb = pos[k][0], pos[k][1] + (i + 1) * BH / (len(ps) + 1)
            kind = "critical" if (p["id"], k) in SEQ_LINKS else p["cls"]
            d = f"M{xa:.1f},{ya:.1f} C{xa + 64:.1f},{ya:.1f} {xb - 64:.1f},{yb:.1f} {xb:.1f},{yb:.1f}"
            (crit if kind == "critical" else links).append(D.path(d, kind, 1 if kind == "critical" else 0.62, None if kind == "critical" else 1.3))
            if p["type"] == "SS":
                links.append(D.t(xb - 8, yb - 5, "SS" + (f"+{p['lag']:g}w" if p["lag"] else ""), 11, D.MUTED, True, "end"))
    for k in ids:
        x, y = pos[k]
        n, cr = N[k], k in SEQ
        if n["kind"] == "gate":
            boxes.append(D.hexagon(x, y, BW, BH, "#FFF4CC", D.RED if cr else "#B8860B", 2))
        elif n["kind"] == "ext":
            boxes.append(D.rect(x, y, BW, BH, "#E3ECF6", D.RED if cr else D.EXTC, 3 if cr else 1.6, 3))
        else:
            col = AREA[WPS[n["wp"]]["area"]]["colour"]
            boxes.append(D.rect(x, y, BW, BH, "#FFFFFF", D.RED if cr else col, 3 if cr else 1.4, 4, 'stroke-dasharray="6 4"' if n["conditional"] else ""))
            boxes.append(D.rect(x, y, 8, BH, col, "none", 0, 2))
        tx = x + (20 if n["kind"] == "gate" else 14)
        info = f"{short(n['owner'])} · {n['sp']} SP · {win(n)}" if n["kind"] == "task" else (f"{n['base']:g} wk · {win(n)}" if n["kind"] == "ext" else f"W{w1(n['finish'])}")
        boxes.append(D.t(tx, y + 16, k, 13, D.RED if cr else D.INK, True) + D.t(x + BW - (18 if n["kind"] == "gate" else 7), y + 16, info, 11.5, D.MUTED, False, "end"))
        for i, l in enumerate(D.wrap(n["name"], BW - (40 if n["kind"] == "gate" else 22), 12.5, False, 2)):
            boxes.append(D.t(tx, y + 33 + i * 15, l, 12.5))
    D.write(os.path.join(DIR, "Study_Planner_Dependency_Map_v4_Technical_Network"), Wd, top + HH + 30, o + links + crit + boxes, 1.0)


if __name__ == "__main__":
    os.makedirs(DIR, exist_ok=True)
    for a in sys.argv[1:] or ["executive", "technical"] + list(AREA):
        {"executive": executive, "technical": technical}.get(a, lambda: area(a))()
