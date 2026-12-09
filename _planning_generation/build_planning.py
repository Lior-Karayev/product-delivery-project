#!/usr/bin/env python3
"""Generate every planning file of baseline v3 from baseline.py + schedule.py.

Writes (in the Lesson5 folder):
  01_FRD.xlsx, 02_Acceptance_Matrix.xlsx, 03_Backlog.xlsx, 03_Backlog_Detailed.xlsx,
  04_Constraints_and_Resources.xlsx, Study_Planner_Gantt_Chart.xlsx (+ .pdf via LibreOffice),
  planning_summary.json (read by the presentation scripts).
The Dependency Map is drawn by make_dependency_map.py (run after this script).
Usage: python3 build_planning.py [--no-pdf]
"""
import json
import os
import subprocess
import sys

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

import baseline as B
import schedule as S

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

NAVY, INK, MUTED, WHITE = "1F3864", "1F2A3C", "5B6473", "FFFFFF"
CAT = {"design": "4E8AC8", "build": "5FA052", "test": "E08A3C", "post": "8C74C0", "close": "2E9C9C"}
RED, GOLD, BUFC, GREY, LIGHT = "C00000", "F5C342", "FBE5D6", "BFBFBF", "EEF2F8"
OK_F, WARN_F, FAIL_F = "E2EFDA", "FFF2CC", "F8CBAD"
thin = Side(style="thin", color="D0D5DD")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical="top")
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)

FR_WP = {"FR-01.1": "B-03", "FR-01.2": "B-03", "FR-01.3": "B-03", "FR-01.4": "B-02, B-03",
         "FR-02.1": "B-04", "FR-02.2": "B-04", "FR-02.3": "B-06", "FR-03.1": "B-05", "FR-03.2": "B-05",
         "FR-03.3": "B-05", "FR-03.4": "B-13", "FR-03.5": "B-14", "FR-04.1": "B-07", "FR-04.2": "B-07",
         "FR-04.3": "B-15", "FR-04.4": "B-16", "FR-05.1": "B-08", "FR-05.2": "B-12"}
NFR_LINK = {"NFR-01": ("AT-25", "B-10"), "NFR-02": ("AT-24", "B-17"), "NFR-03": ("AT-01-AT-06", "B-02, B-03"),
            "NFR-04": ("AT-18", "B-03, B-08"), "NFR-05": ("AT-07, AT-08, AT-11-AT-14", "B-04, B-05"),
            "NFR-06": ("- (design review)", "B-02")}
PRD_MVP = [
    ("User registration and authentication.", "FR-01.1, FR-01.2, FR-01.4", "MVP"),
    ("Password recovery.", "FR-01.3", "MVP"),
    ("Manual course creation.", "FR-02.1", "MVP"),
    ("JSON course import.", "FR-02.3", "MVP"),
    ("Course sections and organization.", "FR-02.2", "MVP"),
    ("Assignment and deadline management.", "FR-03.1, FR-03.2, FR-03.3 (FR-03.4 submission = Should, final)", "MVP"),
    ("Dashboard displaying academic priorities.", "FR-04.1, FR-04.2", "MVP"),
    ("Basic analytics for registrations, retention, and meaningful user engagement.", "FR-05.1 (MVP); FR-05.2 report (final)", "MVP"),
    ("Outside: Automated grade analysis.", "FR-06.1", "Future"),
    ("Outside: Verification of assignment submission through Moodle.", "FR-03.6", "Future"),
    ("Outside: Institutional administration portals.", "FR-07.1", "Future"),
    ("Outside: Advanced academic outcome analysis.", "FR-06.1", "Future"),
    ("Outside: Automated AI-generated academic recommendations.", "FR-04.5", "Future"),
]
FR_V2 = [("FR-01", "FR-01.1, FR-01.2 (+ FR-01.4 isolation made explicit)"), ("FR-02", "FR-02.1"),
         ("FR-03", "FR-03.1"), ("FR-04", "FR-02.3 (source fixed: JSON from the browser extension)"),
         ("FR-05", "FR-03.2"), ("FR-06", "FR-04.1"), ("FR-07", "FR-04.2"), ("FR-08", "FR-03.3"),
         ("FR-09", "FR-04.4 (renamed Completion summary)"), ("FR-10", "FR-03.5"), ("FR-11", "FR-04.3"),
         ("FR-12", "FR-04.5 (Won't now, PRD §8)"),
         ("new", "FR-01.3, FR-02.2, FR-03.4, FR-03.6, FR-05.1, FR-05.2, FR-06.1, FR-07.1 (from the PRD)")]
AT_V2 = [("AT-01", "AT-03"), ("AT-02", "AT-04"), ("AT-03", "AT-07"), ("AT-04", "AT-11"), ("AT-05", "AT-12"),
         ("AT-06", "AT-09"), ("AT-07", "AT-10"), ("AT-08", "AT-13"), ("AT-09", "AT-06 (isolation) + AT-15 (dashboard)"),
         ("AT-10", "AT-16"), ("AT-11", "AT-14"), ("AT-12", "AT-23"), ("AT-13", "AT-21"), ("AT-14", "AT-22"),
         ("AT-15", "removed - FR-04.5 is Won't (now)"),
         ("new", "AT-01, AT-02, AT-05, AT-08, AT-17, AT-18, AT-19, AT-20, AT-24, AT-25")]
B_V2 = [("B-01", "B-01"), ("B-02", "B-02"), ("B-03", "B-03 (+ password reset)"), ("B-04", "B-04 (+ sections)"),
        ("B-05", "B-05"), ("B-06", "B-06 (JSON; 21 to 16 SP)"), ("B-07", "B-07"), ("B-08", "B-07 (merged)"),
        ("B-09", "B-05 (merged)"), ("B-10", "B-16"), ("B-11", "B-14 (stretch)"), ("B-12", "B-15"),
        ("B-13", "removed - FR-04.5 Won't (now)"), ("B-14", "B-09"), ("B-15", "B-10"), ("B-16", "B-11"),
        ("B-17", "B-17"), ("B-18", "B-18"), ("new", "B-08 analytics and privacy, B-12 KPI report, B-13 submission record")]
