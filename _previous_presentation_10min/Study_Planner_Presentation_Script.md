# Study Planner — Presentation Script

**Course:** Product & Project Management · **Submission:** Thursday, December 3, 2026
**Length:** 10 minutes · **Speakers:** Presenter 1–4 (about 2.5 minutes each) · **Deck:** `Study_Planner_Presentation.pptx` (12 slides)

> All values come from the current Lesson5 files (FRD, Acceptance Matrix, Detailed Backlog, Constraints & Resources, Gantt Chart baseline v2, Dependency Map). The plan is a **proposed academic baseline**. Hours and dates are **planning estimates**, not measured results.

**How to read this script**

- Lines that start with `>` under each slide are the words to say. The same text is in the PowerPoint speaker notes.
- Speaking pace: about 130 words per minute. Each presenter has about 310–330 words (about 2.5 minutes).
- **Bold** words in the speech are good places to point at the slide.

| Presenter | Slides | Topics | Time |
|---|---|---|---|
| Presenter 1 | 1–3 | Opening, planning chain, **FRD** | ~2:30 |
| Presenter 2 | 4–6 | **Acceptance Matrix**, **Detailed Backlog**, work package example | ~2:30 |
| Presenter 3 | 7–9 | **Constraints & Resources**, **Product Roadmap** | ~2:30 |
| Presenter 4 | 10–12 | **Gantt Chart**, **Dependency Map**, traceability and close | ~2:30 |

---

## Presenter 1 — Slides 1–3 (about 2:30)

#### Slide 1 — Title (0:20)

> Good morning. We are presenting **Study Planner**, a web app that helps students manage their courses, assignments and deadlines in one place. Today we will not repeat the product idea. Instead, we will show **how we planned the work**: from requirements, to tests, to tasks, to a schedule. Everything you see is a **proposed academic baseline**. It is a planning exercise, not a promise of real development.

#### Slide 2 — Five planning documents, one connected chain (0:55)

> Our plan has **five documents**, and they work as one chain. The **FRD** answers: what must the product do? The **Acceptance Matrix** answers: how do we prove that it works? The **Detailed Backlog** answers: what work do we need to do? **Constraints and Resources** answer: what limits us, and who does what? And finally, the **schedule** answers: when, and in what order? We show the schedule in three views: a Roadmap, a Gantt Chart and a Dependency Map.
>
> Every document uses **IDs**. A requirement, FR, links to tests, AT. Tests link to backlog tasks, B. Backlog tasks link to scheduled work packages, T, and to milestones, M. This is called **traceability**. We will follow one example, **FR-04**, through the whole talk.

#### Slide 3 — FRD (1:15)

> Let's start with the **FRD**, the Functional Requirements Document. We have **twelve functional requirements**, and we gave each one a MoSCoW priority. **Eight are Must**, and together they are our MVP. **Three are Should**, and they come after the MVP. **One is Could**, personal recommendations, and it is deferred.
>
> Here are four examples. **FR-01**: users register and sign in, and only the owner can see the account. **FR-04**: academic import from one supported source, with no duplicates, and without losing the user's own edits. **FR-07**: urgency sorting. Overdue tasks come first, then upcoming deadlines, then tasks with no date. And **FR-10**, deadline reminders, is a Should requirement for after the MVP.
>
> Notice that every requirement describes behaviour that we can **check**. This is important, because every requirement needs a test. Presenter 2 will now show you how we test them.

**Transition to Presenter 2:** "...Presenter 2 will now show you how we test them."

### Hebrew explanation — Presenter 1 (הסבר בעברית פשוטה)

