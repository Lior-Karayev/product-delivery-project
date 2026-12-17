#!/usr/bin/env python3
"""Write the v4 documents (PRD, risk register, management summary, README) from the data and the computed plan."""
import math
import os
import re
import subprocess
import sys

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

from common import C, K, MS, N, OUT, P, S, TASKS, W, WPS, sev, short, v3v4, w1, win, req_text

FIN, ENG = MS[W.FINAL], MS[W.ENGINEERING]
U = P["utilisation"]
SC = {s["id"]: s for s in P["scenarios"]}
join = lambda x: ", ".join(x) or "-"


def tab(head, rows):
    cell = lambda v: str(v).replace("|", "/").replace("\n", " ")
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(cell(c) for c in r) + " |" for r in rows])


def months(v):
    return f"{v / 40 * 12:.0f}"


def prd():
    g = lambda p: tab(["ID", "Requirement", "Class", "Priority", "Milestone", "Decisions"],
                      [[r["id"], f"**{r['title']}.** {r['text']}", S.CLASS[r["cls"]], r["moscow"], r["ms"] if r["ms"] != "-" else "Not in the MVP", join(r["pds"])] for r in S.FR if r["id"].startswith(p + ".")])
    o = [f"""# Product Requirements Document v4: Study Planner

**Product:** Study Planner · **Course:** {C.COURSE} · **Version:** 4.0 · **Date:** {C.BASELINE_DATE}
**Status:** planning baseline v4, draft for PM approval at gate G-01
**Consolidates:** PRD v1.1, PRD addendum v2.1 and the PM scope correction of {C.BASELINE_DATE}. Those files are unchanged.

## 1. What changed

- The MVP is now **one expanded MVP** with all confirmed product expansions. There are no releases V1.1, V1.2 or V2.0.
- The eight-week MVP (baseline v3) is history. Its application is the starting point for v4.
- Real accounts replace simulated ones.
- Individual AI-derived insights for lecturers stay **conditional**. PD-09 is still open.

Requirement classes:

| Class | Meaning |
|---|---|
| Confirmed | Decided by the PM. Committed in v4 |
| Proposed | Planned because it makes a confirmed item safe or workable. The PM can remove it |
| Conditional | Built only after its decision gates |
| Future opportunity | Not planned |
| Out of scope | Replaced, or not a system function |

## 2. Vision and problem

Study Planner is an AI-powered learning and academic planning platform. It helps each person understand what to study, when and how, and which subjects need more attention.

- **Students** see deadlines in several places, but not which work matters most or when it fits into their week.
- **Independent learners** have a goal, but no syllabus, structure, feedback or pace.
- **Institutions and lecturers** often learn about difficulties only after a failed assignment or exam.

The guiding principle of PRD v1.1 stays: measure how well the product helps people manage their studies, not how long they use it.

## 3. Audiences

| Audience | Main need | Who pays |
|---|---|---|
| Academic students | Know what to do next | Student or institution |
| Independent learners | Turn a goal into an achievable course | Learner |
| Institutions and lecturers | Support students earlier, with governed AI | Institution |

All three are served by the expanded MVP. The order of work is in DEC-31.

## 4. Scope of the expanded MVP
"""]
    o.append(tab(["Area", "Scope item", "Requirements"], [[a, t, r] for a, it in C.PM_SCOPE for t, r in it]))
    o.append("""
### Boundaries

- Practice assessments are not official grading.
- Private conversations are never available to lecturers or institutions.
- The product does not replace Moodle, run official quizzes, or collect live exam questions.
- It does not store Moodle passwords.
- It does not diagnose learning disabilities or medical conditions.

## 5. Functional requirements

Acceptance criteria and tests are in `01_FRD_v4.xlsx` and `02_Acceptance_Matrix_v4.xlsx`.
""")
    for k, t in S.GROUPS.items():
        o.append(f"### {k} {t}\n\n{g(k)}\n")
    o.append("## 6. Non-functional requirements\n\nValues marked A-10 or A-31 are provisional until measured.\n\n" +
             tab(["ID", "Category", "Requirement", "Measure", "Class", "Milestone"], [[r["id"], r["title"], r["text"], r["measure"], S.CLASS[r["cls"]], r["ms"]] for r in S.NFR]))
    o.append("""
## 7. Data and AI principles

| Information type | Treatment |
|---|---|
| Structured (API, file) | Show source and last update |
| Extracted (syllabus) | Show the passage; confirm important values |
| Inferred (estimates, findings) | Label as an estimate; the user can change or dispute it |
| User-provided | Use it, and show who entered it |

- The AI recommends priorities and builds plans. Rules check facts: free time, verified deadlines, manual blocks. The user has the final word.
- Completion, submission and "late submission is possible" are three separate facts.
- Help for graded work is guided. Full solutions are for ungraded practice.
- The product works without personal parameters and without AI, and says what is missing.

## 8. Privacy

- Four separate permissions: record, process, aggregate, disclose. One never implies another.
- Conversations are stored apart from all lecturer and institution functions.
- Small groups are suppressed in class analytics, and results are delayed.
- Legal advice is needed on consent, minors, retention and notices (X-01). This document is not legal advice.

**PD-09 is intentionally unresolved:** *Can students refuse to share AI-derived learning analytics or identified difficulties with their lecturers?* The project team and the course instructor decide (gate G-10). No requirement assumes an answer.

## 9. Business model

A limited free plan, a monthly AI subscription with a renewable allowance, extra usage packages, and institutional licences with a limit. No price, allowance or partnership is assumed. Gate G-03 decides them after costs are measured.

## 10. Success metrics
""")
    o.append(tab(["ID", "KPI", "Measurement", "Frequency"], [k[:4] for k in S.KPIS]))
    o.append("""
Pilot targets from PRD v1.1 stay: at least 80% of pilot users create or import a course (PT-1), and at least 60% of activated users return in the fourth week (PT-2). The v4 student pilot is long enough to observe the fourth week for users who join at the start.

## 11. Open decisions
""")
    o.append(tab(["Gate", "Decision", "PD", "Decided by", "Planned week", "Latest week without delay", "Blocks"],
                 [[k, n["name"], n["pd"], n["approver"], w1(n["finish"]), w1(n["finish"] + n["float"]), n["blocks"]] for k, n in N.items() if n["kind"] == "gate"]))
    o.append(f"""
## 12. Conflicts found and how v4 handles them

| Conflict | Handling |
|---|---|
| The addendum has 55 expansion requirements; one (FR-17.3) is marked Future | 54 are in scope; FR-17.3 stays a future opportunity (DEC-35) |
| PRD v1.1 asks for simulated accounts; the expanded MVP needs real ones | Real accounts in v4 (DEC-28) |
| FR-04.5 and FR-13.1 describe the same function | FR-04.5 is replaced by FR-13.1 |
| FR-03.6 was "Won't"; the PM now includes official Moodle integration | FR-03.6 is in scope through FR-15.2 |
| v3 assumed that an outside team builds the browser extension | v4 plans the work (A-27) |
| PD-02 orders customer segments and gates expansion on evidence | Replaced by the single MVP (DEC-25). Only the order of work remains |
| Grades (FR-06.1) are not in the PM's list, but KPI-03 needs them | Stay future; KPI-03 is not measured. Needs PM confirmation |
""")
    return "\n".join(o)


