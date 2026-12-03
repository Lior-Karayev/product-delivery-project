# Study Planner — Presentation Script (6 minutes)

**Course:** Product & Project Management · **Length:** 6 minutes · **Speakers:** Presenter 1–4 (about 90 seconds each) · **Deck:** `study-planner-lesson-5.pptx` (5 slides)

All numbers come from the latest Lesson5 files (FRD, Acceptance Matrix, Detailed Backlog, Constraints & Resources, Gantt Chart baseline v2, Dependency Map). Estimates, hours and dates are **planning assumptions**, not measured results.

**How to use this script**

- Lines that start with `>` are the words to say. The same text is in the PowerPoint speaker notes.
- Speak slowly and naturally (about 110–120 words per minute). Each presenter has about 160–175 words (about 670 in total).
- **Bold** words are good moments to point at the slide.
- Understand the ideas; you do not need to memorize every word.

| Presenter | Slide | Topic | Time | Words |
|---|---|---|---|---|
| Presenter 1 | 1–2 | Opening · FRD & Acceptance Matrix | 1:30 | ~175 |
| Presenter 2 | 3 | Detailed Backlog, Constraints & Resources | 1:30 | ~170 |
| Presenter 3 | 4 | Product Roadmap | 1:30 | ~160 |
| Presenter 4 | 5 | Dependency Map & conclusion | 1:30 | ~165 |

---

## Presenter 1 — Slides 1–2 (about 1:30)

#### Slide 1 — Opening (0:10)

> Good morning. We are presenting **Study Planner**, an app that helps students manage courses, assignments and deadlines. Today we show how we planned the project.

#### Slide 2 — FRD & Acceptance Matrix (1:20)

> We start with the **FRD**, the Functional Requirements Document. It lists **twelve functional requirements**: what the product must do. We sorted them with MoSCoW. **Eight are Must**, and they form our MVP. Three are Should, for after the MVP. One is Could, and it is deferred.
>
> But a requirement is useful only if we can check it. So the **Acceptance Matrix** turns each requirement into a test, with an action and an expected result. We have **fifteen tests**. **Eleven are mandatory** for the MVP: the MVP is accepted only when all eleven pass.
>
> Here is an example. **FR-04** says: import courses and assignments, with no duplicates. **AT-06** imports the same file twice, and every item must appear only once. **AT-07** imports broken data, and the user must see a clear error. Now "import works" is something we can measure.

**Transition:** "Presenter 2 will now explain the work behind these requirements."

---

## Presenter 2 — Slide 3 (about 1:30)

#### Slide 3 — Detailed Backlog, Constraints & Resources (1:30)

> Thank you. To build the requirements, we created a **Detailed Backlog**. It has **eighteen work packages**, broken into **sixty-six tasks**, for a total of **one hundred fifty-eight story points**.
>
> Why break the work down? Small tasks are easier to estimate, assign and track. For example, **B-06, Academic Import**, has twenty-one story points. **Backend** builds the parsing and safe saving. **Frontend** builds the import screen. **Integration** connects them. And **QA** tests good and broken files.
>
> Every plan also has limits. **Time**: eight weeks, with the MVP at the end of week five. **Budget**: limited, so we use free tools. **Team availability**: four students who also have other courses. These limits shape the plan: we do the **Must** work first, and we keep **buffers** for delays.
>
> Our resources are **four team members**, development tools and free cloud infrastructure. Please remember: our estimates and hours are **planning assumptions, not measured results**. We will check them after the first two weeks.

**Transition:** "Presenter 3 will now show how this work becomes a timeline."

---

## Presenter 3 — Slide 4 (about 1:30)

#### Slide 4 — Product Roadmap (1:30)

> Thank you. This is our **Product Roadmap**. It shows the big picture: one timeline of **eight weeks**, with only the main stages and milestones.
>
> In weeks one and two, we **design** the product and build the **foundation**. Until week four, we **build and test the MVP** features. Week five is mostly a **buffer**, and at the **end of week five we deliver the MVP**.
>
> After that, real students try the product in a **pilot**. In week seven, we fix what they found and add improvements. In week eight, we run final tests, and at the **end of week eight we deliver the final product**.
>
> Why deliver an MVP first? It gives us a working product early. We can test it with real users, learn from their feedback, and improve it before the final delivery. And if something is late, the most important features are already done.

**Transition:** "Presenter 4 will now show how our tasks depend on each other."

---

## Presenter 4 — Slide 5 (about 1:30)

#### Slide 5 — Dependency Map & Conclusion (1:30)

> Thank you. The Roadmap shows **when**. The **Dependency Map** shows **in what order**. Each box is a work package. Each arrow is a dependency: one task needs another task first.
>
> Some tasks do not depend on each other, so they run **in parallel**. In week one, design, infrastructure and academic import all start together. This saves time.
>
> Other tasks must **wait**. For example, MVP acceptance testing must finish before the **MVP delivery**.
>
> The **red arrows** show the **critical path**: tasks with no free time. If one is late, the deadline moves. So we added **time buffers**, like the one-week MVP buffer.
>
> Features marked **Should**, like reminders and filtering, are optional. If we are late, we can remove them without blocking the final delivery.
>
> To conclude: the FRD says what to build, the Acceptance Matrix proves it works, the Backlog defines the work within our constraints and resources, and the Roadmap and Dependency Map plan when and in what order. Together, they are **one coordinated plan**. Thank you.

---

## Timing summary

| Presenter | Slides | Target | Words |
|---|---|---|---|
| Presenter 1 | 1–2 | 1:30 | ~175 |
| Presenter 2 | 3 | 1:30 | ~170 |
| Presenter 3 | 4 | 1:30 | ~160 |
| Presenter 4 | 5 | 1:30 | ~165 |
| **Total** | **5** | **6:00** | **~670** |

**If a presenter runs long:** shorten the example, not the explanation. Keep the transitions.