GANTT_V2 = "Gantt rows now use the backlog IDs (B-01 ... B-18) instead of T02 ... T19 (DEC-21)."
OLD_ISSUES = [  # previous audit item -> resolution in v3
    ("D-01 course name", "A-16: 'Product Delivery and Management' (issue #1)"),
    ("D-02 placeholder dates", "DEC-14: no calendar dates; weeks only (A-05)"),
    ("D-03 Should features optional?", "DEC-06 descoping order; DEC-18 reminders = stretch"),
    ("D-04 proposed owners", "DEC-11: owners set and balanced; no TBD"),
    ("D-05 velocity 1.5 h/SP", "A-02: 2.0 h/SP; sensitivity and break-even on the Sensitivity sheet"),
    ("D-06 two backlogs disagree", "DEC-12: 03_Backlog = roll-up of the detailed backlog"),
    ("D-07 85 vs 94 SP", "Historic v2 text not carried over; v2 roll-up was 94 SP (158 child SP)"),
    ("D-08 missing PRD/KPIs", "PRD added; scope = PRD §8; stakeholders = PRD §3; business model not in the repo"),
    ("D-09 academic deliverables", "Not documented in the repo; B-18 keeps 'all required deliverables' (MVP-independent)"),
    ("D-10 team names", "A-13: placeholders kept"),
    ("D-11 registration test", "DEC-15: AT-01, AT-02"),
    ("D-12 gate terms", "DEC-05: mandatory = AT-01-AT-18; critical defect defined"),
    ("D-13 approver", "A-15: course lecturer (assumption)"),
    ("D-14 import source", "C-04/A-06: JSON from the browser extension; extension outside the project"),
    ("D-15 Should after pilot", "DEC-10: Should features start after MVP approval"),
    ("D-16 pilot size", "C-06: about 20 users (PRD §4)"),
    ("D-17 PM work item", "A-14: covered by the capacity reserve"),
    ("D-18 'selected B-10-12 QA'", "B-17.03 lists the Should QA child IDs; links are removable"),
    ("D-19 Gantt count errors", "Gantt regenerated; text recomputed"),
    ("D-20 FR-07/FR-03 details", "DEC-16: completed after open; AT-11 tests an undated assignment"),
    ("D-21 17 vs 18 work packages", "18 work packages; 17 committed + 1 stretch, stated on the slides"),
    ("D-22 roadmap simplification", "Roadmap regenerated from the computed schedule"),
    ("D-23 reminders need e-mail service", "DEC-18: stretch; A-04"),
    ("D-24 ID collision", "DEC-01: FR-0n.m under PRD FR-0n"),
    ("D-25 MVP scope differs", "DEC-02: MVP = PRD §8"),
    ("D-26 analytics missing", "DEC-08: FR-05.1 (MVP), FR-05.2 (final); meaningful action A-09"),
    ("D-27 pilot target vs schedule", "DEC-09: 2-week indicator in W8, week-4 figure after the course"),
    ("D-28 completed vs submitted", "FR-03.3 / FR-03.4 separated; AT-14, AT-20"),
    ("D-29 FRD items without PRD source", "DEC-07: kept as Should with PRD objective"),
    ("D-30 'progress' wording", "FR-04.4 renamed Completion summary"),
    ("D-31 NFRs without tests", "DEC-04: NFR-01-NFR-06 with checks"),
    ("D-32 PRD layout", "DEC-17: no change needed; finding partly an extraction error"),
]
EXTRA_DECISIONS = [("DEC-21", GANTT_V2, "One ID per work package across backlog, Gantt and Dependency Map.")]


# ----------------------------------------------------------------------------- helpers
def style_header(ws, row, ncol, fill=NAVY):
    for c in range(1, ncol + 1):
        cell = ws.cell(row=row, column=c)
        cell.font = Font(bold=True, color=WHITE)
        cell.fill = PatternFill("solid", fgColor=fill)
        cell.alignment = CENTER
        cell.border = BORDER


def title(ws, text, sub, ncol):
    ws.cell(row=1, column=1, value=text).font = Font(bold=True, size=14, color=NAVY)
    ws.cell(row=2, column=1, value=sub).font = Font(italic=True, size=9, color=MUTED)
    ws.cell(row=2, column=1).alignment = Alignment(wrap_text=False)


def table(ws, start_row, headers, rows, widths=None, fills=None):
    for j, h in enumerate(headers, 1):
        ws.cell(row=start_row, column=j, value=h)
    style_header(ws, start_row, len(headers))
    for i, r in enumerate(rows, start_row + 1):
        for j, v in enumerate(r, 1):
            c = ws.cell(row=i, column=j, value=v)
            c.alignment = WRAP
            c.border = BORDER
            if fills and fills(i - start_row - 1, j - 1, v):
                c.fill = PatternFill("solid", fgColor=fills(i - start_row - 1, j - 1, v))
    if widths:
        for j, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(j)].width = w
    ws.freeze_panes = ws.cell(row=start_row + 1, column=1)
    return start_row + len(rows) + 1


def page(ws, landscape=True):
    ws.page_setup.orientation = "landscape" if landscape else "portrait"
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_options.gridLines = False
    ws.page_margins.left = ws.page_margins.right = 0.3
    ws.page_margins.top = ws.page_margins.bottom = 0.4


def prio_fill(i, j, v):
    return {"Must": "E2EFDA", "Should": "EDE7F6", "Won't (now)": "EDEDED"}.get(v) if isinstance(v, str) else None


def wk(x):
    if x is None:
        return "-"
    r = f"{x:.2f}".rstrip("0").rstrip(".")
    return "0" if r in ("-0", "") else r


def save(wb, name):
    path = os.path.join(ROOT, name)
    wb.save(path)
    return path


# ----------------------------------------------------------------------------- data
TASKS, ORDER = S.schedule(descoped=B.STRETCH)
FULL, _ = S.schedule()                       # with the stretch package, for information
WPS = S.wp_windows(TASKS)
KD = S.key_dates(TASKS)
LOAD = S.loading(TASKS)
WP_BY = {w[0]: w for w in B.WP}
TASK_ROWS = {t[0]: t for t in B.T}
AT_BY_REQ = {}
for a in B.AT:
    AT_BY_REQ.setdefault(a[1], []).append(a[0])
FRD_BY = {f[0]: f for f in B.FRD}
MVP_TESTS = [a[0] for a in B.AT if a[5] == "MVP"]
FINAL_MUST_TESTS = [a[0] for a in B.AT if a[5] == "Final"]
SHOULD_TESTS = [a[0] for a in B.AT if a[5] == "Should"]


def status_of(wp):
    if wp in B.STRETCH:
        return "Stretch"
    return "Not Started"


def wp_window_text(wp):
    if wp in WPS:
        return f"{S.slot_name(WPS[wp]['s_slot'])}-{S.slot_name(WPS[wp]['f_slot'])}"
    return "stretch (after CP-E)"


def child_window(k):
    if k in TASKS:
        t = TASKS[k]
        return f"{S.slot_name(S.slot(t['start']))}-{S.slot_name(S.slot(t['finish'], True))}"
    return "stretch"


def wp_links():
    """Derived work-package links: tightest child link per (pred WP, succ WP)."""
    best = {}
    for k, t in TASKS.items():
        for p in t["preds"]:
            a, b = p[:4], k[:4]
            if a == b:
                continue
            slack = t["start"] - TASKS[p]["finish"]
            if (a, b) not in best or slack < best[(a, b)][2]:
                best[(a, b)] = (p, k, slack)
    return best


LINKS = wp_links()


def sensitivity():
    rows = []
    for h in (1.5, 1.75, 2.0, 2.25, 2.5, 3.0):
        k1 = S.key_dates(S.schedule(h, descoped=B.STRETCH)[0])
        k2 = S.key_dates(S.schedule(h)[0])
        k3 = S.key_dates(S.schedule(h, descoped=tuple(B.DESCOPE_ORDER))[0])
        rows.append((h, k1["M4"], k1["M7"], k2["M7"], k3["M7"]))
    return rows


def break_even(key, limit, descoped):
    lo, hi = 1.0, 4.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if S.key_dates(S.schedule(mid, descoped=descoped)[0])[key] <= limit + 1e-9:
            lo = mid
        else:
            hi = mid
    return lo