def risks():
    tasks = lambda r: [t for t in TASKS.values() if r in t["risks"]]
    sc = lambda v: (v[0] * v[1], v[2] * v[3])
    rows = []
    for r in sorted(C.RISKS, key=lambda r: -sc(r[3])[0]):
        a, b = sc(r[2]), sc(r[3])
        rows.append([r[0], r[1], f"{a[0]} → {a[1]}", f"**{b[0]} → {b[1]}**", f"{sev(b[0])} → {sev(b[1])}", "Changed" if r[2] != r[3] else "-", f"{sum(t['sp'] for t in tasks(r[0]))} SP in {len(tasks(r[0]))} tasks"])
    cnt = lambda i, v: ", ".join(f"{n} {s.lower()}" for s in ("Critical", "High", "Medium", "Low") if (n := sum(sev(sc(r[v])[i]) == s for r in C.RISKS)))
    o = [f"""# Risk Register v4: Study Planner

**Version:** 4.0 · **Date:** {C.BASELINE_DATE} · **Status:** reassessment for planning baseline v4, needs PM approval
**Based on:** [`RISK_REGISTER.md`](../RISK_REGISTER.md) v1.0, which stays unchanged because the risk presentation uses its values. Method, scales, evidence and full descriptions are there.

## 1. Result

| | Before mitigation | After mitigation |
|---|---|---|
| Version 1.0 | {cnt(0, 2)} | {cnt(1, 2)} |
| Version 4.0 | {cnt(0, 3)} | {cnt(1, 3)} |

The decision to build one expanded MVP raises exposure in five risks: R-04, R-09, R-10, R-14 and R-15. Scores are team judgement, not measurements.

## 2. All 15 risks

Scores are probability × impact, before → after mitigation.
"""]
    o.append(tab(["ID", "Risk", "v1.0", "v4.0", "Severity v4", "Change", "Work in the plan"], rows))
    o.append("\nA task can reduce several risks, so the last column must not be added up.\n\n## 3. What changed and why\n")
    for r in C.RISKS:
        if r[2] != r[3]:
            o.append(f"- **{r[0]} {r[1]}** ({r[3][0]}×{r[3][1]}, after mitigation {r[3][2]}×{r[3][3]}). {r[5]}")
    o.append(f"""
### R-15 in detail

The earlier response was to avoid the risk: deliver the student planner first and expand on evidence. The PM has decided otherwise. The new response is to **mitigate**:

| Measure | In the plan |
|---|---|
| Modular architecture | 04.01 module contracts, 02.01 automated contract tests |
| Incremental internal development | Capability order DEC-31, milestones EM-02 to EM-09 |
| Parallel workstreams | Ten areas; the limit is two people for backend and AI work (R-16) |
| Integration checkpoints | IC-1 to IC-4 (02.02 to 02.05) before system integration |
| Early validation of high-risk parts | 13.02 extraction, 14.01 Moodle, 15.01 AI cost, 18.05 ranking, 03.09 prototype |
| Scope change control | 01.03; every addition or removal needs a PM decision |
| Forecast reviews | 01.04 after the first 100 SP, 02.06 and 02.07 |
| Schedule buffer | {w1(FIN['buffer'])} weeks (80% value) |

**Remaining concern.** Evidence from real users arrives only in the student pilot, planned to end in week {w1(MS['EM-13']['planned'])}. By then most of the effort is spent. No internal measure removes this.

## 4. Mitigation activities

Each activity has an owner, effort and place in the schedule. Details are in `03_Backlog_Detailed_v4.xlsx`.
""")
    for r in C.RISKS:
        ts = sorted(tasks(r[0]), key=lambda t: t["start"])
        o.append(f"### {r[0]} {r[1]}\n\n**Response:** {r[6]}\n\n**Contingency, not scheduled:** {r[7]}\n")
        o.append(tab(["Task", "Activity", "Responsible", "Hours", "Window"], [[t["id"], t["name"], t["owner"], f"{t['hours']:.0f}", win(t)] for t in ts if t["id"] not in ("39.03", "39.04", "39.05", "43.02", "43.05")]) + "\n")
    o.append("## 5. Proposed delivery risks\n\nNew in v4. They need PM approval and are not part of the 15 product risks.\n")
    o.append(tab(["ID", "Risk", "Before", "After", "Why", "Response"], [[r[0], r[1], f"{r[2][0] * r[2][1]} {sev(r[2][0] * r[2][1])}", f"{r[2][2] * r[2][3]} {sev(r[2][2] * r[2][3])}", r[4], r[5]] for r in C.NEW_RISKS]))
    o.append("""
## 6. Open points

- **PD-09 is intentionally unresolved.** It blocks only tasks 36.03 to 36.05.
- R-04 must be scored again at gate G-11, before any lecturer sees an individual AI-derived insight.
- Legal, privacy, financial and contractual commitments are not approved by this register.
""")
    return "\n".join(o)


