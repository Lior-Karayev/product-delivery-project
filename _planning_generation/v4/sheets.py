#!/usr/bin/env python3
"""Write the Excel artifacts of baseline v4 from planning_summary.json and the source data."""
import math
import os
import sys

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L

from common import C, K, MS, N, OUT, P, S, TASKS, V3_STATE, W, WPS, pred_text, prio, req_text, sev, short, tests_of_task, v3v4, w1, win, wp_of_req

NAVY, MUTED, WHITE, RED = "1F3864", "5B6473", "FFFFFF", "C00000"
AREA = {a["key"]: a for a in P["areas"]}
thin = Side(style="thin", color="D0D5DD")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical="top")
NUM = Alignment(horizontal="center", vertical="top")
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
FILLS = {"Must": "E2EFDA", "Should": "EDE7F6", "Should (conditional)": "FCE4D6", "Won't": "EDEDED", "Confirmed": "E2EFDA", "Proposed": "FFF2CC",
         "Conditional": "FCE4D6", "Future opportunity": "EDEDED", "Out of scope": "EDEDED", "Critical": "F4B6B6", "High": "FCE4D6", "Medium": "FFF2CC",
         "Low": "E2EFDA", "External": "DDEBF7", "Decision gate": "FFE699", "Optional": "EDE7F6", "Yes": "F8CBAD", "Mandatory": None}


def hexc(c):
    return c.lstrip("#").upper()


def new(title_text, sub, name):
    wb = Workbook()
    ws = wb.active
    ws.title = name
    head(ws, title_text, sub)
    return wb, ws


def head(ws, t, sub):
    ws["A1"] = t
    ws["A1"].font = Font(bold=True, size=14, color=NAVY)
    ws["A2"] = sub
    ws["A2"].font = Font(italic=True, size=9, color=MUTED)


def table(ws, headers, rows, widths, start=4, flt=True):
    for j, h in enumerate(headers, 1):
        c = ws.cell(row=start, column=j, value=h)
        c.font, c.fill, c.alignment, c.border = Font(bold=True, color=WHITE), PatternFill("solid", fgColor=NAVY), CENTER, BORDER
        ws.column_dimensions[L(j)].width = max(widths[j - 1], max(map(len, h.split())) + 3)
    for i, r in enumerate(rows, start + 1):
        for j, v in enumerate(r, 1):
            c = ws.cell(row=i, column=j, value=round(v, 2) if isinstance(v, float) else v)
            c.alignment, c.border = (NUM if isinstance(v, (int, float)) else WRAP), BORDER
            f = FILLS.get(v) if isinstance(v, str) else None
            if f:
                c.fill = PatternFill("solid", fgColor=f)
    ws.freeze_panes = ws.cell(row=start + 1, column=2 if len(headers) > 6 else 1)
    if flt and rows:
        ws.auto_filter.ref = f"A{start}:{L(len(headers))}{start + len(rows)}"
    page(ws, start)
    return start + len(rows)


def page(ws, header_row=4):
    ws.page_setup.orientation, ws.page_setup.paperSize = "landscape", ws.PAPERSIZE_A3
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = f"{header_row}:{header_row}"


def sheet(wb, name, t, sub, headers, rows, widths, **kw):
    ws = wb.create_sheet(name)
    head(ws, t, sub)
    table(ws, headers, rows, widths, **kw)
    return ws


def save(wb, name):
    wb.save(os.path.join(OUT, name))
    print("wrote", name)


def join(x):
    return ", ".join(x) or "-"


def criteria(r):
    return "\n".join(f"{a['id']}: {a['expected']}" for a in S.AT if r["id"] in a["reqs"]) or "-"


def gates_of(pds):
    out = [g["id"] for g in W.GATES.values() if set(S.lst(g["pd"])) & set(pds)]
    return join([f"{p}" for p in pds]) + (f" ({join(out)})" if out else "")


PLAN_LINE = f"Planned finish week {w1(P['duration'])}; with buffer week {w1(P['commitment'])}. Weeks from the v4 kick-off, no calendar dates (A-37)."


