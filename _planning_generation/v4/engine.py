"""Baseline v4 scheduling engine.

1. cpm()       logical critical path: dependencies only, unlimited people -> ES/EF/LS/LF, total and free float
2. level()     resource-levelled schedule: one task at a time per member, skills, independent testing
3. chain()     resource-constrained critical sequence (the chain that sets the end date in the levelled plan)
4. simulate()  schedule buffers from a Monte Carlo run over estimate and waiting-time uncertainty

Time is measured in project weeks from the v4 kick-off (0.0). No calendar dates (DEC-14).
No project length, package count, milestone name or diagram size is assumed here: all come from wbs.py.
"""
import random
from collections import defaultdict

import numpy as np

import wbs as W

MEMBERS = ["Member 1", "Member 2", "Member 3", "Member 4"]
CAPACITY = 15.0            # A-01 h/week per member
UTILISATION = 0.85         # A-03 share of capacity planned for backlog tasks
HOURS_PER_SP = 2.0         # A-02
EPS = 1e-6
SPREAD = {"L": (0.85, 1.0, 1.20), "M": (0.80, 1.0, 1.40), "H": (0.70, 1.0, 1.80)}   # A-33
COMMON = (0.90, 1.00, 1.25)                                                           # A-33 shared estimating error


def network(hps=HOURS_PER_SP, capacity=None, scale=None, ext=None, conditional=True, drop_optional=False, extra=None,
            without=()):
    """Return nodes: id -> dict(dur, preds, ...). `scale`(task) -> effort factor; `ext` id -> weeks."""
    cap = capacity or {m: CAPACITY * UTILISATION for m in MEMBERS}
    nodes = {}
    for t in W.TASKS.values():
        if (t["conditional"] and not conditional) or t["id"] in without:
            continue
        hours = t["sp"] * hps * (scale(t) if scale else 1.0)
        nodes[t["id"]] = dict(t, hours=hours, ext=False)
    for x in W.EXT.values():
        if x["id"] not in without:
            nodes[x["id"]] = dict(x, hours=0.0, ext=True, dur=(ext or {}).get(x["id"], x["base"]))
    for g in W.GATES.values():
        if not conditional and g["id"] in ("G-10", "G-11"):
            pass                                             # decisions are still taken; only the build is removed
        if g["id"] not in without:
            nodes[g["id"]] = dict(g, hours=0.0, ext=True, dur=0.0)
    for k, n in (extra or {}).items():
        nodes[k] = dict(n)
    for n in nodes.values():
        n["preds"] = [p for p in n["preds"] if p["id"] in nodes and not (drop_optional and p["cls"] == "Optional")]
        if not n["ext"]:
            n["dur"] = n["hours"] / (sum(cap.values()) / len(cap))
    return nodes, cap


def topo(nodes):
    indeg = {k: len(n["preds"]) for k, n in nodes.items()}
    succ = defaultdict(list)
    for k, n in nodes.items():
        for p in n["preds"]:
            succ[p["id"]].append((k, p))
    ready, order = sorted(k for k, d in indeg.items() if d == 0), []
    while ready:
        k = ready.pop(0)
        order.append(k)
        for s, _ in succ[k]:
            indeg[s] -= 1
            if indeg[s] == 0:
                ready.append(s)
    if len(order) != len(nodes):
        raise ValueError("circular dependency: " + ", ".join(sorted(set(nodes) - set(order))[:8]))
    return order, succ


def cpm(nodes):
    order, succ = topo(nodes)
    r = {}
    for k in order:
        n = nodes[k]
        es = 0.0
        for p in n["preds"]:
            q = r[p["id"]]
            es = max(es, (q["ef"] if p["type"] == "FS" else q["es"]) + p["lag"])
        r[k] = dict(es=es, ef=es + n["dur"])
    end = max(x["ef"] for x in r.values())
    for k in reversed(order):
        d, lf, ff = nodes[k]["dur"], end, end - r[k]["ef"]
        for s, p in succ[k]:
            if p["type"] == "FS":
                lf = min(lf, r[s]["ls"] - p["lag"])
                ff = min(ff, r[s]["es"] - p["lag"] - r[k]["ef"])
            else:
                lf = min(lf, r[s]["ls"] - p["lag"] + d)
                ff = min(ff, r[s]["es"] - p["lag"] - r[k]["es"])
        r[k].update(lf=lf, ls=lf - d, tf=max(0.0, lf - r[k]["ef"]), ff=max(0.0, ff))
    return r, end