PATHS = [
    ("From data to an adaptive plan", ["11.01", "18.01", "18.02", "19.02", "20.01", "20.05", "20.06", "02.03"],
     ["The ranking needs weights, exams and source labels, so the data model comes first", "The AI ranks prepared signals", "The weekly plan places work in the order of the ranking",
      "Replanning changes an existing plan", "Evaluation needs the finished function", "The feature test uses the evaluated version", "The checkpoint joins planning with imported data"]),
    ("From legal advice to account deletion", ["37.02", "X-01", "37.03", "G-05", "06.04", "06.05", "06.07"],
     ["The adviser needs prepared questions", "Policies are drafted from the advice", "The PM decides on the drafts", "Deletion rules cannot be coded before the retention decision", "Screens use the finished service", "The test covers the complete flow"]),
    ("From institutional request to final acceptance", ["32.04", "X-04", "42.01", "42.02", "X-07", "42.04", "43.04", "43.05", "44.04", "44.05"],
     ["Authorization starts with a formal request", "Real Moodle data is not allowed before authorization", "Training uses the institution's real courses", "The pilot starts with trained users", "Analysis needs the full period",
      "Fixes follow the findings", "The final regression tests the fixed version", "Acceptance evidence records the final results", "The review needs the evidence"]),
    ("From AI cost to live subscriptions", ["15.01", "29.01", "29.03", "G-03", "30.01", "31.02", "31.03", "31.06", "31.07"],
     ["The cost model uses measured cost per action", "Terms compare price options with cost", "The PM decides on the options", "Plan rules implement the decision", "A subscription buys a defined plan", "Packages and refunds change an existing subscription",
      "All payment flows are tested together", "Live money only after tests pass"]),
]