# ------------------------------------------------------------------ 01 FRD
def frd():
    wb, ws = new("Study Planner | Functional requirements v4 (expanded MVP)",
                 "One MVP, no later releases. Class: Confirmed = PM decision; Proposed = planned, PM may remove it; Conditional = built only after its gates. Milestone = internal checkpoint where it is tested.", "FRD")
    rows = []
    for r in S.FR:
        m = MS.get(r["ms"])
        rows.append([r["id"], S.GROUPS[r["id"].split(".")[0]], r["title"], r["text"], S.CLASS[r["cls"]], r["moscow"],
                     "Expanded MVP" if r["cls"] in "CPX" else "Not in the MVP", f"{m['id']} {m['short']}" if m else "-", w1(m["planned"]) if m else "-",
                     join(r["deps"]), join(r["assump"]), gates_of(r["pds"]) if r["pds"] else "-", criteria(r), join(S.TESTS_OF[r["id"]]),
                     join(wp_of_req(r["id"])), join(r["kpis"]), join(r["risks"]), V3_STATE.get(r["id"], "New in v4" if r["cls"] in "CPX" else "-"), S.ORIGIN[r["origin"]]])
    table(ws, ["ID", "Area", "Feature", "Functional behaviour", "Class", "Priority", "Delivery", "Milestone", "Planned week", "Depends on", "Assumptions", "Open or related decisions",
               "Measurable acceptance criteria", "Tests", "Work packages", "KPIs", "Risks", "State of the v3 code", "Origin"], rows,
          [9, 18, 22, 52, 13, 10, 12, 16, 9, 16, 12, 20, 58, 14, 14, 16, 13, 18, 22])
    sheet(wb, "NFR", "Study Planner | Non-functional requirements v4", "Thresholds marked A-31 or A-10 are provisional and are confirmed by the first measurements.",
          ["ID", "Category", "Requirement", "Measure", "Class", "Priority", "Milestone", "Assumptions", "Decisions", "Acceptance criteria", "Tests", "Work packages", "Risks", "Origin"],
          [[r["id"], r["title"], r["text"], r["measure"], S.CLASS[r["cls"]], r["moscow"], f"{r['ms']} {MS[r['ms']]['short']}", join(r["assump"]), gates_of(r["pds"]) if r["pds"] else "-",
            criteria(r), join(S.TESTS_OF[r["id"]]), join(wp_of_req(r["id"])), join(r["risks"]), S.ORIGIN[r["origin"]]] for r in S.NFR],
          [9, 20, 46, 50, 13, 10, 18, 12, 12, 54, 14, 16, 13, 24])
    sheet(wb, "PM scope map", "Study Planner | PM scope list to requirements", "Every line of the PM scope correction (2026-12-17) is covered.",
          ["Scope area", "PM scope item", "Requirements", "Status"],
          [[a, t, r, "Conditional" if all(S.REQ[x]["cls"] == "X" for x in S.lst(r)) else "Confirmed"] for a, it in C.PM_SCOPE for t, r in it], [28, 48, 44, 14])
    sheet(wb, "Changes v3 to v4", "Study Planner | Requirement changes", "IDs are kept. Baseline v3 files are unchanged.",
          ["ID", "Feature", "Change", "v3 release", "v4 class"],
          [[r["id"], r["title"], S.ORIGIN[r["origin"]], {"v3": "v3", "v3*": "v3"}.get(r["origin"], "-"), S.CLASS[r["cls"]]] for r in S.FR + S.NFR if r["origin"] != "v3"],
          [10, 36, 40, 11, 18])
    sheet(wb, "KPIs", "Study Planner | KPIs", "Measured by FR-05.1 to FR-05.3 unless noted.", ["ID", "KPI", "Measurement", "Frequency", "Source", "Requirements"],
          [[*k, join([r["id"] for r in S.FR if k[0] in r["kpis"]])] for k in S.KPIS], [9, 28, 52, 15, 36, 60])
    save(wb, "01_FRD_v4.xlsx")