def _sgs(nodes, cap, succ_count, prio, skills, independent=True):
    """Serial schedule generation with gap filling."""
    start, finish, owner = {}, {}, {}
    cal = {m: [] for m in cap}                                 # sorted busy intervals
    waiting = {k: len(n["preds"]) for k, n in nodes.items()}
    ready = [k for k, d in waiting.items() if d == 0]
    while ready:
        k = min(ready, key=lambda i: (prio[i], i))
        ready.remove(k)
        n = nodes[k]
        es = 0.0
        for p in n["preds"]:
            es = max(es, (finish[p["id"]] if p["type"] == "FS" else start[p["id"]]) + p["lag"])
        if n["ext"]:
            start[k], finish[k], owner[k] = es, es + n["dur"], n.get("party") or n.get("approver")
        else:
            who = [m for m in skills[n["disc"]] if cap.get(m, 0) > 0] or [m for m in cap if cap[m] > 0]
            if independent and n["disc"] == "QA":
                authors = {owner[p["id"]] for p in n["preds"]
                           if p["id"] in W.TASKS and W.TASKS[p["id"]]["wp"] == n["wp"] and W.TASKS[p["id"]]["disc"] in W.BUILD}
                who = [m for m in who if m not in authors] or who
            best = None
            for rank, m in enumerate(who):
                d, s = n["hours"] / cap[m], es
                at = 0
                for i, (a, b) in enumerate(cal[m]):
                    if s + d <= a + EPS:
                        at = i
                        break
                    s = max(s, b)
                    at = i + 1
                key = (round(s + d, 6), rank)
                if best is None or key < best[0]:
                    best = (key, m, s, d, at)
            _, m, s, d, at = best
            cal[m].insert(at, (s, s + d))
            start[k], finish[k], owner[k] = s, s + d, m
        for s2 in succ_count[k]:
            waiting[s2] -= 1
            if waiting[s2] == 0:
                ready.append(s2)
    return start, finish, owner


def targets(m):
    return W.MS[m]["preds"] if m in W.MS else [m]


def delivery_rank(nodes):
    """Rank of the first milestone (in delivery order) that needs a node."""
    rank = {}
    for i, (m, _) in enumerate(W.DELIVERY_ORDER + [(W.FINAL, 0)]):
        stack = [p for p in targets(m) if p in nodes]
        while stack:
            k = stack.pop()
            if k in rank:
                continue
            rank[k] = i
            stack += [p["id"] for p in nodes[k]["preds"]]
    for k in nodes:
        rank.setdefault(k, len(W.DELIVERY_ORDER))
    return rank


def level(nodes, cap, iterations=400, seed=4, skills=None, base=None):
    """Best of many priority orders (deterministic for a given seed).

    Objective: project end first, then the engineering gate, then early capability milestones (DEC-31).
    """
    skills = skills or W.SKILLS
    crit, end = cpm(nodes)
    _, succ = topo(nodes)
    sc = {k: [s for s, _ in succ[k]] for k in nodes}
    rnd = random.Random(seed)
    rank = delivery_rank(nodes)
    start = {k: rank[k] * 6.0 + crit[k]["ls"] for k in nodes}
    cur = {k: (base or start).get(k, start[k]) for k in nodes}
    watch = [(targets(m), w) for m, w in W.DELIVERY_ORDER] + [(W.MS[W.ENGINEERING]["preds"], 0.15)]

    def run(prio):
        st, fi, ow = _sgs(nodes, cap, sc, prio, skills)
        score = max(fi.values()) + sum(w * max([fi[p] for p in ps if p in fi] or [0]) for ps, w in watch)
        return score, st, fi, ow
    best = run(cur)
    for step in (2.0, 4.0, 10.0, 30.0):
        c_prio = {k: rank[k] * step + crit[k]["ls"] for k in nodes}
        c = run(c_prio)
        if c[0] < best[0] - EPS:
            best, cur = c, c_prio
    width = 6.0
    for i in range(iterations):
        w = width * (1 - i / max(1, iterations)) + 0.5
        share = (0.25, 0.08, 0.03)[i % 3]
        cand = {k: v + (rnd.gauss(0, w) if rnd.random() < share else 0) for k, v in cur.items()}
        c = run(cand)
        if c[0] < best[0] - 1e-9:
            best, cur = c, cand
    return dict(start=best[1], finish=best[2], owner=best[3], prio=cur, end=max(best[2].values()))