def summary():
    crit = P["critical_sequence"]
    o = [f"""# Planning Baseline v4: management summary

**Date:** {C.BASELINE_DATE} · **Status:** draft for PM approval · all values are planning estimates, not results

## 1. Main result

**The complete expanded MVP needs about {P['duration']:.0f} project weeks with the current team. We recommend committing to {math.ceil(P['commitment'])} weeks.**

- The work is {K['hours']:,.0f} hours ({K['sp']:,} Story Points). The team can plan 51 hours per week.
- The MVP is **engineering-ready in week {w1(ENG['planned'])}** (week {w1(ENG['p80'])} with buffer). This does not depend on an institution.
- **Final acceptance in week {w1(FIN['planned'])}** does depend on one: it needs Moodle authorization and a pilot institution. Neither exists today.
- A project week is a week in which all four members work. With 40 such weeks per year, {P['duration']:.0f} weeks take about {months(P['duration'])} months and {math.ceil(P['commitment'])} weeks about {months(math.ceil(P['commitment']))} months.

The chance of finishing by week {P['duration']:.0f} without using the buffer is low: in the simulation half of the runs end after week {w1(FIN['p50'])}.

## 2. Feasibility

**Technically possible, but high risk for a four-person team working 15 hours a week.**

1. **Two people set the pace.** Backend, data, AI, integration and security work can only be done by Members 3 and 4. They are fully planned until system integration. Members 1 and 2 have free time.
2. **The estimate is probably optimistic.** {K['hours']:,.0f} hours for {K['in_scope']} requirements is about {K['hours'] / K['in_scope']:.0f} hours each, including design, testing, pilots and documents. Two hours per point has never been measured.
3. **Market evidence comes late.** The student pilot ends in week {w1(MS['EM-13']['planned'])}. The earlier plan tested demand before expanding.
4. **Some conditions are outside the team:** an institution, legal advice, a legal entity for payments, a budget for AI usage and a security test.

The single MVP is kept as decided. If the date matters more than the full scope, that is a PM decision; this plan removes nothing by itself.

## 3. Scope

{K['in_scope']} requirements are in scope: {K['confirmed']} confirmed, {K['proposed']} proposed, {K['conditional']} conditional. {K['future']} are future opportunities and {K['out']} are replaced or not a system function. All {K['expansion_in_scope']} active expansion requirements of the addendum are included.
"""]
    o.append(tab(["Area", "Work packages", "Tasks", "SP", "Hours", "Weeks"], [[a["name"], len(x), sum(w["n"] for w in x), sum(w["sp"] for w in x), f"{sum(w['hours'] for w in x):.0f}", f"{w1(min(w['start'] for w in x))}-{w1(max(w['finish'] for w in x))}"]
                                                                     for a in P["areas"] if (x := [w for w in WPS.values() if w["area"] == a["key"]])]))
    o.append("\n## 4. Baseline v3 and v4\n\n" + tab(["Topic", "v3 (history)", "v4"], v3v4()))
    o.append("\n## 5. Milestones\n\nInternal checkpoints, not releases. Several areas run in parallel.\n\n" +
             tab(["ID", "Milestone", "Planned week", "With buffer"], [[m["id"], m["name"], w1(m["planned"]), w1(m["p80"])] for m in sorted(MS.values(), key=lambda m: m["planned"])]))
    o.append(f"""
## 6. What sets the date

**Logical critical path, {w1(P['logical_duration'])} weeks.** It uses dependencies only, as if people were unlimited:

`{' → '.join(P['critical_path'])}`

The longest logical chain is the institutional one: security and privacy pack, API request, {N['X-04']['base']:.0f} weeks of waiting, pilot, fixes, acceptance.

**Critical sequence with four people, {w1(P['duration'])} weeks.** {len(crit)} steps. Until week {w1(MS['EM-10']['planned'])} it is mostly the work of Members 3 and 4. After that it is integration, security test, institutional pilot and final regression:

`{' → '.join(k for k, _ in crit)}`

A link in this chain is either a dependency or the same person being busy. The Gantt workbook gives the reason for each step.

**Approval is not on the critical sequence.** It can take {P['approval_float']:.0f} weeks longer than assumed before the planned end moves, if the request is filed in week {w1(N['32.04']['finish'])}.

## 7. Utilization and bottlenecks
""")
    o.append(tab(["Member", "Hours", "Whole plan", "Until integration", "Highest week"], [[m, f"{v['hours']:.0f}", f"{v['avg']:.0%}", f"{v['until_rc1']:.0%}", f"{v['peak']:.0%}"] for m, v in U.items()]))
    o.append("\nShare of 15 hours per week. The target is at most 85%.\n\n## 8. External dependencies\n\nNo party has been contacted and no date is confirmed.\n\n" +
             tab(["ID", "Wait", "Assumed weeks (low / base / high)", "Planned", "Room before the end moves"], [[k, n["name"], f"{n['low']:g} / {n['base']:g} / {n['high']:g}", win(n), f"{P['approval_float'] if k == 'X-04' else n['float']:.1f} weeks"] for k, n in N.items() if n["kind"] == "ext"]))
    o.append("\n## 9. Schedule buffers\n\n" + tab(["Milestone", "Planned", "50% value", "80% value", "Buffer"], [[f"{m['id']} {m['name']}", w1(m["planned"]), w1(m["p50"]), w1(m["p80"]), w1(m["buffer"])] for m in (MS["EM-04"], ENG, MS["EM-13"], FIN)]) +
             "\n\nFrom 6,000 simulation runs with the ranges in A-33 and A-36. The ranges are judgement, so the buffer is as well.\n\n## 10. Example dependency paths\n")
    for name, ids, why in PATHS:
        o.append(f"**{name}**\n\n" + tab(["From", "To", "Reason"], [[f"{a} {N[a]['name']}", f"{b} {N[b]['name']}", r] for a, b, r in zip(ids, ids[1:], why)]) + "\n")
    o.append("## 11. Sensitivity\n\nEach scenario is planned again from the beginning, without buffer.\n\n" +
             tab(["ID", "Scenario", "Engineering-ready", "Final", "Change"], [["-", "Baseline", w1(P["engineering"]), w1(P["duration"]), "-"]] + [[s["id"], s["text"], w1(s["engineering"]), w1(s["final"]), f"{s['delta']:+.1f}"] for s in P["scenarios"]]))
    o.append(f"""
**Strongest effects, in order:**

1. **Hours per Story Point.** 3.0 instead of 2.0 adds {SC['S-08']['delta']:.0f} weeks.
2. **Team availability.** 10 hours per week instead of 15 also adds {SC['S-02']['delta']:.0f} weeks. The two are equal because both change only the ratio of work to time.
3. **Backend and AI capacity.** Half of Member 4 missing adds {SC['S-03']['delta']:.0f} weeks. Training Members 1 and 2 saves about {-SC['S-12']['delta']:.0f}.
4. **AI complexity.** 50% more AI effort adds {SC['S-04']['delta']:.0f} weeks.
5. **Approval delay.** 8 more weeks change nothing; 26 more weeks add about {SC['S-06']['delta']:.0f}.

Small differences (under one week) are within the accuracy of the method.

## 12. Risk exposure

R-15 rises from 20 to 25 and stays high after mitigation (12). R-04, R-09, R-10 and R-14 also rise. Four new delivery risks are proposed. See [`RISK_REGISTER_v4.md`](RISK_REGISTER_v4.md).

## 13. Decisions needed from the PM

| Decision | Needed by week | Why |
|---|---|---|
| Approve scope, proposed requirements and DEC-35 (G-01) | {w1(N['G-01']['finish'])} | Blocks the production data model |
| AI provider and test budget (G-02) | {w1(N['G-02']['finish'] + N['G-02']['float'])} | Blocks every AI function |
| Legal advice budget (X-01) | {w1(N['X-01']['start'])} | Feeds G-05, G-06, G-07 and G-12 |
| Commercial terms (G-03) | {w1(N['G-03']['finish'] + N['G-03']['float'])} | Blocks plans and payments |
| PD-09, with the course instructor (G-10) | {w1(N['G-10']['finish'] + N['G-10']['float'])} | Blocks individual insights only |
| Budget for the independent security test (38.04) | {w1(N['38.04']['finish'] + N['38.04']['float'])} | Blocks the institutional pilot |
| Legal entity for live payments (A-28) | {w1(N['X-03']['start'])} | Blocks live payments and EM-15 |
| What happens if no institution joins (S-15) | {w1(ENG['planned'])} | EM-15 cannot close without a decision |
| Train Members 1 and 2 on AI and data tasks (S-12) | {w1(MS['EM-01']['planned'])} | Cheapest way to shorten the plan |

## 14. Most important assumptions

- 15 hours per member per week, 85% planned (A-01, A-30).
- 2.0 hours per Story Point, kept until measured (A-02). Task 01.04 recalculates the plan after the first 100 SP.
- Members can cover the second skills listed for them (A-29).
- The v3 application can be reused (A-34). If not, the plan grows by about {SC['S-10']['delta']:.0f} weeks.
- Waiting times are allowances (A-36).
""")
    return "\n".join(o)


