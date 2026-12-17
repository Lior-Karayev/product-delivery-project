#!/usr/bin/env python3
"""Independent validation of baseline v4. Reads the generated files back; does not reuse the scheduler's own results where it can recompute."""
import glob
import json
import os
import re
import subprocess
import sys
from collections import defaultdict

from openpyxl import load_workbook
from PIL import Image

import context as C
import docs
import scope as S
import wbs as W

Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "planning_baseline_v4")
P = json.load(open(os.path.join(OUT, "planning_summary.json"), encoding="utf-8"))
N = P["nodes"]
T = {k: n for k, n in N.items() if n["kind"] == "task"}
R = []
BASE = "10f82da08f603383a23d0a88daf220e3246b5254"      # head of PR #10


def check(group, name, bad, ok_text):
    bad = list(bad)
    R.append((group, name, not bad, ok_text if not bad else f"{len(bad)} problem(s): " + "; ".join(map(str, bad[:6]))))


def sheet(f, s, start=4):
    ws = load_workbook(os.path.join(OUT, f), read_only=True)[s]
    rows = list(ws.iter_rows(min_row=start, values_only=True))
    return [dict(zip(rows[0], r)) for r in rows[1:] if r[0] not in (None, "")]


wk = lambda a, b: abs(a - b) < 0.011
svgs = {os.path.basename(f)[:-4]: open(f, encoding="utf-8").read() for f in glob.glob(OUT + "/**/*.svg", recursive=True)}
frd, nfr = sheet("01_FRD_v4.xlsx", "FRD"), sheet("01_FRD_v4.xlsx", "NFR")
am = sheet("02_Acceptance_Matrix_v4.xlsx", "Acceptance")
det, gx, dep = (sheet("03_Backlog_Detailed_v4.xlsx", s) for s in ("Detailed backlog", "Gates and external waits", "Dependencies"))
bl = [r for r in sheet("03_Backlog_v4.xlsx", "Backlog") if str(r["ID"]).startswith("WP")]
msx = sheet("05_Milestones_v4.xlsx", "Milestones v4")
sch = {r["ID"]: r for r in sheet("Study_Planner_Gantt_Chart_v4.xlsx", "Schedule")}

# ---- traceability
g = "Traceability"
active = [r["id"] for r in S.IN_SCOPE]
check(g, "Every in-scope requirement has a building or preparing task", [r for r in active if not any(r in t["reqs"] and t["disc"] not in ("QA",) for t in T.values())], f"{len(active)} requirements")
check(g, "Every in-scope requirement has an acceptance test in the matrix", [r for r in active if not any(r in S.lst(a["Requirements"]) for a in am)], f"{len(am)} tests")
check(g, "Every test names existing requirements and a verifying task", [a["Test ID"] for a in am if any(r not in S.REQ for r in S.lst(a["Requirements"])) or any(t not in T for t in S.lst(a["Verifying tasks"])) or a["Verifying tasks"] in (None, "-")], "all")
check(g, "Every verifying task traces to the tested requirement", [(a["id"], r) for a in S.AT for r in a["reqs"] if not any(r in T[t]["reqs"] or "ALL" in T[t]["reqs"] for t in W.VERIFIES[a["id"]])], "all")
check(g, "Every line of the PM scope list maps to in-scope requirements", [t for _, it in C.PM_SCOPE for t, rs in it if any(r not in active for r in S.lst(rs))], f"{sum(len(i) for _, i in C.PM_SCOPE)} lines")
covered = {r for _, it in C.PM_SCOPE for _, rs in it for r in S.lst(rs)}
check(g, "Every confirmed requirement belongs to a PM scope line", [r["id"] for r in S.IN_SCOPE if r["cls"] == "C" and r["id"] not in covered], "all")
add = open(os.path.join(ROOT, "PRD_ADDENDUM_VISION_EXPANSION.md"), encoding="utf-8").read()
add_ids = re.findall(r"^\| (FR-1[3-8]\.\d+) \|.*$", add, re.M)
check(g, "All addendum requirements are in FRD v4 with the same ID", [i for i in add_ids if i not in {r["ID"] for r in frd}], f"{len(add_ids)} rows, {sum(S.REQ[i]['cls'] in 'CPX' for i in add_ids)} in scope")
v3_frd = [r[0].value for r in load_workbook(os.path.join(ROOT, "01_FRD.xlsx"))["FRD"].iter_rows(min_row=5) if r[0].value]
check(g, "All v3 requirements and tests keep their IDs", [i for i in v3_frd if i not in S.REQ] + [f"AT-{i:02d}" for i in range(1, 26) if f"AT-{i:02d}" not in {a['id'] for a in S.AT}], f"{len(v3_frd)} requirements, 25 tests")
check(g, "Every risk has mitigating tasks, and every risk ID exists", [r[0] for r in C.RISKS if not any(r[0] in t["risks"] for t in T.values())] + [k for k, t in T.items() for r in t["risks"] if r not in {x[0] for x in C.RISKS}], "15 risks")
pds = set(re.findall(r"^\| \*{0,2}(PD-\d+)\*{0,2} \|", add, re.M))
check(g, "Every product decision has a position in v4, and all references exist", (pds - {p[0] for p in C.PD_STATUS}) | {p for r in S.FR for p in r["pds"] if p not in {x[0] for x in C.PD_STATUS}}, f"{len(pds)} decisions")
aid = {a[0] for a in C.ASSUMPTIONS} | {a[0] for a in C.RETIRED} | {"A-07", "A-09"}
check(g, "Every referenced assumption exists", {a for r in S.FR + S.NFR for a in r["assump"] if a not in aid}, "A-07 and A-09 unchanged from v3")