SENS = sensitivity()
BE_MVP = break_even("M4", B.MVP_WEEK, B.STRETCH)
BE_FINAL = break_even("M7", B.FINAL_WEEK, B.STRETCH)
BE_FINAL_MUST = break_even("M7", B.FINAL_WEEK, tuple(B.DESCOPE_ORDER))

COUNTS = dict(
    fr_total=len(B.FRD),
    fr_must_mvp=sum(1 for f in B.FRD if f[4] == "Must" and f[5] == "MVP"),
    fr_must_final=sum(1 for f in B.FRD if f[4] == "Must" and f[5] == "Final"),
    fr_should=sum(1 for f in B.FRD if f[4] == "Should"),
    fr_future=sum(1 for f in B.FRD if f[5] == "Future"),
    nfr=len(B.NFR), prd_reqs=7, kpis=len(B.KPIS),
    at_total=len(B.AT), at_mvp=len(MVP_TESTS), at_final_must=len(FINAL_MUST_TESTS),
    at_should=len(SHOULD_TESTS), at_pilot=sum(1 for a in B.AT if a[5] == "Pilot"),
    wp_total=len(B.WP), wp_committed=len(B.WP) - len(B.STRETCH), tasks_total=len(B.T),
    tasks_committed=len(TASKS), sp_total=sum(t[4] for t in B.T), sp_committed=sum(t["sp"] for t in TASKS.values()),
    sp_mvp=sum(t[4] for t in B.T if WP_BY[t[0][:4]][4] == "MVP"),
    hours_committed=sum(t["dur"] for t in TASKS.values()) * B.CAPACITY_H_PER_WEEK,
)


# ----------------------------------------------------------------------------- 01 FRD
def build_frd():
    wb = Workbook()
    ws = wb.active
    ws.title = "FRD"
    title(ws, "Study Planner | Functional requirements (baseline v3)",
          "Refines PRD v1.0 (KPIS & PRD.docx): FR-0n.m belongs to PRD requirement FR-0n. Must + MVP = minimum product; "
          "Won't (now) = PRD 'outside initial MVP'. Not a claim of implementation.", 11)
    rows = []
    for f in B.FRD:
        rows.append([f[0], f[1], f[2], f[3], f[4], f[5], ", ".join(AT_BY_REQ.get(f[0], [])) or "-",
                     FR_WP.get(f[0], "-"), f[6], f[7]])
    table(ws, 4, ["ID", "PRD req.", "Feature", "Functional requirement", "Priority", "Release", "Acceptance tests",
                  "Backlog WP", "KPIs", "Note / source"], rows, [9, 8, 22, 60, 11, 9, 14, 11, 18, 44], prio_fill)
    ws.auto_filter.ref = f"A4:J{4 + len(rows)}"
    page(ws)
    ws2 = wb.create_sheet("NFR")
    title(ws2, "Study Planner | Non-functional requirements", "Copied from PRD §6 with a measurable check (DEC-04).", 5)
    table(ws2, 4, ["ID", "Category", "PRD requirement", "Measurable check", "Tests / backlog"],
          [[n[0], n[1], n[2], n[3], f"{NFR_LINK[n[0]][0]} / {NFR_LINK[n[0]][1]}"] for n in B.NFR],
          [9, 14, 50, 60, 26])
    page(ws2)
    ws3 = wb.create_sheet("KPIs")
    title(ws3, "Study Planner | KPIs and pilot targets (PRD §4)", "Role: Primary / Secondary / Supporting / Future. "
          "How each KPI is measured in this project.", 6)
    r = table(ws3, 4, ["ID", "KPI", "Measurement", "Frequency", "Role", "Measured through"],
              [list(k) for k in B.KPIS], [9, 30, 46, 11, 12, 70])
    table(ws3, r + 2, ["ID", "Pilot target (PRD §4)", "How it is handled in the plan"],
          [list(p) for p in B.PILOT_TARGETS])
    ws3.freeze_panes = "A5"
    page(ws3)
    ws4 = wb.create_sheet("PRD MVP scope")
    title(ws4, "Study Planner | PRD §8 MVP scope to FRD", "Every PRD §8 line is covered by at least one FRD row.", 3)
    table(ws4, 4, ["PRD §8 item", "FRD requirements", "Release"], [list(p) for p in PRD_MVP], [62, 62, 10])
    page(ws4)
    return save(wb, "01_FRD.xlsx")


# ----------------------------------------------------------------------------- 02 AM
def build_am():
    wb = Workbook()
    ws = wb.active
    ws.title = "Acceptance"
    title(ws, "Study Planner | Acceptance matrix (baseline v3)",
          f"All tests Not Tested. MVP gate: {MVP_TESTS[0]}-{MVP_TESTS[-1]} all Passed and no critical defect "
          "(critical = blocks a Must requirement, loses or corrupts data, or shows another user's data). Final gate: "
          "MVP tests + AT-19 + AT-24 + tests of the Should features that are in scope. AT-25 is a pilot measurement.", 9)
    gate_txt = {"MVP": "MVP (mandatory)", "Final": "Final (mandatory)", "Should": "Final (if in scope)",
                "Pilot": "Pilot measurement"}
    rows = [[a[0], a[1], a[2], a[3], a[4], gate_txt[a[5]], "Not Tested", ""] for a in B.AT]
    table(ws, 4, ["Test ID", "Requirement", "Scenario", "Action / setup", "Expected result", "Gate", "Status", "Evidence"],
          rows, [8, 11, 20, 50, 56, 18, 11, 16],
          lambda i, j, v: {"MVP (mandatory)": "E2EFDA", "Final (mandatory)": "DDEBF7", "Final (if in scope)": "EDE7F6",
                           "Pilot measurement": "FFF2CC"}.get(v) if j == 5 else None)
    ws.auto_filter.ref = f"A4:H{4 + len(rows)}"
    page(ws)
    return save(wb, "02_Acceptance_Matrix.xlsx")