def resource_links(nodes, lv):
    by = defaultdict(list)
    for k in nodes:
        if not nodes[k]["ext"]:
            by[lv["owner"][k]].append(k)
    out = []
    for m, ks in by.items():
        ks.sort(key=lambda k: lv["start"][k])
        out += list(zip(ks, ks[1:]))
    return out


def levelled_float(nodes, lv):
    """Total float in the levelled plan: dependencies plus the order of work of each member."""
    succ = defaultdict(list)
    for k, n in nodes.items():
        for p in n["preds"]:
            succ[p["id"]].append((k, p["type"], p["lag"]))
    for a, b in resource_links(nodes, lv):
        succ[a].append((b, "FS", 0.0))
    ls, out = {}, {}
    for k in sorted(nodes, key=lambda k: (lv["start"][k], lv["finish"][k], len(nodes) if nodes[k]["ext"] else 0), reverse=True):
        _ls(k, nodes, lv, succ, ls)
    for k in nodes:
        out[k] = max(0.0, ls[k] - lv["start"][k])
    return out


def _ls(k, nodes, lv, succ, ls):
    if k in ls:
        return ls[k]
    d = lv["finish"][k] - lv["start"][k]
    v = lv["end"] - d
    for s, typ, lag in succ[k]:
        x = _ls(s, nodes, lv, succ, ls) - lag
        v = min(v, x - d if typ == "FS" else x)
    ls[k] = v
    return v


def chain(nodes, lv, target):
    """Trace the sequence that sets the date of `target`: each step is (node, reason of the link to the next)."""
    prev_of = {b: a for a, b in resource_links(nodes, lv)}
    k, out = target, [(target, "")]
    while lv["start"][k] > EPS:
        st, cand = lv["start"][k], []
        for p in nodes[k]["preds"]:
            t = (lv["finish"] if p["type"] == "FS" else lv["start"])[p["id"]] + p["lag"]
            if abs(t - st) < 1e-4:
                cand.append((0 if p["type"] == "FS" else 1, p["id"], "external" if p["id"].startswith("X-") else
                             "decision" if p["id"].startswith("G-") else "dependency"))
        q = prev_of.get(k)
        if q and abs(lv["finish"][q] - st) < 1e-4:
            cand.append((2, q, "same member"))
        if not cand:
            raise ValueError(f"no driver found for {k} at {st}")
        _, k, why = min(cand)
        out.append((k, why))
    return out[::-1]


def simulate(nodes, lv, watch, runs=6000, seed=4):
    """Monte Carlo on the levelled plan with the order of work fixed. Returns percentiles per watched list of nodes."""
    rng = np.random.default_rng(seed)
    preds = {k: [(p["id"], p["type"], p["lag"]) for p in n["preds"]] for k, n in nodes.items()}
    for a, b in resource_links(nodes, lv):
        preds[b].append((a, "FS", 0.0))
    common = rng.triangular(*COMMON, runs)
    S, F = {}, {}
    todo = sorted(nodes, key=lambda k: (lv["start"][k], lv["finish"][k]))
    todo_set = set(todo)
    while todo:
        rest = []
        for k in todo:
            if any(p in todo_set for p, _, _ in preds[k]):
                rest.append(k)
                continue
            n = nodes[k]
            s = np.zeros(runs)
            for p, typ, lag in preds[k]:
                s = np.maximum(s, (F if typ == "FS" else S)[p] + lag)
            d0 = lv["finish"][k] - lv["start"][k]
            if n["ext"]:
                d = rng.triangular(n["low"], n["base"], max(n["high"], n["base"] + 1e-6), runs) if d0 > 0 and n["low"] < n["high"] else d0
            else:
                d = d0 * rng.triangular(*SPREAD[n["unc"]], runs) * common
            S[k], F[k] = s, s + d
            todo_set.discard(k)
        if len(rest) == len(todo):
            raise ValueError("cycle in levelled network")
        todo = rest
    out = {}
    for name, ks in watch.items():
        v = np.max([F[k] for k in ks], axis=0)
        out[name] = {q: float(np.percentile(v, q)) for q in (50, 80, 90)}
    return out


def weekly_load(nodes, lv):
    n = int(np.ceil(lv["end"])) + 1
    load = {m: [0.0] * n for m in MEMBERS}
    for k, t in nodes.items():
        if t["ext"]:
            continue
        a, b = lv["start"][k], lv["finish"][k]
        for w in range(int(a), min(n, int(b) + 1)):
            ov = max(0.0, min(b, w + 1) - max(a, w))
            load[lv["owner"][k]][w] += ov / (b - a) * t["hours"]
    return load