# ------------------------------------------------------------------ 02 Acceptance matrix
def am():
    meth = {"T": "Test", "E": "Evaluation set", "R": "Review", "P": "Pilot measurement"}
    wb, ws = new("Study Planner | Acceptance matrix v4", "Nothing in v4 has been tested yet. The v3 column is evidence for the old scope only. Conditional tests apply only if FR-17.5 is built. Thresholds A-31 are provisional.", "Acceptance")
    rows = []
    for a in S.AT:
        cls = {S.REQ[r]["cls"] for r in a["reqs"]}
        n = int(a["id"][3:])
        gate = max((S.REQ[r]["ms"] for r in a["reqs"]))
        gate = {"AT-55": "EM-14", "AT-102": "EM-13"}.get(a["id"], gate)
        rows.append([a["id"], join(a["reqs"]), a["scenario"], a["action"], a["expected"], meth[a["method"]], "Conditional" if cls == {"X"} else "Must pass",
                     f"{gate} {MS[gate]['short']}", join(W.VERIFIES[a["id"]]), join(sorted({TASKS[t]["owner"] for t in W.VERIFIES[a["id"]]})), "Not tested",
                     a["change"], ("Passed in v3 (old wording)" if a["change"] == "amended" else "Passed in v3") if n <= 18 else "-"])
    table(ws, ["Test ID", "Requirements", "Scenario", "Action", "Expected result", "Method", "Type", "First passed at", "Verifying tasks", "Tester", "Status v4", "Change", "v3 evidence"],
          rows, [9, 18, 24, 48, 56, 14, 12, 20, 16, 12, 11, 10, 20])
    sheet(wb, "Coverage", "Study Planner | Requirement to test to task", "Every in-scope requirement has at least one test and one task.",
          ["Requirement", "Feature", "Class", "Tests", "Building tasks", "Verifying tasks"],
          [[r["id"], r["title"], S.CLASS[r["cls"]], join(S.TESTS_OF[r["id"]]),
            join([k for k, t in TASKS.items() if r["id"] in t["reqs"] and t["disc"] not in ("QA", "AIQ", "PILOT")]),
            join(sorted({t for a in S.TESTS_OF[r["id"]] for t in W.VERIFIES[a]}))] for r in S.IN_SCOPE], [12, 36, 13, 22, 60, 40])
    save(wb, "02_Acceptance_Matrix_v4.xlsx")