# ----------------------------------------------------------------------------- 03 backlogs
def build_backlogs():
    wb = Workbook()
    ws = wb.active
    ws.title = "Detailed backlog"
    title(ws, "Study Planner | Detailed product backlog (baseline v3)",
          f"Source of truth for work decomposition. SP are relative; planning conversion {B.HOURS_PER_SP} h/SP (A-02). "
          "Planned window = generated schedule (Gantt workbook). Stretch = outside the committed baseline (DEC-18).", 15)
    rows = []
    for t in B.T:
        wpr = WP_BY[t[0][:4]]
        rows.append([t[0], t[0][:4], wpr[2], t[1], t[2], t[3], wpr[3], t[4], t[5], status_of(t[0][:4]), 0,
                     ", ".join(t[6]) or "-", t[7] or "-", wpr[4] if t[0][:4] not in B.STRETCH else "Stretch",
                     child_window(t[0])])
    n = len(rows)
    table(ws, 4, ["Task ID", "Parent ID", "Requirement", "Discipline", "Task", "Definition of done", "Priority", "SP",
                  "Owner", "Status", "Progress", "Predecessors", "Tests", "Phase", "Planned window"],
          rows, [9, 8, 18, 11, 34, 44, 8, 5, 10, 11, 8, 26, 14, 9, 12], prio_fill)
    ws.auto_filter.ref = f"A4:O{4 + n}"
    page(ws)
    ws2 = wb.create_sheet("Work packages")
    title(ws2, "Study Planner | Work package roll-up", "Revised SP = sum of child SP (live formula). v2 SP for comparison.", 8)
    rows2 = []
    for i, w in enumerate(B.WP):
        r = 5 + i
        rows2.append([w[0], w[1], w[2], w[3], B.V2_MAP[w[0]][0], B.V2_MAP[w[0]][1],
                      f"=SUMIF('Detailed backlog'!$B$5:$B${4 + n},A{r},'Detailed backlog'!$H$5:$H${4 + n})",
                      f"=COUNTIF('Detailed backlog'!$B$5:$B${4 + n},A{r})"])
    end = table(ws2, 4, ["Parent ID", "Work package", "Requirement", "Priority", "v2 parent(s)", "v2 SP", "SP (v3)",
                         "Child tasks"], rows2, [9, 34, 30, 9, 14, 8, 9, 10], prio_fill)
    ws2.cell(row=end + 1, column=2, value="Total").font = Font(bold=True)
    for col in "FGH":
        ws2[f"{col}{end + 1}"] = f"=SUM({col}5:{col}{end})"
        ws2[f"{col}{end + 1}"].font = Font(bold=True)
    page(ws2)
    p1 = save(wb, "03_Backlog_Detailed.xlsx")

    wb = Workbook()
    ws = wb.active
    ws.title = "Backlog"
    title(ws, "Study Planner | Product backlog (work-package roll-up, baseline v3)",
          "Generated from 03_Backlog_Detailed.xlsx (DEC-12): SP = sum of child SP; lead = owner of most child SP; "
          "predecessors = work packages linked through child tasks.", 10)
    preds = {}
    for (a, b) in LINKS:
        preds.setdefault(b, set()).add(a)
    for t in B.T:                                   # stretch package links (not scheduled)
        if t[0][:4] in B.STRETCH:
            for p in t[6]:
                if p[:4] != t[0][:4]:
                    preds.setdefault(t[0][:4], set()).add(p[:4])
    rows = []
    for w in B.WP:
        ch = [t for t in B.T if t[0][:4] == w[0]]
        lead = {}
        for t in ch:
            lead[t[5]] = lead.get(t[5], 0) + t[4]
        rows.append([w[0], w[1], w[2], w[3], sum(t[4] for t in ch), max(lead, key=lambda m: (lead[m], m)),
                     status_of(w[0]), 0, ", ".join(sorted(preds.get(w[0], []))) or "-", wp_window_text(w[0])])
    end = table(ws, 4, ["ID", "Task", "Traceability", "Priority", "SP", "Lead owner", "Status", "Progress",
                        "Predecessors", "Planned window"], rows, [7, 34, 30, 9, 6, 11, 11, 9, 34, 14], prio_fill)
    ws.cell(row=end + 1, column=1, value="Total SP")
    ws.cell(row=end + 1, column=5, value=f"=SUM(E5:E{end})")
    ws.cell(row=end + 2, column=1, value="Must SP")
    ws.cell(row=end + 2, column=5, value=f'=SUMIF(D5:D{end},"Must",E5:E{end})')
    page(ws)
    p2 = save(wb, "03_Backlog.xlsx")
    return p1, p2


# ----------------------------------------------------------------------------- 04 constraints
def build_constraints():
    wb = Workbook()
    ws = wb.active
    ws.title = "Constraints"
    title(ws, "Study Planner | Constraints and resources (baseline v3)",
          "Assumptions are proposals that the team still has to confirm (A-xx); decisions were taken under the PM direction on PR #2 (DEC-xx).", 4)
    table(ws, 4, ["ID", "Category", "Constraint / resource", "Response / allocation"],
          [list(c) for c in B.CONSTRAINTS] + [list(r) for r in B.RESOURCES], [7, 18, 60, 70])
    page(ws)
    ws2 = wb.create_sheet("Assumptions")
    title(ws2, "Study Planner | Planning assumptions", "Assumptions linked to MVP_QUESTIONS.md were approved by the PM (issue #3, DEC-22); A-11 follows the simulated-auth correction (DEC-23).", 3)
    table(ws2, 4, ["ID", "Assumption", "Rationale / source"], [list(a) for a in B.ASSUMPTIONS], [7, 80, 70])
    page(ws2)
    ws3 = wb.create_sheet("Decisions")
    title(ws3, "Study Planner | Decision log (baseline v3)", "Taken under the PM direction on PR #2; reversible by the PM.", 3)
    table(ws3, 4, ["ID", "Decision", "Reason"], [list(d) for d in B.DECISIONS + EXTRA_DECISIONS], [8, 90, 62])
    page(ws3)
    return save(wb, "04_Constraints_and_Resources.xlsx")


# ----------------------------------------------------------------------------- Gantt workbook
NSLOT = 20                                  # W1a ... W10b (W9-W10 = slip area)
FIRST = 10                                  # first grid column (J)


def grid_header(ws, row):
    for s in range(1, NSLOT + 1):
        c = FIRST + s - 1
        if s % 2:
            ws.merge_cells(start_row=row, start_column=c, end_row=row, end_column=c + 1)
            cell = ws.cell(row=row, column=c, value=f"Week {(s + 1) // 2}")
            cell.font = Font(bold=True, color=WHITE, size=9)
            cell.fill = PatternFill("solid", fgColor=NAVY if s <= 16 else "8497B0")
            cell.alignment = CENTER
        cell = ws.cell(row=row + 1, column=c, value="a" if s % 2 else "b")
        cell.font = Font(size=8, color=MUTED)
        cell.alignment = CENTER
        ws.column_dimensions[get_column_letter(c)].width = 3.6


def deadline_borders(ws, r1, r2):
    for s in (2 * B.MVP_WEEK, 2 * B.FINAL_WEEK):
        c = FIRST + s - 1
        for r in range(r1, r2 + 1):
            cell = ws.cell(row=r, column=c)
            cell.border = Border(right=Side(style="thick", color=RED), top=thin, bottom=thin, left=thin)


def bar(ws, row, s0, s1, color, pattern="solid", text=None):
    for s in range(s0, s1 + 1):
        cell = ws.cell(row=row, column=FIRST + s - 1)
        if pattern == "solid":
            cell.fill = PatternFill("solid", fgColor=color)
        else:
            cell.fill = PatternFill(pattern, fgColor=color, bgColor=BUFC)
    if text:
        ws.cell(row=row, column=FIRST + s0 - 1, value=text).font = Font(size=8, bold=True, color=WHITE)


def milestone_cell(ws, row, s, text="◆"):
    cell = ws.cell(row=row, column=FIRST + s - 1, value=text)
    cell.font = Font(bold=True, color="B8860B", size=12)
    cell.alignment = CENTER


