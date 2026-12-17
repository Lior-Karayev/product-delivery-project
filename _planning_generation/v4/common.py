"""Shared access to the computed plan and small text helpers."""
import json
import math
import os

import context as C
import scope as S
import wbs as W

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "planning_baseline_v4")
P = json.load(open(os.path.join(OUT, "planning_summary.json"), encoding="utf-8"))
V3 = json.load(open(os.path.join(ROOT, "_planning_generation", "planning_summary.json"), encoding="utf-8"))
N, WPS, MS, K = P["nodes"], P["wps"], P["milestones"], P["counts"]
TASKS = {k: n for k, n in N.items() if n["kind"] == "task"}
V3_STATE = {**{f"FR-0{a}": "Implemented in v3 (simulated)" for a in ("1.1", "1.2", "1.3")}, "FR-01.4": "Implemented in v3",
            **{r: "Implemented in v3" for r in ("FR-02.1", "FR-02.2", "FR-02.3", "FR-03.1", "FR-03.2", "FR-03.3", "FR-04.1", "FR-04.2", "FR-05.1")},
            **{r: "Planned in v3, not built" for r in ("FR-03.4", "FR-03.5", "FR-04.3", "FR-04.4", "FR-05.2")}}


def w1(x):
    return f"{x:.1f}"


def win(n):
    """Weeks in which a node is planned: 'W12' or 'W12-W14' (W1 = first project week)."""
    a, b = int(math.floor(n["start"] + 1e-6)) + 1, max(1, int(math.ceil(n["finish"] - 1e-6)))
    return f"W{a}" if b <= a else f"W{a}-W{b}"


def short(m):
    return m.replace("Member ", "M")


def pred_text(n):
    out = []
    for p in n["preds"]:
        t = p["id"]
        if p["type"] == "SS":
            t += " SS" + (f"+{p['lag']:g}w" if p["lag"] else "")
        t += {"Optional": " (optional)", "Conditional": " (conditional)"}.get(p["cls"], "")
        out.append(t)
    return ", ".join(out) or "-"


def req_text(reqs):
    return "All in-scope requirements" if "ALL" in reqs else ", ".join(reqs) or "-"


def prio(reqs, conditional=False):
    if conditional:
        return "Should (conditional)"
    return "Must" if "ALL" in reqs or any(S.REQ[r]["moscow"] == "Must" for r in reqs) else "Should"


def tests_of_task(t):
    named = W.named_tests(t["dod"])
    if named:
        return ", ".join(named)
    return "All committed tests" if "ALL" in t["reqs"] else ", ".join(t["tests"]) or "-"


def wp_of_req(r):
    return sorted({t["wp"] for t in TASKS.values() if r in t["reqs"]})


def sev(x):
    return "Critical" if x >= 17 else "High" if x >= 10 else "Medium" if x >= 5 else "Low"


def v3v4():
    """Baseline comparison used by the workbook, the summary and the README."""
    c3 = V3["counts"]
    crit3 = "Work packages with critical tasks: " + ", ".join(k for k, w in V3["wps"].items() if w["critical"])
    util3 = c3["hours_committed"] / (V3["key_dates"]["M7"] * 60)
    u = P["utilisation"]
    return [
        ("Scope", "Core planner, simulated accounts, no AI", "One expanded MVP: platform, data, planning AI, learning, independent learners, commercial, institutional"),
        ("Functional requirements", f"{c3['fr_total']} (18 in scope, 4 future)", f"{K['fr_total']} ({sum(r['cls'] in 'CPX' for r in S.FR)} in scope, {K['future']} future, {K['out']} not a system function or replaced)"),
        ("Non-functional requirements", str(c3["nfr"]), str(K["nfr"])),
        ("Acceptance tests", str(c3["at_total"]), f"{K['at_total']} ({K['at_new']} new, {K['at_amended']} amended)"),
        ("Work packages", f"{c3['wp_total']} ({c3['wp_committed']} committed)", str(K["wp"])),
        ("Child tasks", f"{c3['tasks_total']} ({c3['tasks_committed']} committed)", f"{K['tasks']} (3 conditional)"),
        ("Story Points", f"{c3['sp_total']} ({c3['sp_committed']} committed)", f"{K['sp']:,} ({K['sp_conditional']} conditional)"),
        ("Estimated effort", f"{c3['hours_committed']:.0f} h", f"{K['hours']:,.0f} h"),
        ("Milestones", "7 (M1-M7)", f"{K['milestones']} (EM-01 to EM-15)"),
        ("Releases", "2 (MVP, final)", "1 (expanded MVP)"),
        ("External waits and decision gates", "Not modelled", f"{K['externals']} waits, {K['gates']} gates"),
        ("Planned capacity", "60 h per week", "51 h per week (85% of 60 h)"),
        ("Average utilization of 60 h", f"{util3:.0%}", f"{P['avg_utilisation']:.0%} over the whole plan; Members 3 and 4 about {u['Member 3']['until_rc1']:.0%} until integration"),
        ("Duration", f"{V3['key_dates']['M7']:.1f} weeks planned, 8 weeks due", f"{P['duration']:.0f} weeks planned, {math.ceil(P['commitment'])} weeks with buffer"),
        ("Schedule buffer", f"MVP {V3['key_dates']['mvp_buffer']:.1f} wk, final {V3['key_dates']['final_buffer']:.1f} wk", f"Engineering {MS['EM-11']['buffer']:.0f} wk, final {P['project_buffer']:.0f} wk"),
        ("Critical path", crit3, "Logical: legal and privacy pack, Moodle authorization, institutional pilot. With four people: the backend and AI work of Members 3 and 4"),
        ("Main bottleneck", "MVP acceptance with a 0.2-week buffer", "Two members for all backend, data, AI and integration work"),
    ]
