# PRD Addendum: Product Vision Expansion

**Product:** Study Planner · **Course:** Product Delivery and Management
**Version:** 2.1 · **Date:** 2026-12-16
**Status:** product direction confirmed by the PM. Not scheduled, and not approved for implementation.
**Extends:** `KPIS & PRD.docx` (PRD v1.1) and `01_FRD.xlsx` (baseline v3), both unchanged
**Risks:** [`RISK_REGISTER.md`](RISK_REGISTER.md)

## Contents

1. [How to read this document](#1-how-to-read-this-document)
2. [Product vision and problem](#2-product-vision-and-problem)
3. [Audiences and value propositions](#3-audiences-and-value-propositions)
4. [Stakeholders](#4-stakeholders)
5. [Business model](#5-business-model)
6. [User journeys](#6-user-journeys)
7. [Functional requirements](#7-functional-requirements)
8. [Non-functional requirements](#8-non-functional-requirements)
9. [Data sources and information quality](#9-data-sources-and-information-quality)
10. [AI responsibilities and limitations](#10-ai-responsibilities-and-limitations)
11. [Personalization](#11-personalization)
12. [Institutions and lecturers](#12-institutions-and-lecturers)
13. [Privacy](#13-privacy)
14. [Scope boundaries](#14-scope-boundaries)
15. [Success metrics](#15-success-metrics)
16. [Dependencies and capabilities](#16-dependencies-and-capabilities)
17. [Assumptions](#17-assumptions)
18. [Decision log and open questions](#18-decision-log-and-open-questions)
19. [Traceability](#19-traceability)

---

## 1. How to read this document

The submitted PRD, FRD, acceptance matrix, backlog, Gantt, roadmap and resource plan are not changed by this addendum. It describes the intended commercial product, not extra work for the academic schedule.

| Label | Meaning |
|---|---|
| **Implemented** | Works in `study-planner-app/` and has a passing acceptance test |
| **Confirmed** | Product direction set by the PM. Wording may be refined; no date or implementation commitment |
| **Proposed** | Suggested here to make the direction workable. Needs approval |
| **Undecided** | Depends on an open decision (PD-xx, §18) |
| **Future** | A possible later opportunity, not part of the confirmed direction |

**Implemented today:** simulated accounts with data isolation (FR-01.1–01.4), courses, sections and JSON import (FR-02.1–02.3), assignments and completion (FR-03.1–03.3), a dashboard ordered by deadline (FR-04.1–04.2) and usage events (FR-05.1). **The product contains no AI today.** Baseline items planned but not built (FR-03.4, 03.5, 04.3, 04.4, 05.2) stay as the FRD defines them.

## 2. Product vision and problem

**Vision.** Study Planner is an AI-powered adaptive learning and academic planning platform. It helps each person understand what to study, when, and how, which subjects need more attention, and how to reach their own learning goals.

**Problem.**

- **Students** see deadlines in several places, but not which work matters most for them or when it fits into their week. Deadline lists ignore assessment weight, personal difficulty, jobs and other commitments.
- **Independent learners** have a goal but no syllabus, structure, feedback or pace.
- **Institutions and lecturers** often learn that students are struggling only after a failed assignment or exam.

The PRD's guiding principle still applies (§10): measure how well the product helps people manage their studies, not how much time they spend in it.

## 3. Audiences and value propositions

| | Academic students | Independent learners | Educational institutions |
|---|---|---|---|
| **Main need** | Know what to do next, and pass what matters | Turn a goal into an achievable course | Support students earlier; offer useful, governed AI |
| **Value** | Priorities and a weekly plan built from academic data, personal proficiency and real availability | A personal syllabus, materials, practice and schedule that adapt | AI access for all licensed students, plus insight into common difficulties |
| **Users** | The student | The learner | Lecturers, administrators and students |
| **Payer** | The student or the institution | The learner | The institution |
| **Main alternatives** | Moodle, calendars, general AI assistants | General AI assistants, online course platforms | The LMS they have, including Moodle's own AI tools |

The three segments are strategic. They will not be served at the same time: academic students come first (PD-02).

**What must make the product different from a general AI assistant:** it combines real academic data, the learner's history and the learner's actual week, and it keeps the plan up to date. Generating text is not enough of a difference.

## 4. Stakeholders

| Stakeholder | Interest | Possible conflict |
|---|---|---|
| Students | Better results, less overload, privacy | May not want lecturers to see their difficulties |
| Independent learners | Progress at an affordable price | Depend fully on AI-generated content |
| Lecturers | Teach better, help early, protect their material | Extra work; duty to act on alerts; concern about AI-written assignments |
| Institution management | Student success, reputation, cost control | Wants measurable insight that students may see as surveillance |
| Institution IT, privacy and legal teams | Security, lawful data use | Can refuse integration or delay a contract |
| Content owners (lecturers, institutions, publishers) | Control over their material | May object to AI processing |
| AI providers | Usage revenue | Control price, limits and model changes |
| Product team | A useful and sustainable product | Three segments compete for the same capacity |

## 5. Business model

Freemium, individual subscriptions, usage packages and institutional licences.

| Offer | Confirmed | Undecided |
|---|---|---|
| **Free plan** | Basic functionality, with limits such as number of courses and content per course | The limits; whether any AI is included (PD-10) |
| **Individual subscription** | AI features, monthly, with a renewable usage allowance | Price (PD-11); allowance size and how usage is measured (PD-12) |
| **Usage packages** | Users can buy extra allowance | Price, expiry, rollover, limits on expensive operations (PD-12) |
| **Institutional licence** | Students of the institution receive access, including AI. Not assumed to be unlimited | Pricing unit, limits, who pays for overuse (PD-13) |

### Implications

| Topic | Implication |
|---|---|
| **Variable cost, fixed income** | Every AI action costs money, while subscriptions and licences bring a fixed amount. Contribution per user = income − (AI usage × unit cost) − payment, hosting and support costs |
| **Usage peaks together** | Students of one institution have exams in the same weeks. Average usage will understate the peak cost and load |
| **The value is mostly in the paid part** | If the free plan has no AI, a free independent learner gets little, because that segment's core value is AI-generated. PD-10 therefore matters more for this segment than for students |
| **Allowance and planning compete** | If automatic rescheduling uses the allowance, a user who runs out may be left with an outdated plan (PD-14) |
| **Study seasons** | Students may cancel between semesters. Monthly income will not be steady |
| **Institutions need more than software** | Contracts usually bring security reviews, support, onboarding, service levels and reporting. These costs do not exist for individual users |
| **Two payers for one person** | A student may already pay when the institution buys a licence. Account, refund and data ownership rules are needed (PD-16) |

No price, allowance, market size, revenue or partnership is assumed in this document.

## 6. User journeys

**A. Student: from import to a weekly plan.** The student imports courses, or an official integration brings them in. The product shows what it found, what it extracted or estimated, and what is missing; the student corrects it. The student enters work shifts, lectures and other commitments, and may add personal goals. The AI proposes priorities with reasons and creates a weekly schedule. The student moves one block by hand and types "keep Thursday evening free". The manual changes are kept in later versions.

**B. Student: an assignment becomes overdue.** The dashboard shows it clearly and asks whether late submission is still possible. If yes, the AI includes the remaining work in the revised plan. If no, it is not scheduled as a submission task, although the student may still choose to study the topic. If the student does not know, the product says so and suggests checking with the lecturer.

**C. Student: learning with the assistant.** The student asks for help with a topic. The assistant explains it and links to the course material it used. It offers an optional short practice exam. Repeated mistakes suggest a gap, which the assistant presents as a possibility, not a fact. It asks whether it may record the difficulty to improve future help. Sharing that difficulty with anyone else is a separate question (PD-09).

**D. Independent learner.** The learner writes: "I want to learn backend development within three months. I have six hours a week and basic programming knowledge." The AI asks about the goal, level and scope, and says so if the goal does not fit the time. It proposes a syllabus, lessons, exercises, assessments and a weekly schedule. The learner edits them. The path adapts to progress and availability.

**E. Lecturer.** The lecturer opens a course and sees the topics that many students find hard, and submission trends from official data. Where permission rules allow, the lecturer sees that a student has not submitted an assignment or has an identified difficulty, and contacts the student to understand why. The lecturer cannot see private AI conversations or practice scores.

## 7. Functional requirements

Identifiers from version 1.0 are kept. New parents start at FR-13 because FRD v2 used FR-01–FR-12 with other meanings. Acceptance tests will be assigned when a requirement is approved for implementation.

### FR-13 AI prioritization and adaptive planning

| ID | Requirement | Status |
|---|---|---|
| FR-13.1 | The AI evaluates and recommends learning priorities from academic, personal, preference and scheduling information (§11). It is not limited to explaining a rule-based ranking | Confirmed |
| FR-13.2 | The AI generates a personalized weekly learning schedule | Confirmed |
| FR-13.3 | Answer "What should I study right now?" with an action that fits the time available, and the reason | Confirmed |
| FR-13.4 | Users define weekly availability: work shifts, lectures, commitments, unavailable periods and study periods. They can correct time and difficulty estimates | Confirmed |
| FR-13.5 | Reconsider the schedule when tasks stay unfinished or priorities change. Small changes apply with undo; larger ones are proposed (PD-26) | Confirmed |
| FR-13.6 | Show progress against the plan. Completion is never shown as submission (PRD §7) | Confirmed |
| FR-13.7 | Optional personal goals: desired grades, preferred courses, courses needing attention, prerequisites for future courses, personal objectives | Confirmed |
| FR-13.8 | Users can override any recommendation and edit the schedule by hand. The AI respects unavailable periods and manual decisions | Confirmed |
| FR-13.9 | Users can change the schedule with natural-language instructions | Confirmed |
| FR-13.10 | Overdue assignments: show clearly, let the student state whether late submission is possible, and replan only if it is | Confirmed |
| FR-13.11 | Validate every AI plan against facts and constraints before showing it, for example free time, verified deadlines and manual blocks | Confirmed in principle; design open (PD-05) |

### FR-14 Personalized AI learning assistant

| ID | Requirement | Status |
|---|---|---|
| FR-14.1 | Contextual help based on the user's own courses, tasks and plan | Confirmed |
| FR-14.2 | Give relevant source references for educational content; separate facts from estimates; say when information is missing | Confirmed |
| FR-14.3 | Ask for confirmation before changing data outside the schedule | Proposed |
| FR-14.4 | Explanations, additional learning material and interactive educational conversations | Confirmed |
| FR-14.5 | Optional diagnostic assessments. The product is usable without them | Confirmed |
| FR-14.6 | AI-generated practice exams and personalized exercises, for personal learning and not for official grading | Confirmed |
| FR-14.7 | Identify possible strengths, knowledge gaps and difficulties, and recommend how to improve. Show them as inferences, not facts | Confirmed |
| FR-14.8 | Tell the student when a possible learning difficulty is identified | Confirmed |
| FR-14.9 | Ask for explicit permission before recording a difficulty found in a private conversation. This is not permission to disclose it | Confirmed |
| FR-14.10 | Let the student review and dispute an identified difficulty; require several observations and show a confidence indicator | Confirmed (PD-17) |

### FR-15 Academic data and content

| ID | Requirement | Status |
|---|---|---|
| FR-15.1 | Import through the browser extension where official integration is not available | Confirmed |
| FR-15.2 | Official, authorized Moodle API integration by agreement with the institution. Strategic objective | Confirmed |
| FR-15.3 | Structured file import and manual entry. FR-02.1 and FR-02.3 are implemented for courses, sections and assignments | Confirmed; partly implemented |
| FR-15.4 | Extract academic details from syllabi: credits, hours, assessments, weights and dates | Confirmed |
| FR-15.5 | Label each item as structured, extracted, inferred or user-provided, with its source and date | Confirmed |
| FR-15.6 | Handle missing, outdated, contradictory and wrongly extracted information (§9) | Confirmed (PD-24) |
| FR-15.10 | Short confirmation step for high-impact imported items: exam dates, major deadlines, weights. Unchanged data is not confirmed again | Confirmed (PD-24) |
| FR-15.7 | Users upload documents, presentations, notes and summaries | Confirmed |
| FR-15.8 | Personal digital notebook that keeps student material separate from official lecturer material | **Proposed design**, needs refinement (PD-23) |
| FR-15.9 | Use external educational sources, with references | Confirmed; source policy open (PD-22) |

### FR-16 Independent learning

| ID | Requirement | Status |
|---|---|---|
| FR-16.1 | Register without an institution and define goal, level, available time and target date | Confirmed |
| FR-16.2 | Generate a personalized syllabus and structured learning path | Confirmed |
| FR-16.3 | Generate exercises and assignments, marked as AI-generated | Confirmed |
| FR-16.4 | Track progress towards the goal | Confirmed |
| FR-16.5 | Ask guiding questions about objectives, knowledge, proficiency, time, preferences and scope | Confirmed |
| FR-16.6 | Generate lessons, topics and educational materials | Confirmed |
| FR-16.7 | Generate diagnostic and progress assessments | Confirmed |
| FR-16.8 | Adapt the path and weekly schedule to progress, performance and availability, using the mechanisms of FR-13 | Confirmed |
| FR-16.9 | Say when a goal is not realistic in the available time, and offer a smaller scope or a later date | Proposed |

### FR-17 Institutions and lecturers

| ID | Requirement | Status |
|---|---|---|
| FR-17.1 | Lecturers provide or mark authorized course material, without duplicating work done in Moodle | Confirmed |
| FR-17.2 | Course and institutional management capabilities | Confirmed; details to be defined |
| FR-17.3 | Analysis of combined workload across courses | Future |
| FR-17.4 | Class-level analytics: common difficulties, topics needing explanation, aggregated performance, common gaps, submission trends | Confirmed as a **core institutional capability**; minimum group size open (PD-18) |
| FR-17.5 | Individual insights for lecturers: subject-specific difficulties, relevant performance indicators and opportunities for support, under a transparency, authorization and privacy framework | **Later stage.** Only after accuracy, fairness and disclosure requirements are validated; **sharing rule undecided (PD-09)** |
| FR-17.6 | Institution accounts, roles, permissions and licences | Confirmed |
| FR-17.7 | Show missing submissions from verified academic data only, never from self-reported completion | Confirmed; available in the first lecturer version |
| FR-17.8 | Private AI conversations never appear in lecturer or institution views | Confirmed |
| FR-17.9 | Individual practice scores are not automatically shown to lecturers | Confirmed |

### FR-18 Plans and usage (new)

| ID | Requirement | Status |
|---|---|---|
| FR-18.1 | Free plan with limits on courses and content | Confirmed; limits open (PD-10) |
| FR-18.2 | Monthly subscription with a renewable AI allowance | Confirmed; details open (PD-11, PD-12) |
| FR-18.3 | Additional usage packages | Confirmed; details open (PD-12) |
| FR-18.4 | Access through an institutional licence | Confirmed; limits open (PD-13) |
| FR-18.5 | Show the remaining allowance and the cost of large actions before they run | Proposed |
| FR-18.6 | Keep deadlines, the last plan and manual editing available when the allowance is used up | Confirmed (PD-14) |

## 8. Non-functional requirements

NFR-01–NFR-06 remain. No thresholds are set here because none have been measured.

| ID | Category | Requirement | Status |
|---|---|---|---|
| NFR-07 | Explainability | Each recommendation shows its main reasons and the information used | Confirmed |
| NFR-08 | Graceful degradation | If AI is unavailable or returns an invalid plan, the user still has deadlines, the last valid plan and manual editing | Proposed |
| NFR-09 | Cost control | AI usage and cost are measured per action, user and institution, with limits | Proposed |
| NFR-10 | Data minimisation | Send the AI provider only what an action needs, under terms that forbid training on it | Proposed |
| NFR-11 | Roles and tenant isolation | Student, lecturer and institution data are separated and tested | Confirmed |
| NFR-12 | AI quality | Evaluation sets for planning, extraction, content and difficulty detection, run before each model or prompt change | Proposed |
| NFR-13 | Source traceability | Each reference opens the passage it supports; broken or unsupported references are not shown | Proposed |
| NFR-14 | Confidentiality of conversations | Conversations are technically separated from analytics, not only hidden on screen | Proposed |
| NFR-15 | Permission records | Permissions to record, process, aggregate and disclose are stored separately, dated and can be reviewed | Separation confirmed; mechanism proposed |
| NFR-16 | Language | AI quality is checked in each supported language. The languages are undecided (PD-27) | Proposed |

## 9. Data sources and information quality

**Four information types**

| Type | Example | Treatment |
|---|---|---|
| **Structured** | Deadline from an authorized API | Most reliable, but can be outdated |
| **Extracted** | Exam weight read from a syllabus | Show the source passage; confirm important values |
| **Inferred** | Estimated study time | Label as an estimate; the user can change it |
| **User-provided** | "Late submission is allowed" | Use, and show who entered it |

**What each source can be expected to provide.** These are expectations to verify with each institution, not confirmed capabilities.

| Information | Official API | Extension | File | Syllabus extraction | Manual |
|---|---|---|---|---|---|
| Courses, assignments, deadlines | Expected | Expected; works today through exported JSON | Implemented | Partial | Implemented |
| Quizzes and availability windows | Expected | To verify | Needs a new schema | Rare | Yes |
| Exam dates | Often held in another system | To verify | Needs a new schema | Partial | Yes |
| Credits, hours, assessment weights | Often held in another system | To verify | Needs a new schema | Main source | Yes |
| Course materials | Expected, subject to rights | Subject to authorization | Upload | — | Upload |
| Submission status | Expected | To verify | Needs a new schema | — | Self-reported only |

**Quality rules (proposed)**

- Missing: say what is missing and how it affects the plan. Never fill a gap silently.
- Outdated: show when each source was last updated.
- Contradictory: show both values and ask the user. Do not choose silently for exam dates, deadlines or weights.
- Wrongly extracted: let the user correct the value; a correction is not overwritten by the next import. The MVP import already works this way.

## 10. AI responsibilities and limitations

| The AI does | The AI does not |
|---|---|
| Weigh competing information and recommend priorities | Change verified facts such as a deadline |
| Build and revise the schedule | Override unavailable periods or manual decisions |
| Explain, teach, and create practice material | Give official grades or academic decisions |
| Suggest possible gaps and strengths | Diagnose a learning disability or present an inference as fact |
| Say when it is uncertain or lacks data | Contact a lecturer or share information by itself |

**How AI judgement and safeguards work together (principle, not architecture).** Rules answer questions that have a correct answer: is this time free, is this deadline real, did the user lock this block? The AI answers questions of judgement: is a low-credit prerequisite worth more attention this week than a heavy assignment? Rules may reject or flag an AI plan, but they do not replace its ranking. The user has the final word. This keeps the value of AI prioritization while limiting harmful mistakes.

**Academic integrity.** Explaining a topic and writing a graded assignment for the student are different things. For graded work the assistant guides with questions, hints and similar examples; for ungraded practice it may give full solutions. A lecturer can set a stricter limit (PD-21).

## 11. Personalization

All personal parameters are optional. The product must work without them and state when a plan is less personal as a result.

| Group | Parameters |
|---|---|
| **Academic** | Deadlines, quiz and exam dates, credits, hours, assessment weights, number of assignments and exams, course workload, prerequisites |
| **Learning** | Proficiency, knowledge gaps, strengths and weaknesses, diagnostic and practice results, pace, previous performance, estimated completion time |
| **Preferences** | Desired grades, preferred courses, courses needing attention, prerequisites for future courses, personal objectives |
| **Scheduling** | Available time, commitments, weekly workload, time before deadlines, unfinished tasks |

**Example.** A two-credit course is a prerequisite for next year. The student marks this, so the AI may rank it above a four-credit course with an earlier but low-weight assignment, and explains why.

**Completion, submission and availability are three separate facts:** the work is finished; the work was handed in; handing in is still possible. The product stores and shows them separately.

## 12. Institutions and lecturers

Six categories of information must stay separate in the product:

| Category | Origin | Student | Lecturer | Institution |
|---|---|---|---|---|
| Official academic records | LMS or institution | Yes | Own courses, by existing permission | By existing permission |
| Personal practice results | AI assessments | Yes | Not automatically | No |
| Private AI conversations | Assistant | Yes | **Never** | **Never** |
| AI-inferred difficulties | AI | Yes, and informed | **Undecided (PD-09)** | **Undecided (PD-09)** |
| Student-authorized information | Student's choice | Yes | Within the permission given | Within the permission given |
| Aggregated analytics | Combined data | — | Yes, above a minimum group size | Yes, above a minimum group size |

**Sequence for lecturers (confirmed).** The first version shows verified academic facts, such as missing submissions, and aggregated class insights. Individual AI-derived insights come later, only after validation. The institutional offer must be valuable through AI access and aggregated insights alone.

**Aggregates can also identify.** Small groups, narrow filters and fresh results can point to one student. Small groups are suppressed, filters are limited, and results are not published immediately (PD-18).

**A hidden link to consider.** A shared difficulty can reveal what is meant to stay private. If a lecturer sees "difficulty with recursion" the day after a practice exam, the practice result is effectively disclosed. The sharing rule must cover what can be deduced, not only what is displayed (PD-09).

## 13. Privacy

- **Purpose.** Information collected to help a student learn is not automatically available to evaluate that student.
- **Four separate permissions.** Permission to *record* information, to *process* it, to include it in an *aggregate*, and to *disclose* it about an individual are different. One never implies another (FR-14.9, NFR-15).
- **Consent may not be enough by itself.** In February 2026 Israel's Privacy Protection Authority published a position on consent that asks for active steps to ensure free and informed consent where there is a power gap between the parties ([Pearl Cohen summary](https://www.pearlcohen.com/israeli-privacy-regulator-issues-position-paper-on-valid-consent/)). A student and an institution may be such a case. Amendment 13 to the Privacy Protection Law has been in force since August 2025 ([Library of Congress](https://www.loc.gov/item/global-legal-monitor/2025-11-17/israel-amendment-to-privacy-protection-law-goes-into-effect/)). Qualified legal advice is needed; this document is not legal advice.
- **An example from practice.** The UK [Jisc code of practice](https://www.jisc.ac.uk/guides/code-of-practice-for-learning-analytics) says students will normally be asked for consent to personal interventions based on learning analytics, with exceptions that must be stated and justified.
- **Data leaving the product.** AI providers process student content. Provider terms, location and retention must be reviewed first.

**Open product and privacy question (PD-09).** *Can students refuse to share AI-derived learning analytics or identified learning difficulties with their lecturers?* This is intentionally unresolved. The team will discuss it with the course instructor. Until then, no requirement in this document assumes consent or refusal.

## 14. Scope boundaries

| Boundary | Status |
|---|---|
| AI practice assessments are not official grading | Confirmed |
| Private conversations are never available to lecturers or institutions | Confirmed |
| The product does not replace Moodle or run official quizzes | Proposed |
| It does not collect live quiz or exam questions | Proposed |
| It does not store users' Moodle passwords | Proposed |
| It does not diagnose learning disabilities or medical conditions | Proposed |

## 15. Success metrics

KPI-01–KPI-07 remain. Targets will be set after a baseline is measured.

| ID | KPI | Measurement | Answers |
|---|---|---|---|
| KPI-08 | Recommendation acceptance | Recommendations followed ÷ shown, with override reasons | Is the prioritization useful? |
| KPI-09 | Plan adherence | Planned blocks completed ÷ planned | Is the plan realistic? |
| KPI-10 | AI cost per active user | AI cost ÷ weekly active users, by plan | Can we afford usage? |
| KPI-11 | Learning-path progress | Learners reaching the first milestone ÷ paths started | Does independent learning work? |
| KPI-12 | Institutional discovery | Structured interviews completed | Is there institutional demand? |
| KPI-13 | Paid conversion and renewal | Free to paid, and renewals after a semester break | Will people pay, and stay? |
| KPI-14 | Contribution margin | Income − variable cost, by plan and institution | Is each segment sustainable? |
| KPI-15 | Extraction accuracy | Values corrected by users or reviewers ÷ values extracted | Can the plan trust its data? |
| KPI-16 | Learning gain | Change between comparable assessments taken **without** AI help | Does the product improve learning? |
| KPI-17 | Difficulty accuracy | Identified difficulties confirmed ÷ reviewed | Are the inferences fair? |

KPI-16 is measured without AI help because results achieved with AI help can hide weak learning (risk R-13).

## 16. Dependencies and capabilities

| Dependency | Needed for | State |
|---|---|---|
| Institution's authorization for Moodle access. An administrator must enable web services ([Moodle docs](https://docs.moodle.org/310/en/Using_web_services)) | FR-15.2, FR-17 | No agreement exists |
| Browser extension, defined outside the baseline (A-06) | FR-15.1 | JSON schema v1 covers courses, sections and assignments only |
| AI provider | FR-13, FR-14, FR-16 | Not selected |
| Real accounts, roles and payment processing | FR-17, FR-18 | Not available; sign-in is simulated (DEC-23) |
| Rights to process course material | FR-15.7, FR-15.9, FR-17.1 | Policy needed |

**Capabilities the product will need:** AI evaluation, learning science, privacy and intellectual-property advice, security, integrations, institutional sales and support. This is a description of skills, not a change to the academic resource plan.

**Technical feasibility**

| Area | Assessment |
|---|---|
| Availability, overdue handling, validation rules | High: ordinary software |
| Prioritization, natural-language editing, explanations | Medium: possible today, but quality must be proven |
| Syllabus extraction | Medium: formats vary between lecturers |
| Reliable difficulty detection | Low to medium: little data per student and no ground truth |
| Official integration across many institutions | Low at first: each institution has its own setup and approval |

## 17. Assumptions

| ID | Assumption | How to test |
|---|---|---|
| A-17 | Students value a recommended priority, not only a list | Compare with a deadline list in user tests |
| A-18 | Students will enter and maintain their availability | Observe over several weeks |
| A-19 | Independent learners prefer a structured product to a general AI assistant | Interviews and a paid offer test |
| A-20 | Institutions have a student-success problem they would pay to solve | Interviews with budget owners |
| A-21 | The extension can collect more than schema v1 | Technical check |
| A-22 | Syllabi are available and detailed enough to extract weights and dates | Test on syllabi from several departments |
| A-23 | Income per user can cover AI usage at an acceptable price | Measure usage in a prototype |
| A-24 | Students will use the assistant openly even when their institution pays for it | Interviews that describe each sharing option |
| A-25 | Lecturers have the time and will to act on insights | Lecturer interviews |

## 18. Decision log and open questions

### Decided

| ID | Decision | Date |
|---|---|---|
| PD-01 | The expanded vision and three customer segments are the product direction. No change to the academic schedule or baseline | 2026-12-16 |
| PD-05 | The AI actively evaluates and recommends priorities. **The earlier recommendation that rules rank and AI only explains was rejected.** Safeguards validate the result; their design is open | 2026-12-16 |
| PD-07 | Several ingestion methods are supported. Official integration is a strategic objective that reduces dependence on the extension | 2026-12-16 |

### Decided provisionally

The PM confirmed PD-02 and the FR-17 sequence, and delegated the other operational questions as provisional project management decisions on 2026-12-16. They can change when evidence is available. They are not legal, privacy, contractual or financial commitments.

| ID | Decision | Basis |
|---|---|---|
| PD-02 | Academic students first, with academic data import, intelligent planning and adaptive rescheduling. Expansion depends on demonstrated demand, retention, technical readiness and willingness to pay. Institutional discussions may run in parallel | PM-confirmed |
| PD-14 | Basic replanning does not use the content allowance. Deadlines, the last valid plan and manual editing always work | Delegated |
| PD-17 | The student sees a finding first and can dispute it. Several observations and a confidence indicator are required. What may be shared, and in what detail, stays with PD-09 | PM-confirmed |
| PD-21 | Guided help for graded work; full solutions for ungraded practice; lecturers can set a stricter limit | Delegated |
| PD-24 | Show conflicts; the student confirms high-impact items. Unchanged data is not confirmed again | PM-confirmed |
| PD-25 | Pause the extension at an institution that objects, and offer file or manual import | Delegated |
| PD-26 | Small changes inside AI-planned blocks apply with undo; larger changes are proposed. Manual blocks and unavailable periods are never moved | Delegated |

PD-06, which recommended aggregates only for institutions, is **replaced**: individual insights are intended (FR-17.5), and the sharing rule moves to PD-09.

### Intentionally unresolved

| ID | Question | Who decides |
|---|---|---|
| **PD-09** | **Can students refuse to share AI-derived learning analytics or identified difficulties with their lecturers?** | Project team with the course instructor |

### Open

| ID | Question | Why it matters |
|---|---|---|
| PD-03 | How will the product be piloted with real users? | Evidence for every later decision |
| PD-04 | Which AI provider and what budget? | R-07, R-08 |
| PD-08 | Reminder channel: in-app, e-mail or push? | Retention; the baseline asks for e-mail, which simulated sign-in cannot support |
| PD-10 | Free plan limits, and is any AI included? | R-14, above all for independent learners |
| PD-11 | Subscription price | R-07, R-14 |
| PD-12 | How is usage measured? Allowance size, package price, expiry, rollover, expensive operations | R-07, R-08 |
| PD-13 | Institutional limits: per student or shared pool? Who pays for overuse? | R-07 |
| PD-15 | How long are conversations, practice results and difficulties kept? What happens when a licence or degree ends? | R-06 |
| PD-16 | Who owns the account and data when a person has both personal and institutional access? | R-05, R-06 |
| PD-18 | Minimum group size for class analytics | R-06 |
| PD-19 | What should the assistant do if a student mentions distress or danger in a private conversation? | Conflicts with complete confidentiality |
| PD-20 | Minimum age, and the rule for minors | Independent registration is open to anyone |
| PD-22 | Which materials and external sources may be processed, and who confirms the rights? | R-11 |
| PD-23 | Notebook design: separation, sharing and export | FR-15.8 |
| PD-27 | Which languages are supported first? | R-03 |

## 19. Traceability

| Requirement | PRD v1.1 / FRD baseline | KPIs | Main risks |
|---|---|---|---|
| FR-13 | FR-03, FR-04; details FR-04.5; builds on FR-04.2, FR-04.4, FR-03.5 | KPI-02, 04, 08, 09 | R-01, R-02, R-14 |
| FR-14 | New; PRD §8 listed AI recommendations as outside the MVP | KPI-03, 16, 17 | R-03, R-04, R-12, R-13 |
| FR-15 | FR-02; builds on FR-02.1, FR-02.3; relates to FR-03.6 | KPI-15 | R-02, R-10, R-11 |
| FR-16 | New audience, not in PRD §3 | KPI-11, 13 | R-03, R-14 |
| FR-17 | FR-07; FR-07.1; PRD §3 secondary stakeholders | KPI-05, 12, 17 | R-04, R-05, R-06, R-09 |
| FR-18 | New; PRD v1.1 has no business model | KPI-10, 13, 14 | R-07, R-08, R-14 |

### Change log

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-16 | First addendum |
| 2.0 | 2026-12-16 | Rebuilt on the PM's full product vision: business model (FR-18), AI-led prioritization, adaptive scheduling, learning assistant, data quality model, independent learning, lecturer insights, privacy categories, PD-09–PD-27. Stage plan and delivery-capacity analysis removed |
| 2.1 | 2026-12-16 | Provisional decisions PD-02, PD-14, PD-17, PD-21, PD-24, PD-25 and PD-26. Confirmation step (FR-15.10), sequence for lecturer insights, four permissions. PD-09 unchanged and open |