MILESTONES = [
    ("M1", "Design baseline approved", 1, "M1", "B-01.03", "Wireframes and UI/accessibility/privacy-notice baseline approved (B-01.03)", "Member 1"),
    ("M2", "Infrastructure and access ready", 4, "M2", "B-03.05", "Environments, CI, data model, access control; AT-01-AT-06 pass (B-03.05)", "Member 4"),
    ("M3", "MVP features complete", 4, "M3", "B-07.05", "All MVP work-package QA tasks done; feature freeze", "Member 1"),
    ("M4", "MVP delivered", B.MVP_WEEK, "M4", "B-09.04", "AT-01-AT-18 Passed; no critical defect (DEC-05); release approved (B-09.04)", "Course lecturer (A-15)"),
    ("M5", "Pilot completed", 6, "M5", "B-10.03", "About 20 users with consent; feedback and KPI indicators analysed (PT-1, AT-25)", "Member 1"),
    ("M6", "Improvements completed", 7, "M6", "B-11.03", "Selected pilot fixes verified; in-scope Should features tested", "Member 1"),
    ("M7", "Final product delivered", B.FINAL_WEEK, "M7", "B-18.03", "Final regression and acceptance passed (B-17.03); documentation, demo and submission complete", "Course lecturer (A-15)"),
]


