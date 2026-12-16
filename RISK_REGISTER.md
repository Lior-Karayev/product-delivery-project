# Risk Register: Study Planner

**Course:** Product Delivery and Management · **Version:** 0.2 · **Date:** 2026-12-16
**Status:** initial assessment of the full product vision. Every score, owner and response is **proposed** and awaits the PM's decision.
**Product basis:** [`PRD_ADDENDUM_VISION_EXPANSION.md`](PRD_ADDENDUM_VISION_EXPANSION.md) version 2.0

## Contents

1. [Executive summary](#1-executive-summary)
2. [Methodology](#2-methodology)
3. [Risk register](#3-risk-register)
4. [Probability-impact matrix](#4-probability-impact-matrix)
5. [Risk assessments](#5-risk-assessments)
6. [Mitigation strategies](#6-mitigation-strategies)
7. [Residual risk](#7-residual-risk)
8. [Dependencies between risks](#8-dependencies-between-risks)
9. [Open decisions](#9-open-decisions)
10. [Presentation candidates](#10-presentation-candidates)

---

## 1. Executive summary

This register assesses Study Planner as a product to be developed, sold and operated. It contains **15 risks**: 1 critical, 11 high, 3 medium, 0 low.

- **Focus is the largest risk (R-15).** The vision contains several products. Building them together could exhaust the resources before one of them works.
- **The business model contains a conflict of trust (R-05).** Institutions want insight into students' difficulties, while students need a private place to admit them.
- **The most harmful AI errors look convincing.** Wrong data (R-02), a wrong priority (R-01), false content (R-03) and a wrong label on a student (R-04) all appear reasonable to the user.
- **Good usage numbers can hide failure.** Students may use and like the product yet learn less (R-13), and the most active users may cost more than they pay (R-07).

If the proposed responses work as expected, we estimate 0 critical, 2 high (R-06, R-14), 12 medium and 1 low.

## 2. Methodology

**Score = probability × impact**, on a qualitative 5×5 scale.

- **Horizon:** from the start of development of the expanded product to the end of its first two academic years in commercial use. This is an assumption for scoring, not a schedule.
- **Condition:** each risk is scored as if the related function is built and offered.
- **Before mitigation:** scores include the principles already confirmed in the PRD addendum, such as user override and private conversations, but not the measures proposed in §6.
- **Evidence:** scores are expert judgement, not statistics. Each assessment names its evidence. No pilot, market research or user data exists for the expanded product.
- **Owners** are proposed *operating roles* for the future product. They are not assignments of academic team members.
- A future feature is not a risk by itself. Each entry names an uncertain event.

| Probability | | Meaning within the horizon |
|---|---|---|
| 1 | Very unlikely | Needs an unusual chain of events |
| 2 | Unlikely | The main cause is controlled |
| 3 | Possible | The cause exists; it could go either way |
| 4 | Likely | The cause exists and nothing effective stops it yet |
| 5 | Very likely | Expected unless something changes |

The impact score is the **highest** level that realistically applies.

| Impact | Learner | Privacy and rights | Cost | Delivery and quality | Business viability |
|---|---|---|---|---|---|
| 1 Negligible | No effect | None | Absorbed | Cosmetic | None |
| 2 Minor | Short inconvenience | Internal error, no personal data | Small and temporary | A workaround exists | An opportunity is delayed |
| 3 Moderate | Some wrong or lost study effort | Limited, correctable | Unplanned; a feature is limited | An important feature is unreliable or delayed | One segment or channel is lost or delayed |
| 4 Major | A course result or reputation is harmed | One person's private data exposed, or unfair treatment | A plan loses money continuously | The core promise fails | Two segments are damaged, or income cannot support the product |
| 5 Critical | Lasting harm to several people | Many people's private data exposed | Cannot pay obligations | The product cannot be delivered | The product ends |

| Score | Severity | Expected response |
|---|---|---|
| 1–4 | 🟢 Low | Accept and watch |
| 5–9 | 🟡 Medium | The owner follows the indicators |
| 10–16 | 🟠 High | An approved response before the function is launched |
| 17–25 | 🔴 Critical | A decision before further investment |

**Strategies:** *Avoid* (remove the cause), *Mitigate* (lower probability or impact), *Transfer* (share it through a contract or supplier), *Accept* (take it knowingly).

## 3. Risk register

Sorted by score. Select an ID for the full assessment. All owners are proposed and every response is **pending**.

| ID | Risk | Category | P | I | Score | Severity | Proposed owner | Strategy | Proposed solution | Residual |
|---|---|---|---|---|---|---|---|---|---|---|
| [R-15](#r-15-we-build-four-products-before-one-works) | We build four products before one works | Product strategy and feasibility | 4 | 5 | **20** | 🔴 Critical | Product Manager | Avoid | One segment and one complete journey first; evidence gates | 8 🟡 |
| [R-02](#r-02-plans-are-built-on-wrong-academic-data) | Plans are built on wrong academic data | Data quality | 4 | 4 | **16** | 🟠 High | Data and Integrations Lead | Mitigate | Confirm high-impact dates and weights; show source and age | 8 🟡 |
| [R-04](#r-04-a-student-is-wrongly-identified-as-struggling) | A student is wrongly identified as struggling | AI inference and ethics | 4 | 4 | **16** | 🟠 High | Learning Science Lead | Mitigate | Evidence threshold; the student sees and can dispute it first | 8 🟡 |
| [R-05](#r-05-students-hide-from-the-assistant-their-lecturers-can-learn-from) | Students hide from the assistant their lecturers can learn from | Trust and consent | 4 | 4 | **16** | 🟠 High | Product Manager, with Privacy Lead | Mitigate | Separate recording from sharing; preview what is disclosed | 9 🟡 |
| [R-14](#r-14-users-try-it-but-do-not-stay-or-pay) | Users try it but do not stay or pay | Market and retention | 4 | 4 | **16** | 🟠 High | Product Manager | Mitigate | Prove the living plan; test payment early; season-based offer | 12 🟠 |
| [R-06](#r-06-private-learning-information-reaches-the-wrong-person) | Private learning information reaches the wrong person | Privacy and security | 3 | 5 | **15** | 🟠 High | Security and Privacy Lead | Mitigate | Separate conversations technically; test each role; keep less | 10 🟠 |
| [R-01](#r-01-the-ai-prioritizes-the-wrong-work) | The AI prioritizes the wrong work | AI reliability: prioritization | 3 | 4 | **12** | 🟠 High | AI Product Lead | Mitigate | Let the AI rank; check its plan against facts; explain and allow override | 6 🟡 |
| [R-07](#r-07-ai-usage-costs-more-than-customers-pay) | AI usage costs more than customers pay | Financial sustainability | 3 | 4 | **12** | 🟠 High | Finance and Business Lead | Mitigate | Measure cost per action; pool limits; overuse terms in contracts | 6 🟡 |
| [R-12](#r-12-lecturers-see-a-homework-machine-not-a-tutor) | Lecturers see a homework machine, not a tutor | Academic integrity and reputation | 3 | 4 | **12** | 🟠 High | Learning Science Lead | Mitigate | Tutor mode for graded work; a limit lecturers can set | 6 🟡 |
| [R-13](#r-13-students-feel-prepared-but-have-learned-less) | Students feel prepared but have learned less | Educational effectiveness | 3 | 4 | **12** | 🟠 High | Learning Science Lead | Mitigate | Hints first; test without AI; measure real learning gain | 8 🟡 |
| [R-03](#r-03-the-ai-teaches-something-false-with-a-convincing-source) | The AI teaches something false, with a convincing source | AI reliability: educational content | 4 | 3 | **12** | 🟠 High | Learning Content Lead | Mitigate | Ground answers in approved sources; verify every reference | 6 🟡 |
| [R-09](#r-09-institutions-show-interest-but-do-not-buy) | Institutions show interest but do not buy | Institutional adoption | 4 | 3 | **12** | 🟠 High | Institutional Partnerships Lead | Mitigate | Find a budget owner; sell one clear outcome; include paid trials | 9 🟡 |
| [R-08](#r-08-ai-help-disappears-in-exam-week) | AI help disappears in exam week | Service continuity and usage design | 3 | 3 | **9** | 🟡 Medium | Operations Lead | Mitigate | Protect replanning; warn early; keep a useful product without AI | 4 🟢 |
| [R-10](#r-10-the-extension-costs-us-the-official-moodle-partnership) | The extension costs us the official Moodle partnership | Integration and partnership | 3 | 3 | **9** | 🟡 Medium | Data and Integrations Lead | Mitigate | Clear extension rules; ask early; offer a move to the API | 6 🟡 |
| [R-11](#r-11-content-owners-object-to-our-use-of-their-material) | Content owners object to our use of their material | Intellectual property | 3 | 3 | **9** | 🟡 Medium | Legal and IP Adviser | Mitigate | Private by default; record rights; remove quickly | 6 🟡 |

## 4. Probability-impact matrix

Before mitigation.

| Probability ↓ / Impact → | 1 Negligible | 2 Minor | 3 Moderate | 4 Major | 5 Critical |
|---|---|---|---|---|---|
| **5 Very likely** | 🟡 5 | 🟠 10 | 🟠 15 | 🔴 20 | 🔴 25 |
| **4 Likely** | 🟢 4 | 🟡 8 | 🟠 12<br>**R-03<br>R-09** | 🟠 16<br>**R-02<br>R-04<br>R-05<br>R-14** | 🔴 20<br>**R-15** |
| **3 Possible** | 🟢 3 | 🟡 6 | 🟡 9<br>**R-08<br>R-10<br>R-11** | 🟠 12<br>**R-01<br>R-07<br>R-12<br>R-13** | 🟠 15<br>**R-06** |
| **2 Unlikely** | 🟢 2 | 🟢 4 | 🟡 6 | 🟡 8 | 🟠 10 |
| **1 Very unlikely** | 🟢 1 | 🟢 2 | 🟢 3 | 🟢 4 | 🟡 5 |

🟢 Low 1–4 · 🟡 Medium 5–9 · 🟠 High 10–16 · 🔴 Critical 17–25

## 5. Risk assessments

### R-01 The AI prioritizes the wrong work

The AI weighs deadlines, assessment weights, proficiency and personal goals. It may combine correct information into a poor judgement, for example by favouring an interesting high-credit course over a prerequisite the student is about to fail. The advice looks reasonable, so nobody notices.

| Field | Assessment |
|---|---|
| Category | AI reliability: prioritization |
| Lifecycle stage | Operation |
| Related requirements | FR-13.1–13.3, 13.7, 13.11 |
| Underlying cause | There is no single correct ranking to check against, and the personal signals (proficiency, pace) are weak at the start. |
| Uncertain event | A student follows a plausible but poor priority for days or weeks. |
| Consequences | Under-preparation for an important exam; a failed prerequisite; loss of trust in the core feature. |
| Affected stakeholders | Students, independent learners, product team |
| Probability | **3 Possible.** The AI sees more factors than a deadline list, but early personal data is thin. It could go either way. |
| Impact | **4 Major.** It harms the central promise and possibly a course result. Visible deadlines and user control limit the damage. |
| Score | **12** 🟠 High |
| Evidence | Judgement; no evaluation exists |
| Proposed owner | AI Product Lead |
| Monitoring indicators | • Overrides are frequent or cluster around one course type (KPI-08)<br>• Rankings change sharply after a small change in input<br>• High-weight exams have too few planned hours |

### R-02 Plans are built on wrong academic data

Exam dates, weights and credits come from Moodle, files, syllabi and users. A syllabus may be old, a lecturer may move an exam by e-mail, or extraction may read 10% as 40%. The AI then produces a convincing plan on a wrong basis.

| Field | Assessment |
|---|---|
| Category | Data quality |
| Lifecycle stage | Operation |
| Related requirements | FR-15.1–15.6, FR-13 |
| Underlying cause | Academic information is spread over several systems, is often unstructured, and changes during the semester. No source covers everything. |
| Uncertain event | A material error in a date, weight or requirement enters the plan and is not noticed in time. |
| Consequences | A missed exam or submission; weeks of effort in the wrong place; complaints to the institution. |
| Affected stakeholders | Students, lecturers, institutions |
| Probability | **4 Likely.** Syllabi have no common format and change after publication. Over many courses, some material errors are likely. |
| Impact | **4 Major.** A wrong exam date can cost a student a course, and one such case can damage trust widely. |
| Score | **16** 🟠 High |
| Evidence | Formats and change frequency are assumptions (A-22) to test |
| Proposed owner | Data and Integrations Lead |
| Monitoring indicators | • User corrections per imported course increase (KPI-15)<br>• Two sources disagree about the same exam<br>• Data has not been refreshed for several weeks |

### R-03 The AI teaches something false, with a convincing source

Explanations, lessons and practice exams are generated. They may contain an error, or a reference that does not exist or does not support the claim. A reference makes a wrong answer more believable. Independent learners have no lecturer to correct it.

| Field | Assessment |
|---|---|
| Category | AI reliability: educational content |
| Lifecycle stage | Operation |
| Related requirements | FR-14.2, 14.4, 14.6, FR-15.9, FR-16.2–16.7 |
| Underlying cause | Language models can produce fluent errors. External sources differ in quality and can contradict the lecturer's material. |
| Uncertain event | A learner studies and remembers incorrect material, or cites a false source in coursework. |
| Consequences | Wrong learning; errors in exams; complaints from lecturers; weaker trust in all AI features. |
| Affected stakeholders | Students, independent learners, lecturers |
| Probability | **4 Likely.** Over many generated answers, some errors are expected even with good models. |
| Impact | **3 Moderate.** Most cases affect one topic and can be corrected. The impact would be higher if an institution had approved the content. |
| Score | **12** 🟠 High |
| Evidence | Known behaviour of language models; the rate for our use is not measured |
| Proposed owner | Learning Content Lead |
| Monitoring indicators | • Users report errors, or references fail to open<br>• Reviewers reject sampled lessons or answer keys<br>• The assistant contradicts official course material |

### R-04 A student is wrongly identified as struggling

The product infers difficulties from practice and behaviour. Someone who studies on paper, rushes a practice exam, is ill, or works in a second language may look weak. If a lecturer acts on this, a wrong guess becomes a label on a person.

| Field | Assessment |
|---|---|
| Category | AI inference and ethics |
| Lifecycle stage | Operation, institutional rollout |
| Related requirements | FR-14.7, 14.8, 14.10, FR-17.5 |
| Underlying cause | A small amount of indirect data is used to judge something complex, and there is no reliable answer to compare with. |
| Uncertain event | A false difficulty is recorded and leads to unfair treatment or an unsuitable intervention, or a real difficulty is missed and everyone feels reassured. |
| Consequences | Stigma, stress, lower expectations from the lecturer, or no help for a student who needed it; complaints against the institution. |
| Affected stakeholders | Students, lecturers, institutions |
| Probability | **4 Likely.** Individual data will be sparse. Studies of at-risk prediction report both false alarms and missed students. |
| Impact | **4 Major.** The harm is personal and hard to reverse once another person has formed an opinion. |
| Score | **16** 🟠 High |
| Evidence | Research on similar systems; none on ours |
| Proposed owner | Learning Science Lead |
| Monitoring indicators | • Students dispute many identified difficulties<br>• Flags are more common in one group, for example second-language students<br>• Lecturers act on a flag without talking to the student |

### R-05 Students hide from the assistant their lecturers can learn from

The institution pays partly for insight; the student needs a private place to admit what they do not understand. If students believe a weakness may reach the person who grades them, they may hide it or avoid the product. Then the insight is worthless too. If students can refuse, the institution may receive too little to justify its licence.

| Field | Assessment |
|---|---|
| Category | Trust and consent |
| Lifecycle stage | Launch, institutional rollout |
| Related requirements | FR-14.8, 14.9, FR-17.5, 17.8, 17.9 |
| Underlying cause | One product serves two parties with different interests, and the sharing rule is unresolved (PD-09). A student may not feel free to refuse an institution. |
| Uncertain event | Students avoid or mislead the assistant, or many refuse to share, after the institution has bought the product for its insights. |
| Consequences | Less honest learning data; biased analytics; low use of licences; a public dispute; legal doubt about the consent. |
| Affected stakeholders | Students, lecturers, institutions, product team |
| Probability | **4 Likely.** The conflict is part of the confirmed model. Either answer to PD-09 disappoints one side unless designed carefully. |
| Impact | **4 Major.** It can weaken the student product and the institutional offer at the same time. |
| Score | **16** 🟠 High |
| Evidence | Legal guidance on consent under a power gap; student reaction is an assumption (A-24) |
| Proposed owner | Product Manager, with Privacy Lead |
| Monitoring indicators | • Students of licensed institutions use the assistant less than individual subscribers<br>• Many refuse sharing, or withdraw permission after the first lecturer contact<br>• Institutions ask for conversations or practice scores |

### R-06 Private learning information reaches the wrong person

The product holds conversations, mistakes, goals and inferred weaknesses next to a lecturer dashboard. Exposure could come from a role error, an attack, the AI provider, instructions hidden in an uploaded file, or a "class average" of three students.

| Field | Assessment |
|---|---|
| Category | Privacy and security |
| Lifecycle stage | Operation |
| Related requirements | FR-14.9, FR-17.4–17.9, NFR-10, 11, 14, 15 |
| Underlying cause | Several roles share one system, sensitive text goes to an outside provider, and small groups make aggregates easy to trace. |
| Uncertain event | Conversations, practice results or inferred difficulties are exposed to a lecturer, another student or an outsider. |
| Consequences | Lasting harm to students; legal and contractual claims; end of institutional trust. |
| Affected stakeholders | Students, institutions, AI provider, product team |
| Probability | **3 Possible.** There are several independent routes to exposure, but established controls exist for most of them. |
| Impact | **5 Critical.** Disclosure cannot be undone, and many people could be affected at once. |
| Score | **15** 🟠 High |
| Evidence | Judgement; a security review has not been done |
| Proposed owner | Security and Privacy Lead |
| Monitoring indicators | • A role test fails, or a new report has no isolation test<br>• Conversation text appears in logs or analytics<br>• A report covers a very small group |

### R-07 AI usage costs more than customers pay

Income is fixed per month or per licence, but every AI action costs money. Generating a full course or many practice exams costs much more than a question. An institution may pay a fixed price and then have thousands of students using AI in the same exam weeks.

| Field | Assessment |
|---|---|
| Category | Financial sustainability |
| Lifecycle stage | Commercialization |
| Related requirements | FR-18.2–18.4, NFR-09 |
| Underlying cause | Cost is variable and not yet measured, while prices must be agreed in advance. The most engaged users cost the most. |
| Uncertain event | The cost of serving a plan or an institution exceeds the income from it, under a price we cannot change during the contract. |
| Consequences | Losses that grow with success; sudden limits; price increases; a broken institutional contract. |
| Affected stakeholders | Product team, subscribers, institutions |
| Probability | **3 Possible.** Allowances limit individual plans, but the institutional terms are open and actual usage is unknown. |
| Impact | **4 Major.** A loss on every active customer cannot be sustained, and a contract can lock it in. |
| Score | **12** 🟠 High |
| Evidence | Industry reports describe heavy users making flat-price AI plans unprofitable; no data on ours |
| Proposed owner | Finance and Business Lead |
| Monitoring indicators | • Contribution margin per plan is negative (KPI-14)<br>• A small share of users creates most of the cost<br>• Exam-week cost is far above the average week |

### R-08 AI help disappears in exam week

Demand is highest exactly when students can least afford a failure. The allowance may run out two days before an exam, the provider may limit requests, or a model may be withdrawn. An automatic plan that cannot be updated may be worse than none.

| Field | Assessment |
|---|---|
| Category | Service continuity and usage design |
| Lifecycle stage | Operation |
| Related requirements | FR-18.2, 18.5, 18.6, NFR-08 |
| Underlying cause | Exam periods are shared by almost all students, allowances renew on a calendar that ignores them, and the AI depends on outside providers. |
| Uncertain event | Many students lose AI planning or tutoring during an exam period, through used-up allowance or provider failure. |
| Consequences | Outdated plans; anger at paid limits; refunds; failed service commitments to institutions. |
| Affected stakeholders | Students, institutions, support staff |
| Probability | **3 Possible.** The peak is certain, but the size of the allowance and provider capacity are undecided. |
| Impact | **3 Moderate.** An important function is lost for a short time. Deadlines, the last plan and course material can remain available. |
| Score | **9** 🟡 Medium |
| Evidence | Judgement; allowance rules are open |
| Proposed owner | Operations Lead |
| Monitoring indicators | • Many users reach 80% of the allowance before exams<br>• Provider errors or delays rise<br>• Support requests about limits increase |

### R-09 Institutions show interest but do not buy

Lecturers may like the product while nobody has the budget, or the legal team, IT, lecturers' representatives and management each need to agree. Moodle now has its own optional AI tools, so "good enough" may already be installed.

| Field | Assessment |
|---|---|
| Category | Institutional adoption |
| Lifecycle stage | Commercialization |
| Related requirements | FR-17, FR-18.4 |
| Underlying cause | The user, the buyer and the approver are different people. A new supplier lacks references, support capacity and compliance documents. |
| Uncertain event | Trials continue without a contract, or an institution buys fewer licences than the investment needs. |
| Consequences | Effort spent on custom integration without income; delayed partnerships; pressure to accept unsuitable terms. |
| Affected stakeholders | Institutions, lecturers, product team |
| Probability | **4 Likely.** Several groups can each stop a purchase, and no institution has confirmed a need. |
| Impact | **3 Moderate.** One segment is lost or delayed, while individual subscriptions can continue. |
| Score | **12** 🟠 High |
| Evidence | No institution has been interviewed; Moodle's AI tools are documented |
| Proposed owner | Institutional Partnerships Lead |
| Monitoring indicators | • No budget owner is named after the second meeting<br>• Requests for custom features come before any commitment<br>• The institution is already enabling Moodle's AI tools |

### R-10 The extension costs us the official Moodle partnership

The extension solves today's access problem, but the institution may see it as collecting its data without permission. The tool that brings students in could then close the door to official integration. A Moodle page change could also stop it without warning.

| Field | Assessment |
|---|---|
| Category | Integration and partnership |
| Lifecycle stage | Launch, operation |
| Related requirements | FR-15.1, 15.2 |
| Underlying cause | We need institutional data before we have institutional agreement, and the institution controls the platform, rules and timing. |
| Uncertain event | An institution blocks or objects to the extension, or a platform change breaks it, before an official integration is available. |
| Consequences | Students of that institution lose automatic import; outdated plans; a damaged sales discussion. |
| Affected stakeholders | Students, institution IT, lecturers, product team |
| Probability | **3 Possible.** Both objection and breakage are plausible, but the student acts with their own access and an institution may tolerate it. |
| Impact | **3 Moderate.** One import method or one institution is affected; files and manual entry remain. |
| Score | **9** 🟡 Medium |
| Evidence | No institution has been asked; the legal position is unknown |
| Proposed owner | Data and Integrations Lead |
| Monitoring indicators | • IT asks how the extension works, or publishes a rule against it<br>• Import failures rise after a Moodle update<br>• Official integration talks stop |

### R-11 Content owners object to our use of their material

Students will upload lecturer slides, book chapters and past exams. The AI creates summaries and practice exams from them. A student may have the right to read a file, but not to let a commercial product process or reuse it. The notebook also mixes personal and official material.

| Field | Assessment |
|---|---|
| Category | Intellectual property |
| Lifecycle stage | Launch, operation |
| Related requirements | FR-14.6, FR-15.7–15.9, FR-17.1 |
| Underlying cause | Access is easy and rights are unclear, and uploaded files do not show their licence. |
| Uncertain event | A lecturer, institution or publisher demands removal or makes a claim about uploaded or generated material. |
| Consequences | Removal of content that plans depend on; legal cost; conflict with the lecturers we want as partners. |
| Affected stakeholders | Lecturers, publishers, institutions, students |
| Probability | **3 Possible.** Uploads of other people's material are nearly certain. A formal objection is only possible while use stays private. |
| Impact | **3 Moderate.** The notebook or some materials may be limited, but planning does not depend on them. |
| Score | **9** 🟡 Medium |
| Evidence | Not legally assessed for Israel or other markets |
| Proposed owner | Legal and IP Adviser |
| Monitoring indicators | • The same file is uploaded by many users<br>• A removal request arrives<br>• Generated questions closely match a past exam |

### R-12 Lecturers see a homework machine, not a tutor

The assistant knows the student's assignments, materials and deadlines, which also makes it an excellent tool for doing the assignment. If lecturers meet AI-written work, the product may be banned at the institutions it wants to sell to. The promise that conversations are private makes suspicion harder to answer.

| Field | Assessment |
|---|---|
| Category | Academic integrity and reputation |
| Lifecycle stage | Launch, institutional rollout |
| Related requirements | FR-14.1, 14.4, 14.6, 14.9 |
| Underlying cause | The same capability can teach or replace learning, and deadline pressure favours replacing it. |
| Uncertain event | A lecturer, department or institution restricts the product because it is associated with AI-written coursework. |
| Consequences | Lost institutional access; damaged reputation; honest users affected by a ban. |
| Affected stakeholders | Students, lecturers, institutions |
| Probability | **3 Possible.** Some misuse is very likely. An official restriction because of it is possible, since general AI tools raise the same concern. |
| Impact | **4 Major.** A ban would damage the institutional segment and the student brand together. |
| Score | **12** 🟠 High |
| Evidence | Judgement; institutional AI policies differ and were not surveyed |
| Proposed owner | Learning Science Lead |
| Monitoring indicators | • Many requests ask for complete answers to recognized assignments<br>• Use peaks just before deadlines and then stops<br>• A department publishes a rule that names AI tools |

### R-13 Students feel prepared but have learned less

Good explanations and successful practice feel like progress. If the AI does the thinking, or its practice exams are easier than the real ones, confidence grows faster than ability. The product could have active, satisfied users and worse exam results.

| Field | Assessment |
|---|---|
| Category | Educational effectiveness |
| Lifecycle stage | Operation |
| Related requirements | FR-14.4–14.6, FR-16, KPI-16 |
| Underlying cause | Ease of use and user satisfaction reward quick answers, while learning needs effort. Practice exams are not matched to the real exam. |
| Uncertain event | Regular users do no better, or do worse, in exams taken without AI. |
| Consequences | Failed exams despite strong in-app results; a central claim that cannot be supported; lost renewals. |
| Affected stakeholders | Students, independent learners, institutions |
| Probability | **3 Possible.** The effect has been observed in research, and careful tutoring design reduced it. Our design does not exist yet. |
| Impact | **4 Major.** The core promise would be false, and the usual usage metrics would hide it. |
| Score | **12** 🟠 High |
| Evidence | In a randomized study of nearly 1,000 school students, an unguarded AI tutor lowered later exam results by 17% against the control group; a guarded version did not. One school, mathematics only |
| Proposed owner | Learning Science Lead |
| Monitoring indicators | • Practice results rise while results without AI do not (KPI-16)<br>• Users ask for the answer before trying<br>• Real exam results are far below the predicted level |

### R-14 Users try it but do not stay or pay

A free general AI assistant can already explain topics, build a syllabus and write a timetable. Meanwhile, a plan that slips every week can become a reminder of failure, and students stop opening it. Semester breaks add a natural moment to cancel.

| Field | Assessment |
|---|---|
| Category | Market and retention |
| Lifecycle stage | Commercialization |
| Related requirements | FR-13.5, FR-16, FR-18.1–18.3 |
| Underlying cause | The difference from free tools is not yet proven, updating a plan needs constant user effort, and student income is limited. |
| Uncertain event | Users import a semester or create a course, then leave or stay on the free plan. |
| Consequences | Too little income to fund AI and development; weak evidence for institutions. |
| Affected stakeholders | Students, independent learners, product team |
| Probability | **4 Likely.** Strong free alternatives exist and demand is untested. Study tools depend on habits that are hard to build. |
| Impact | **4 Major.** Without paying or returning users, the business cannot continue on individual sales. |
| Score | **16** 🟠 High |
| Evidence | No willingness-to-pay or retention data (A-17, A-18, A-19) |
| Proposed owner | Product Manager |
| Monitoring indicators | • Few users return in the fourth week (KPI-02)<br>• Plans are ignored or rescheduled repeatedly (KPI-09)<br>• Users copy results to a general AI assistant, or cancel after exams (KPI-13) |

### R-15 We build four products before one works

The vision contains a planner, a tutor, a course generator and an institutional analytics platform. Each needs different skills, sales and quality controls. Building them together spreads effort so thin that none becomes reliable enough to trust or pay for.

| Field | Assessment |
|---|---|
| Category | Product strategy and feasibility |
| Lifecycle stage | Design, development |
| Related requirements | All of FR-13–FR-18 |
| Underlying cause | All segments are strategic and share an AI core, so it is tempting to treat them as one product. The order is not decided (PD-02). |
| Uncertain event | Development resources run out while several partly finished products exist and no segment is proven. |
| Consequences | Low quality in the functions where errors are most harmful; no income; no evidence for investors or institutions. |
| Affected stakeholders | Product team, all customer segments |
| Probability | **4 Likely.** Every segment is confirmed and there is no agreed order or stopping rule. |
| Impact | **5 Critical.** It can end the product, and it makes most other risks worse at the same time. |
| Score | **20** 🔴 Critical |
| Evidence | Judgement from the size of the confirmed scope: 6 requirement groups, more than 50 requirements |
| Proposed owner | Product Manager |
| Monitoring indicators | • Work is open in three or more requirement groups at once<br>• Features are completed without usage evidence<br>• Institutional requests change the priorities of the student product |

## 6. Mitigation strategies

**Status labels:** *Proposed*, *Approved*, *Rejected*, *Pending PM decision*. Nothing below is approved, except where a decided PD is named.

### R-01 response: Mitigate

- **Preventive measures:**
  - Let the AI rank, and check each plan for verified near deadlines, high-weight exams and prerequisites that have no planned time.
  - Show the two or three main reasons and let the user change them.
  - Have experienced students and lecturers judge a set of realistic cases before launch, and repeat this after each model change.
  - State when the ranking relies on little personal information.
- **Contingency plan:** Return affected users to the deadline view, keep their manual plan, and correct the failing case type before turning ranking on again.
- **Alternatives and trade-offs:**
  - *Rules rank and AI only explains.* Easier to test, but removes the value of the product; already rejected (PD-05).
  - *The AI ranks with no checks.* Most flexible, but obvious errors reach students.
- **Related decisions:** PD-05 (principle decided), PD-26
- **Decision status:** Pending PM decision

### R-02 response: Mitigate

- **Preventive measures:**
  - Ask the student to confirm a short list of high-impact items: exam dates, major deadlines, weights.
  - Show the source passage and the last update for each item.
  - Show conflicts to the user and never resolve exam dates silently.
  - Measure extraction accuracy on real syllabi before using it in plans.
- **Contingency plan:** Mark the data as unverified, warn every user of the same course, and rebuild their plans after correction.
- **Alternatives and trade-offs:**
  - *Use only structured API data.* More reliable, but loses weights and credits, which personalization needs.
  - *Ask students to enter everything.* Accurate if done, but too much work and likely to reduce adoption.
- **Related decisions:** PD-24
- **Decision status:** Pending PM decision

### R-03 response: Mitigate

- **Preventive measures:**
  - Prefer the course's authorized material; label content that comes from elsewhere.
  - Check that each referenced passage exists and supports the statement, or remove the reference.
  - Solve generated practice questions a second time independently before showing them.
  - Say "I could not find a reliable source" when that is true.
- **Contingency plan:** Withdraw the affected content, tell the users who received it, and limit the topic to verified material.
- **Alternatives and trade-offs:**
  - *Use only lecturer-approved material.* High reliability, but cannot serve independent learners.
  - *Have experts review all content.* Best quality, but too slow and expensive for personalized content.
- **Related decisions:** PD-22, PD-27
- **Decision status:** Pending PM decision

### R-04 response: Mitigate

- **Preventive measures:**
  - Require several separate observations, and show the evidence and the confidence.
  - Show the student first and let them respond or correct it (PD-17).
  - Use neutral wording about a topic ("may need practice with recursion"), never about the person.
  - Compare error rates between groups before any lecturer sees individual insights.
  - Let insights start a conversation, never a grade or sanction.
- **Contingency plan:** Stop individual insights, correct the record for everyone who received it, and review the decisions that were based on it.
- **Alternatives and trade-offs:**
  - *Show difficulties only to the student.* Removes most of the harm, but reduces the value for institutions.
  - *Use verified facts only, such as missing submissions.* Far more reliable, but detects problems later.
- **Related decisions:** PD-17
- **Decision status:** Pending PM decision

### R-05 response: Mitigate

- **Preventive measures:**
  - Keep permission to record and permission to disclose separate, with neither assumed.
  - Show the student exactly what the lecturer would see before anything is shared.
  - Promise in the contract and on screen that conversations and scores are never shared.
  - Test each possible answer to PD-09 with students and lecturers before selling individual insights.
  - Design the institutional offer so that it has value from AI access and aggregates alone.
- **Contingency plan:** Suspend individual sharing, keep aggregates, and tell students plainly what was and was not shared.
- **Alternatives and trade-offs:**
  - *Students choose for each difficulty.* Strongest trust, but incomplete insight; students in need may refuse.
  - *Sharing by default with a right to refuse.* More data, but weaker consent and more suspicion.
  - *Sharing as a condition of the institutional licence.* Most complete, but highest legal and trust risk.
  - *Aggregates only.* Simple and safe, but removes a confirmed capability.
- **Related decisions:** PD-09 (intentionally unresolved), PD-16
- **Decision status:** Pending PM decision

### R-06 response: Mitigate

- **Preventive measures:**
  - Store conversations apart from institutional data, with no technical path to the dashboards.
  - Test every role and report for what it must not show.
  - Suppress results for small groups (PD-18).
  - Treat uploaded files as untrusted: their text must not be able to trigger actions.
  - Set short retention periods and delete on request (PD-15).
  - Commission an independent security test before the first institution.
- **Contingency plan:** Close the route, revoke access, preserve evidence, inform affected people, and follow legal notification duties with professional advice.
- **Alternatives and trade-offs:**
  - *Store no conversations.* Least to lose, but the assistant cannot remember or improve.
  - *Separate installation for each institution.* Strong isolation, but much higher cost.
- **Related decisions:** PD-15, PD-18, PD-19, PD-20
- **Decision status:** Pending PM decision

### R-07 response: Mitigate

- **Preventive measures:**
  - Measure the cost of each AI action in a prototype before setting any price.
  - Put a usage limit in every institutional licence, with agreed terms for overuse.
  - Charge large operations separately or ask for confirmation first (FR-18.5).
  - Model exam weeks, not only averages.
  - Use a cheaper model for simple actions and reuse results where possible.
- **Contingency plan:** Apply contract limits, move large actions to cheaper or delayed processing, and renegotiate at renewal.
- **Alternatives and trade-offs:**
  - *Pure pay-per-use.* Protects the margin, but students avoid using help when they need it.
  - *Institution brings its own AI contract.* Moves the cost away, but only suits large institutions and complicates quality control.
- **Related decisions:** PD-04, PD-11, PD-12, PD-13
- **Decision status:** Pending PM decision

### R-08 response: Mitigate

- **Preventive measures:**
  - Do not let basic replanning use the same allowance as content generation (PD-14).
  - Warn before large actions and before known exam dates.
  - Keep deadlines, the last valid plan and manual editing available without AI.
  - Test a second provider for the planning function.
- **Contingency plan:** Switch to the second provider or a simpler model, put planning ahead of content generation, and give temporary extra allowance.
- **Alternatives and trade-offs:**
  - *Allowance that follows the semester, not the month.* Fits real demand, but makes billing and cost control harder.
  - *Unlimited use in exam weeks.* Popular, but creates the cost problem in R-07.
- **Related decisions:** PD-12, PD-14
- **Decision status:** Pending PM decision

### R-09 response: Mitigate

- **Preventive measures:**
  - Interview budget owners, not only lecturers, about a problem they already pay for.
  - Offer one measurable outcome in one faculty.
  - Agree in advance what a trial must show to become a contract.
  - Prepare security, privacy and support documents early.
  - Build nothing for a single institution without payment.
- **Contingency plan:** Close the trial, continue with individual subscribers, and approach student unions or single departments.
- **Alternatives and trade-offs:**
  - *Make institutions the first customer.* Larger contracts and official data, but the product depends on slow decisions.
  - *Grow through students first, then approach the institution.* Shows demand, but the institution may object to unofficial use (R-10).
- **Related decisions:** PD-02, PD-13
- **Decision status:** Pending PM decision

### R-10 response: Mitigate

- **Preventive measures:**
  - Collect only what the student can already see, after the student starts the import, and never passwords.
  - Publish a plain description of what the extension reads.
  - Decide the rule for institutions that object (PD-25).
  - Offer institutions a clear path from the extension to the official API.
  - Keep one import format for all methods so that a source can be replaced.
- **Contingency plan:** Stop the extension for that institution, give students file and manual import, and offer the institution a direct discussion.
- **Alternatives and trade-offs:**
  - *Official integration only.* Best relationship, but no product until an agreement exists.
  - *Extension only.* Independent, but fragile and weak for institutional sales.
- **Related decisions:** PD-25
- **Decision status:** Pending PM decision

### R-11 response: Mitigate

- **Preventive measures:**
  - Keep uploads private to the user, and never reuse them for others.
  - Let lecturers state what may be processed.
  - Ask the user to confirm their right to upload, and provide a removal process.
  - Limit long quotations; link to the source instead.
  - Get legal advice before launch (PD-22).
- **Contingency plan:** Remove the material and content derived from it, inform the user, and rebuild the study plan with other sources.
- **Alternatives and trade-offs:**
  - *No uploads.* Removes most of the risk, but also much personalization.
  - *License content from publishers.* Clear rights, but expensive and slow.
- **Related decisions:** PD-22, PD-23
- **Decision status:** Pending PM decision

### R-12 response: Mitigate

- **Preventive measures:**
  - Recognize graded assignments, and guide with questions, hints and similar examples instead of a full answer.
  - Let lecturers set the allowed type of help for each assignment (PD-21).
  - Publish a clear integrity policy for students and institutions.
  - Offer students a voluntary record of how they used the assistant.
- **Contingency plan:** Limit help for the affected course, work with the lecturer on rules, and explain what was and was not shared.
- **Alternatives and trade-offs:**
  - *Answer everything.* Most attractive to some students, but closes the institutional market.
  - *Refuse all help with assignments.* Safe for lecturers, but less useful, and students will use another AI.
- **Related decisions:** PD-21
- **Decision status:** Pending PM decision

### R-13 response: Mitigate

- **Preventive measures:**
  - Ask for an attempt first, then give hints, then the full solution.
  - Include regular practice without AI help.
  - Never present a practice score as a prediction of the official grade.
  - Run a controlled comparison before claiming better results.
- **Contingency plan:** Change the default to guided mode, correct public claims, and tell users where results are weak.
- **Alternatives and trade-offs:**
  - *Let users choose direct answers freely.* Pleasant and quick, but encourages dependence.
  - *Make guidance strict for everyone.* Better for learning, but some users will leave for a general AI.
- **Related decisions:** Claims policy; to be discussed
- **Decision status:** Pending PM decision

### R-14 response: Mitigate

- **Preventive measures:**
  - Focus on what a chatbot cannot do easily: live academic data, the real week, and continuous adjustment.
  - When a plan slips, offer a smaller plan instead of a growing backlog.
  - Offer a real paid option to early users before building the full product.
  - Test a semester price or a pause option.
  - Compare directly with a general AI assistant in user tests.
- **Contingency plan:** Stop expanding, interview users who left, and rebuild around the one function they return to, or end the paid offer.
- **Alternatives and trade-offs:**
  - *Put some AI in the free plan.* Shows the value before payment, but adds cost (R-07).
  - *Sell only to institutions.* Avoids consumer churn, but increases dependence on R-09.
- **Related decisions:** PD-02, PD-10, PD-11, PD-26
- **Decision status:** Pending PM decision

### R-15 response: Avoid

- **Preventive measures:**
  - Choose one first segment and one complete journey, for example import, plan, adjust.
  - Set evidence gates: no new segment before return use and willingness to pay are shown.
  - Build the planning core so that all segments can use it later.
  - Keep a visible list of what is deliberately not being built.
- **Contingency plan:** Freeze new work, keep the journey with the strongest evidence, and close or postpone the rest openly.
- **Alternatives and trade-offs:**
  - *Start with institutions.* Income per contract is larger, but needs integration, security and analytics first.
  - *Start with independent learners.* No Moodle or permissions needed, but the strongest free competition.
  - *Develop all in parallel.* Broadest story, but needs a much larger team and budget.
- **Related decisions:** PD-02
- **Decision status:** Pending PM decision

## 7. Residual risk

Estimates if the proposed responses are approved and work.

| ID | Risk | Before | P | I | After | Severity | Reason |
|---|---|---|---|---|---|---|---|
| R-14 | Users try it but do not stay or pay | 16 | 3 | 4 | **12** | 🟠 High | Early tests show sooner what people want. They cannot create demand, so this stays high. |
| R-06 | Private learning information reaches the wrong person | 15 | 2 | 5 | **10** | 🟠 High | Controls reduce probability. The impact of exposure stays critical. |
| R-05 | Students hide from the assistant their lecturers can learn from | 16 | 3 | 3 | **9** | 🟡 Medium | Clear separation helps, but the conflict of interests does not disappear. |
| R-09 | Institutions show interest but do not buy | 12 | 3 | 3 | **9** | 🟡 Medium | Better qualification saves effort, but the decision stays with the institution. |
| R-02 | Plans are built on wrong academic data | 16 | 2 | 4 | **8** | 🟡 Medium | Confirmation catches most critical errors. Late changes by lecturers can still be missed, and the harm would be the same. |
| R-04 | A student is wrongly identified as struggling | 16 | 2 | 4 | **8** | 🟡 Medium | Better evidence and student review make errors rarer. An error that reaches a lecturer would still be serious. |
| R-13 | Students feel prepared but have learned less | 12 | 2 | 4 | **8** | 🟡 Medium | Guided design has helped elsewhere. Our own effect stays uncertain until it is measured. |
| R-15 | We build four products before one works | 20 | 2 | 4 | **8** | 🟡 Medium | A clear order removes most of the cause. Pressure to widen the scope will return. |
| R-01 | The AI prioritizes the wrong work | 12 | 2 | 3 | **6** | 🟡 Medium | Checks stop the clear errors. Differences of judgement remain, but the user can see and change them. |
| R-03 | The AI teaches something false, with a convincing source | 12 | 3 | 2 | **6** | 🟡 Medium | Grounding and checks reduce serious errors. Small ones will remain, and the source lets users check them. |
| R-07 | AI usage costs more than customers pay | 12 | 2 | 3 | **6** | 🟡 Medium | Limits and measurement cap the loss. Provider prices and usage can still change. |
| R-10 | The extension costs us the official Moodle partnership | 9 | 3 | 2 | **6** | 🟡 Medium | Open rules lower the conflict. Platform changes still happen, but import can be replaced. |
| R-11 | Content owners object to our use of their material | 9 | 2 | 3 | **6** | 🟡 Medium | Private use and quick removal limit claims, but user behaviour cannot be fully controlled. |
| R-12 | Lecturers see a homework machine, not a tutor | 12 | 2 | 3 | **6** | 🟡 Medium | Guided help lowers the conflict. Determined users can still misuse any AI tool. |
| R-08 | AI help disappears in exam week | 9 | 2 | 2 | **4** | 🟢 Low | Planning stays available; tutoring may still be limited for a short time. |

### Matrix after mitigation

| Probability ↓ / Impact → | 1 Negligible | 2 Minor | 3 Moderate | 4 Major | 5 Critical |
|---|---|---|---|---|---|
| **5 Very likely** | 🟡 5 | 🟠 10 | 🟠 15 | 🔴 20 | 🔴 25 |
| **4 Likely** | 🟢 4 | 🟡 8 | 🟠 12 | 🟠 16 | 🔴 20 |
| **3 Possible** | 🟢 3 | 🟡 6<br>**R-03<br>R-10** | 🟡 9<br>**R-05<br>R-09** | 🟠 12<br>**R-14** | 🟠 15 |
| **2 Unlikely** | 🟢 2 | 🟢 4<br>**R-08** | 🟡 6<br>**R-01<br>R-07<br>R-11<br>R-12** | 🟡 8<br>**R-02<br>R-04<br>R-13<br>R-15** | 🟠 10<br>**R-06** |
| **1 Very unlikely** | 🟢 1 | 🟢 2 | 🟢 3 | 🟢 4 | 🟡 5 |

## 8. Dependencies between risks

| If this happens | It increases | Because |
|---|---|---|
| R-15 Too many products | R-01, R-03, R-04, R-14 | Less effort is left for quality and evidence |
| R-02 Wrong academic data | R-01 | A good judgement on wrong facts is still wrong |
| R-04 Wrong label | R-05 | One unfair contact can end students' willingness to share |
| R-05 Students hide | R-04, R-09 | Fewer honest signals make inferences worse and insights less valuable |
| R-06 Private data exposed | R-05, R-09 | Trust falls for students and buyers together |
| R-10 Conflict over the extension | R-02, R-09 | Less reliable data and a harder sales discussion |
| R-12 Seen as a homework machine | R-09 | Lecturers oppose the purchase |
| R-13 Weak learning | R-14, R-09 | Users do not renew and institutions see no benefit |

**Responses that work against each other**

| Response | Helps | Can worsen |
|---|---|---|
| Strict usage limits | R-07 | R-08, R-14 |
| AI in the free plan | R-14 | R-07 |
| Letting students refuse sharing | R-05 | R-09 |
| Hints instead of answers | R-12, R-13 | R-14 |
| Growing through the extension | R-14 | R-10 |

**Two chains matter most.** *Trust:* R-04 → R-05 → R-09. *Focus:* R-15 → weaker quality → R-14.

## 9. Open decisions

Full list: PRD addendum §18. These affect the risk responses most.

| Decision | Risks | Position |
|---|---|---|
| **PD-09 Can students refuse to share AI-derived difficulties with lecturers?** | R-05, R-04, R-09 | **Intentionally unresolved.** For the team and the course instructor. The register does not assume an answer |
| PD-02 Order of the segments | R-15, R-14, R-09 | Recommendation: students first |
| PD-05 Design of AI safeguards | R-01 | Principle decided: AI ranks, safeguards validate |
| PD-10 Free plan and AI | R-14, R-07 | Open |
| PD-12, PD-13 Allowance and institutional limits | R-07, R-08 | Measure cost first |
| PD-14 What still works without allowance | R-08 | Recommendation: planning stays available |
| PD-17 Detail and dispute of difficulties | R-04, R-05 | Recommendation: the student sees it first |
| PD-19 Signs of distress in private conversations | R-05, R-06 | Open; needs professional advice |
| PD-21 Learning help or graded work | R-12, R-13 | Recommendation: guided help |
| PD-25 Extension where the institution objects | R-10 | Open |

## 10. Presentation candidates

**Preliminary.** The four risks will be selected after the discussions.

| Candidate | Score | Dimension | Why it is interesting |
|---|---|---|---|
| R-05 Students hide from the assistant | 16 | Trust and ethics | A real conflict between two customers; linked to the open question for the instructor |
| R-15 Four products before one works | 20 | Strategy and project management | Highest score; the solution is the courage to postpone |
| R-07 AI costs more than customers pay | 12 | Finance | Success can increase the loss |
| R-13 Students feel prepared but learn less | 12 | Educational quality | Surprising, with research evidence |

**Backups:** R-02 (plans built on wrong academic data) and R-12 (a homework machine, not a tutor).

## Sources

- H. Bastani and others, [Generative AI without guardrails can harm learning](https://papers.ssrn.com/abstract=4895486), PNAS 2025 (R-13)
- The Open University, [Disproved predictions of at-risk students](https://university.open.ac.uk/scholarship-and-innovation/esteem/sites/www.open.ac.uk.scholarship-and-innovation.esteem/files/resources/Hlosta%2C%20Herodotou%2C%20Gillespie%20and%20Papathoma%2C%20Disproved%20predictions%20of%20at-risk%20students.%20eSTEeM%20final%20report.pdf) (R-04)
- Pearl Cohen, [Israeli privacy regulator issues position paper on valid consent](https://www.pearlcohen.com/israeli-privacy-regulator-issues-position-paper-on-valid-consent/) (R-05)
- Jisc, [Code of practice for learning analytics](https://www.jisc.ac.uk/guides/code-of-practice-for-learning-analytics) (R-05)
- Moodle, [AI subsystem](https://docs.moodle.org/en/AI_subsystem) (R-09) and [Using web services](https://docs.moodle.org/310/en/Using_web_services) (R-10)
- TechSpot, [report on heavy use of flat-price AI subscriptions](https://techspot.com/news/112759-openai-anthropic-cant-afford-have-everyone-use-ai.html), secondary source (R-07)

These sources were read through search summaries. Check the originals before quoting them in the presentation.

## Change log

| Version | Date | Change |
|---|---|---|
| 0.1 | 2026-12-16 | First register, focused on the academic implementation |
| 0.2 | 2026-12-16 | New assessment of the full product. All scores, owners and responses reset. **Risk IDs were reassigned**; use the table below |

| Version 0.1 | Result in 0.2 |
|---|---|
| R-01 AI recommends the wrong thing | Rebuilt as R-01 (judgement) and R-02 (wrong data). The rules-only solution was rejected |
| R-02 AI cost; R-07 Who pays | Rebuilt as R-07 (margin) and R-14 (willingness to pay) |
| R-03 AI provider fails | Merged into R-08 |
| R-04 Moodle blocked | Rebuilt as R-10, around the partnership conflict |
| R-05 Data leak | Rebuilt as R-06 for conversations, roles and small groups |
| R-06 Colleges do not adopt | Rebuilt as R-09 |
| R-08 No return; R-14 Independent learners | Merged into R-14 |
| R-09 Three segments | Rebuilt as R-15, around product strategy |
| R-13 Wrong label | Rebuilt as R-04 |
| R-10 Release date; R-11 Team knowledge; R-15 Course pilot | Removed: specific to the academic delivery |
| R-12 AI defects pass tests | Removed as a separate risk; evaluation is now part of the R-01–R-04 responses |
| — | New: R-03, R-05, R-11, R-12, R-13 |