def readme():
    files = [("Management summary", "PLANNING_SUMMARY_v4.md"), ("Executive dependency map", "dependency_maps/Study_Planner_Dependency_Map_v4_Executive.png"), ("Complete technical network", "dependency_maps/Study_Planner_Dependency_Map_v4_Technical_Network.svg"),
             ("Gantt chart", "Study_Planner_Gantt_Chart_v4.png"), ("Gantt workbook: schedule, buffers, sensitivity", "Study_Planner_Gantt_Chart_v4.xlsx"), ("Product roadmap", "Study_Planner_Roadmap_v4.png"), ("PRD", "PRD_v4.md"), ("PRD, Word", "PRD_v4.docx"), ("FRD", "01_FRD_v4.xlsx"),
             ("Acceptance matrix", "02_Acceptance_Matrix_v4.xlsx"), ("Product backlog", "03_Backlog_v4.xlsx"), ("Detailed backlog, WBS, gates, dependencies", "03_Backlog_Detailed_v4.xlsx"), ("Constraints, resources, assumptions, decisions", "04_Constraints_and_Resources_v4.xlsx"),
             ("Milestones", "05_Milestones_v4.xlsx"), ("Risk register", "RISK_REGISTER_v4.md"), ("Validation report", "VALIDATION_REPORT_v4.md"), ("Computed plan (data)", "planning_summary.json")]
    d = "dependency_maps/Study_Planner_Dependency_Map_v4_Area_"
    return f"""# Planning Baseline v4

The plan for one expanded MVP. Baseline v3 stays unchanged in the repository root.

**{P['duration']:.0f} project weeks planned, {math.ceil(P['commitment'])} with buffer** · {K['in_scope']} requirements · {K['at_total']} tests · {K['wp']} work packages · {K['tasks']} tasks · {K['sp']:,} SP · {K['hours']:,.0f} hours · {K['milestones']} milestones

| Document | File |
|---|---|
""" + "\n".join(f"| {a} | [{os.path.basename(b)}]({b}) |" for a, b in files) + """

## Dependency maps by area

| Area | Map |
|---|---|
""" + "\n".join(f"| {a['key']} {a['name']} | [PNG]({d}{a['key']}.png) · [SVG]({d}{a['key']}.svg) · [PDF]({d}{a['key']}.pdf) |" for a in P["areas"]) + """

## How to read the maps

- **Executive map:** all work packages on the time axis, with milestones, gates, waits and buffer. It shows selected links only and says which.
- **Area maps:** every task and every link inside one area. Links to other areas are listed in the task box.
- **Technical network:** every task, gate, wait and link.
- Red is the critical sequence: the chain that sets the end date with four people. It is longer than the logical critical path, which ignores people. Both are in the Gantt workbook.

Do not edit these files by hand. Change the data in [`_planning_generation/v4/`](../_planning_generation/v4/README.md) and run `bash build_all.sh`.
"""