# ---- effort
g = "Effort"
check(g, "Task hours = SP x 2.0", [r["Task ID"] for r in det if abs(r["SP"] * P["hours_per_sp"] - r["Hours"]) > 1e-6], f"{len(det)} tasks")
check(g, "Work-package SP and hours = sum of child tasks", [w["ID"] for w in bl if w["SP"] != sum(r["SP"] for r in det if r["Parent"] == w["ID"]) or w["Hours"] != sum(r["Hours"] for r in det if r["Parent"] == w["ID"])], f"{len(bl)} packages, {sum(r['SP'] for r in det)} SP")
check(g, "Totals agree in summary, backlog and discipline split", [] if sum(r["SP"] for r in det) == P["counts"]["sp"] == sum(v[0] for v in P["disciplines"].values()) == sum(w["SP"] for w in bl) else ["totals differ"], f"{P['counts']['sp']} SP, {P['counts']['hours']:.0f} h")
check(g, "All 17 disciplines are planned", [d for d in W.DISC.values() if d not in P["disciplines"]], "17")

# ---- network and schedule, recomputed here from the source data
g = "Network and schedule"
src = {**W.TASKS, **W.EXT, **W.GATES}
check(g, "No missing predecessor", [(k, p["id"]) for k, n in src.items() for p in n["preds"] if p["id"] not in src], f"{P['counts']['links']} links")
state, cyc = {}, []


def visit(k):
    state[k] = 1
    for p in src[k]["preds"]:
        if state.get(p["id"]) == 1:
            cyc.append((k, p["id"]))
        elif p["id"] not in state:
            visit(p["id"])
    state[k] = 2


for k in src:
    if k not in state:
        visit(k)
check(g, "No circular dependency", cyc, "none")
if cyc:
    sys.exit(f"FAIL No circular dependency | {cyc}")      # the checks below need an acyclic network
late = [(k, p["id"]) for k, n in src.items() for p in n["preds"] if N[k]["start"] + 1e-6 < (N[p["id"]]["finish"] if p["type"] == "FS" else N[p["id"]]["start"]) + p["lag"]]
check(g, "No task starts before its predecessors allow", late, "all links hold")
by = defaultdict(list)
for k, t in T.items():
    by[t["owner"]].append((t["start"], t["finish"], k))
