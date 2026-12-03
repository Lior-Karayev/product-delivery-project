> **SUPERSEDED (2026-12-03).** This is the first audit (baseline v2 + PRD cross-check), kept as history. The current audit is [`DOCUMENTATION_AUDIT.md`](../DOCUMENTATION_AUDIT.md).

# Documentation Audit — Study Planner (academic project)

**Scope:** the documentation of the academic *Study Planner* project for the Product Delivery and Management course (issue #1). This is not the independently developed Study Planner product.
**Audited:** branch `docs/audit-issue-1`, based on `main` at the first commit (2026-12-03).
**Method:** every spreadsheet was read cell by cell (formulas and calculated values). Story-point totals were recomputed. The Gantt workbook's copy of the Detailed Backlog was compared row by row with `03_Backlog_Detailed.xlsx`. The deck's speaker notes and the four presenter guides were compared with the script.
**Open questions** are numbered **Q-nn** and are in [`PROJECT_QUESTIONS.md`](PROJECT_QUESTIONS.md) (in Hebrew, for the PM).

Legend: ✅ consistent · ⚠️ discrepancy or unconfirmed · ❌ missing

---

## 1. Inventory

### 1.1 Current documents

| File | Type | Role | Generated from | Status |
|---|---|---|---|---|
| `KPIS & PRD.docx` | Word document | PRD v1.0 "Initial Draft": objectives, audience, KPI-01–KPI-07, pilot success criteria, PRD FR-01–FR-07, non-functional requirements, MVP scope, risks | hand-made (dated 2026-11-05). Copied unchanged from the course folder one level above `Lesson5/` | ⚠️ current, but conflicts with the FRD (section 4.1) |
| `01_FRD.xlsx` | Spreadsheet | Functional requirements FR-01–FR-12, MoSCoW, release | hand-made | ✅ current, "proposed academic baseline" |
| `02_Acceptance_Matrix.xlsx` | Spreadsheet | AT-01–AT-15, MVP gate rule | hand-made | ✅ current, all tests "Not Tested" |
| `03_Backlog.xlsx` | Spreadsheet | 18 parent work packages B-01–B-18, initial SP (94) | hand-made | ⚠️ current file, but its estimates are superseded by the Detailed Backlog (see D-06, Q-06) |
| `03_Backlog_Detailed.xlsx` | Spreadsheet | 66 child tasks (158 SP) + work-package roll-up | hand-made | ✅ current; source of truth for work decomposition (Gantt DEC-04) |
| `04_Constraints_and_Resources.xlsx` | Spreadsheet | C-01–C-08, R-01–R-08 | hand-made | ✅ current; "all assumptions are proposed" |
| `Study_Planner_Gantt_Chart.xlsx` | Spreadsheet (10 sheets) | Baseline v2: Task Register, CPM, milestones M1–M7, buffers, resources, traceability, change log | hand-made / formulas | ✅ current (baseline v2) |
| `Study_Planner_Gantt_Chart.pdf` | PDF | Print of the Gantt workbook | export of the `.xlsx` | ✅ shows baseline v2 values |
| `Study_Planner_Dependency_Map.png` | Image | Activity-on-node network, baseline v2 | v2 network (also embedded in the Gantt "Dependency Map" sheet) | ✅ current (differs from the v1 archive copy) |
| `Study_Planner_Roadmap.svg` / `.png` | Diagram | 8-week product roadmap, M1–M7 | `_presentation_generation/make_roadmap.py` | ✅ matches the Gantt phases; ⚠️ shows placeholder dates (D-02) |
| `study-planner-lesson-5.pptx` | Deck | 6-minute talk, 5 slides, speaker notes | `_presentation_generation/build_deck.js` + `apply_theme.js` | ✅ notes match the script |
| `study-planner-lesson-5.pdf` | PDF | Export of the deck | LibreOffice export | ✅ |
| `Study_Planner_Presentation_Plan.md` | Markdown | Slide plan, timing and sources | hand-made | ✅ |
| `Study_Planner_Presentation_Script.md` | Markdown | English script (source of the speaker notes) | hand-made | ✅ |
| `Presenter_1_HE.md` … `Presenter_4_HE.md` (+ `.pdf`) | Markdown / PDF | Hebrew preparation guide + English text for each presenter | `make_presenter_guides.py` | ✅ English text matches the script exactly (all 4) |
| `_presentation_generation/` | Scripts | `build_all.sh`, `build_deck.js`, `apply_theme.js`, `make_roadmap.py`, `prepare_assets.py`, `make_presenter_guides.py`, `assets/`, `package*.json`, `README.md` | — | ✅ output paths match the current file names |

### 1.2 Archived versions (kept as history; **not** requirements)

| Folder | Contents | Superseded by |
|---|---|---|
| `_previous_baseline_v1/` | Gantt v1 (`.xlsx`, `.pdf`, 7 sheets) and Dependency Map v1 | Gantt baseline v2 and its Change Log (v1 → v2) |
| `_previous_presentation_10min/` | 10-minute, 12-slide deck (`Study_Planner_Presentation.pptx`/`.pdf`), its plan, script, roadmap and 4 guides, plus the generation scripts | the 6-minute deck `study-planner-lesson-5.pptx` |

The archive files keep their original names (for example `Study_Planner_Presentation.pptx`). The archives were not changed.

### 1.3 Not in the repository

| File | Note |
|---|---|
| `node_modules/`, `.claude/`, LibreOffice lock files | Excluded by `.gitignore`. Run `npm install` in `_presentation_generation/` before rebuilding the deck. |

---

## 2. Planning baseline: checked against the files

The issue describes a previous baseline: 8 weeks, MVP at the end of week 5, final delivery at the end of week 8, FR-12 deferred. Each point was checked in the current files.

| Element | Evidence | Result |
|---|---|---|
| 8 weeks | `04_Constraints` C-01; Gantt "Resources & Constraints" B8 | ✅ |
| MVP at the end of W5 | C-01; Gantt T11 = W5b; M4 target week 5; validation check 4 = PASS | ✅ |
| Final delivery at the end of W8 | Gantt T19 = W8b; M7 target week 8; validation check 5 = PASS | ✅ |
| FR-12 deferred | FRD FR-12 = Could / Deferred; backlog B-13 = Could / TBD; detailed B-13.xx = Deferred / Future; Gantt DEC-12 | ✅ |
| MVP = FR-01–FR-08 | FRD release column; Traceability §1 | ✅ |
| MVP gate = AT-01–AT-11 all passed + no critical defects | Acceptance Matrix row 2; Gantt DEC-07, M4 | ✅ (⚠️ "mandatory" and "critical defect" are not defined in the Acceptance Matrix, Q-12) |
| Calendar dates | Gantt start date Mon 2027-03-01 is a **placeholder** (assumption A03) | ⚠️ D-02, Q-02 |
| Effort and capacity | 1 SP = 1.5 h (A11, DEC-05), 15 h/member/week (A01): assumptions, not measured | ⚠️ Q-05 |

**Conclusion:** the baseline is confirmed by the current files. Its dates and effort figures are planning assumptions, and the files say so.

---

## 3. Cross-checks that pass

| Check | Evidence |
|---|---|
| 12 FRs = 8 Must / 3 Should / 1 Could | `01_FRD.xlsx` rows 5–16 |
| 15 ATs; every FR has at least one AT | `02_Acceptance_Matrix.xlsx`; Gantt Traceability §2 |
| FRD ↔ Backlog ↔ Gantt priorities match | Traceability §1 (all "Aligned"); validation check 17 |
| Detailed Backlog = 66 tasks, 158 SP (96 MVP / 50 Post-MVP / 12 Future); 146 SP scheduled | recomputed from `03_Backlog_Detailed.xlsx`; Gantt Detailed Backlog J73 = 146 |
| The Gantt's Detailed Backlog sheet matches `03_Backlog_Detailed.xlsx` | all 66 rows: task, definition of done, priority, SP, backlog owner, predecessors, phase and status are identical. Only the *planned owner* differs, and those changes are marked as proposals (D-04). |
| Work-package SP (e.g. B-06 = 21 SP, 6 tasks) | Work packages sheet; Traceability §3 |
| Member 3 has 33 of 96 MVP SP (risk R03) | recomputed |
| 8 TBD owners in the backlog (I-02) | recomputed |
| Deck slides 2–5 numbers (12/8/3/1, 15/11, 18/66/158, B-06 21 SP/6 tasks, 8 weeks/W5) | `build_deck.js` vs the spreadsheets |
| Speaker notes = script | notes of all 5 slides extracted from the `.pptx` |
| Presenter guides (English part) = script | all 4 guides, line by line |
| Dependency example T10 → BUF2 → T11 (Plan §5: D26, D27, D29) | Gantt Dependencies rows 30, 31, 33 |
| Week-1 parallel work T02 ∥ T03 ∥ T07 | Task Register (all start W1a); Dependency Map note |
| Gantt not shown in the deck | Plan §1; deck has no Gantt image (`prepare_assets.py` uses only the Dependency Map) |
| Pilot recruitment before W6 (C-06) | Gantt T12 starts W5b |

---

## 4. Discrepancies and gaps

| ID | Discrepancy | Evidence (location) | Severity | Handling |
|---|---|---|---|---|
| D-01 | The course has three different names: "Product & Project Management", "Product Delivery and Management" and "Product Management" | `build_deck.js` title slide; Plan line 3; Script line 3 · issue #1 · folder name `Product Management'` | Medium (shown on the title slide) | Q-01 |
| D-02 | The roadmap (slide 4) shows real dates ("Fri 2 Apr", "Fri 23 Apr") taken from the placeholder start date 2027-03-01 | `make_roadmap.py` line 60; `Study_Planner_Roadmap.svg`; Gantt assumption A03 "placeholder" | Medium | Q-02 |
| D-03 | Should features (FR-09–FR-11): the FRD says Should / Post-MVP, but the Gantt (DEC-08) and the script (slide 5) present them as optional and removable. No descoping order is decided. | FRD rows 13–15; Gantt DEC-08, I-08, R05; Script slide 5; B-17.01 "selected extensions" | High | Q-03 |
| D-04 | The Gantt plans with owners that are only proposed: 8 TBD owners filled in and 4 tasks moved away from Member 3. The backlog files still show the original owners (e.g. Gantt T09B lead = Team Member 1, backlog B-09.01 = Member 3). Without the moves, the MVP buffer is fully used. | Gantt Detailed Backlog L–M; DEC-09; I-02, I-03; Change Log §4 row 77; validation check 22 | High | Q-04 |
| D-05 | The schedule only works if 1 SP ≈ 1.5 h. The v1 ratio was about 3.3 h/SP. At ≥ 1.94 h/SP, neither the W5 MVP nor the W8 final date holds. | Gantt A11, R01, I-01, Change Log §4 | High | Q-05 |
| D-06 | `03_Backlog.xlsx` (initial 94 SP, parent-level predecessors such as B-12 → B-10) differs from the Detailed Backlog (158 SP, child-level predecessors). The Gantt calls it superseded (I-06), but the file itself does not say so. | `03_Backlog.xlsx` row 2; Gantt I-06; Work packages sheet | Low | Q-06 |
| D-07 | The Gantt Change Log says the original backlog had **85 SP** and "18 rows, 85 SP". The file sums to **94 SP** (86 without B-13), and Change Log §3 of the same workbook also shows 94. The archived v1 Gantt contains no SP figure. The v1 "3.3 h/SP" ratio (283 h / 85 SP) depends on this number. | Gantt Change Log A2, B87 (I-06), row 66, row 76 | Medium | Q-07 |
| D-08 | Documents named in the plan as "presented earlier": the **PRD and KPIs are now in the repo** (`KPIS & PRD.docx`), and the PRD covers MVP scope (§8) and stakeholders (§3) in part. Still missing: a separate Scope document, a stakeholder analysis and the business model. | Plan §1; PRD §3, §8 | Medium (traceability) | Q-08 |
| D-09 | The academic deliverables for this lesson (what is submitted and graded, deadline, presentation date) are not documented anywhere. | — | High | Q-09 |
| D-10 | Team members are anonymous (Member 1–4 / Team Member 1–4 / Presenter 1–4). No document says whether Member n is Presenter n. The title slide shows placeholders. | Backlog Owner column; Gantt; deck slide 1; Plan §2 | Medium | Q-10 |
| D-11 | FR-01 includes "register", but no acceptance test covers registration (AT-01/AT-02 test sign-in only). Sign-out is tested only at child level (B-03.02). | FRD FR-01; AT-01, AT-02 | Medium | Q-11 |
| D-12 | The MVP gate depends on "mandatory tests" and "no critical defects", but neither term is defined. The Gantt reads "mandatory" as AT-01–AT-11. | Acceptance Matrix row 2; Gantt DEC-07, M4 | Medium | Q-12 |
| D-13 | The approver of M4 and M7 is "Course Lecturer". That is not confirmed (R-08 "confirm deadlines and acceptance"; A08). | Gantt Milestones H8, H11 | Low | Q-13 |
| D-14 | The FRD, C-04 and the Gantt say the import source is unknown. The PRD names it: **JSON files generated by the Study Planner browser extension**. No backlog item covers that extension, and the PRD does not say whether the team builds it. | FRD FR-04; C-04; Gantt A06, R08; PRD FR-02 | High (for development) | Q-14 |
| D-15 | Should features start only after the pilot analysis (B-15.03), but the FRD does not require this. Proposal PSC-01 is not applied. | Detailed Backlog B-10.01/B-11.01/B-12.01; Gantt I-05, PSC-01 | Medium | Q-15 |
| D-16 | The planning files have no pilot size target (the v1 "≥ 8 students" was removed), but the PRD says **about 20 invited users**. C-08 and the Gantt say to keep the pilot small because of free-tier limits. | Gantt I-09; C-06, C-08; PRD §4, §9 | Low | Q-16 |
| D-17 | No backlog item covers project management or requirements work. The v1 T01 was retired. | Gantt DEC-10, I-07, A14 | Low | Q-17 |
| D-18 | The B-17.02 predecessor "selected B-10–12 QA" is not a child ID. The Gantt reads it as B-10.03, B-11.04, B-12.03. | `03_Backlog_Detailed.xlsx` row 66; Gantt I-04 | Low | Q-18 |
| D-19 | Two count errors in the Gantt text: (a) "three small API tasks (B-07.01, B-09.01)" lists only two IDs; (b) R07 says Team Member 1 has "7 proposed integration/API tasks", but the Detailed Backlog sheet shows 8 (6 TBD integration tasks + B-07.01 + B-09.01). | Gantt Resources & Constraints C20; Validation & Decisions B43 | Low | Q-19 |
| D-20 | FR-07 does not say where *completed* assignments appear in the sort order. FR-03 "deadline may be empty" has no explicit AT (only AT-10 covers it indirectly). | FRD FR-03, FR-07; AT-04, AT-10 | Low | Q-20 |
| D-21 | Slide 3 says "18 work packages" (backlog), but the Dependency Map on slide 5 shows 17 (B-13 is not scheduled). Both are correct, but the audience may see a contradiction. | `build_deck.js` slide 3; slide 5 image description; Gantt DEC-12 | Low | Q-21 |
| D-22 | The roadmap simplifies the stages: "W6 user pilot · W7 fixes" and "Final testing W8". In the Gantt, the pilot runs W5b–W6a, fixes W6b–W7a and final acceptance W7a–W8a. The roadmap has a footnote ("Phases overlap…"). | `make_roadmap.py` line 52; Task Register T12, T13, T17 | Info | Q-22 |
| D-23 | Reminders (FR-10) may need a notification service beyond the free tiers. The Gantt puts T15 on the critical path. | C-03, C-08; Gantt R10, R05 | Medium | Q-03 (part of the Should decision) |

### 4.1 PRD and KPIs ↔ FRD and planning documents

The PRD (`KPIS & PRD.docx`, v1.0 "Initial Draft", 2026-11-05) is older than the FRD and the planning files (2026-11-26 onwards). None of the planning files refers to it.

**Consistent with the PRD:** the product is for students managing courses, assignments and deadlines. AI recommendations are outside the MVP (PRD §8), which matches FR-12 Could / Deferred. Registration, sign-in and account isolation are in the MVP. Manual course creation, assignment and deadline management, and a dashboard are in the MVP. Import is in the MVP (PRD "JSON course import" = FRD FR-04). The privacy approach (collect minimal data, restrict access) matches C-05.

| ID | Discrepancy | Evidence (location) | Severity | Handling |
|---|---|---|---|---|
| D-24 | **Requirement IDs collide.** PRD FR-01–FR-07 and FRD FR-01–FR-12 use the same IDs for different requirements. For example, PRD FR-04 = Study Dashboard but FRD FR-04 = Academic import, and PRD FR-06 = Academic progress (grades) but FRD FR-06 = Central dashboard. There is no mapping between the two. | PRD §5; `01_FRD.xlsx` | High | Q-24 |
| D-25 | **The MVP scope differs.** The PRD MVP (§8) includes **log-out, password recovery, course sections, basic analytics** (registrations, retention, engagement), and assignment **submission status and date** "where supported". None of these is in the FRD, Acceptance Matrix, backlogs or Gantt (FRD FR-01 = register and sign in only). | PRD FR-01, FR-02, FR-03, FR-05, §8; FRD FR-01–FR-08 | High | Q-23 |
| D-26 | **Product analytics** (PRD FR-05) underlies all KPIs: it collects usage data and separates *meaningful actions* from general interactions. It has no FRD requirement, AT or backlog item. "Meaningful action" (KPI-02, KPI-04, pilot target 2) is never defined. | PRD FR-05, §4, §7 | High | Q-23, Q-26 |
| D-27 | **The pilot success criteria cannot be measured within the schedule.** The PRD target is "≥ 60 % of activated users return … in the **fourth week** after activation", with about 20 users. The Gantt pilot runs W5b–W6a, and the project ends in W8, about 2.5 weeks after MVP delivery. The other target (≥ 80 % create or import a course) has no measurement task in the backlog. | PRD §4 "Initial Success Criteria"; Gantt T12, M5, T19; B-15.xx | High | Q-25 |
| D-28 | **Completed vs. submitted.** The PRD (§7) says a completed task must **not** be treated as a submitted assignment, and KPI-06 needs submission data. The FRD only has *completion status* (FR-08), and FR-09 counts completed tasks. | PRD FR-03, §7, KPI-06; FRD FR-08, FR-09 | Medium | Q-27 |
| D-29 | **Requirements in the FRD but not in the PRD:** urgency sorting is close to the PRD's "priority tasks" on the dashboard (PRD FR-04), but **deadline reminders (FR-10)** and **filtering (FR-11)** have no PRD source or KPI link. | FRD FR-07, FR-10, FR-11; PRD §5 | Low | Q-28 |
| D-30 | **"Progress" means two different things.** FRD FR-09 "Progress tracking" = completed / total assignments (Should, Post-MVP). PRD FR-06 "Academic Progress Tracking" = grades, future scope (KPI-03). | FRD FR-09; PRD FR-06 | Low | Q-28 |
| D-31 | **The PRD's non-functional requirements** (usability, performance, security, privacy, reliability, scalability) have no acceptance tests and no backlog items. Only security/isolation is covered (AT-02, AT-09, B-02.03), and reliability is covered in part ("persists after reload"). | PRD §6; Acceptance Matrix | Medium | Q-29 |
| D-32 | **The PRD looks unfinished.** It starts with a Hebrew list of draft KPI ideas before the title. §4 has only the closing note and the success criteria (the KPI table is at the end of the file). FR-07 (institutional partnerships) is a team activity, not a system function. | `KPIS & PRD.docx` | Low | Q-23 |

---

## 5. Changes made in this PR

| Change | Files | Reason |
|---|---|---|
| Added this audit | `DOCUMENTATION_AUDIT.md` | Issue #1, task 6 |
| Added the questions for the PM | `PROJECT_QUESTIONS.md` | Issue #1, task 5 |
| Added the PRD and KPIs document, unchanged (byte-for-byte copy; no comments or tracked changes in the file) | `KPIS & PRD.docx` | Requested by the user; it was outside the repository (D-08) |

**No planning document, deck or generated file was changed in this PR.** Every discrepancy found is either a product or planning decision (scope, owners, dates, gates), or a text error inside `Study_Planner_Gantt_Chart.xlsx` (D-07, D-19). That workbook depends on live formulas, an embedded image and conditional formatting. Editing it with a script (openpyxl or a LibreOffice round trip) could break them, so those corrections wait for PM approval (Q-07, Q-19) and should be made in Excel by hand. The matching `Study_Planner_Gantt_Chart.pdf` must then be exported again.

Earlier commit on `main` (before this PR): the deck and its PDF were renamed from `Study_Planner_Presentation.*` to `study-planner-lesson-5.*`. `build_deck.js`, `build_all.sh`, `_presentation_generation/README.md`, the Plan and the Script were updated to match. The archives keep their old names.

---

## 6. References outside this repository

| Reference | Where | Note |
|---|---|---|
| PRD, KPIs ("presented earlier") | Plan §1 | Now in the repo as `KPIS & PRD.docx` (the original stays in the course folder above `Lesson5/`; if it is edited there, this copy must be updated) |
| Scope, Stakeholders, Business model ("presented earlier") | Plan §1 | Not in the repo; the PRD covers them in part (Q-08) |
| "Study Planner browser extension" (produces the import JSON) | PRD FR-02 | Not in the repo or the backlog (Q-14) |
| Moodle (submission verification, outside the MVP) | PRD §8 | External system; not in C-04 (Q-14) |
| "User requirement 1–12" (the brief for Gantt v2) | Gantt Change Log column G; Decision Log column E | The brief is not in the repo; the reasons in the Gantt cannot be traced to it |
| Gantt v1 "of 26-Nov-2026" | Gantt Change Log A2 | The archive copy `_previous_baseline_v1/` exists; the date is not confirmed in the file |
| Course syllabus or assignment brief, lecturer acceptance rules | C-08/R-08, A08 | Not in the repo (Q-09, Q-13) |
| Tools: pptxgenjs (npm), LibreOffice, google-chrome, Python + Pillow | `build_all.sh` | Needed to rebuild; not stored in the repo |

---

## 7. Pending decisions (summary)

| Priority | Questions |
|---|---|
| Blocking: product and planning decisions | Q-23 PRD vs. FRD scope · Q-24 requirement IDs · Q-25 pilot success criteria vs. schedule · Q-01 course name · Q-02 dates · Q-03 Should features in the final delivery · Q-04 owners · Q-05 effort and capacity · Q-08 missing documents · Q-09 academic deliverables · Q-10 team |
| Needed to complete the documents | Q-26 analytics and "meaningful action" · Q-27 completed vs. submitted · Q-06 status of `03_Backlog` · Q-07 85 vs 94 SP · Q-11 registration test · Q-12 gate definitions · Q-13 approver · Q-14 import source (JSON / browser extension) · Q-15 Should predecessors · Q-29 non-functional requirements |
| Optional clarifications | Q-28 FRD items with no PRD source and "progress" wording · Q-16 pilot size · Q-17 PM item · Q-18 B-17.02 wording · Q-19 Gantt text corrections · Q-20 FR-07/FR-03 details · Q-21 17/18 work packages on the slides · Q-22 roadmap simplification |

**After the PM answers:** apply the decisions (in Excel by hand for `.xlsx` files), export again any derived files (`Study_Planner_Gantt_Chart.pdf`, and `_presentation_generation/build_all.sh` if the deck, roadmap or script changes), then repeat sections 2–4 of this audit in the same PR or a follow-up.
