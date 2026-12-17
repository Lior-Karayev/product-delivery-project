#!/usr/bin/env python3
"""Compute baseline v4 once and write planning_summary.json. Every artifact reads that file, so they cannot disagree."""
import hashlib
import json
import os
import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor

import context as C
import engine as E
import scope as S
import wbs as W

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(os.path.dirname(HERE)), "planning_baseline_v4")
BASE_ITER, SCEN_ITER = 1500, 500
AI = {"AI", "AIQ"}
CORE_REBUILD = {"05.03", "08.01", "08.02", "08.03", "08.04", "08.05", "08.06"}
NO_INSTITUTION = ("X-04", "X-07", "X-08", "32.05", "42.01", "42.02", "42.03", "42.04", "43.04")


def caps(h=15.0, **kw):
    c = {m: h * E.UTILISATION for m in E.MEMBERS}
    for k, v in kw.items():
        c[k.replace("_", " ")] = v * E.UTILISATION
    return c


CROSS = {**W.SKILLS, "AI": ["Member 3", "Member 4", "Member 1", "Member 2"], "DATA": ["Member 3", "Member 4", "Member 1", "Member 2"]}
FIFTH = {k: (v + ["Member 5"] if v[0] in ("Member 3", "Member 4") or k == "QA" else v) for k, v in W.SKILLS.items()}
SCENARIOS = [  # id, group, text, network kwargs, skills
    ("S-01", "Team availability", "12 h per member per week instead of 15", dict(capacity=caps(12)), None),
    ("S-02", "Team availability", "10 h per member per week", dict(capacity=caps(10)), None),
    ("S-03", "Team availability", "Member 4 gives half the hours from the start", dict(capacity=caps(15, Member_4=7.5)), None),
    ("S-04", "AI complexity", "AI and AI evaluation tasks need 50% more effort", dict(scale="ai50"), None),
    ("S-05", "Institutional approval", "Moodle approval takes 8 weeks longer (28 weeks)", dict(ext={"X-04": 28}), None),
    ("S-06", "Institutional approval", "Moodle approval takes 26 weeks longer (46 weeks)", dict(ext={"X-04": 46}), None),
    ("S-07", "Effort", "All work needs 25% more effort (2.5 h/SP)", dict(hps=2.5), None),
    ("S-08", "Effort", "All work needs 50% more effort (3.0 h/SP)", dict(hps=3.0), None),
    ("S-09", "Effort", "Work is faster than planned (1.5 h/SP)", dict(hps=1.5), None),
    ("S-10", "Effort", "v3 code cannot be reused: core migration and features cost three times as much", dict(scale="core3"), None),
    ("S-11", "Scope", "Conditional work (36.03-36.05) is not built", dict(conditional=False), None),
    ("S-12", "Resources", "Members 1 and 2 are trained to cover AI and data tasks", dict(), "cross"),
    ("S-13", "Resources", "A fifth member for backend, AI and integration (hypothetical)", dict(capacity=dict(caps(), **{"Member 5": 15 * E.UTILISATION})), "fifth"),
    ("S-14", "Combined", "12 h per week, 2.5 h/SP and approval after 46 weeks", dict(capacity=caps(12), hps=2.5, ext={"X-04": 46}), None),
    ("S-15", "Acceptance", "No institution joins: final acceptance without the institutional pilot (needs a PM decision)", dict(without=NO_INSTITUTION), None),
]
SCALES = {"ai50": lambda t: 1.5 if t["disc"] in AI else 1.0, "core3": lambda t: 3.0 if t["id"] in CORE_REBUILD else 1.0}


def date(lv, ids):
    v = [lv["finish"][p] for p in ids if p in lv["finish"]]
    return max(v) if v else None


def run_scenario(a):
    sid, kw, skills, base = a
    kw = dict(kw)
    if isinstance(kw.get("scale"), str):
        kw["scale"] = SCALES[kw["scale"]]
    nodes, cap = E.network(**kw)
    lv = E.level(nodes, cap, SCEN_ITER, seed=11, skills={"cross": CROSS, "fifth": FIFTH}.get(skills), base=base)
    return sid, dict(final=date(lv, W.MS[W.FINAL]["preds"]), engineering=date(lv, W.MS[W.ENGINEERING]["preds"]),
                     student=date(lv, W.MS["EM-13"]["preds"]))


def classify(cs):
    for c in ("Mandatory", "External", "Decision gate", "Optional", "Conditional"):
        if c in cs:
            return c


def reduce_links(links, keep):
    succ = defaultdict(set)
    for a, b in links:
        succ[a].add(b)

    def reach(a, b):
        st, seen = [x for x in succ[a] if x != b], set()
        while st:
            x = st.pop()
            if x == b:
                return True
            if x not in seen:
                seen.add(x)
                st += succ[x]
        return False
    return {(a, b): (a, b) in keep or not reach(a, b) for a, b in links}


def fingerprint():
    """Hash of everything the schedule depends on; an unchanged plan is not recomputed."""
    h = hashlib.sha256()
    for f in ("scope.py", "wbs.py", "engine.py", "plan.py"):
        h.update(open(os.path.join(HERE, f), "rb").read())
    return h.hexdigest()[:16]