- **מה אני מציג/ה:** את פתיחת המצגת, את "שרשרת המסמכים" ואת מסמך הדרישות הפונקציונליות (FRD).
- **FRD** — מסמך שמתאר *מה* המערכת צריכה לעשות, בלי להסביר *איך*. כל דרישה כתובה כהתנהגות שאפשר לבדוק.
- **MoSCoW** — שיטת תעדוף: Must (חובה), Should (רצוי), Could (אפשרי), Won't. אצלנו: 8 Must = ה-MVP, ‏3 Should = אחרי ה-MVP, ‏1 Could = נדחה.
- **MVP** — הגרסה הקטנה ביותר שעדיין נותנת ערך אמיתי למשתמש. אצלנו היא כוללת את FR-01 עד FR-08.
- **Traceability (עקיבות)** — כל פריט בתוכנית מקושר בעזרת מזהים (FR → AT → B → T → M). כך אפשר לבדוק שאין דרישה בלי בדיקה ואין משימה בלי סיבה.
- **החלטה של הפרויקט:** בחרנו ב-FR-04 (ייבוא אקדמי) כדוגמה שעוברת לאורך כל המצגת, כי זו הדרישה הגדולה והמסוכנת ביותר, והיא מופיעה בכל המסמכים.
- **החלטה של הפרויקט:** FR-12 (המלצות אישיות) נדחתה כי היא בעדיפות Could ולא נכנסת ל-8 השבועות.

---

## Presenter 2 — Slides 4–6 (about 2:30)

#### Slide 4 — Acceptance Matrix (0:55)

> Thank you. The **Acceptance Matrix** turns each requirement into a test. We have **fifteen tests**, AT-01 to AT-15. Every test has a scenario, an action and an expected result.
>
> For example, **AT-02** tests a wrong password: access is denied and no personal data is shown. For import we have two tests. **AT-06** imports the same file twice, and the data must appear only once. **AT-07** imports broken data: the user sees a clear error, and nothing changes. **AT-10** checks the urgency order.
>
> We also defined an **MVP gate**. The MVP is accepted only when all eleven mandatory tests, **AT-01 to AT-11**, pass, and no critical defects remain. Right now, all tests are **"Not Tested"**. This is a plan, not a result.

#### Slide 5 — Detailed Backlog (0:45)

> Next is the **Detailed Backlog**, which describes the work. We have **eighteen work packages**, B-01 to B-18, and we broke them into **sixty-six smaller tasks**. Each task has a discipline, an owner, a definition of done and predecessors.
>
> After this breakdown, our estimate grew from **ninety-four to one hundred fifty-eight story points**. Story points are relative estimates, not hours. The chart shows that **Backend and QA** are the largest parts of the work. Every feature has its own QA task, so testing is planned from the start, not left for the end. One package, personal recommendations, is deferred.

#### Slide 6 — Work package example: B-06 Academic Import (0:50)

> Here is one example: **B-06, Academic Import**. It implements FR-04, and it is our biggest package, with twenty-one story points.
>
> First, a **Product** task defines the import format. Then **Backend** builds parsing and validation, and then duplicate-safe saving. At the same time, **Frontend** builds the import screen. **Integration** connects both sides. Finally, **QA** tests valid files, duplicates and broken data, which are exactly tests AT-06 and AT-07.
>
> So one requirement becomes six small tasks, with a clear order and clear owners. Now Presenter 3 will explain what limits our plan.

**Transition to Presenter 3:** "...Now Presenter 3 will explain what limits our plan."

### Hebrew explanation — Presenter 2 (הסבר בעברית פשוטה)

- **מה אני מציג/ה:** את מטריצת הקבלה, את ה-Backlog המפורט, ודוגמה לפירוק חבילת עבודה.
- **Acceptance Matrix (מטריצת קבלה)** — טבלה שבה לכל דרישה יש בדיקה: תרחיש, פעולה ותוצאה צפויה. כך יודעים מתי דרישה "גמורה".
- **בדיקה שלילית** — בדיקה של מקרה שגוי (סיסמה לא נכונה, קובץ שבור). חשוב לבדוק גם מה קורה כשמשהו משתבש. AT-02 ו-AT-07 הן דוגמאות.
- **MVP gate (שער MVP)** — תנאי מעבר: ה-MVP מתקבל רק אם כל 11 הבדיקות המחייבות (AT-01 עד AT-11) עוברות ואין תקלות קריטיות. כרגע כל הבדיקות במצב Not Tested — זו תוכנית, לא תוצאה.
- **Backlog** — רשימת כל העבודה. "חבילת עבודה" (Work package, למשל B-06) מתפרקת ל"משימות בת" (למשל B-06.01).
- **Story Points** — הערכה *יחסית* של גודל המשימה, לא שעות. אחרי הפירוק ההערכה עלתה מ-94 ל-158 SP, כי רואים יותר עבודה כשמפרקים לפרטים.
- **Definition of Done** — מה צריך להתקיים כדי שהמשימה תיחשב גמורה. למשל ב-B-06.03: "ייבוא חוזר לא יוצר כפילויות".
- **החלטה של הפרויקט:** כל פיצ'ר מפורק לפי תחומים — Frontend, Backend, Integration, QA — כדי שלכל אחד יהיה בעלים ברור וסדר עבודה ברור.