# ------------------------------------------------------------------ 03 backlogs
def backlogs():
    wb, ws = new("Study Planner | Detailed product backlog v4", f"{K['tasks']} tasks, {K['sp']:,} SP at {P['hours_per_sp']} h/SP. Links without a note are mandatory finish-to-start. {PLAN_LINE}", "Detailed backlog")
    rows = []
    for k, t in TASKS.items():
        types = sorted({f"{p['cls']} {p['type']}" for p in t["preds"]})
        rows.append([k, t["wp"], W.DISC[t["disc"]], t["name"], t["dod"], req_text(t["reqs"]), tests_of_task(t), t["owner"], t["sp"], t["hours"], prio(t["reqs"], t["conditional"]),
                     "Expanded MVP", pred_text(t), join(types), {"L": "Low", "M": "Normal", "H": "High"}[t["unc"]], join(t["risks"]), win(t), t["start"], t["finish"],
                     t["tf"], t["float"], "Yes" if t["sequence"] else "", "Conditional" if t["conditional"] else "Planned"])
    n = len(rows)
    table(ws, ["Task ID", "Parent", "Discipline", "Task", "Definition of done", "Requirements", "Tests", "Responsible", "SP", "Hours", "Priority", "Target", "Predecessors", "Dependency type",
               "Uncertainty", "Risks", "Window", "Start (wk)", "Finish (wk)", "Logical float", "Plan float", "Critical sequence", "Status"], rows,
          [8, 8, 18, 38, 46, 24, 20, 11, 6, 7, 11, 12, 24, 22, 11, 12, 11, 8, 8, 8, 8, 9, 12])
    ws2 = wb.create_sheet("WBS")
    head(ws2, "Study Planner | Work breakdown structure", "Area, work package, task. Totals are live formulas over the detailed backlog.")
    rows2, styles = [], []
    for a in P["areas"]:
        ws_ids = [w for w in WPS.values() if w["area"] == a["key"]]
        rows2.append([a["key"], a["name"], "", "", "", ""])
        styles.append(("area", a["colour"]))
        for w in ws_ids:
            rows2.append([w["id"], "   " + w["name"], join([short(m) for m in w["owners"]]), f"=SUMIF('Detailed backlog'!$B$5:$B${4 + n},A{5 + len(rows2)},'Detailed backlog'!$I$5:$I${4 + n})",
                          f"=SUMIF('Detailed backlog'!$B$5:$B${4 + n},A{5 + len(rows2)},'Detailed backlog'!$J$5:$J${4 + n})", win(w)])
            styles.append(("wp", None))
            for k in w["tasks"]:
                t = TASKS[k]
                rows2.append([k, "        " + t["name"], short(t["owner"]), t["sp"], t["hours"], win(t)])
                styles.append(("task", None))
    table(ws2, ["ID", "Element", "Responsible", "SP", "Hours", "Window"], rows2, [10, 78, 16, 8, 9, 12], flt=False)
    for i, (s, c) in enumerate(styles, 5):
        for j in range(1, 7):
            cell = ws2.cell(row=i, column=j)
            if s == "area":
                cell.fill, cell.font = PatternFill("solid", fgColor=hexc(c)), Font(bold=True, color=WHITE)
            elif s == "wp":
                cell.fill, cell.font = PatternFill("solid", fgColor="EEF2F8"), Font(bold=True, color=NAVY)
    sheet(wb, "Gates and external waits", "Study Planner | Decision gates and external waits", "No team effort is hidden here. Waiting times are allowances (A-36), not confirmed dates.",
          ["ID", "Type", "Name", "Decided or delivered by", "Predecessors", "Planned (wk)", "Latest without delay (wk)", "Assumed wait low / base / high (wk)", "Related decision", "Blocks"],
          [[k, "Decision gate" if n["kind"] == "gate" else "External", n["name"], n.get("approver") or n.get("party"), pred_text(n), n["finish"], n["finish"] + n["float"],
            f"{n['low']:g} / {n['base']:g} / {n['high']:g}" if n["kind"] == "ext" else "-", n.get("pd", "-"), n.get("blocks") or join(n["succs"])]
           for k, n in N.items() if n["kind"] != "task"], [8, 14, 52, 26, 20, 10, 13, 18, 20, 50])
    links = [[k, N[k]["name"], p["id"], N[p["id"]]["name"], p["type"], p["lag"], p["cls"], "Yes" if N[k]["sequence"] and N[p["id"]]["sequence"] else ""] for k, n in N.items() for p in n["preds"]]
    sheet(wb, "Dependencies", "Study Planner | All dependencies", f"{len(links)} links. FS = finish-to-start, SS = start-to-start.",
          ["Successor", "Name", "Predecessor", "Name", "Type", "Lag (wk)", "Class", "Both on the critical sequence"], links, [10, 50, 11, 50, 7, 8, 14, 14])
    save(wb, "03_Backlog_Detailed_v4.xlsx")

    wb, ws = new("Study Planner | Product backlog v4 (work packages)", "Sum of the detailed backlog. Predecessors come from links between child tasks.", "Backlog")
    pre = {}
    for l in P["links"]:
        pre.setdefault(l["b"], []).append(l["a"])
    rows = [[w["id"], AREA[w["area"]]["name"], w["name"], req_text(w["reqs"]), join(sorted({a for r in w["reqs"] if r != "ALL" for a in S.TESTS_OF[r]}, key=lambda a: int(a[3:]))),
             prio(w["reqs"]), w["n"], w["sp"], w["hours"], w["lead"], join([short(m) for m in w["owners"]]), join(sorted(pre.get(w["id"], []))), join(w["risks"]), "Expanded MVP",
             win(w), "Yes" if w["sequence"] else "", "Partly conditional" if w["conditional"] else "Planned"] for w in WPS.values()]
    end = table(ws, ["ID", "Area", "Work package", "Requirements", "Tests", "Priority", "Tasks", "SP", "Hours", "Lead", "Team", "Predecessors", "Risks", "Target", "Window", "Critical sequence", "Status"],
                rows, [8, 20, 36, 32, 30, 9, 7, 7, 8, 11, 13, 34, 14, 12, 12, 10, 14])
    ws.cell(row=end + 1, column=3, value="Total").font = Font(bold=True)
    for c in "GHI":
        ws[f"{c}{end + 1}"] = f"=SUM({c}5:{c}{end})"
        ws[f"{c}{end + 1}"].font = Font(bold=True)
    save(wb, "03_Backlog_v4.xlsx")