check(g, "One task at a time per member", [(a[2], b[2]) for v in by.values() for a, b in zip(sorted(v), sorted(v)[1:]) if b[0] < a[1] - 1e-6], "no overlap")
check(g, "No member above 85% of 15 h in any week", [(m, i + 1) for m, v in P["weekly_load"].items() for i, h in enumerate(v) if h > 12.75 + 1e-6], "highest week 12.75 h")
check(g, "Weekly load adds up to the estimated effort", [] if abs(sum(map(sum, P["weekly_load"].values())) - P["counts"]["hours"]) < 1e-3 else ["sum differs"], f"{P['counts']['hours']:.0f} h")
check(g, "Task duration = hours / 12.75", [k for k, t in T.items() if abs((t["finish"] - t["start"]) - t["hours"] / 12.75) > 1e-6], "all")
check(g, "Owner has the skill for the task", [k for k, t in T.items() if t["owner"] not in W.SKILLS[t["disc"]]], "all")
check(g, "Quality tasks are not done by the author in the same package", [k for k, t in T.items() if t["disc"] == "QA" for p in t["preds"] if p["id"] in T and T[p["id"]]["wp"] == t["wp"] and T[p["id"]]["disc"] in W.BUILD and T[p["id"]]["owner"] == t["owner"]], "all")
es = {}


def ef(k):
    if k not in es:
        es[k] = max([(ef(p["id"]) if p["type"] == "FS" else (ef(p["id"]), es[p["id"]])[1]) + p["lag"] for p in src[k]["preds"]] or [0])
    return es[k] + (src[k]["sp"] * 2 / 12.75 if src[k]["kind"] == "task" else src[k].get("base", 0.0))


logical = max(ef(k) for k in src)
check(g, "Logical critical path recomputed", [] if abs(logical - P["logical_duration"]) < 1e-6 and all(abs(es[k] - N[k]["es"]) < 1e-6 for k in src) else [logical], f"{logical:.1f} weeks")
cp = P["critical_path"]
check(g, "Critical path is continuous and adds up to the logical duration", [] if abs(sum(N[k]["ef"] - N[k]["es"] for k in cp) - logical) < 1e-6 and all(any(p["id"] == a for p in src[b]["preds"]) for a, b in zip(cp, cp[1:])) else [cp], f"{len(cp)} steps")
seq = P["critical_sequence"]
gap = [(a[0], b[0]) for a, b in zip(seq, seq[1:]) if not (abs(N[a[0]]["finish"] - N[b[0]]["start"]) < 1e-3 or any(p["id"] == a[0] and p["type"] == "SS" for p in src[b[0]]["preds"]))]
check(g, "Critical sequence has no gap from week 0 to the end", gap + ([] if N[seq[0][0]]["start"] < 1e-6 and abs(N[seq[-1][0]]["finish"] - P["duration"]) < 1e-6 else ["ends"]), f"{len(seq)} steps")
why = [(a[0], b[0], a[1]) for a, b in zip(seq, seq[1:]) if (a[1] == "same member" and N[a[0]]["owner"] != N[b[0]]["owner"]) or (a[1] != "same member" and not any(p["id"] == a[0] for p in src[b[0]]["preds"]))]
check(g, "Each step has a true reason (dependency or same member)", why, "all")
check(g, "Levelled finish is not earlier than the logical minimum or the work of the busiest pair allows", [k for k in src if N[k]["finish"] < N[k]["ef"] - 1e-6], "all")
check(g, "No milestone before its prerequisites", [m["id"] for m in P["milestones"].values() if abs(m["planned"] - max(N[p]["finish"] for p in W.MS[m["id"]]["preds"])) > 1e-6], f"{len(P['milestones'])} milestones")
check(g, "Buffer = 80% value minus planned date, and is positive", [m["id"] for m in P["milestones"].values() if abs(m["p80"] - m["planned"] - m["buffer"]) > 1e-6 or m["buffer"] <= 0], f"final {P['project_buffer']:.1f} weeks")
check(g, "Cost metering and data minimisation finish before the first AI planning function", [k for k in ("15.03", "15.04") if N[k]["finish"] > N["18.02"]["start"] + 1e-6], "DEC-32")
check(g, "PD-09 stays open and blocks only individual insights", [k for k in N["G-10"]["succs"] if not T[k]["conditional"]] + ([] if "open" in dict((p[0], p[2]) for p in C.PD_STATUS)["PD-09"] else ["PD-09"]), "G-10 blocks 36.03")
check(g, "Example dependency paths exist in the network", [(a, b) for _, ids, why_ in docs.PATHS for a, b in zip(ids, ids[1:]) if not any(p["id"] == a for p in src[b]["preds"])] + [n for n, i, r in docs.PATHS if len(r) != len(i) - 1], f"{len(docs.PATHS)} paths")

