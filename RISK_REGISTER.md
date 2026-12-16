# Risk Register: Study Planner

**Course:** Product Delivery and Management · **Version:** 1.0 · **Date:** 2026-12-16
**Status:** complete provisional assessment. The PM approved the mitigation strategies for all 15 risks as **provisional project management decisions**. This is not approval of any legal, privacy, contractual or financial commitment. PD-09 stays open.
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

If the approved responses work as expected, we estimate 0 critical, 2 high (R-06, R-14), 12 medium and 1 low.

## 2. Methodology

**Score = probability × impact**, on a qualitative 5×5 scale.

- **Horizon:** from the start of development of the expanded product to the end of its first two academic years in commercial use. This is an assumption for scoring, not a schedule.
- **Condition:** each risk is scored as if the related function is built and offered.
- **Before mitigation:** scores include the principles already confirmed in the PRD addendum, such as user override and private conversations, but not the measures in §6.
- **Evidence:** scores are expert judgement, not statistics. Each assessment names its evidence. No pilot, market research or user data exists for the expanded product.
- **Owners** are provisional *operating roles* for the future product. They are not assignments of academic team members.
- **Residual scores** are estimates that assume the measures are carried out and work. They are not results.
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

Sorted by score. Select an ID for the full assessment. Owners are operating roles. Every response is **provisionally approved**.