# ------------------------------------------------------------------ 04 constraints and resources
def constraints():
    wb, ws = new("Study Planner | Constraints v4", "Nothing here confirms a budget, an extra person, an institution or an approval date.", "Constraints")
    table(ws, ["ID", "Category", "Constraint", "Response in the plan"], [list(c) for c in C.CONSTRAINTS], [8, 22, 70, 70])
    sheet(wb, "Resources", "Study Planner | Resources", "RS- replaces R- for resources, so R- means risks only (DEC-27).", ["ID", "Type", "Resource", "Use and limits"], [list(c) for c in C.RESOURCES], [8, 18, 48, 84])
    sheet(wb, "Skills", "Study Planner | Who can do what", "First name = preferred. An assumption for planning (A-29).", ["Discipline", "Members in order of preference", "Tasks", "SP", "Hours", "Share of SP"],
          [[W.DISC[k], join(W.SKILLS[k]), P["disciplines"][W.DISC[k]][1], P["disciplines"][W.DISC[k]][0], P["disciplines"][W.DISC[k]][0] * P["hours_per_sp"], f"{P['disciplines'][W.DISC[k]][0] / K['sp']:.0%}"] for k in W.DISC], [26, 46, 8, 8, 9, 11])
    u = P["utilisation"]
    ws = sheet(wb, "Utilization", "Study Planner | Utilization", f"Share of 15 h per week. Target at most 85%. Until integration = before EM-10 (week {w1(MS['EM-10']['planned'])}).",
               ["Member", "SP", "Hours", "Average, whole plan", "Average until integration", "Highest week", "Reading"],
               [[m, v["sp"], v["hours"], f"{v['avg']:.0%}", f"{v['until_rc1']:.0%}", f"{v['peak']:.0%}",
                 "Bottleneck: fully planned until integration" if v["until_rc1"] > 0.75 else "Has free capacity; can be trained to help (S-12)"] for m, v in u.items()], [12, 8, 9, 14, 16, 12, 56])
    sheet(wb, "Assumptions", "Study Planner | Assumption log v4", "A-01 to A-25 keep their meaning. A-26 onward are new.", ["ID", "Assumption", "Basis", "How it is checked", "If it is wrong"],
          [list(a) for a in C.ASSUMPTIONS] + [[a, "Replaced: " + t, "-", "-", r] for a, t, r in C.RETIRED], [8, 70, 56, 40, 44])
    sheet(wb, "Decisions", "Study Planner | Decision log v4", "DEC-01 to DEC-24 stay in the v3 workbook.", ["ID", "Decision", "Reason", "Status"], [list(d) for d in C.DECISIONS], [9, 90, 60, 22])
    sheet(wb, "Product decisions", "Study Planner | Product decisions (PD) in v4", "Gates are explicit nodes in the schedule.", ["ID", "Decision", "Position in v4"], [list(d) for d in C.PD_STATUS], [8, 80, 50])
    bott = [["Backend, data, AI and integration", "Members 3 and 4", f"{sum(v[0] for k, v in P['disciplines'].items() if k in {W.DISC[d] for d, s in W.SKILLS.items() if s[0] in ('Member 3', 'Member 4')})} SP for two people", "Sets the date of EM-10", "S-12, S-13"],
            ["Institution approval", "Pilot institution", "20 weeks assumed; none contacted", f"Can take {P['approval_float']:.0f} weeks longer before the end moves", "S-05, S-06, S-15"],
            ["Independent security test", "External tester", "3 weeks assumed; no budget", "On the critical sequence before the institutional pilot", "38.04"],
            ["Institutional pilot", "Pilot institution", "6 weeks of use", "On the critical sequence; must fit a teaching period", "Calendar scenario"],
            ["Legal and privacy advice", "External adviser", "4 weeks assumed; no budget", "Gates G-05, G-06 and G-07", "X-01"]]
    sheet(wb, "Bottlenecks", "Study Planner | Bottlenecks", "Internal work and external waiting are listed separately.", ["Bottleneck", "Who", "Size", "Effect", "Reference"], bott, [34, 24, 40, 56, 22])
    save(wb, "04_Constraints_and_Resources_v4.xlsx")