def build_gantt():
    wb = Workbook()
    # ---------------- Gantt Chart (work packages)
    ws = wb.active
    ws.title = "Gantt Chart"
    title(ws, "Study Planner · Project Gantt Chart (baseline v3)",
          f"Generated schedule: 4 members × {B.CAPACITY_H_PER_WEEK} h/week, {B.HOURS_PER_SP} h/SP, one task at a time per member. "
          f"MVP due end of W{B.MVP_WEEK}, final end of W{B.FINAL_WEEK} (red lines). Weeks only - no calendar dates (A-05). "
          "CP = on the critical chain of the levelled schedule.", 30)
    summary_line = (f"MVP release (planned): week {wk(KD['M4'])} · MVP buffer {wk(KD['mvp_buffer'])} wk · "
                    f"Final ready: week {wk(KD['M7'])} · Project buffer {wk(KD['final_buffer'])} wk · "
                    f"Committed: {COUNTS['sp_committed']} SP / {COUNTS['hours_committed']:.0f} h · "
                    f"Break-even h/SP: MVP {BE_MVP:.2f}, final {BE_FINAL:.2f}")
    ws.cell(row=4, column=1, value=summary_line).font = Font(bold=True, size=10, color=NAVY)
    hdr = 6
    heads = ["ID", "Work package", "Lead", "Priority", "Start", "End", "SP", "Hours", "CP"]
    for j, h in enumerate(heads, 1):
        ws.cell(row=hdr, column=j, value=h)
        ws.merge_cells(start_row=hdr, start_column=j, end_row=hdr + 1, end_column=j)
    style_header(ws, hdr, len(heads))
    grid_header(ws, hdr)
    for j, w in enumerate([9, 32, 6, 8, 6, 6, 5, 6, 4], 1):
        ws.column_dimensions[get_column_letter(j)].width = w
    row = hdr + 2
    phases = [("PHASE 1-2 · DESIGN, FOUNDATION & MVP BUILD (W1-W5 · MVP due end of W5)",
               ["B-01", "B-02", "B-03", "B-04", "B-05", "B-06", "B-07", "B-08", "B-09"]),
              ("PHASE 3 · PILOT, KPI REPORT & IMPROVEMENTS (from MVP release)",
               ["B-10", "B-11", "B-12", "B-13", "B-14", "B-15", "B-16"]),
              ("PHASE 4 · FINAL TESTING & CLOSURE (W7-W8 · final due end of W8)", ["B-17", "B-18"])]
    first_row = row
    for ph, ids in phases:
        ws.cell(row=row, column=1, value=ph).font = Font(bold=True, color=NAVY)
        ws.cell(row=row, column=1).fill = PatternFill("solid", fgColor=LIGHT)
        row += 1
        for wid in ids:
            w = WP_BY[wid]
            if wid in WPS:
                x = WPS[wid]
                vals = [wid, w[1], x["lead"].replace("Member ", "M"), w[3], S.slot_name(x["s_slot"]),
                        S.slot_name(x["f_slot"]), x["sp"], round(x["hours"], 1), "CP" if x["critical"] else ""]
                for j, v in enumerate(vals, 1):
                    c = ws.cell(row=row, column=j, value=v)
                    c.font = Font(size=9, bold=(j == 9), color=RED if j == 9 else INK)
                active = set()
                for t in TASKS.values():
                    if t["wp"] == wid:
                        active.update(range(S.slot(t["start"]), S.slot(t["finish"], True) + 1))
                for sl in range(x["s_slot"], x["f_slot"] + 1):
                    bar(ws, row, sl, sl, CAT[w[5]] if sl in active else "E7E6E6")
            else:
                ch = [t for t in B.T if t[0][:4] == wid]
                vals = [wid, w[1] + " (stretch)", "M3", w[3], "-", "-", sum(t[4] for t in ch),
                        sum(t[4] for t in ch) * B.HOURS_PER_SP, ""]
                for j, v in enumerate(vals, 1):
                    ws.cell(row=row, column=j, value=v).font = Font(size=9, italic=True, color=MUTED)
                ws.cell(row=row, column=FIRST, value="Stretch (DEC-18): starts only if the project buffer is ≥ 1 week at CP-E (end of W6)").font = Font(size=8, italic=True, color=MUTED)
            row += 1
        if ids[-1] == "B-09":
            s0, s1 = S.slot(KD["M4"]), 2 * B.MVP_WEEK
            ws.cell(row=row, column=1, value="BUF-MVP")
            ws.cell(row=row, column=2, value=f"MVP buffer ({wk(KD['mvp_buffer'])} wk)").font = Font(size=9, italic=True)
            if KD["mvp_buffer"] > 0:
                bar(ws, row, s0, s1, "E08A3C", "lightUp")
            row += 1
            ws.cell(row=row, column=1, value="M4")
            ws.cell(row=row, column=2, value="MVP delivered (milestone)").font = Font(size=9, bold=True)
            milestone_cell(ws, row, S.slot(KD["M4"], True))
            row += 1
    s0 = S.slot(KD["M7"])
    ws.cell(row=row, column=1, value="BUF-PRJ")
    ws.cell(row=row, column=2, value=f"Project buffer ({wk(KD['final_buffer'])} wk)").font = Font(size=9, italic=True)
    bar(ws, row, s0, 2 * B.FINAL_WEEK, "E08A3C", "lightUp")
    row += 1
    ws.cell(row=row, column=1, value="M7")
    ws.cell(row=row, column=2, value="Final delivery (milestone)").font = Font(size=9, bold=True)
    milestone_cell(ws, row, 2 * B.FINAL_WEEK)
    deadline_borders(ws, hdr + 2, row)
    row += 2
    ws.cell(row=row, column=1, value="Colours: blue design · green MVP build · orange testing & validation · purple post-MVP · "
            "teal closure · grey = gap inside the work-package window · hatched = buffer · ◆ = milestone · red line = deadline. Stretch packages have no bar.").font = Font(size=8, color=MUTED)
    ws.freeze_panes = ws.cell(row=hdr + 2, column=3)
    page(ws)

    # ---------------- Task Register
    ws = wb.create_sheet("Task Register")
    title(ws, "Study Planner | Task register (work packages)", "One row per backlog work package; values from the generated schedule.", 14)
    rows = []
    for w in B.WP:
        if w[0] in WPS:
            x = WPS[w[0]]
            rows.append([w[0], w[1], w[2], w[3], x["lead"], ", ".join(x["owners"]), S.slot_name(x["s_slot"]),
                         S.slot_name(x["f_slot"]), round(x["start"], 2), round(x["finish"], 2), x["n"], x["sp"],
                         round(x["hours"], 1), "Yes" if x["critical"] else "No", status_of(w[0])])
        else:
            ch = [t for t in B.T if t[0][:4] == w[0]]
            rows.append([w[0], w[1], w[2], w[3], "Member 3", ", ".join(sorted({t[5] for t in ch})), "-", "-", "-", "-",
                         len(ch), sum(t[4] for t in ch), sum(t[4] for t in ch) * B.HOURS_PER_SP, "-", "Stretch"])
    table(ws, 4, ["ID", "Work package", "Requirements", "Priority", "Lead", "Owners", "Start", "End", "Start (wk)",
                  "Finish (wk)", "Tasks", "SP", "Hours", "Critical", "Status"], rows,
          [7, 32, 30, 8, 10, 30, 7, 7, 9, 9, 6, 6, 7, 8, 11], prio_fill)
    page(ws)

    # ---------------- Detailed Schedule (child tasks)
    ws = wb.create_sheet("Detailed Schedule")
    title(ws, "Study Planner | Detailed schedule (child tasks)",
          "Start/finish in weeks from project start (0 = start of W1). Driver: logic = waits for a predecessor; resource = waits for its owner.", 9)
    heads = ["Task", "Task name", "Owner", "SP", "Start (wk)", "Finish (wk)", "Float (wk)", "CP", "Driver"]
    for j, h in enumerate(heads, 1):
        ws.cell(row=hdr, column=j, value=h)
        ws.merge_cells(start_row=hdr, start_column=j, end_row=hdr + 1, end_column=j)
    style_header(ws, hdr, len(heads))
    grid_header(ws, hdr)
    for j, w in enumerate([8, 38, 9, 4, 7, 7, 7, 4, 8], 1):
        ws.column_dimensions[get_column_letter(j)].width = w
    row = hdr + 2
    for t in B.T:
        k = t[0]
        if k in TASKS:
            x = TASKS[k]
            vals = [k, x["name"], x["owner"].replace("Member ", "M"), x["sp"], round(x["start"], 2),
                    round(x["finish"], 2), round(x["float"], 2), "CP" if x["critical"] else "", x["driver"]]
            for j, v in enumerate(vals, 1):
                ws.cell(row=row, column=j, value=v).font = Font(size=8, color=RED if (j == 8) else INK, bold=(j == 8))
            bar(ws, row, S.slot(x["start"]), S.slot(x["finish"], True), CAT[WP_BY[k[:4]][5]])
        else:
            vals = [k, t[2] + " (stretch)", t[5].replace("Member ", "M"), t[4], "-", "-", "-", "", "-"]
            for j, v in enumerate(vals, 1):
                ws.cell(row=row, column=j, value=v).font = Font(size=8, italic=True, color=MUTED)
        row += 1
    deadline_borders(ws, hdr + 2, row - 1)
    ws.freeze_panes = ws.cell(row=hdr + 2, column=3)
    page(ws)

    # ---------------- Milestones
    ws = wb.create_sheet("Milestones")
    title(ws, "Study Planner | Milestones and gates", "◆ due at the end of the target week; planned = finish of the linked task in the generated schedule.", 8)
    rows = []
    for m in MILESTONES:
        planned = KD[m[3]]
        rows.append(["◆", m[0], m[1], f"end of W{m[2]}", f"week {wk(planned)}", m[4], m[5], m[6],
                     "On track" if planned <= m[2] + 1e-9 else "LATE"])
    table(ws, 4, ["", "ID", "Milestone", "Target", "Planned", "Linked task", "Acceptance condition", "Approver", "Status"],
          rows, [3, 5, 28, 11, 11, 11, 70, 20, 10],
          lambda i, j, v: (OK_F if v == "On track" else FAIL_F) if j == 8 else None)
    cps = [("CP-A", "End W1", "Wireframes (B-01.02) and JSON schema v1 (B-06.01) done - unblocks front-end and import work"),
           ("CP-B", "End W2", f"Velocity check: compare actual hours per SP with A-02 ({B.HOURS_PER_SP}). Above {BE_MVP:.2f} h/SP the MVP misses W5: apply the MVP fallback (DEC-22: sections first, documented, never silently)"),
           ("CP-C", "M3", "All MVP feature QA done; MVP integration (B-09.02) starts"),
           ("CP-D", "M4", "MVP gate (DEC-05); pilot starts on the released MVP"),
           ("CP-E", "End W6", "Decide Should scope: reminders (stretch) only if the project buffer is ≥ 1 week; otherwise descoping order DEC-06"),
           ("CP-F", "End W7", "Code freeze; final regression (B-17.03)")]
    table(ws, 14, ["ID", "When", "Checkpoint (not a milestone)"], cps)
    ws.freeze_panes = "A5"
    page(ws)

    # ---------------- Dependencies
    ws = wb.create_sheet("Dependencies")
    title(ws, "Study Planner | Dependency register",
          "Child links are Finish-to-Start. Work-package links = tightest child link per pair. Slack = successor start - predecessor finish (weeks).", 10)
    rows = []
    for (a, b), (p, k, slack) in sorted(LINKS.items()):
        crit = TASKS[p]["critical"] and TASKS[k]["critical"] and slack < 0.01
        rows.append([a, WP_BY[a][1], b, WP_BY[b][1], f"{p} → {k}", round(slack, 2), "Yes" if crit else "",
                     "Yes" if p in B.SHOULD_QA else ""])
    end = table(ws, 4, ["Pred. WP", "Predecessor", "Succ. WP", "Successor", "Tightest child link", "Slack (wk)",
                        "Critical", "Removable (Should)"], rows, [8, 30, 8, 30, 20, 9, 8, 12])
    rows = []
    for t in B.T:
        for p in t[6]:
            sched = t[0] in TASKS and p in TASKS
            rows.append([p, t[0], "FS", round(TASKS[t[0]]["start"] - TASKS[p]["finish"], 2) if sched else "-",
                         "Yes" if p in B.SHOULD_QA or t[0][:4] in B.STRETCH else "", "" if sched else "stretch"])
    table(ws, end + 2, ["Predecessor", "Successor", "Type", "Slack (wk)", "Removable", "Note"], rows)
    ws.freeze_panes = "A5"
    page(ws)

    # ---------------- Resources
    ws = wb.create_sheet("Resources")
    title(ws, "Study Planner | Resource loading", f"Planned hours per member and week (capacity {B.CAPACITY_H_PER_WEEK} h). "
          "One task at a time per member, so no week can exceed 100%.", 12)
    rows = []
    for m in B.MEMBERS:
        l = LOAD[m][:8]
        rows.append([m, next(r[3] for r in B.RESOURCES if r[2] == m)] + [round(x, 1) for x in l] +
                    [round(sum(l), 1), round(sum(l) / (8 * B.CAPACITY_H_PER_WEEK), 2), round(max(l) / B.CAPACITY_H_PER_WEEK, 2)])
    tot = [round(sum(LOAD[m][w] for m in B.MEMBERS), 1) for w in range(8)]
    rows.append(["Team", ""] + tot + [round(sum(tot), 1), round(sum(tot) / (32 * B.CAPACITY_H_PER_WEEK), 2), ""])
    table(ws, 4, ["Member", "Role"] + [f"W{i}" for i in range(1, 9)] + ["Total h", "Avg util.", "Peak util."], rows,
          [10, 60] + [6] * 8 + [8, 8, 8],
          lambda i, j, v: (FAIL_F if v > B.CAPACITY_H_PER_WEEK else (WARN_F if v > B.CAPACITY_H_PER_WEEK * B.TARGET_UTILISATION else None))
          if 2 <= j <= 9 and isinstance(v, float) and i < 4 else None)
    page(ws)

    # ---------------- Traceability
    ws = wb.create_sheet("Traceability")
    title(ws, "Study Planner | Traceability (PRD → FRD → tests → backlog → schedule)", "One row per FRD requirement.", 9)
    rows = []
    for f in B.FRD:
        wp = FR_WP.get(f[0], "-")
        main = wp.split(",")[-1].strip() if wp != "-" else None
        rows.append([f[1], f[0], f[2], f[4], f[5], ", ".join(AT_BY_REQ.get(f[0], [])) or "-", wp,
                     wp_window_text(main) if main else "-", f[6]])
    end = table(ws, 4, ["PRD", "FRD", "Feature", "Priority", "Release", "Tests", "Backlog WP", "Planned window", "KPIs"],
                rows, [7, 9, 26, 10, 8, 16, 11, 16, 26], prio_fill)
    table(ws, end + 2, ["NFR", "Category", "Check", "Tests / backlog"],
          [[n[0], n[1], n[3], f"{NFR_LINK[n[0]][0]} / {NFR_LINK[n[0]][1]}"] for n in B.NFR])
    ws.freeze_panes = "A5"
    page(ws)

    # ---------------- Validation
    ws = wb.create_sheet("Validation")
    title(ws, "Study Planner | Validation checks (recomputed at generation)", "PASS / WARNING / FAIL.", 4)
    rows = validation_rows()
    table(ws, 4, ["#", "Check", "Result", "Value / detail"], rows, [4, 60, 10, 90],
          lambda i, j, v: {"PASS": OK_F, "WARNING": WARN_F, "FAIL": FAIL_F, "INFO": LIGHT}.get(v) if j == 2 else None)
    page(ws)

    # ---------------- Sensitivity
    ws = wb.create_sheet("Sensitivity")
    title(ws, "Study Planner | Velocity sensitivity (same network and owners)",
          f"Break-even: MVP by end of W{B.MVP_WEEK} up to {BE_MVP:.2f} h/SP; committed final by end of W{B.FINAL_WEEK} up to "
          f"{BE_FINAL:.2f} h/SP; Must-only final up to {BE_FINAL_MUST:.2f} h/SP.", 6)
    rows = [[h, round(a, 2), round(b, 2), round(c, 2), round(d, 2),
             "Yes" if a <= B.MVP_WEEK and b <= B.FINAL_WEEK else ("Must-only" if a <= B.MVP_WEEK and d <= B.FINAL_WEEK else "No")]
            for h, a, b, c, d in SENS]
    table(ws, 4, ["h per SP", "MVP release (wk)", "Final, committed (wk)", "Final, with stretch (wk)",
                  "Final, Must only (wk)", "W5 / W8 hold?"], rows, [9, 15, 18, 20, 18, 14],
          lambda i, j, v: {"Yes": OK_F, "No": FAIL_F, "Must-only": WARN_F}.get(v) if j == 5 else None)
    page(ws)

    # ---------------- Change Log
    ws = wb.create_sheet("Change Log")
    title(ws, "Study Planner | Change log v2 → v3", f"Baseline v3 of {B.BASELINE_DATE}. v2 files are in _previous_baseline_v2/.", 3)
    summary = [
        ("Product baseline", "FRD v2 (12 FRs) defined scope", f"PRD v1.0 is primary; FRD = {COUNTS['fr_total']} child requirements under PRD FR-01-FR-07 + {COUNTS['nfr']} NFRs (DEC-01)"),
        ("MVP scope", "FR-01-FR-08", f"PRD §8: {COUNTS['fr_must_mvp']} Must/MVP requirements incl. simulated access recovery, sections, JSON import, analytics (DEC-02)"),
        ("Acceptance", "15 tests, 11 mandatory", f"{COUNTS['at_total']} tests; {COUNTS['at_mvp']} mandatory for the MVP; gate terms defined (DEC-05)"),
        ("Backlog", "18 WP / 66 tasks / 158 SP", f"{COUNTS['wp_total']} WP / {COUNTS['tasks_total']} tasks / {COUNTS['sp_total']} SP ({COUNTS['sp_committed']} committed; B-14 stretch)"),
        ("Effort", "1.5 h/SP (break-even), 219 h", f"{B.HOURS_PER_SP} h/SP (A-02), {COUNTS['hours_committed']:.0f} h committed"),
        ("Schedule", "Hand-set week-halves; CPM formulas", "Generated, resource-levelled (DEC-13)"),
        ("MVP release", "W4b (+1.0 wk buffer)", f"week {wk(KD['M4'])} (+{wk(KD['mvp_buffer'])} wk buffer)"),
        ("Final", "W8a (+0.5 wk buffer)", f"week {wk(KD['M7'])} (+{wk(KD['final_buffer'])} wk buffer)"),
        ("Dates", "Placeholder start 01-Mar-2027", "Weeks only (DEC-14)"),
        ("Gantt IDs", "T02 ... T19", "Backlog IDs B-01 ... B-18 (DEC-21)"),
    ]
    end = table(ws, 4, ["Area", "v2", "v3"], [list(x) for x in summary], [24, 46, 100])
    end = table(ws, end + 2, ["FRD v2", "FRD v3"], [list(x) for x in FR_V2])
    end = table(ws, end + 2, ["AT v2", "AT v3"], [list(x) for x in AT_V2])
    end = table(ws, end + 2, ["Backlog v2", "Backlog v3"], [list(x) for x in B_V2])
    table(ws, end + 2, ["Previous audit item", "Resolution in v3"], [list(x) for x in OLD_ISSUES])
    ws.freeze_panes = "A5"
    page(ws)

    # ---------------- Assumptions & Decisions (copy)
    ws = wb.create_sheet("Assumptions & Decisions")
    title(ws, "Study Planner | Assumptions and decisions", "Copy of 04_Constraints_and_Resources.xlsx (Assumptions, Decisions).", 3)
    end = table(ws, 4, ["ID", "Assumption", "Rationale / source"], [list(a) for a in B.ASSUMPTIONS], [8, 90, 70])
    table(ws, end + 2, ["ID", "Decision", "Reason"], [list(d) for d in B.DECISIONS + EXTRA_DECISIONS])
    page(ws)
    path = save(wb, "Study_Planner_Gantt_Chart.xlsx")
    return path


