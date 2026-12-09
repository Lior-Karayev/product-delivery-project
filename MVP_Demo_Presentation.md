# Study Planner — MVP Live Demo (5 minutes, 3 presenters)

**Course:** Product Delivery and Management · **Format:** 5-minute live demo · **Presenters:** Presenter 1–3 · **Language:** English
**Content status:** MVP on `main` (issue #3; also deployable to Render, see `study-planner-app/README.md`), PRD v1.1, FRD / Acceptance Matrix baseline v3, PM decisions DEC-22 and DEC-23. Every result quoted here comes from `study-planner-app/docs/ACCEPTANCE_RESULTS.md` and was re-run on 2026-12-09 after the design polish, the import preview and the Reset demo page.

The earlier planning talk (6 minutes, 4 presenters) is in `Study_Planner_Presentation_*.md` and is not changed.

**Per-presenter files:** `MVP_Presenter_1_HE.md` … `MVP_Presenter_3_HE.md` (+ `.pdf`). Each has a short Hebrew step-by-step guide followed by that presenter's English script. They are generated from section 5 of this file by `_presentation_generation/make_mvp_presenter_guides.py`; edit the script here, then re-run the generator.

---

## 1. Goal and message

**Goal:** show in five minutes, only inside the running product, that the MVP already gives real value to a student, and that we can prove it. We walk through the flow a real student follows and explain each step while we do it.

> A student opens Study Planner, builds or imports a semester in seconds, and immediately knows what to do next. Every step we show is an acceptance test that passes. The product measures real value (meaningful actions), not time spent on screen.

That last sentence is the PRD's guiding principle (§10). We repeat it at the end.

**Three proof points, one per presenter**

| Presenter | Value claim | Proven by (Acceptance Matrix) | PRD / KPI link |
|---|---|---|---|
| **P1: Start in seconds** | No barrier to entry, privacy first, a course in a few clicks | AT-02 invalid name, AT-18 Privacy Policy, AT-01 registration, AT-15 empty state, AT-07 add course, AT-08 add section, AT-12 missing title, AT-11 no deadline | FR-01, FR-02.1, FR-02.2, FR-03.1, NFR-04, KPI-01 |
| **P2: Always know what's next** | Import a whole semester; the dashboard ranks it; your edits and deletions are respected | AT-09 import + re-import, AT-16 priority order, AT-14 complete and reopen, AT-13 delete, AT-10 bad file | FR-02.3, FR-03, FR-04, KPI-04, PT-1 |
| **P3: Trust and measurement** | Your data is yours; destructive actions are confirmed; we measure value without reading your content | AT-16 overdue first, AT-06 isolation, AT-07 delete confirmation, AT-17 / AT-18 events | FR-01.4, FR-02.1, FR-05, KPI-02, KPI-04 |

**Not in the timed run (kept as extra scenarios, section 7):** simulated recovery (AT-05), changing a deadline (AT-13), renaming or deleting a section (AT-08), the mobile layout. Post-MVP items (submission record, reminders, filters, completion summary, KPI report) are mentioned only as "next".

## 2. Run of show

| Time | Who | In the product | Scenario (AT) |
|---|---|---|---|
| 0:00–0:20 | P1 | Sign-in page: the problem and the promise (headline and the three value lines) | — |
| 0:20–1:00 | P1 | Create a simulated account: e-mail-like name refused → Privacy Policy pop-up → account → empty dashboard | AT-02, AT-18, AT-01, AT-15 |
| 1:00–1:40 | P1 | Add a course by hand → add a section → empty title refused → assignment without a deadline | AT-07, AT-08, AT-12, AT-11 |
| 1:40–3:20 | P2 | Import with preview → dashboard "Next up" → complete and reopen → edit one item, delete another → re-import → broken file | AT-09, AT-16, AT-14, AT-13, AT-10 |
| 3:20–4:15 | P3 | Demo Student B: overdue first → P2's course URL gives "Not found" → delete course asks for confirmation → Privacy Policy: what we measure | AT-16, AT-06, AT-07, AT-17, AT-18 |
| 4:15–5:00 | P3 | Still on the product (B's dashboard): results and what's next, spoken | results and pilot targets |

Total: **5:00**. Spoken text: about 700 words in total, fewer than a talk-only slot because the clicks take time.

## 3. Key screens

- **Opening:** the sign-in page itself. Its headline *"All your courses and deadlines in one place, and always a clear next step"* and its three value lines (*Import in seconds*, *Know what is next*, *Organise your way*).
- **Measurement:** Presenter 3 opens the **Privacy Policy** (footer link). Its second paragraph says exactly what is recorded: meaningful actions, a pseudonymous ID, no course names, titles, notes or deadlines, no page views.
- **Closing numbers (spoken):** 18 / 18 MVP acceptance tests · 74 automated tests (50 unit and integration, 24 browser on desktop and mobile) · 0 serious or critical accessibility violations (axe, WCAG 2.1 AA) · 6 ms to render a dashboard with 200 assignments (limit 2 s, AT-24). Next: a pilot with about 20 students; targets PT-1 ≥ 80% create or import a course, PT-2 ≥ 60% return in week 4; then the KPI report (FR-05.2) and the submission record (FR-03.4, KPI-06).

## 4. Demo preparation (do this the day of the talk)

1. **Fresh data.** Local: `cd study-planner-app && rm -rf data && npm run seed:demo && npm start`. Render: open the site 2 minutes early (it may be asleep), then select **Synthetic data only** at the end of the footer and use **Reset demo** with the team's code. Either way do it **on the day**: Demo Student B's "Problem set 1" is due *yesterday*, so it shows as overdue. Nobody in the audience sees this step.
2. **Browser.** One window, one tab, on the sign-in page, at **125% zoom**, desktop width. Close the other tabs, hide the bookmarks bar, turn on Do Not Disturb.
3. **Files.** Keep `fixtures/sample-import.json` and `fixtures/invalid-wrong-version.json` in one folder you reach quickly from the file picker (for example the Desktop). Backup: the **Download a sample file** link on the import page.
4. **Hand-over.** One laptop and one driver per section. Say each hand-over sentence while the next person takes the mouse.
5. **Plan B.** Keep screenshots of each step (or a 60-second screen recording) in a folder. If the demo fails, say "here is the same step from our test run" and continue. Do not debug on stage.
6. **Rehearse twice with a timer.** Each presenter has one step marked *Cut this step if late*. If you are behind your end time, skip it.

---

## 5. Script

Lines that start with `>` are spoken. *[Brackets]* are actions. **Bold** words are a cue to point at the screen.

### Presenter 1: Start in seconds (0:00–1:40, about 240 words)

**Opening on the sign-in page (0:00–0:20)**

> Hi, we're presenting **Study Planner**. Students keep their courses, assignments and deadlines in many places: Moodle, e-mails, chats, notes. They miss deadlines and lose time deciding what to do first. Our answer is on this page: **all your courses and deadlines in one place, and always a clear next step**. Everything you'll see in the next five minutes is the working product.

**Registration (0:20–1:00)**

*[Click **Create a simulated account**. Type "me@uni.ac.il".]*

> Sign-in is **simulated**, a PM decision (DEC-23): we never collect real e-mails or passwords. So if I type an e-mail address, the **Create** button stays disabled (**AT-02**).

*[Clear the field, type "Demo Student 7". Click the **Privacy Policy** link: the policy opens in a pop-up.]*

> One made-up name. And before any account exists, the student must accept our **Privacy Policy**: what we store, and that analytics never contain their content (**AT-18**).

*[**Accept and close** (the box is now ticked) → **Create simulated account**.]*

> And we're in (**AT-01**). An empty dashboard that tells me what to do next (**AT-15**).

**A course by hand (1:00–1:40)**

*[Click **Add a course** → name "Calculus 1", code "MATH-101" → **Add course**.]*

> Not every course comes from an export, so I can add one by hand (**AT-07**).

*[In **Add a section** type "Week 1" → **Add section**.]*

> I group work into **sections**, any name I like: a week, homework, labs (**AT-08**).

*[Click **Add assignment** → leave the title empty → **Add assignment**.]*

> If I forget the title, I get a clear message, **Enter a title**, and nothing is saved (**AT-12**).

*[Type "Exercise sheet 1", section "Week 1", no date → **Add assignment**. Cut this step if late.]*

> A deadline is optional: this one simply has **no deadline** (**AT-11**). Now let's bring in the rest of the semester.

**Hand-over:** "*Presenter 2 will import the rest of the semester in about ten seconds.*"

### Presenter 2: Always know what's next (1:40–3:20, about 260 words)

*[Click **Import** in the top menu → **Choose a JSON file** → `sample-import.json`. The preview pop-up opens.]*

> Our browser extension exports a student's courses as a JSON file. Before anything is saved, we get a **preview**: **two courses, three sections, five assignments**. Each course opens to show its sections and deadlines, and anything I don't want I can **exclude** right here.

*[Open "Data Structures", point at an **Exclude** button (don't click it) → **Import** → **Go to the dashboard**.]*

> One click, and the semester is in. No typing.

> Here is the core value. The dashboard answers one question: **what should I do next?** Overdue first, then the nearest deadline, then items with no date, like Presenter 1's exercise sheet. The most urgent item is **Next up** (**AT-16**), the priority rule the PM approved.

*[Click **Complete** on the top item.]*

> I finish the reading and mark it complete. **Lab 1** becomes my next step. If I clicked by mistake, **Reopen** puts it back (**AT-14**). And completing is not submitting, as the PRD requires.

*[Click **Reopen** on the completed item, then **Complete** again. Cut this step if late.]*

*[Click "Homework 1" → change the title to "Homework 1: PRD outline (draft 2)" → **Save assignment**. Copy the course URL from the address bar.]*

*[On the same course page click "Prepare questions for the guest lecture" → **Delete assignment** (**AT-13**).]*

> Now the hard part. I edited one imported item and deleted another. What happens if I **import the same file again**?

*[**Import** (top menu) → **Choose a JSON file** → `sample-import.json`.]*

> The preview already knows: my homework **keeps my edits**, and the item I deleted is **skipped**. It doesn't come back.

*[**Import**.]*

> **No duplicates**, nothing overwritten (**AT-09**). Students can re-sync every week and stay in control.

*[**Choose a JSON file** → `invalid-wrong-version.json`.]*

> A wrong file gives a clear error straight away, and **nothing in the account changes** (**AT-10**).

**Hand-over:** "*Presenter 3 will show why students can trust this with their data.*"

### Presenter 3: Trust and measurement (3:20–5:00, about 230 words)

*[Click **Sign out** → **Continue** as **Demo Student B**.]*

> I'm now a different student. At the top: an **overdue** problem set, in red, ranked first. The ranking works for everyone (**AT-16**).

*[Paste Presenter 2's course URL into the address bar → Enter.]*

> This is Presenter 2's course link. As another user I get **"Not found"**. Every query is filtered by the owner, so I can't even tell the course exists: **account isolation**, **AT-06**.

*[**Back** → open the **Statistics** course → **Delete course**. Cut this step if late.]*

> Destructive actions ask first: deleting this course would also delete **two assignments**, and I must confirm (**AT-07**).

*[**Cancel**. Click **Privacy Policy** in the footer.]*

> Finally, measurement. We measure how well we help students, **not how much time they spend** here. We record **meaningful actions**, like importing or completing, with a **pseudonymous ID**, and **never course names, titles, notes or deadlines**. **Page views aren't recorded** (**AT-17**, **AT-18**). These events feed our KPIs: registrations, retention and engagement.

*[Go back to the dashboard and leave it on screen.]*

> So what do we have? **Eighteen out of eighteen** MVP acceptance tests pass: our MVP gate is met. **Seventy-four** automated tests, **no serious accessibility issues** on desktop and mobile, and a dashboard with two hundred assignments loads in **six milliseconds**.
>
> Next is a pilot with about twenty students. Our targets: **eighty percent** create or import a course, and **sixty percent** come back in week four. Then we build the KPI report and the submission record.
>
> Study Planner: one place for your semester, and always a clear next step. Thank you.

---

## 6. Likely questions (any presenter)

| Question | Short answer |
|---|---|
| Why is the sign-in fake? | A PM decision (DEC-23): an academic MVP must not handle real credentials. Sessions, CSRF protection and data isolation are real. The handoff (§7) describes how to switch to real authentication. |
| Where does the JSON come from? | From the Study Planner browser extension (schema v1, `IMPORT_SCHEMA.md`). The extension itself is outside this MVP; we test with fixture files. |
| How do you know it works? | Each FR has an acceptance test in the matrix. The test names in the code start with the AT ID. Eight deliberately introduced bugs were each caught by a test. |
| Where are the analytics events? | In the database, never on screen. The Privacy Policy states what they contain; the team can list them with `npm run events` (not shown in the demo). |
| Why no reminders or filters? | MoSCoW: they are *Should* items for the final release (FR-03.5, FR-04.3). We built every *Must* item first. |
| How will you measure retention? | The activation and return events (FR-05.1). The full 4-week figure needs the pilot; within the course we can observe a 2-week indicator (DEC-09). |

## 7. Extra scenarios (only if there is time left, or to answer a question)

Each one takes 15–30 seconds and works on the data the demo leaves behind. Do not add them to the timed run.

| Scenario | Who | Clicks | What it proves |
|---|---|---|---|
| **Change a deadline** | P2 | Open "Homework 1" → set the date to yesterday → **Save assignment** → **Dashboard** | It jumps to **Overdue** and becomes **Next up**: the ranking is live (AT-13, AT-16). |
| **Rename and delete a section** | P1 | Course "Calculus 1" → **Rename or delete** under "Week 1" → rename to "Week 1 – Limits" → **Rename**; then **Delete section** | The assignment stays in the course under "Not in a section" (AT-08). |
| **Simulated recovery** | P3 | **Sign out** → **Lost access? Simulated recovery** → choose Demo Student A → **Send recovery link (simulated)** → **Open recovery link** → **Sign in with this link**; then press Back and open the link again | The outbox shows the message a real product would send; the link works once and is then refused (AT-05). |
| **Delete with no confirmation needed** | P1 | Add an empty course "Test" → **Delete course** | An empty course is deleted at once; only a course with assignments asks first (AT-07). |
| **Excluding in the preview** | P2 | In a new account: **Import** → choose the file → **Exclude** "Data Structures" → **Import** | Only the other course is imported; excluding every course disables **Import** (FR-02.3). |
| **Mobile layout** | any | Browser DevTools device toolbar → Pixel 7 | Same dashboard, no horizontal scrolling at 412 px (tested on desktop and mobile). |