def main(force=False):
    path = os.path.join(OUT, "planning_summary.json")
    if not force and os.path.exists(path):
        old = json.load(open(path, encoding="utf-8"))
        if old.get("inputs") == fingerprint():
            print("plan is up to date")
            return old
    nodes, cap = E.network()
    cp, logical_end = E.cpm(nodes)
    lv = E.level(nodes, cap, BASE_ITER)
    fl = E.levelled_float(nodes, lv)
    seq = E.chain(nodes, lv, "44.05")
    seq_ids = {k for k, _ in seq}
    jobs = [(s[0], s[3], s[4], lv["prio"]) for s in SCENARIOS]
    with ProcessPoolExecutor(max_workers=max(1, min(6, (os.cpu_count() or 2) // 2))) as ex:
        fut = ex.map(run_scenario, jobs)
        sim = E.simulate(nodes, lv, {m["id"]: m["preds"] for m in W.MS.values()})
        scen = dict(fut)
    load = E.weekly_load(nodes, lv)
    succ = defaultdict(list)
    for k, n in nodes.items():
        for p in n["preds"]:
            succ[p["id"]].append(k)
    N = {}
    for k, n in nodes.items():
        d = dict(id=k, kind=n["kind"], name=n["name"], start=lv["start"][k], finish=lv["finish"][k], owner=lv["owner"][k],
                 float=fl[k], critical=fl[k] < 0.02, sequence=k in seq_ids, es=cp[k]["es"], ef=cp[k]["ef"], ls=cp[k]["ls"],
                 lf=cp[k]["lf"], tf=cp[k]["tf"], ff=cp[k]["ff"], cp=cp[k]["tf"] < 1e-6, hours=n["hours"],
                 preds=[{x: p[x] for x in ("id", "type", "lag", "cls", "raw")} for p in n["preds"]], succs=sorted(succ[k]))
        if n["kind"] == "task":
            tests = sorted({a for r in n["reqs"] for a in S.TESTS_OF.get(r, [])}, key=lambda a: int(a[3:]))
            d.update(wp=n["wp"], disc=n["disc"], dod=n["dod"], sp=n["sp"], unc=n["unc"], reqs=n["reqs"], tests=tests,
                     risks=n["risks"], conditional=n["conditional"])
        elif n["kind"] == "ext":
            d.update(party=n["party"], low=n["low"], base=n["base"], high=n["high"], xkind=n["xkind"])
        else:
            d.update(pd=n["pd"], approver=n["approver"], blocks=n["blocks"])
        N[k] = d
    wps = {}
    for w in W.WP.values():
        ch = [N[t] for t in W.TASKS if W.TASKS[t]["wp"] == w["id"]]
        by = Counter()
        for t in ch:
            by[t["owner"]] += t["sp"]
        segs = []
        for a, b in sorted((t["start"], t["finish"]) for t in ch):
            if segs and a <= segs[-1][1] + 0.75:
                segs[-1][1] = max(segs[-1][1], b)
            else:
                segs.append([a, b])
        wps[w["id"]] = dict(id=w["id"], area=w["area"], name=w["name"], reqs=w["reqs"], risks=w["risks"], sp=sum(t["sp"] for t in ch),
                            hours=sum(t["hours"] for t in ch), n=len(ch), start=min(t["start"] for t in ch), finish=max(t["finish"] for t in ch),
                            segs=segs, owners=sorted(by), lead=max(by, key=lambda m: (by[m], m)), split=dict(by),
                            es=min(t["es"] for t in ch), lf=max(t["lf"] for t in ch), float=min(t["float"] for t in ch),
                            critical=any(t["critical"] for t in ch), sequence=any(t["sequence"] for t in ch),
                            conditional=any(t["conditional"] for t in ch), tasks=[t["id"] for t in ch])
    key = lambda k: N[k]["wp"] if k in W.TASKS else k
    agg = {}
    for k, n in N.items():
        for p in n["preds"]:
            a, b = key(p["id"]), key(k)
            if a == b:
                continue
            slack = n["start"] - (N[p["id"]]["finish"] if p["type"] == "FS" else N[p["id"]]["start"]) - p["lag"]
            e = agg.setdefault((a, b), dict(a=a, b=b, support=[], slack=1e9, classes=set(), critical=False))
            e["support"].append([p["id"], k, p["type"], p["lag"], p["cls"]])
            e["classes"].add(p["cls"])
            if slack < e["slack"]:
                e.update(slack=slack, p=p["id"], k=k)
            if p["id"] in seq_ids and k in seq_ids and slack < 1e-4:
                e["critical"] = True
    keep = {k for k, e in agg.items() if e["critical"]}
    shown = reduce_links(list(agg), keep)
    links = [dict(a=e["a"], b=e["b"], p=e["p"], k=e["k"], slack=max(0.0, e["slack"]), cls=classify(e["classes"]), critical=e["critical"],
                  essential=shown[k], support=e["support"]) for k, e in sorted(agg.items())]
    ms = {}
    for m in W.MS.values():
        f = max(N[p]["finish"] for p in m["preds"])
        drv = max(m["preds"], key=lambda p: N[p]["finish"])
        ms[m["id"]] = dict({x: m[x] for x in ("id", "name", "objective", "deliver", "entry", "exit", "approver", "risks", "short", "preds")},
                           planned=f, p50=sim[m["id"]][50], p80=sim[m["id"]][80], p90=sim[m["id"]][90], buffer=sim[m["id"]][80] - f,
                           earliest=max(N[p]["ef"] for p in m["preds"]), driver=drv,
                           reqs=[r["id"] for r in S.IN_SCOPE if r["ms"] == m["id"]])
    tot = sum(sum(v) for v in load.values())
    # weeks the approval may take longer before the end moves: latest start of every follower that needs its finish
    approval_float = min(N[k]["start"] + N[k]["float"] - p["lag"] for k, n in nodes.items() for p in n["preds"]
                         if p["id"] == "X-04" and p["type"] == "FS") - N["X-04"]["finish"]
    end = lv["end"]
    cls = Counter(r["cls"] for r in S.FR + S.NFR)
    T = [n for n in N.values() if n["kind"] == "task"]
    counts = dict(fr_total=len(S.FR), nfr=len(S.NFR), req_total=len(S.FR) + len(S.NFR), in_scope=len(S.IN_SCOPE),
                  confirmed=cls["C"], proposed=cls["P"], conditional=cls["X"], future=cls["F"], out=cls["O"],
                  expansion=len(S.EXPANSION), expansion_in_scope=sum(r["cls"] in "CPX" for r in S.EXPANSION),
                  at_total=len(S.AT), at_new=sum(a["change"] == "new" for a in S.AT), at_amended=sum(a["change"] == "amended" for a in S.AT),
                  wp=len(W.WP), tasks=len(T), sp=sum(t["sp"] for t in T), hours=sum(t["hours"] for t in T),
                  sp_conditional=sum(t["sp"] for t in T if t["conditional"]), gates=len(W.GATES), externals=len(W.EXT), milestones=len(W.MS),
                  links=sum(len(n["preds"]) for n in N.values()))
    link_cls = Counter(p["cls"] for n in N.values() for p in n["preds"])
    build_end = ms["EM-10"]["planned"]
    util = {m: dict(hours=sum(v), sp=sum(t["sp"] for t in T if t["owner"] == m), avg=sum(v) / (end * E.CAPACITY), peak=max(v) / E.CAPACITY,
                    until_rc1=sum(v[:int(build_end)]) / (int(build_end) * E.CAPACITY)) for m, v in load.items()}
    disc = defaultdict(lambda: [0, 0])
    for t in T:
        disc[t["disc"]][0] += t["sp"]
        disc[t["disc"]][1] += 1
    cpath = sorted((k for k in N if N[k]["cp"]), key=lambda k: (N[k]["es"], N[k]["ef"]))
    out = dict(inputs=fingerprint(), baseline=C.BASELINE, date=C.BASELINE_DATE, course=C.COURSE, hours_per_sp=E.HOURS_PER_SP, capacity=E.CAPACITY,
               utilisation_target=E.UTILISATION, counts=counts, link_classes=dict(link_cls), logical_duration=logical_end, duration=end,
               commitment=ms[W.FINAL]["p80"], engineering=ms[W.ENGINEERING]["planned"], engineering_commitment=ms[W.ENGINEERING]["p80"],
               project_buffer=ms[W.FINAL]["buffer"], approval_float=approval_float, avg_utilisation=tot / (end * E.CAPACITY * len(E.MEMBERS)),
               utilisation=util, weekly_load=load, disciplines={W.DISC[k]: v for k, v in disc.items()}, nodes=N, wps=wps, links=links,
               milestones=ms, critical_path=cpath, critical_sequence=[[k, why] for k, why in seq],
               areas=[dict(key=a, name=b, colour=c) for a, b, c in W.AREAS],
               scenarios=[dict(id=s[0], group=s[1], text=s[2], **scen[s[0]], delta=scen[s[0]]["final"] - end) for s in SCENARIOS])
    os.makedirs(OUT, exist_ok=True)
    json.dump(out, open(os.path.join(OUT, "planning_summary.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"planned {end:.1f} wk, commitment {out['commitment']:.1f} wk, engineering {out['engineering']:.1f}/{out['engineering_commitment']:.1f}, "
          f"approval float {out['approval_float']:.1f}, SP {counts['sp']}, tasks {counts['tasks']}")
    return out


if __name__ == "__main__":
    o = main("--force" in sys.argv)
    for m in o["milestones"].values():
        print(m["id"], m["short"], round(m["earliest"], 1), round(m["planned"], 1), round(m["p80"], 1))
    for s in o["scenarios"]:
        print(s["id"], s["text"], *(round(s[k], 1) if s[k] is not None else None for k in ("engineering", "student", "final", "delta")))
    print({m: {a: round(b, 2) for a, b in v.items()} for m, v in o["utilisation"].items()})
    print("logical", round(o["logical_duration"], 1), o["critical_path"])
    print("sequence", " ".join(k for k, _ in o["critical_sequence"]))