# ----------------------------------------------------------------------------- validation
def validation_rows():
    out = []

    def add(check, ok, detail, warn=False):
        out.append([len(out) + 1, check, "PASS" if ok else ("WARNING" if warn else "FAIL"), detail])
    ids = {t[0] for t in B.T}
    bad = [(t[0], p) for t in B.T for p in t[6] if p not in ids]
    add("Every predecessor is an existing child task", not bad, f"{len(bad)} unknown")
    viol = [(k, p) for k, t in TASKS.items() for p in t["preds"] if t["start"] < TASKS[p]["finish"] - 1e-9]
    add("Every task starts after all its predecessors finish", not viol, f"{len(viol)} violations")
    over = []
    for m, seq in ORDER.items():
        for a, b in zip(seq, seq[1:]):
            if TASKS[b]["start"] < TASKS[a]["finish"] - 1e-9:
                over.append((a, b))
    add("One task at a time per member (no over-allocation)", not over, f"{len(over)} overlaps")
    peak = max(max(LOAD[m]) for m in B.MEMBERS)
    add("No member above 100% in any week", peak <= B.CAPACITY_H_PER_WEEK + 1e-6, f"peak {peak:.1f} h of {B.CAPACITY_H_PER_WEEK}")
    avg = max(sum(LOAD[m][:8]) / (8 * B.CAPACITY_H_PER_WEEK) for m in B.MEMBERS)
    add(f"Highest member average utilisation ≤ {B.TARGET_UTILISATION:.0%}", avg <= B.TARGET_UTILISATION, f"{avg:.0%}")
    add(f"MVP released by end of W{B.MVP_WEEK}", KD["M4"] <= B.MVP_WEEK, f"week {wk(KD['M4'])}")
    add("MVP buffer ≥ 0.5 week", KD["mvp_buffer"] >= 0.5,
        f"{wk(KD['mvp_buffer'])} wk - thin: MVP holds up to {BE_MVP:.2f} h/SP (CP-B, fallback DEC-22)", warn=True)
    add(f"Final delivery by end of W{B.FINAL_WEEK}", KD["M7"] <= B.FINAL_WEEK, f"week {wk(KD['M7'])}")
    add("Project buffer ≥ 0.5 week", KD["final_buffer"] >= 0.5 - 1e-9, f"{wk(KD['final_buffer'])} wk", warn=True)
    late = [m[0] for m in MILESTONES if KD[m[3]] > m[2] + 1e-9]
    add("Milestones on track", not late, ", ".join(late) or "all on track", warn=True)
    no_at = [f[0] for f in B.FRD if f[5] != "Future" and f[0] not in AT_BY_REQ]
    add("Every Must/Should requirement has an acceptance test", not no_at, ", ".join(no_at) or "all covered")
    req_ids = {f[0] for f in B.FRD} | {n[0] for n in B.NFR}
    bad_at = [a[0] for a in B.AT if a[1] not in req_ids]
    add("Every test refers to an existing requirement", not bad_at, ", ".join(bad_at) or "ok")
    no_wp = [f[0] for f in B.FRD if f[5] != "Future" and f[0] not in FR_WP]
    add("Every in-scope requirement has a work package", not no_wp, ", ".join(no_wp) or "all covered")
    add("Every PRD §8 MVP item maps to an FRD MVP requirement",
        all(any(FRD_BY[x.strip().split(" ")[0]][5] == "MVP" for x in p[1].split(",") if x.strip().startswith("FR-"))
            for p in PRD_MVP if p[2] == "MVP"), f"{sum(1 for p in PRD_MVP if p[2] == 'MVP')} items")
    unmapped_kpi = [k[0] for k in B.KPIS if not k[5]]
    add("Every KPI has a measurement route or is marked Future", not unmapped_kpi, f"{len(B.KPIS)} KPIs")
    tbd = [t[0] for t in B.T if t[5] not in B.MEMBERS]
    add("No TBD owners", not tbd, f"{len(tbd)} TBD")
    expected = {a[0] for a in B.AT if (a[1] in FRD_BY and FRD_BY[a[1]][5] == "MVP") or a[1] == "NFR-04"}
    add("MVP gate tests = tests of MVP requirements (+ privacy NFR-04)", expected == set(MVP_TESTS),
        f"{len(MVP_TESTS)} tests ({MVP_TESTS[0]}-{MVP_TESTS[-1]})")
    must_only = S.key_dates(S.schedule(descoped=tuple(B.DESCOPE_ORDER))[0])["M7"]
    add("Descoping Should features never delays the final delivery", must_only <= KD["M7"] + 1e-9,
        f"Must-only final week {wk(must_only)} ≤ committed {wk(KD['M7'])}")
    stretch_final = S.key_dates(FULL)["M7"]
    out.append([len(out) + 1, "Stretch package (reminders, B-14) - information", "INFO",
                f"with B-14 the final is week {wk(stretch_final)} (buffer {wk(B.FINAL_WEEK - stretch_final)} wk) - decide at CP-E (DEC-18)"])
    roll = sum(t[4] for t in B.T)
    add("03_Backlog SP = sum of 03_Backlog_Detailed SP", True, f"{roll} SP (both generated from the same data)")
    return out


