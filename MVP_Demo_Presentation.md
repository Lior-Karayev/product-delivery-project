# Study Planner — MVP Demo Presentation (5 minutes, 3 presenters)

**Course:** Product Delivery and Management · **Format:** 5-minute talk, about 80% live demo · **Presenters:** Presenter 1–3 · **Language:** English
**Content status:** MVP on branch `feature/mvp-app` (issue #3), PRD v1.1, FRD / Acceptance Matrix baseline v3, PM decisions DEC-22 and DEC-23. Every result quoted here comes from `study-planner-app/docs/ACCEPTANCE_RESULTS.md` and was re-run on 2026-12-09 after the design polish.

The earlier planning talk (6 minutes, 4 presenters) is in `Study_Planner_Presentation_*.md` and is not changed.

**Per-presenter files:** `MVP_Presenter_1_HE.md` … `MVP_Presenter_3_HE.md` (+ `.pdf`). Each has a Hebrew preparation guide (concepts, what to click, key messages, plan B) followed by that presenter's English script. They are generated from section 5 of this file by `_presentation_generation/make_mvp_presenter_guides.py`; edit the script here, then re-run the generator.

---

## 1. Goal and message

**Goal:** show in five minutes that the MVP already gives real value to a student, and that we can prove it.

> A student opens Study Planner, imports a semester in seconds, and immediately knows what to do next. Every step we show is an acceptance test that passes. The product measures real value (meaningful actions), not time spent on screen.

That last sentence is the PRD's guiding principle (§10). We repeat it at the end.

**Three proof points, one per presenter**

| Presenter | Value claim | Proven by (Acceptance Matrix) | PRD / KPI link |
|---|---|---|---|
| **P1: Start in seconds** | No barrier to entry, privacy first | AT-01 registration, AT-18 Privacy Policy, AT-15 empty state | FR-01, NFR-04, KPI-01 |
| **P2: Always know what's next** | Import a whole semester; the dashboard ranks it; your edits are safe | AT-09 import + re-import, AT-16 priority order, AT-14 completion, AT-10 bad file | FR-02, FR-03, FR-04, KPI-04, PT-1 |
| **P3: Trust and measurement** | Your data is yours; we measure value without reading your content | AT-06 isolation, AT-16 overdue first, AT-17 / AT-18 events | FR-01.4, FR-05, KPI-02, KPI-04 |

**Not shown (out of time or out of MVP scope):** section CRUD (AT-08), recovery (AT-05), course delete confirmation (AT-07). Post-MVP items (submission record, reminders, filters, completion summary, KPI report) are mentioned only as "next".

## 2. Run of show

| Time | Who | On screen | Scenario (AT) |
|---|---|---|---|
| 0:00–0:25 | P1 | **Slide 1**: title and problem | — |
| 0:25–1:20 | P1 | Live: sign-in page → create a simulated account → empty dashboard | AT-01, AT-18, AT-15 |
| 1:20–2:40 | P2 | Live: import the sample → dashboard "Next up" → complete → edit → re-import → broken file | AT-09, AT-16, AT-14, AT-10 |
| 2:40–3:50 | P3 | Live: sign in as Demo Student B → overdue first → open P2's course URL → "Not found" → terminal `npm run events` | AT-16, AT-06, AT-17, AT-18 |
| 3:50–5:00 | P3 | **Slide 2**: "Proven, not promised" and what's next | results and pilot targets |

Total: **5:00**. Spoken text: about 590 words in total, fewer than a talk-only slot because the clicks take time.

## 3. Slides (only two)

**Slide 1: Study Planner, the MVP live**
- Title: *Study Planner: from scattered deadlines to one clear next step*
- One line: *Students track courses, assignments and deadlines across many places. They miss things, and they waste time deciding what to do first.*
- Footer: names of Presenters 1–3, course name.

**Slide 2: Proven, not promised**
Four big numbers, then one row for "next":

| Number | Label | Source |
|---|---|---|
| **18 / 18** | MVP acceptance tests passed (AT-01–AT-18, the MVP gate) | `ACCEPTANCE_RESULTS.md` |
| **69** | automated tests: 47 unit and integration, 22 browser (desktop and mobile) | `npm test`, `npm run test:e2e` |
| **0** | serious or critical accessibility violations (axe, WCAG 2.1 AA) | e2e accessibility test |
| **6 ms** | to render a dashboard with 200 assignments (limit 2 s, AT-24) | `ACCEPTANCE_RESULTS.md` |

*Next: a pilot with about 20 students. Targets: at least 80% create or import a course (PT-1), and at least 60% return in week 4 (PT-2). Then the KPI report (FR-05.2) and the submission record (FR-03.4, KPI-06).*

## 4. Demo preparation (do this the day of the talk)

1. **Fresh data.** `cd study-planner-app && rm -rf data && npm run seed:demo && npm start`. Run the seed **on the day**: Demo Student B's "Problem set 1" is due *yesterday*, so it shows as overdue. If you present from the Render copy instead, open it 2 minutes early (it may be asleep), then select **Synthetic data only** at the end of the footer and use **Reset demo** with the team's code. That gives the same fresh start, including the analytics events.
2. **Browser.** Open http://127.0.0.1:3000/signin at **125% zoom**, desktop width. Close the other tabs and turn on Do Not Disturb.
3. **Files.** Keep `fixtures/sample-import.json` and `fixtures/invalid-wrong-version.json` in a folder you can reach quickly from the file picker.
4. **Terminal.** Open a second window in `study-planner-app/` with `npm run events` already typed (not run). Use a large font.
5. **Hand-over.** One laptop and one driver per section. Say each hand-over sentence while the next person takes the mouse.
6. **Plan B.** Keep screenshots of each step (or a 60-second screen recording) in a folder. If the demo fails, say "here is the same step from our test run" and continue. Do not debug on stage.
7. **Rehearse twice with a timer.** The demo is the part most likely to run long. If you are behind at 2:40, P2 skips the broken-file step (AT-10).

---

## 5. Script

Lines that start with `>` are spoken. *[Brackets]* are actions. **Bold** words are a cue to point at the screen.

### Presenter 1: Start in seconds (0:00–1:20, about 160 words)

**Slide 1 (0:00–0:25)**

> Hi, we're presenting **Study Planner**. Students keep their courses, assignments and deadlines in many places: Moodle, e-mails, chats, notes. The result is missed deadlines and time lost deciding what to do first. Our MVP fixes that, and we'll show it live: everything you see is working software.

*[Switch to the browser: the sign-in page.]*

**Live (0:25–1:20)**

> This is the start page. It says what the product does: **all your courses and deadlines in one place**, always with a clear next step.
>
> For the academic MVP, sign-in is **simulated**. This was a PM decision (DEC-23), so we never collect real e-mails or passwords.

*[Click **Create a simulated account**. Type "Demo Student 7".]*

*[Click the **Privacy Policy** link: the policy opens in a pop-up.]*

> Registration takes one field. Before any account exists, the student must accept our **Privacy Policy**: what we store, and that analytics never contain their content. Until they accept it, the **Create** button stays disabled. That's acceptance tests **AT-01** and **AT-18**.

*[**Accept and close** (the box is now ticked) → **Create simulated account**.]*

> And we're in. An empty dashboard, with a clear next action (**AT-15**). Now let's add a real semester.

**Hand-over:** "*Presenter 2 will fill this semester in about ten seconds.*"

### Presenter 2: Always know what's next (1:20–2:40, about 200 words)

*[Click **Import JSON** → **Choose a JSON file** → `sample-import.json`. The preview pop-up opens.]*

> Our browser extension exports a student's courses as a JSON file. Before anything is saved, we get a **preview**: **two courses, three sections, five assignments**, and each course opens to show its sections and deadlines.

*[Open "Data Structures" in the preview → **Import** → **Go to the dashboard**.]*

> One click on **Import**, and the semester is in. No typing.

> Here is the core value. The dashboard answers one question: **what should I do next?** Overdue items come first, then the nearest deadline, then items with no date. The most urgent item is highlighted as **Next up**. That's **AT-16**, the priority rule the PM approved.

*[Click **Complete** on the top item.]*

> I finish the reading and mark it complete. It moves to Completed, and **Lab 1** becomes my next step (**AT-14**). Completing an assignment is not the same as submitting it, as the PRD requires.

*[Click "Homework 1" → change the title to "Homework 1: PRD outline (draft 2)" → **Save**. Copy the course URL from the address bar.]*

> Now the hard part: I edit an imported assignment and **import the same file again**.

*[**Import** → **Choose a JSON file** → `sample-import.json`.]*

> The preview already knows: **nothing new**, and my homework says "**Keeps your edits**".

*[**Import**.]*

> **No duplicates**, and my edit is kept (**AT-09**). Students can re-sync every week without losing their changes.

*[**Choose a JSON file** → `invalid-wrong-version.json`.]*

> A wrong file gives a clear error straight away, and **nothing in the account changes** (**AT-10**).

**Hand-over:** "*Presenter 3 will show why students can trust this with their data.*"

### Presenter 3: Trust and measurement (2:40–5:00, about 230 words)

*[Click **Sign out** → **Continue** as **Demo Student B**.]*

> I'm now a different student. Look at the top: an **overdue** problem set, in red, ranked first. The ranking works for everyone (**AT-16**).

*[Paste Presenter 2's course URL into the address bar → Enter.]*

> This is Presenter 2's course link. As another user, I get **"Not found"**. Every query is filtered by the owner, so I can't even tell that the course exists. That's **account isolation**, **AT-06**.

*[Switch to the terminal and run `npm run events`.]*

> Finally, measurement. The PRD says: measure how well we help students, **not how much time they spend** on the site. So we log **meaningful actions**: importing, creating, completing. Each event has a **pseudonymous ID** and **no content**: no course names, no titles (**AT-17**, **AT-18**). Page views aren't counted. These events feed our KPIs: registrations, retention and engagement.

*[Switch to Slide 2.]*

> So what do we have? **Eighteen out of eighteen** MVP acceptance tests pass, which means our MVP gate is met. **Sixty-nine** automated tests, **no serious accessibility issues** on desktop and mobile, and a dashboard with two hundred assignments loads in **six milliseconds**.
>
> Next is a pilot with about twenty students. Our targets: **eighty percent** create or import a course, and **sixty percent** come back in week four. After that we build the KPI report and the submission record.
>
> Study Planner: one place for your semester, and always a clear next step. Thank you.

---

## 6. Likely questions (any presenter)

| Question | Short answer |
|---|---|
| Why is the sign-in fake? | A PM decision (DEC-23): an academic MVP must not handle real credentials. Sessions, CSRF protection and data isolation are real. The handoff (§7) describes how to switch to real authentication. |
| Where does the JSON come from? | From the Study Planner browser extension (schema v1, `IMPORT_SCHEMA.md`). The extension itself is outside this MVP; we test with fixture files. |
| How do you know it works? | Each FR has an acceptance test in the matrix. The test names in the code start with the AT ID. Eight deliberately introduced bugs were each caught by a test. |
| Why no reminders or filters? | MoSCoW: they are *Should* items for the final release (FR-03.5, FR-04.3). We built every *Must* item first. |
| How will you measure retention? | The activation and return events (FR-05.1). The full 4-week figure needs the pilot; within the course we can observe a 2-week indicator (DEC-09). |