| ID | Risk | Category | P | I | Score | Severity | Responsible role | Strategy | Solution | Residual |
|---|---|---|---|---|---|---|---|---|---|---|
| [R-15](#r-15-we-build-four-products-before-one-works) | We build four products before one works | Product strategy and feasibility | 4 | 5 | **20** | 🔴 Critical | Product Manager | Avoid | Students first; one complete journey; evidence gates | 8 🟡 |
| [R-02](#r-02-plans-are-built-on-wrong-academic-data) | Plans are built on wrong academic data | Data quality | 4 | 4 | **16** | 🟠 High | Data and Integrations Lead | Mitigate | Confirm high-impact dates and weights; show source and age | 8 🟡 |
| [R-04](#r-04-a-student-is-wrongly-identified-as-struggling) | A student is wrongly identified as struggling | AI inference and ethics | 4 | 4 | **16** | 🟠 High | Learning Science Lead | Mitigate | Several observations; student can dispute; lecturers see verified facts first | 6 🟡 |
| [R-05](#r-05-students-hide-difficulties-they-fear-lecturers-will-see) | Students hide difficulties they fear lecturers will see | Trust and consent | 4 | 4 | **16** | 🟠 High | Product Manager | Mitigate | Conversations and scores stay private; lecturers get class-level insights | 9 🟡 |
| [R-14](#r-14-users-try-it-but-do-not-stay-or-pay) | Users try it but do not stay or pay | Market and retention | 4 | 4 | **16** | 🟠 High | Product Manager | Mitigate | Prove the living plan; test payment early; season-based offer | 12 🟠 |
| [R-06](#r-06-private-learning-information-reaches-the-wrong-person) | Private learning information reaches the wrong person | Privacy and security | 3 | 5 | **15** | 🟠 High | Security and Privacy Lead | Mitigate | Separate conversations technically; test each role; keep less | 10 🟠 |
| [R-01](#r-01-the-ai-prioritizes-the-wrong-work) | The AI prioritizes the wrong work | AI reliability: prioritization | 3 | 4 | **12** | 🟠 High | AI Product Lead | Mitigate | Let the AI rank; check its plan against facts; explain and allow override | 6 🟡 |
| [R-07](#r-07-ai-usage-costs-more-than-customers-pay) | AI usage costs more than customers pay | Financial sustainability | 3 | 4 | **12** | 🟠 High | Finance and Business Lead | Mitigate | Allowance and packages; right model for each task; institutional limits | 6 🟡 |
| [R-12](#r-12-lecturers-see-a-homework-machine-not-a-tutor) | Lecturers see a homework machine, not a tutor | Academic integrity and reputation | 3 | 4 | **12** | 🟠 High | Learning Science Lead | Mitigate | Tutor mode for graded work; a limit lecturers can set | 6 🟡 |
| [R-13](#r-13-students-feel-prepared-but-have-learned-less) | Students feel prepared but have learned less | Educational effectiveness | 3 | 4 | **12** | 🟠 High | Learning Science Lead | Mitigate | Hints first; test without AI; measure real learning gain | 8 🟡 |
| [R-03](#r-03-the-ai-teaches-something-false-with-a-convincing-source) | The AI teaches something false, with a convincing source | AI reliability: educational content | 4 | 3 | **12** | 🟠 High | Learning Content Lead | Mitigate | Approved sources; every reference verified; checks match the stakes | 6 🟡 |
| [R-09](#r-09-institutions-show-interest-but-do-not-buy) | Institutions show interest but do not buy | Institutional adoption | 4 | 3 | **12** | 🟠 High | Institutional Partnerships Lead | Mitigate | Find the budget owner; sell AI access and class insights | 9 🟡 |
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
| Responsible role | AI Product Lead (provisional operating role) |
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
| Responsible role | Data and Integrations Lead (provisional operating role) |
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
| Responsible role | Learning Content Lead (provisional operating role) |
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
| Responsible role | Learning Science Lead (provisional operating role) |
| Monitoring indicators | • Students dispute many identified difficulties<br>• Flags are more common in one group, for example second-language students<br>• Lecturers act on a flag without talking to the student |

### R-05 Students hide difficulties they fear lecturers will see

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
| Responsible role | Product Manager (provisional operating role) |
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
| Responsible role | Security and Privacy Lead (provisional operating role) |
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
| Responsible role | Finance and Business Lead (provisional operating role) |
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
| Responsible role | Operations Lead (provisional operating role) |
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
| Responsible role | Institutional Partnerships Lead (provisional operating role) |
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
| Responsible role | Data and Integrations Lead (provisional operating role) |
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
| Responsible role | Legal and IP Adviser (provisional operating role) |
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
| Responsible role | Learning Science Lead (provisional operating role) |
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
| Responsible role | Learning Science Lead (provisional operating role) |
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
| Responsible role | Product Manager (provisional operating role) |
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
| Responsible role | Product Manager (provisional operating role) |
| Monitoring indicators | • Work is open in three or more requirement groups at once<br>• Features are completed without usage evidence<br>• Institutional requests change the priorities of the student product |

## 6. Mitigation strategies

**Status labels**

- **PM-confirmed:** the PM decided this response specifically (R-02, R-04, R-05, R-15).
- **Approved, delegated:** the PM approved the recommended strategy and delegated its details.
- Both are provisional. *Needs validation* lists what no internal decision can settle.

### Conflicts between responses, and how they were resolved

| Conflict | Decision | Reason |
|---|---|---|
| Checking sources (R-03) costs more AI usage (R-07) | Check depth follows the stakes | Errors in assessments do more harm than errors in casual conversation |
| Usage limits (R-07) can stop help in exam weeks (R-08) | Basic replanning does not use the content allowance | An outdated plan harms the student, and replanning should be a small cost; to be confirmed by measurement |
| Hints first (R-12, R-13) may annoy users (R-14) | Guided help for graded work, full solutions for ungraded practice | Protects learning without refusing help |
| Growth through the extension (R-14) may harm partnerships (R-10) | Pause the extension where the institution objects | A partnership is worth more than one import method |
| Free AI attracts users (R-14) but costs money (R-07) | Not decided; a small, capped trial may be tested first (PD-10) | It is a financial commitment without data |

### R-01 response: Mitigate

**Decision:** AI ranks. Safeguards check the plan for verified near deadlines, high-weight exams and prerequisites with no planned time, and flag the gap. The user decides.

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
- **Needs validation:** Judgement of realistic cases by students and lecturers.
- **Decision status:** Approved, delegated (provisional)

### R-02 response: Mitigate

**Decision:** A short confirmation step for exam dates, major deadlines and weights. Show source and update time, highlight conflicts, and do not ask again about unchanged data.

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
- **Needs validation:** Extraction accuracy on real syllabi from several departments.
- **Decision status:** PM-confirmed (provisional)

### R-03 response: Mitigate

**Decision:** Ground answers in approved sources and verify every reference. Check depth depends on the stakes: assessments, answer keys and cited facts get the full check, casual conversation a lighter one.

- **Preventive measures:**
  - Prefer the course's authorized material; label content that comes from elsewhere.
  - Check that each referenced passage exists and supports the statement, or remove the reference.
  - Solve generated practice questions a second time independently before showing them.
  - Say "I could not find a reliable source" when that is true, instead of guessing.
- **Contingency plan:** Withdraw the affected content, tell the users who received it, and limit the topic to verified material.
- **Alternatives and trade-offs:**
  - *Use only lecturer-approved material.* High reliability, but cannot serve independent learners.
  - *Have experts review all content.* Best quality, but too slow and expensive for personalized content.
- **Related decisions:** PD-22, PD-27
- **Needs validation:** Error rate measured by subject experts, in each supported language.
- **Decision status:** Approved, delegated (provisional)

### R-04 response: Mitigate

**Decision:** Several observations before any finding, a confidence indicator, and a right to review and dispute. Lecturers first see only verified academic facts and safe aggregates. Individual AI insights wait until accuracy, fairness and disclosure rules are validated.

- **Preventive measures:**
  - Require several separate observations, and show the evidence and the confidence.
  - Show the student first and let them respond or correct it (PD-17).
  - Use neutral wording about a topic ("may need practice with recursion"), never about the person.
  - Compare error rates between groups before any lecturer sees individual insights.
  - Let insights start a conversation, never a grade or sanction.
- **Contingency plan:** Stop individual insights, correct the record for everyone who received it, and review the decisions that were based on it.
- **Alternatives and trade-offs:**
  - *Show difficulties only to the student, permanently.* Removes most harm, but gives up early support by lecturers.
  - *Give lecturers individual AI insights from the start.* Earlier help, but unproven accuracy and fairness; rejected for the first version.
- **Related decisions:** PD-17
- **Needs validation:** Accuracy and fairness study; disclosure rules (PD-09).
- **Decision status:** PM-confirmed (provisional)

### R-05 response: Mitigate

**Decision:** Institutional value rests on AI access and aggregated class insights. Conversations and practice scores stay private. Four permissions stay separate: record, process, aggregate, disclose.

- **Preventive measures:**
  - Keep four permissions separate: record, process, aggregate and disclose. One never implies another.
  - Show the student what stays private and what contributes to class results.
  - State in the contract and on screen that conversations and practice scores are never shared.
  - Suppress small groups and limit filters that could single out a student (PD-18).
  - Delay publication of class results so that they cannot be linked to one student's recent practice.
  - Interview students and lecturers about each possible answer to PD-09.
- **Contingency plan:** Suspend individual sharing, keep aggregates, and tell students plainly what was and was not shared.
- **Alternatives and trade-offs:**
  - *Aggregates and AI access only, permanently.* Simplest and safest, but gives up the intended individual insights.
  - *Student chooses for each difficulty.* Strong trust, but incomplete insight. Depends on PD-09.
  - *Shared by default with a right to refuse.* More data, but weaker consent. Depends on PD-09.
  - *Sharing as a licence condition.* Most complete, but the highest legal and trust risk. Depends on PD-09.
- **Related decisions:** PD-09 (intentionally unresolved), PD-16
- **Needs validation:** PD-09, with the team and course instructor; legal advice on consent; student interviews.
- **Decision status:** PM-confirmed (provisional)

### R-06 response: Mitigate

**Decision:** Conversations are stored with no technical path to institutional views. Every role is tested for what it must not see. Small groups are suppressed. An independent security test comes before the first institution.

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
- **Needs validation:** Independent security test; legal advice on duties and retention (PD-15).
- **Decision status:** Approved, delegated (provisional)

### R-07 response: Mitigate

**Decision:** Renewable allowance plus usage packages, a suitable model for each task, and a usage limit in every institutional licence. No price is set until cost per action is measured.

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
- **Needs validation:** Measured cost per action; willingness to pay; contract terms (PD-04, PD-11–PD-13). **No financial commitment is approved.**
- **Decision status:** Approved, delegated (provisional)

### R-08 response: Mitigate

**Decision:** Basic replanning does not use the content allowance. Warn before exam weeks. Without AI, deadlines, the last valid plan and manual editing still work.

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
- **Needs validation:** Provider limits under peak load.
- **Decision status:** Approved, delegated (provisional)

### R-09 response: Mitigate

**Decision:** Hold institutional talks in parallel, with no custom development without payment. Lead with AI access and aggregated insights. Agree in advance what turns a trial into a contract.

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
- **Needs validation:** Interviews with budget owners.
- **Decision status:** Approved, delegated (provisional)

### R-10 response: Mitigate

**Decision:** The student starts every import, and only data the student can see is read. If an institution objects, the extension is paused there and file or manual import is offered (PD-25).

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
- **Needs validation:** The institution's policy and legal position.
- **Decision status:** Approved, delegated (provisional)

### R-11 response: Mitigate

**Decision:** Uploads are private to the user and never reused for others. Lecturers state what may be processed. A removal process exists at launch.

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
- **Needs validation:** Intellectual-property advice (PD-22).
- **Decision status:** Approved, delegated (provisional)

### R-12 response: Mitigate

**Decision:** Guided help for graded work: questions, hints and similar examples. Full answers are allowed for ungraded practice. Lecturers can set a stricter limit.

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
- **Needs validation:** Review against institutions' AI policies.
- **Decision status:** Approved, delegated (provisional)

### R-13 response: Mitigate

**Decision:** Attempt first, then hints, then the solution. Regular practice without AI. No public claim of better results before a controlled comparison.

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
- **Needs validation:** A controlled comparison with our own users.
- **Decision status:** Approved, delegated (provisional)

### R-14 response: Mitigate

**Decision:** Focus on what a general AI assistant cannot easily do: live academic data, the real week and continuous adjustment. Offer a smaller plan when one slips. Test payment before building more.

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
- **Needs validation:** Retention and willingness to pay.
- **Decision status:** Approved, delegated (provisional)

### R-15 response: Avoid

**Decision:** Start with academic students and one journey: import, plan, adapt. Expand only on demonstrated demand, retention, technical readiness and willingness to pay. Institutional talks may run in parallel.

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
- **Needs validation:** Evidence for each gate.
- **Decision status:** PM-confirmed (provisional)

## 7. Residual risk

Estimates if the approved responses are carried out and work.

| ID | Risk | Before | P | I | After | Severity | Why probability changes | Why impact changes |
|---|---|---|---|---|---|---|---|---|
| R-14 | Users try it but do not stay or pay | 16 | 3 | 4 | **12** | 🟠 High | 4 → 3: early tests remove features nobody wants. | Stays 4: without paying or returning users the business still fails. |
| R-06 | Private learning information reaches the wrong person | 15 | 2 | 5 | **10** | 🟠 High | 3 → 2: the main routes to exposure are closed and tested. | Stays 5: exposure cannot be undone. |
| R-05 | Students hide difficulties they fear lecturers will see | 16 | 3 | 3 | **9** | 🟡 Medium | 4 → 3: students can see what stays private, but PD-09 is open and trust must be earned. | 4 → 3: if students still hold back, the institutional offer keeps its value. |
| R-09 | Institutions show interest but do not buy | 12 | 3 | 3 | **9** | 🟡 Medium | 4 → 3: meeting the budget owner early removes weak leads. | Stays 3: the segment is still lost if no institution buys. |
| R-02 | Plans are built on wrong academic data | 16 | 2 | 4 | **8** | 🟡 Medium | 4 → 2: the values that matter most are checked by the person who can verify them. | Stays 4: a wrong exam date that slips through does the same harm. |
| R-13 | Students feel prepared but have learned less | 12 | 2 | 4 | **8** | 🟡 Medium | 3 → 2: the same design idea avoided the harm in published research. | Stays 4: if learning is weak, the core promise still fails. |
| R-15 | We build four products before one works | 20 | 2 | 4 | **8** | 🟡 Medium | 4 → 2: the order and the gates are now decided. | 5 → 4: one focused product survives a delay better than four unfinished ones. |
| R-01 | The AI prioritizes the wrong work | 12 | 2 | 3 | **6** | 🟡 Medium | 3 → 2: checks catch the clear mistakes before the student sees them. | 4 → 3: reasons and override let the student correct a poor plan early. |
| R-03 | The AI teaches something false, with a convincing source | 12 | 3 | 2 | **6** | 🟡 Medium | 4 → 3: serious errors become rarer, but small ones will still occur over many answers. | 3 → 2: a working source lets the learner find and correct most errors. |
| R-04 | A student is wrongly identified as struggling | 16 | 2 | 3 | **6** | 🟡 Medium | 4 → 2: more evidence and student review remove many false findings. | 4 → 3: in the first version an error reaches the student, not a lecturer. **Score again before individual AI insights are introduced.** |
| R-07 | AI usage costs more than customers pay | 12 | 2 | 3 | **6** | 🟡 Medium | 3 → 2: limits and packages tie usage to income. | 4 → 3: a contract limit caps the loss on any one customer. |
| R-10 | The extension costs us the official Moodle partnership | 9 | 3 | 2 | **6** | 🟡 Medium | Stays 3: platform changes and institutional decisions are outside our control. | 3 → 2: import can be replaced by another method. |
| R-11 | Content owners object to our use of their material | 9 | 2 | 3 | **6** | 🟡 Medium | 3 → 2: private use gives owners less reason to object. | Stays 3: a valid claim could still limit the notebook. |
| R-12 | Lecturers see a homework machine, not a tutor | 12 | 2 | 3 | **6** | 🟡 Medium | 3 → 2: the default supports learning, so a ban is harder to justify. | 4 → 3: a lecturer can restrict one assignment instead of banning the product. |
| R-08 | AI help disappears in exam week | 9 | 2 | 2 | **4** | 🟢 Low | 3 → 2: planning is protected and a second provider is tested. | 3 → 2: what can still fail is tutoring, for a short time. |

### Matrix after mitigation

| Probability ↓ / Impact → | 1 Negligible | 2 Minor | 3 Moderate | 4 Major | 5 Critical |
|---|---|---|---|---|---|
| **5 Very likely** | 🟡 5 | 🟠 10 | 🟠 15 | 🔴 20 | 🔴 25 |
| **4 Likely** | 🟢 4 | 🟡 8 | 🟠 12 | 🟠 16 | 🔴 20 |
| **3 Possible** | 🟢 3 | 🟡 6<br>**R-03<br>R-10** | 🟡 9<br>**R-05<br>R-09** | 🟠 12<br>**R-14** | 🟠 15 |
| **2 Unlikely** | 🟢 2 | 🟢 4<br>**R-08** | 🟡 6<br>**R-01<br>R-04<br>R-07<br>R-11<br>R-12** | 🟡 8<br>**R-02<br>R-13<br>R-15** | 🟠 10<br>**R-06** |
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

**PD-09 is intentionally unresolved:** *Can students refuse to share AI-derived learning analytics or identified difficulties with their lecturers?* It is for the academic team and the course instructor. No score or response here assumes an answer.

### Decided provisionally

| Decision | Outcome | Risks |
|---|---|---|
| PD-02 Segment order | Academic students first; expansion through evidence gates | R-15 |
| PD-14 Without allowance | Basic replanning stays available | R-08 |
| PD-17 Dispute of findings | The student reviews first and can dispute. The level of detail shared stays with PD-09 | R-04 |
| PD-21 Graded work | Guided help by default; lecturers can be stricter | R-12 |
| PD-24 Conflicting data | Show the conflict; the student confirms high-impact items | R-02 |
| PD-25 Objecting institution | Pause the extension there | R-10 |
| PD-26 Automatic changes | Small changes inside AI-planned blocks apply with undo; larger ones are proposed. Manual blocks are never moved | R-01, R-14 |

### Needs external validation or a later commitment

| Topic | Who can settle it | Risks |
|---|---|---|
| Lawful basis, consent, retention, minors (PD-09, PD-15, PD-16, PD-20) | Legal and privacy advisers, institutions | R-05, R-06 |
| Minimum group size (PD-18) | Privacy adviser, after a re-identification test | R-05, R-06 |
| Budget, prices, allowance and contract limits (PD-04, PD-10–PD-13) | PM, after cost is measured | R-07, R-14 |
| Rights to process course material (PD-22) | Legal and IP adviser | R-11 |
| Signs of distress in private chats (PD-19) | Student-support professionals | R-05, R-06 |
| Accuracy and fairness of identified difficulties | Independent evaluation | R-04 |

## 10. Presentation candidates

The PM selected **three** risks for the detailed presentation. All 15 appear in its matrix and appendix.

| Risk | Score | Why it was selected | Key management decision |
|---|---|---|---|
| **R-03** AI teaches something false | 12 → 6 | Easy to understand, and central to an AI learning product | How much checking is enough, given its cost |
| **R-05** Students hide difficulties | 16 → 9 | A real conflict between two customers; not a purely technical problem | Build institutional value on class insights, not on individual exposure |
| **R-07** AI costs more than customers pay | 12 → 6 | Success itself can cause the loss | Tie usage to income before setting a price |

Together they cover quality, trust and money, and they affect each other: more checking raises cost, and stronger privacy limits what can be sold.

**Backups:** R-15 (four products before one works) and R-02 (wrong academic data).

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
| 1.0 | 2026-12-16 | Mitigations approved as provisional decisions. Conflicts between responses resolved. Residual impact of R-04 lowered from 4 to 3, because lecturers do not receive individual AI insights in the first version. Reasons added for every score change |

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