---

## Presenter 3 — Slides 7–9 (about 2:30)

#### Slide 7 — Constraints (0:50)

> Thank you. Every project has limits. We listed **eight constraints**. Here are six.
>
> **Time:** eight weeks, with the MVP at the end of week five, so Must work comes first. **People:** four students, and our weekly hours are not confirmed yet. **Budget:** we use only free tools. **External systems:** we support one import source, so we define the format in the first week. **Privacy:** this is personal academic data, so every account is isolated. And the **pilot:** we still need to recruit volunteers before week six.
>
> Two more constraints, other courses and free-tier limits, are handled with buffers and weekly checks.

#### Slide 8 — Resources (0:45)

> Our resources are **four team members** with clear roles. Member 1 is the product owner and integrator. Member 2 does UX and front-end. Member 3 does back-end and data. And Member 4 does import, QA and DevOps.
>
> The chart shows **planned team hours per week**. The top of the chart is our capacity: sixty hours per week. The team stays below capacity, but some members reach their limit in single weeks, so we review the load weekly. Week five is almost empty on purpose: it is the MVP buffer.
>
> One important note: these hours are based on an **assumption**. We assume fifteen hours per person per week, and one story point is about one and a half hours. We will check this after the first two weeks.

#### Slide 9 — Product Roadmap (0:55)

> Now, the **Product Roadmap**: the simplest view of our schedule, with four phases on one timeline.
>
> **Phase one**, design and foundation, in weeks one and two. **Phase two**, MVP build and release, from week one to week five. **Phase three**, pilot and improvements. And **phase four**, final testing and closure.
>
> The two big gates are in red. The **MVP is delivered at the end of week five**, and the **final product at the end of week eight**. The hatched areas are **time buffers**. They protect our deadlines.
>
> For the details, Presenter 4 will show you the Gantt Chart and the Dependency Map.

**Transition to Presenter 4:** "...For the details, Presenter 4 will show you the Gantt Chart and the Dependency Map."

### Hebrew explanation — Presenter 3 (הסבר בעברית פשוטה)

- **מה אני מציג/ה:** אילוצים, משאבים ומפת הדרכים (Roadmap).
- **Constraint (אילוץ)** — מגבלה שאי אפשר לשנות בקלות: זמן, אנשים, תקציב, מערכות חיצוניות, פרטיות. לכל אילוץ יש "תגובה" — מה התוכנית עושה בגללו.
- **Resource (משאב)** — מה שיש לנו כדי לבצע: אנשים, כלים, תשתיות, משתתפי פיילוט.
- **Capacity (קיבולת)** — כמה שעות זמינות. ההנחה: 15 שעות לאדם בשבוע, 4 אנשים = 60 שעות בשבוע לצוות.
- **הנחת ההערכה** — 1 Story Point ≈ 1.5 שעות. זו *הנחה* ולא מדידה. נבדוק אותה אחרי שבועות 1–2. אם היא לא נכונה, נוריד פיצ'רים מסוג Should.
- **Roadmap** — תמונה פשוטה של התוכנית: שלבים ואבני דרך בלבד, בלי משימות. מתאימה להסבר להנהלה או למרצה.
- **Buffer (חוצץ זמן)** — זמן שמור בלי עבודה מתוכננת, שמגן על תאריך היעד אם משהו מתעכב.
- **החלטות של הפרויקט:** שבוע 5 כמעט ריק בכוונה (חוצץ MVP); הגדרת פורמט הייבוא כבר בשבוע 1 בגלל אילוץ C-04; הקצאת המשימות היא *הצעה* שהצוות צריך לאשר.

---