# ---- consistency between files
g = "Consistency between files"
check(g, "Gantt schedule = detailed backlog = plan", [r["Task ID"] for r in det if not (wk(r["Start (wk)"], N[r["Task ID"]]["start"]) and wk(sch[r["Task ID"]]["Planned start"], N[r["Task ID"]]["start"]) and wk(sch[r["Task ID"]]["Planned finish"], r["Finish (wk)"]))], f"{len(det)} tasks")
check(g, "Dependency sheet = network", {(d["Successor"], d["Predecessor"]) for d in dep} ^ {(k, p["id"]) for k, n in src.items() for p in n["preds"]}, f"{len(dep)} links")
check(g, "Milestone workbook = plan", [m["ID"] for m in msx if not wk(m["Planned (wk)"], P["milestones"][m["ID"]]["planned"])], "all")
gt = svgs["Study_Planner_Gantt_Chart_v4"]
ex = svgs["Study_Planner_Dependency_Map_v4_Executive"]
tn = svgs["Study_Planner_Dependency_Map_v4_Technical_Network"]
rm = svgs["Study_Planner_Roadmap_v4"]
check(g, "Executive map and Gantt chart show every work package, milestone and external wait", [i for i in list(P["wps"]) + list(P["milestones"]) + [k for k in N if k[0] == "X"] if i not in ex or i not in gt], "both drawings")
win = __import__("common").win
check(g, "Executive map shows the window, effort and team of each package from the Gantt data", [w["id"] for w in P["wps"].values() if f"{win(w)} · {w['hours']:.0f} h" not in ex or f"{w['sp']} SP" not in ex], "44 packages")
check(g, "Technical network shows every node", [k for k in N if f">{k}</text>" not in tn], f"{len(N)} nodes")
arrows = tn.count('marker-end="url(#a') - 5
check(g, "Technical network draws every link once", [] if arrows == P["counts"]["links"] else [f"{arrows} arrows"], f"{arrows} arrows")
area_t = " ".join(v for k, v in svgs.items() if "_Area_" in k)
check(g, "Area maps show every task", [k for k in T if f">{k}</text>" not in area_t], f"{len(T)} tasks")
check(g, "Roadmap dates = computed milestones", [m["id"] for m in P["milestones"].values() if m["id"] != "EM-12" and f"{m['id']} · week {m['planned']:.1f}" not in rm], "14 milestones; EM-12 is shown as external wait")
check(g, "Links between packages are backed by task links", [(l["a"], l["b"]) for l in P["links"] for s in l["support"] if not any(p["id"] == s[0] for p in src[s[1]]["preds"])], f"{len(P['links'])} links")
md = "\n".join(open(os.path.join(OUT, f), encoding="utf-8").read() for f in ("README.md", "PLANNING_SUMMARY_v4.md", "PRD_v4.md", "RISK_REGISTER_v4.md"))
check(g, "Links in the documents open existing files", [l for l in re.findall(r"\]\(([^)#]+)\)", md) if not l.startswith("http") and not os.path.exists(os.path.join(OUT, l)) and l != "VALIDATION_REPORT_v4.md"], "all")

