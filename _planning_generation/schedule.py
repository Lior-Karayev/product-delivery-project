"""Resource-levelled schedule for the baseline v3 backlog (DEC-13).

Time is measured in weeks from project start (0.0 = start of W1, 8.0 = end of W8).
Each member works CAPACITY_H_PER_WEEK hours per week on one task at a time.
Task duration (weeks) = SP x HOURS_PER_SP / CAPACITY_H_PER_WEEK.
List scheduling: whenever a member is free, the ready task with the longest
remaining path (in hours) is started. Float is computed on the levelled network
(precedence links + the actual task order of each member).
"""
import math
import baseline as B

EPS = 1e-6


def schedule(hours_per_sp=B.HOURS_PER_SP, capacity=B.CAPACITY_H_PER_WEEK, descoped=()):
    tasks = {t[0]: dict(id=t[0], wp=t[0][:4], disc=t[1], name=t[2], dod=t[3], sp=t[4],
                        owner=t[5], preds=list(t[6]), tests=t[7]) for t in B.T}
    for k in list(tasks):
        if tasks[k]["wp"] in descoped:
            del tasks[k]
    for t in tasks.values():
        t["preds"] = [p for p in t["preds"] if p in tasks]
        t["dur"] = t["sp"] * hours_per_sp / capacity
    succ = {k: [] for k in tasks}
    for t in tasks.values():
        for p in t["preds"]:
            succ[p].append(t["id"])
    # priority = longest path (weeks) from task start to project end
    memo = {}

    def tail(k):
        if k not in memo:
            memo[k] = tasks[k]["dur"] + max([tail(s) for s in succ[k]] or [0])
        return memo[k]
    for k in tasks:
        tail(k)
    free = {m: 0.0 for m in B.MEMBERS}
    done, order = {}, {m: [] for m in B.MEMBERS}
    remaining = set(tasks)
    while remaining:
        best = None
        for k in remaining:
            t = tasks[k]
            if any(p not in done for p in t["preds"]):
                continue
            ready = max([done[p] for p in t["preds"]] or [0.0])
            start = max(ready, free[t["owner"]])
            key = (start, -memo[k], k)
            if best is None or key < best[0]:
                best = (key, k, start)
        _, k, start = best
        t = tasks[k]
        t["start"], t["finish"] = start, start + t["dur"]
        done[k] = t["finish"]
        free[t["owner"]] = t["finish"]
        order[t["owner"]].append(k)
        remaining.discard(k)
    # float on the levelled network
    res_succ = {k: list(succ[k]) for k in tasks}
    for m, seq in order.items():
        for a, b in zip(seq, seq[1:]):
            res_succ[a].append(b)
    end = max(t["finish"] for t in tasks.values())
    lf = {}

    def late_finish(k):
        if k not in lf:
            lf[k] = min([late_finish(s) - tasks[s]["dur"] for s in res_succ[k]] or [end])
        return lf[k]
    for k, t in tasks.items():
        t["float"] = late_finish(k) - t["finish"]
        t["critical"] = t["float"] < 0.01
        t["driver"] = "resource" if t["start"] > max([done[p] for p in t["preds"]] or [0]) + EPS else "logic"
    return tasks, order


def slot(x, end=False):
    """Week position -> half-week slot 1..N (W1a = 1)."""
    return max(1, math.ceil(x * 2 - EPS)) if end else int(math.floor(x * 2 + EPS)) + 1


def slot_name(s):
    return f"W{(s + 1) // 2}{'a' if s % 2 else 'b'}"


def wp_windows(tasks):
    wps = {}
    for w in B.WP:
        ch = [t for t in tasks.values() if t["wp"] == w[0]]
        if not ch:
            continue
        s, f = min(t["start"] for t in ch), max(t["finish"] for t in ch)
        wps[w[0]] = dict(id=w[0], name=w[1], reqs=w[2], prio=w[3], phase=w[4], cat=w[5],
                         start=s, finish=f, s_slot=slot(s), f_slot=slot(f, True),
                         sp=sum(t["sp"] for t in ch), hours=sum(t["dur"] for t in ch) * B.CAPACITY_H_PER_WEEK,
                         n=len(ch), critical=any(t["critical"] for t in ch),
                         owners=sorted({t["owner"] for t in ch}))
        lead = {}
        for t in ch:
            lead[t["owner"]] = lead.get(t["owner"], 0) + t["sp"]
        wps[w[0]]["lead"] = max(lead, key=lambda m: (lead[m], m))
    return wps


def key_dates(tasks):
    f = lambda k: tasks[k]["finish"] if k in tasks else None
    mvp_release = f("B-09.04")
    final_ready = max(f("B-17.04"), f("B-18.03"))
    return dict(
        M1=f("B-01.03"), M2=f("B-03.05"),
        M3=max(f(k) for k in ["B-03.05", "B-04.04", "B-05.04", "B-06.06", "B-07.05", "B-08.04"]),
        M4=mvp_release, M5=f("B-10.03"),
        M6=max(x for x in [f("B-11.03")] + [f(k) for k in B.SHOULD_QA] if x is not None),
        M7=final_ready,
        mvp_buffer=B.MVP_WEEK - mvp_release, final_buffer=B.FINAL_WEEK - final_ready,
        pilot_start=tasks["B-10.02"]["start"],
    )


def loading(tasks, weeks=10):
    load = {m: [0.0] * weeks for m in B.MEMBERS}
    for t in tasks.values():
        a, b = t["start"], t["finish"]
        for w in range(weeks):
            ov = max(0.0, min(b, w + 1) - max(a, w))
            load[t["owner"]][w] += ov * B.CAPACITY_H_PER_WEEK
    return load


if __name__ == "__main__":
    tasks, order = schedule()
    kd = key_dates(tasks)
    print({k: round(v, 2) for k, v in kd.items()})
    print("SP total", sum(t["sp"] for t in tasks.values()),
          "MVP SP", sum(t["sp"] for t in tasks.values() if t["wp"] <= "B-09"))
    for m in B.MEMBERS:
        print(m, round(sum(tasks[k]["dur"] for k in order[m]) * 15, 1), "h ; last finish",
              round(max(tasks[k]["finish"] for k in order[m]), 2))
    for w in wp_windows(tasks).values():
        print(w["id"], slot_name(w["s_slot"]), slot_name(w["f_slot"]), w["sp"], "CP" if w["critical"] else "", w["lead"])
    for hps in (1.5, 2.0, 2.5, 3.0):
        t2, _ = schedule(hps)
        k2 = key_dates(t2)
        t3, _ = schedule(hps, descoped=tuple(B.DESCOPE_ORDER))
        k3 = key_dates(t3)
        print(hps, "MVP", round(k2["M4"], 2), "final", round(k2["M7"], 2), "| no Should final", round(k3["M7"], 2))