# ------------------------------------------------------------------ 05 milestones
def milestone_rows():
    return [[m["id"], m["name"], m["objective"], m["deliver"], join(m["preds"]), m["entry"], m["exit"], m["approver"], "Expanded MVP", join(m["reqs"]), join(m["risks"]),
             m["earliest"], m["planned"], m["p80"], m["buffer"], m["driver"]] for m in MS.values()]


MS_HEAD = ["ID", "Milestone", "Objective", "Required deliverables", "Predecessors", "Entry criteria", "Exit criteria", "Approver", "Target", "Requirements tested here", "Risks",
           "Earliest by logic (wk)", "Planned (wk)", "With buffer, 80% (wk)", "Buffer (wk)", "Last driver"]
MS_W = [8, 34, 40, 44, 22, 36, 50, 20, 12, 40, 14, 10, 9, 11, 8, 9]


def milestones():
    wb, ws = new("Study Planner | Milestones v4", "Internal milestones of one expanded MVP, not releases. They overlap where work can run in parallel. " + PLAN_LINE, "Milestones v4")
    table(ws, MS_HEAD, milestone_rows(), MS_W)
    sheet(wb, "Milestones v3 (history)", "Study Planner | Milestones of baseline v3", "Historical meaning kept. Planned weeks of the eight-week plan, from _planning_generation/planning_summary.json.",
          ["ID", "Milestone", "Planned week in v3", "Relation to v4"],
          [["M1", "Design baseline approved", 0.8, "History"], ["M2", "Infrastructure and access ready", 3.33, "History; production version is EM-02"], ["M3", "MVP features complete", 3.87, "History"],
           ["M4", "MVP delivered", 4.8, "History; v3 application is the starting point of v4 (A-34)"], ["M5", "Pilot completed", 5.73, "Moved to EM-13 with real accounts"], ["M6", "Improvements completed", 6.8, "Covered by WP-43"],
           ["M7", "Final product delivered", 7.47, "Replaced by EM-15 in the active baseline"]], [8, 36, 18, 60])
    save(wb, "05_Milestones_v4.xlsx")


# ------------------------------------------------------------------ Gantt workbook
def gantt_sheet(wb, name, t, sub, rows, first=False):
    ws = wb.active if first else wb.create_sheet(name)
    ws.title = name
    head(ws, t, sub)
    weeks = int(math.ceil(P["commitment"]))
    H = ["ID", "Element", "Team", "SP", "Start", "Finish", "Float"]
    g0 = len(H) + 1
    for j, h in enumerate(H, 1):
        ws.cell(row=4, column=j, value=h)
    for w in range(weeks):
        ws.cell(row=4, column=g0 + w, value=w + 1)
        ws.column_dimensions[L(g0 + w)].width = 2.9
    for j in range(1, g0 + weeks):
        c = ws.cell(row=4, column=j)
        c.font, c.fill, c.alignment = Font(bold=True, color=WHITE, size=9 if j < g0 else 7), PatternFill("solid", fgColor=NAVY if j < g0 or j - g0 < P["duration"] else "B07A4A"), CENTER
    for j, w in enumerate([8, 46, 14, 6, 7, 7, 7], 1):
        ws.column_dimensions[L(j)].width = w
    for i, r in enumerate(rows, 5):
        bold = r["style"] in ("area", "wp")
        for j, v in enumerate(r["cells"], 1):
            c = ws.cell(row=i, column=j, value=round(v, 1) if isinstance(v, float) else v)
            c.font = Font(bold=bold, size=9, color=WHITE if r["style"] == "area" else "1F2A3C")
            if r["style"] == "area":
                c.fill = PatternFill("solid", fgColor=hexc(r["colour"]))
        for a, b in r["segs"]:
            for w in range(int(a + 1e-6), max(int(a + 1e-6) + 1, int(math.ceil(b - 1e-6)))):
                c = ws.cell(row=i, column=g0 + w)
                c.fill = PatternFill("solid", fgColor=RED if r.get("crit") else hexc(r["colour"]))
        if r["style"] == "ms":
            c = ws.cell(row=i, column=g0 + int(r["at"]), value="◆")
            c.font, c.alignment = Font(bold=True, size=9, color="B8860B"), CENTER
            for w in range(int(r["at"]) + 1, int(math.ceil(r["p80"]))):
                ws.cell(row=i, column=g0 + w).fill = PatternFill("lightUp", fgColor="E08A3C", bgColor="FBE5D6")
    ws.freeze_panes = ws.cell(row=5, column=g0)
    page(ws)