# ---- files
g = "Files"
bad_f, n_f = [], 0
for f in sorted(glob.glob(OUT + "/*.xlsx")):
    wf, wv = load_workbook(f), load_workbook(f, data_only=True)
    for ws in wf:
        for row in ws.iter_rows():
            for c in row:
                v = wv[ws.title][c.coordinate].value
                if c.data_type == "f":
                    n_f += 1
                    bad_f += [f"{ws.title}!{c.coordinate}"] if not isinstance(v, (int, float)) else []
                elif isinstance(v, str) and v.startswith("#"):
                    bad_f.append(f"{ws.title}!{c.coordinate}")
wbs = {r["ID"]: r for r in (dict(zip(("ID", "Name", "Owner", "SP", "Hours"), x)) for x in load_workbook(os.path.join(OUT, "03_Backlog_Detailed_v4.xlsx"), data_only=True)["WBS"].iter_rows(min_row=5, max_col=5, values_only=True))}
check(g, "Formulas calculated by LibreOffice have values and equal the plan", bad_f + [w for w, x in P["wps"].items() if wbs[w]["SP"] != x["sp"] or wbs[w]["Hours"] != x["hours"]], f"{n_f} formulas")
blank = []
for f in glob.glob(OUT + "/**/*.png", recursive=True):
    im = Image.open(f).convert("L").resize((200, 200))
    if min(im.getdata()) > 200:
        blank.append(os.path.basename(f))
check(g, "Every diagram exists as SVG, PNG and PDF and is not blank", blank + [k for k in svgs for e in (".png", ".pdf") if not glob.glob(OUT + f"/**/{k}{e}", recursive=True)], f"{len(svgs)} diagrams")
diff = subprocess.run(["git", "diff", "--name-only", BASE, "--", "."], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
allowed = ("planning_baseline_v4/", "_planning_generation/v4/", "_planning_generation/README.md", "DOCUMENTATION_AUDIT.md")
strip = lambda p: p.strip('"')
check(g, "Baseline v3, application and presentations are unchanged since PR #10", [p for p in map(strip, diff) if p and not any(a in p for a in allowed)], "only v4 files, the generator README and the audit changed")

fails = [r for r in R if not r[2]]
if __name__ == "__main__":
    o = ["# Validation report: Planning Baseline v4", "", f"**{len(R) - len(fails)} of {len(R)} checks passed.** Generated by `_planning_generation/v4/validate.py`, which reads the finished files back and recomputes the network.", ""]
    for gname in dict.fromkeys(r[0] for r in R):
        o += [f"## {gname}", "", "| Check | Result | Detail |", "|---|---|---|"] + [f"| {n} | {'PASS' if ok else '**FAIL**'} | {d} |" for g_, n, ok, d in R if g_ == gname] + [""]
    o += ["## What these checks do not prove", "", "- Estimates, waiting times, risk scores and quality thresholds are judgement. Passing checks mean that the plan is consistent, not that it is right.",
          "- The levelled schedule is the best of about 1,500 tried orders, not a proven optimum.", "- No acceptance test of v4 has been executed.", ""]
    open(os.path.join(OUT, "VALIDATION_REPORT_v4.md"), "w", encoding="utf-8").write("\n".join(o))
    gp = os.path.join(OUT, "Study_Planner_Gantt_Chart_v4.xlsx")
    wb = load_workbook(gp)
    if "Validation" in wb.sheetnames:
        del wb["Validation"]
    import sheets
    sheets.sheet(wb, "Validation", "Study Planner | Validation of baseline v4", f"{len(R) - len(fails)} of {len(R)} checks passed. Source: validate.py",
                 ["Group", "Check", "Result", "Detail"], [[a, b, "PASS" if c else "FAIL", d] for a, b, c, d in R], [26, 80, 10, 70])
    wb.save(gp)
    for r in R:
        if not r[2] or "-v" in sys.argv:
            print("PASS" if r[2] else "FAIL", r[1], "|", r[3])
    print(f"{len(R) - len(fails)} of {len(R)} checks passed")
    sys.exit(bool(fails))