def to_docx(md, path):
    d = Document()
    sec = d.sections[0]
    sec.orientation, sec.page_width, sec.page_height = WD_ORIENT.LANDSCAPE, Cm(29.7), Cm(21)
    for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, m, Cm(1.8))
    d.styles["Normal"].font.name, d.styles["Normal"].font.size = "Arial", Pt(10)

    def rich(p, text, size=None, color=None):
        text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
        for part in re.split(r"(\*\*.+?\*\*|`.+?`|\*[^*]+?\*)", text):
            if not part:
                continue
            b, i = part.startswith("**"), part.startswith("*") and not part.startswith("**")
            r = p.add_run(part.strip("*`"))
            r.bold, r.italic = b or None, i or None
            if size:
                r.font.size = Pt(size)
            if color:
                r.font.color.rgb = RGBColor.from_string(color)
                r.bold = True
    lines, i = md.splitlines(), 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("#"):
            n = len(l) - len(l.lstrip("#"))
            d.add_heading(l[n:].strip(), 0 if n == 1 else n - 1)
        elif l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            rows.pop(1)
            t = d.add_table(len(rows), len(rows[0]), style="Table Grid")
            t.autofit = False
            wts = [min(60, max(6, max(len(r[j]) for r in rows))) for j in range(len(rows[0]))]
            for j, v in enumerate(wts):
                t.columns[j].width = Cm(26 * v / sum(wts))
            for a, r in enumerate(rows):
                for j, c in enumerate(r):
                    cell = t.cell(a, j)
                    cell.width = Cm(26 * wts[j] / sum(wts))
                    cell.paragraphs[0].paragraph_format.space_after = Pt(2)
                    rich(cell.paragraphs[0], c, 8, "FFFFFF" if a == 0 else None)
                    if a == 0:
                        sh = OxmlElement("w:shd")
                        sh.set(qn("w:val"), "clear")
                        sh.set(qn("w:fill"), "1F3864")
                        cell._tc.get_or_add_tcPr().append(sh)
            h = OxmlElement("w:tblHeader")
            h.set(qn("w:val"), "true")
            t.rows[0]._tr.get_or_add_trPr().append(h)
            d.add_paragraph()
            continue
        elif l.startswith("- "):
            rich(d.add_paragraph(style="List Bullet"), l[2:])
        elif l.strip():
            rich(d.add_paragraph(), l)
        i += 1
    d.save(path)


if __name__ == "__main__":
    for name, fn in (("PRD_v4.md", prd), ("RISK_REGISTER_v4.md", risks), ("PLANNING_SUMMARY_v4.md", summary), ("README.md", readme)):
        open(os.path.join(OUT, name), "w", encoding="utf-8").write(re.sub(r"\n{3,}", "\n\n", fn()).strip() + "\n")
    to_docx(open(os.path.join(OUT, "PRD_v4.md"), encoding="utf-8").read(), os.path.join(OUT, "PRD_v4.docx"))
    print("wrote PRD, risk register, summary, README")