## Presenter 4 — Slides 10–12 (about 2:30)

#### Slide 10 — Gantt Chart (0:50)

> Thank you. The **Gantt Chart** is the detailed version of the roadmap. It has **seventeen work packages** and two delivery milestones, and each work package matches one backlog package. We plan in **half-weeks**, so every week has an "a" half and a "b" half. For example, T07, Academic Import, starts in week one, half a, and ends in week three, half b.
>
> The **red dashed lines** are the two deadlines: the end of week five and the end of week eight. The light orange bars are the **three buffers**, two weeks in total. Seventeen of nineteen items are on the **critical path**. This means that a delay in almost any task uses up buffer time, so we will track the buffers every week.

#### Slide 11 — Dependency Map (0:50)

> The **Dependency Map** shows why the Gantt looks this way. Each box is a work package, and each arrow shows what must happen before what. We have **forty-six links** of three types: finish-to-start, start-to-start and finish-to-finish.
>
> The **red arrows** are the critical chain. In the zoom you can see the **MVP gate**: integration and acceptance testing, then the MVP buffer, then MVP delivery. The Should features, like reminders and filtering, are **optional**. If we are late, we can remove them, and the final delivery still works.

#### Slide 12 — Traceability and close (0:50)

> To finish, let's connect everything with one example. **FR-04**, academic import, is tested by **AT-06 and AT-07**. It is built in backlog package **B-06**, with six tasks. It is scheduled as **T07**, in weeks one to three, on the critical path. It is verified in **T10**, MVP acceptance testing, and delivered at milestone **M4**, at the end of week five.
>
> Our plan has the same links for all twelve requirements. If a requirement changes, we can quickly see which tests, tasks and dates change with it. This makes the plan easy to check and easy to update. Thank you. We are happy to take your questions.

**Closing:** Presenter 4 invites questions; any presenter answers questions about their own slides.

### Hebrew explanation — Presenter 4 (הסבר בעברית פשוטה)

- **מה אני מציג/ה:** תרשים גאנט, מפת תלויות, ואת הסיכום — עקיבות מקצה לקצה.
- **Gantt Chart (תרשים גאנט)** — טבלה עם ציר זמן: כל שורה היא חבילת עבודה (T02–T19) וכל פס מראה מתי היא מתבצעת. אצלנו הרזולוציה היא חצי שבוע (a/b).
- **Critical Path (נתיב קריטי)** — שרשרת המשימות שאין לה "זמן פנוי" (Float = 0). עיכוב בה מעכב את המסירה. אצלנו 17 מתוך 19 פריטים קריטיים, ולכן אנחנו מגינים על התאריכים בעזרת חוצצים.
- **Dependency (תלות)** — קשר בין משימות. FS = משימה מתחילה אחרי שהקודמת נגמרת; SS = מתחילה אחרי שהקודמת התחילה; FF = מסתיימת אחרי שהקודמת הסתיימה. יש 46 קשרים: ‏18 FS, ‏16 SS, ‏12 FF.
- **Lag** — השהיה בתוך קשר, למשל "SS+0.5w" = מתחילה חצי שבוע אחרי שהקודמת התחילה.
- **פיצ'רים אופציונליים** — T14–T16 (Should) מסומנים כניתנים להסרה: אם נאחר, נוריד אותם, והמסירה הסופית לא תזוז.
- **החלטה של הפרויקט:** הדוגמה FR-04 → AT-06/AT-07 → B-06 → T07 → T10 → M4 מראה שכל דרישה מקושרת לבדיקה, למשימות, ללוח הזמנים ולאבן דרך.

---

## Timing summary

| Presenter | Slides | Target | Words (approx.) |
|---|---|---|---|
| Presenter 1 | 1–3 | 2:30 | ~330 |
| Presenter 2 | 4–6 | 2:30 | ~310 |
| Presenter 3 | 7–9 | 2:30 | ~330 |
| Presenter 4 | 10–12 | 2:30 | ~315 |
| **Total** | **12** | **10:00** | **~1,285** |

**Rehearsal tip:** if a presenter runs long, shorten the examples on their slides first (for example, mention only two of the four constraint cards). Do not skip the transitions.