def gantt():
    wb = Workbook()
    col = {a: AREA[a]["colour"] for a in AREA}
    ms_rows = [dict(style="ms", cells=[m["id"], m["name"], m["approver"].split(",")[0], "", m["planned"], m["p80"], ""], segs=[], colour="#F5C342", at=m["planned"], p80=m["p80"]) for m in MS.values()]
    ext = [dict(style="task", cells=[k, n["name"], n["party"].split(";")[0], "", n["start"], n["finish"], n["float"]], segs=[[n["start"], n["finish"]]], colour="#7F93AD", crit=n["sequence"]) for k, n in N.items() if n["kind"] == "ext"]
    rows = [dict(style="area", cells=["", "Milestones (hatched = buffer to the 80% value)"] + [""] * 5, segs=[], colour="#5B6473")] + ms_rows
    rows += [dict(style="area", cells=["", "External waits (no team effort)"] + [""] * 5, segs=[], colour="#5B6473")] + ext
    trows = []
    for a in P["areas"]:
        rows.append(dict(style="area", cells=[a["key"], a["name"]] + [""] * 5, segs=[], colour=a["colour"]))
        for w in [w for w in WPS.values() if w["area"] == a["key"]]:
            r = dict(style="wp", cells=[w["id"], w["name"], join([short(m) for m in w["owners"]]), w["sp"], w["start"], w["finish"], w["float"]], segs=w["segs"], colour=a["colour"])
            rows.append(dict(r, style="task"))
            trows.append(r)
            trows += [dict(style="task", cells=[k, N[k]["name"], short(N[k]["owner"]), N[k]["sp"], N[k]["start"], N[k]["finish"], N[k]["float"]], segs=[[N[k]["start"], N[k]["finish"]]], colour=a["colour"], crit=N[k]["sequence"]) for k in w["tasks"]]
    gantt_sheet(wb, "Gantt", "Study Planner | Gantt chart v4: work packages", "Columns are project weeks. Brown week numbers are the buffer. Gaps in a bar are weeks without work on that package. " + PLAN_LINE, rows, True)
    gantt_sheet(wb, "Gantt tasks", "Study Planner | Gantt chart v4: tasks", "Red = critical sequence of the levelled plan.", trows)
    srt = sorted(N, key=lambda k: (N[k]["start"], N[k]["finish"]))
    sheet(wb, "Schedule", "Study Planner | Schedule calculation", "Earliest and latest dates use dependencies only (unlimited people). Planned dates also respect the four members. All values in project weeks.",
          ["ID", "Name", "Kind", "Owner", "Hours", "Earliest start", "Earliest finish", "Latest start", "Latest finish", "Total float", "Free float", "Logical critical path", "Planned start", "Planned finish", "Plan float", "Critical sequence"],
          [[k, N[k]["name"], {"task": "Task", "ext": "External", "gate": "Decision gate"}[N[k]["kind"]], N[k]["owner"], N[k]["hours"], *(N[k][x] for x in ("es", "ef", "ls", "lf", "tf", "ff")), "Yes" if N[k]["cp"] else "",
            N[k]["start"], N[k]["finish"], N[k]["float"], "Yes" if N[k]["sequence"] else ""] for k in srt], [8, 50, 13, 22, 8] + [10] * 11)
    why = {"dependency": "Waits for the previous task", "same member": "Same member is busy until then", "external": "Waits for the external party", "decision": "Waits for the decision", "": "End"}
    ws = sheet(wb, "Critical path", "Study Planner | Logical critical path", f"Dependencies only, unlimited people: {w1(P['logical_duration'])} weeks. Zero total float.",
               ["Step", "ID", "Name", "Earliest start", "Earliest finish"], [[i, k, N[k]["name"], N[k]["es"], N[k]["ef"]] for i, k in enumerate(P["critical_path"], 1)], [7, 9, 70, 12, 12])
    sheet(wb, "Critical sequence", "Study Planner | Resource-constrained critical sequence", f"The chain that sets the planned end at week {w1(P['duration'])} with four members.",
          ["Step", "ID", "Name", "Owner", "Planned start", "Planned finish", "Why the next step waits"], [[i, k, N[k]["name"], N[k]["owner"], N[k]["start"], N[k]["finish"], why[x]] for i, (k, x) in enumerate(P["critical_sequence"], 1)], [7, 9, 64, 18, 11, 11, 34])
    weeks = len(P["weekly_load"]["Member 1"])
    sheet(wb, "Weekly load", "Study Planner | Hours per member and week", "Limit 12.75 h (85% of 15 h).", ["Week", *P["weekly_load"], "Team", "Share of 60 h"],
          [[w + 1, *(P["weekly_load"][m][w] for m in P["weekly_load"]), sum(v[w] for v in P["weekly_load"].values()), f"{sum(v[w] for v in P['weekly_load'].values()) / 60:.0%}"] for w in range(weeks)], [8, 12, 12, 12, 12, 10, 14])
    table(wb.create_sheet("Milestones"), MS_HEAD, milestone_rows(), MS_W)
    head(wb["Milestones"], "Study Planner | Milestones", "Same data as 05_Milestones_v4.xlsx.")
    sheet(wb, "Buffers", "Study Planner | Schedule buffers", "Simulation with 6,000 runs. Work order fixed; task and waiting times vary (A-33, A-36). Buffer = 80% value minus planned date.",
          ["Milestone", "Name", "Planned", "50% value", "80% value", "90% value", "Buffer"], [[m["id"], m["name"], m["planned"], m["p50"], m["p80"], m["p90"], m["buffer"]] for m in MS.values()], [10, 52, 10, 10, 10, 10, 10])
    scen = [["Base", "Baseline", "Planned values", P["engineering"], MS["EM-13"]["planned"], P["duration"], 0.0]] + [[s["id"], s["group"], s["text"], s["engineering"], s["student"], s["final"], s["delta"]] for s in P["scenarios"]]
    e = table(wb.create_sheet("Sensitivity"), ["ID", "Group", "Scenario", "Engineering-ready (wk)", "Student pilot done (wk)", "Final (wk)", "Change (wk)"], scen, [8, 24, 80, 14, 14, 10, 10])
    ws = wb["Sensitivity"]
    head(ws, "Study Planner | Sensitivity", "Each scenario is planned again from the beginning, without buffer. Differences under one week are within the accuracy of the planning method.")
    ws.cell(row=e + 2, column=1, value="Calendar scenario (illustration): if the team can work in 40 of 52 calendar weeks, "
            f"{P['duration']:.0f} project weeks take about {P['duration'] / 40 * 12:.0f} months and {math.ceil(P['commitment'])} weeks about {math.ceil(P['commitment']) / 40 * 12:.0f} months.")
    sheet(wb, "v3 and v4", "Study Planner | Baseline comparison", "v3 values from _planning_generation/planning_summary.json.", ["Topic", "Baseline v3", "Baseline v4"], [list(r) for r in v3v4()], [32, 62, 92], flt=False)
    save(wb, "Study_Planner_Gantt_Chart_v4.xlsx")


ALL = dict(frd=frd, am=am, backlogs=backlogs, constraints=constraints, milestones=milestones, gantt=gantt)
if __name__ == "__main__":
    for name in sys.argv[1:] or ALL:
        ALL[name]()