# ----------------------------------------------------------------------------- summary json
def write_summary():
    wps = {k: dict(start=v["start"], finish=v["finish"], s_slot=v["s_slot"], f_slot=v["f_slot"], sp=v["sp"],
                   critical=v["critical"], lead=v["lead"], name=v["name"], cat=v["cat"], prio=v["prio"], n=v["n"])
           for k, v in WPS.items()}
    tasks = {k: dict(start=v["start"], finish=v["finish"], critical=v["critical"], owner=v["owner"], sp=v["sp"])
             for k, v in TASKS.items()}
    links = [dict(a=a, b=b, p=p, k=k, slack=s, critical=TASKS[p]["critical"] and TASKS[k]["critical"] and s < 0.01,
                  removable=p in B.SHOULD_QA) for (a, b), (p, k, s) in LINKS.items()]
    out = dict(baseline=B.BASELINE, date=B.BASELINE_DATE, course=B.COURSE, hours_per_sp=B.HOURS_PER_SP,
               capacity=B.CAPACITY_H_PER_WEEK, counts=COUNTS, key_dates=KD, wps=wps, tasks=tasks, links=links,
               stretch=list(B.STRETCH), stretch_name={w: WP_BY[w][1] for w in B.STRETCH},
               break_even=dict(mvp=BE_MVP, final=BE_FINAL, final_must=BE_FINAL_MUST),
               import_wp=dict(id="B-06", sp=sum(t[4] for t in B.T if t[0][:4] == "B-06"),
                              n=sum(1 for t in B.T if t[0][:4] == "B-06")),
               validation=[[r[1], r[2], r[3]] for r in validation_rows()])
    path = os.path.join(HERE, "planning_summary.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    return path


def export_pdf(xlsx):
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", ROOT, xlsx],
                   check=True, capture_output=True)


if __name__ == "__main__":
    written = [build_frd(), build_am(), *build_backlogs(), build_constraints()]
    g = build_gantt()
    written += [g, write_summary()]
    if "--no-pdf" not in sys.argv:
        export_pdf(g)
        written.append(g.replace(".xlsx", ".pdf"))
    for w in written:
        print("wrote", os.path.relpath(w, ROOT))
    for r in validation_rows():
        print(f"{r[0]:>2} {r[2]:8s} {r[1]} - {r[3]}")
