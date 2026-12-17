# Product Requirements Document v4: Study Planner

**Product:** Study Planner · **Course:** Product Delivery and Management · **Version:** 4.0 · **Date:** 2026-12-17
**Status:** planning baseline v4, draft for PM approval at gate G-01
**Consolidates:** PRD v1.1, PRD addendum v2.1 and the PM scope correction of 2026-12-17. Those files are unchanged.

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

| Area | Scope item | Requirements |
|---|---|---|
| Core platform | User registration and authentication | FR-01.1, FR-01.2, FR-01.3 |
| Core platform | Persistent accounts and data storage | FR-01.4, NFR-05 |
| Core platform | Course management | FR-02.1, FR-02.2 |
| Core platform | Assignment management | FR-03.1, FR-03.2, FR-03.3, FR-03.4 |
| Core platform | Dashboard and progress tracking | FR-04.1, FR-04.3, FR-04.4, FR-13.6 |
| Core platform | Notifications and reminders | FR-03.5 |
| Core platform | Existing core MVP functionality | FR-02.3, FR-04.2, FR-05.1, FR-05.2 |
| Academic integration | Moodle integration through authorized APIs | FR-15.2, FR-03.6 |
| Academic integration | Browser extension where permitted | FR-15.1 |
| Academic integration | Structured academic data imports | FR-15.3, FR-02.3 |
| Academic integration | Manual data entry | FR-15.3 |
| Academic integration | Academic data validation | FR-15.5, FR-15.6, FR-15.10 |
| Academic integration | Syllabus extraction and processing | FR-15.4 |
| Academic integration | Assignment, examination and quiz information | FR-15.11 |
| AI-powered planning | Intelligent task prioritization | FR-13.1, FR-13.3 |
| AI-powered planning | Personalized weekly scheduling | FR-13.2 |
| AI-powered planning | User-defined availability | FR-13.4 |
| AI-powered planning | Adaptive rescheduling | FR-13.5 |
| AI-powered planning | Natural-language schedule modifications | FR-13.9 |
| AI-powered planning | Personal academic preferences and goals | FR-13.7 |
| AI-powered planning | Overdue assignment management | FR-13.10 |
| AI-powered planning | Explainable recommendations and manual overrides | NFR-07, FR-13.8, FR-13.11 |
| Personalized learning | Contextual AI assistant | FR-14.1, FR-14.3, FR-14.4 |
| Personalized learning | Optional diagnostic assessments | FR-14.5 |
| Personalized learning | AI-generated practice examinations | FR-14.6 |
| Personalized learning | Personalized exercises and explanations | FR-14.4, FR-14.6 |
| Personalized learning | Learning difficulty identification | FR-14.7, FR-14.8, FR-14.9, FR-14.10 |
| Personalized learning | Strength and weakness analysis | FR-14.7 |
| Personalized learning | Source verification and citations | FR-14.2, FR-15.9, NFR-13 |
| Personalized learning | Personal digital notebook and document uploads | FR-15.7, FR-15.8 |
| Independent learners | AI-assisted course creation | FR-16.1, FR-16.2 |
| Independent learners | Guided learning objective discovery | FR-16.5, FR-16.9 |
| Independent learners | Personalized syllabus generation | FR-16.2 |
| Independent learners | Structured learning paths | FR-16.2, FR-16.4 |
| Independent learners | Generated lessons and exercises | FR-16.3, FR-16.6 |
| Independent learners | Adaptive learning schedules | FR-16.8 |
| Independent learners | Progress assessments | FR-16.7 |
| Institutional capabilities | Institutional licensing | FR-17.6, FR-18.4 |
| Institutional capabilities | Institutional management | FR-17.2 |
| Institutional capabilities | Official Moodle integration | FR-15.2 |
| Institutional capabilities | Lecturer interfaces | FR-17.1, FR-17.7 |
| Institutional capabilities | Aggregated classroom analytics | FR-17.4 |
| Institutional capabilities | Common learning difficulties | FR-17.4 |
| Institutional capabilities | Teaching effectiveness insights | FR-17.10 |
| Institutional capabilities | Individual academic information within permissions | FR-17.11, FR-17.9 |
| Institutional capabilities | Individual AI-derived insights (conditional) | FR-17.5 |
| Commercial capabilities | Limited free plan | FR-18.1 |
| Commercial capabilities | Monthly AI subscriptions | FR-18.2 |
| Commercial capabilities | Renewable usage allowances | FR-18.2, FR-18.6 |
| Commercial capabilities | Additional usage packages | FR-18.3 |
| Commercial capabilities | Institutional AI allowances | FR-18.7 |
| Commercial capabilities | Usage monitoring | FR-18.5, FR-18.9 |
| Commercial capabilities | Cost management | FR-18.9, NFR-09 |
| Commercial capabilities | Subscription and payment management | FR-18.8 |
| Security, privacy and quality | Role-based access control | NFR-11, FR-17.6 |
| Security, privacy and quality | Student information protection | NFR-03, NFR-04, NFR-10, NFR-20, FR-01.5 |
| Security, privacy and quality | Private AI conversations | FR-17.8, NFR-14 |
| Security, privacy and quality | Data disclosure controls | FR-17.12, NFR-15 |
| Security, privacy and quality | AI quality evaluation | NFR-12, NFR-16, FR-05.3 |
| Security, privacy and quality | Academic integrity safeguards | FR-14.11 |
| Security, privacy and quality | Educational content reliability | FR-14.12, NFR-13 |
| Security, privacy and quality | Relevant risk mitigation capabilities | NFR-01, NFR-02, NFR-06, NFR-08, NFR-17, NFR-18, NFR-19 |

### Boundaries

- Practice assessments are not official grading.
- Private conversations are never available to lecturers or institutions.
- The product does not replace Moodle, run official quizzes, or collect live exam questions.
- It does not store Moodle passwords.
- It does not diagnose learning disabilities or medical conditions.

## 5. Functional requirements

Acceptance criteria and tests are in `01_FRD_v4.xlsx` and `02_Acceptance_Matrix_v4.xlsx`.

### FR-01 User accounts

| ID | Requirement | Class | Priority | Milestone | Decisions |
|---|---|---|---|---|---|
| FR-01.1 | **Registration.** Create a real account with a verified e-mail address. The privacy notice is accepted first; the minimum-age rule applies. Replaces simulated registration (DEC-23). | Confirmed | Must | EM-02 | PD-20 |
| FR-01.2 | **Sign-in and sign-out.** Sign in with real credentials through a maintained authentication component, and sign out. Protected pages need a valid server-side session. | Confirmed | Must | EM-02 | - |
| FR-01.3 | **Access recovery.** Send a one-time recovery link to the verified address. It works once, expires, and ends other sessions. | Confirmed | Must | EM-02 | - |
| FR-01.4 | **Account isolation.** Each user sees and changes only their own data unless a role and a permission allow more. | Confirmed | Must | EM-02 | - |
| FR-01.5 | **Account settings, data export and deletion.** Users change account settings, export their data, and delete the account with its personal data. | Proposed | Should | EM-02 | PD-15, PD-16 |

### FR-02 Course management

| ID | Requirement | Class | Priority | Milestone | Decisions |
|---|---|---|---|---|---|
| FR-02.1 | **Manual course management.** Create, edit and delete courses. Deleting a course with assignments needs confirmation. | Confirmed | Must | EM-03 | - |
| FR-02.2 | **Course sections.** Create, rename and delete sections. Each assignment belongs to at most one section. | Confirmed | Must | EM-03 | - |
| FR-02.3 | **JSON course import.** Import courses, sections and assignments from JSON. Re-import creates no duplicates and keeps the user's edits. An invalid file changes nothing. | Confirmed | Must | EM-03 | - |

### FR-03 Assignments and reminders

| ID | Requirement | Class | Priority | Milestone | Decisions |
|---|---|---|---|---|---|
| FR-03.1 | **Create assignment.** Create an assignment with title and course, and an optional deadline and section. | Confirmed | Must | EM-03 | - |
| FR-03.2 | **Edit and delete assignment.** Edit the details and deadline, and delete an assignment. | Confirmed | Must | EM-03 | - |
| FR-03.3 | **Completion status.** Mark an assignment complete or reopen it. Completion is never treated as submission. | Confirmed | Must | EM-03 | - |
| FR-03.4 | **Submission record.** Record that an assignment was submitted, with its date, and show whether it was on time. Self-reported and verified records are labelled differently. | Confirmed | Must | EM-03 | - |
| FR-03.5 | **Notifications and reminders.** Notify users about deadlines, overdue work, plan changes and low allowance. Each type can be switched off. | Confirmed | Must | EM-03 | PD-08 |
| FR-03.6 | **Moodle submission verification.** Verify submission status through the authorized Moodle API. | Confirmed | Must | EM-08 | - |

### FR-04 Dashboard and progress

| ID | Requirement | Class | Priority | Milestone | Decisions |
|---|---|---|---|---|---|
| FR-04.1 | **Study dashboard.** Show all open assignments with course, section and deadline in one place, with a clear empty state. | Confirmed | Must | EM-03 | - |
| FR-04.2 | **Deadline ordering.** Deadline view: overdue, upcoming by date, undated, then completed. It stays available next to the AI ranking and is the fallback when AI is not. | Confirmed | Must | EM-03 | - |
| FR-04.3 | **Filtering.** Filter the dashboard by course and status. | Confirmed | Should | EM-03 | - |
| FR-04.4 | **Completion summary.** Show completed and total assignments, including an empty list. | Confirmed | Must | EM-03 | - |
| FR-04.5 | **AI recommendations.** Replaced by FR-13.1-FR-13.3. The ID is kept for traceability only. | Out of scope | Won't | Not in the MVP | - |

### FR-05 Product analytics

| ID | Requirement | Class | Priority | Milestone | Decisions |
|---|---|---|---|---|---|
| FR-05.1 | **Usage event logging.** Record pseudonymous, content-free events for registration, activation, meaningful actions and sessions. | Confirmed | Must | EM-03 | - |
| FR-05.2 | **KPI report.** Team-only report of registrations, activation, return, meaningful actions and session time. | Confirmed | Must | EM-07 | - |
| FR-05.3 | **Expanded KPI measurement.** Measure recommendation acceptance, plan adherence, AI cost, path progress, conversion, extraction and difficulty accuracy, and learning gain. | Proposed | Should | EM-07 | - |

### FR-06 Academic progress (grades)

| ID | Requirement | Class | Priority | Milestone | Decisions |
|---|---|---|---|---|---|
| FR-06.1 | **Academic progress (grades).** Record grades and compare results across semesters. | Future opportunity | Won't | Not in the MVP | - |

### FR-07 Partnership record

| ID | Requirement | Class | Priority | Milestone | Decisions |
|---|---|---|---|---|---|
| FR-07.1 | **Partnership record.** Keep a record of institutional partnerships. A team activity, not a system function; institutional administration is FR-17.2 and FR-17.6. | Out of scope | Won't | Not in the MVP | - |

### FR-13 AI prioritization and adaptive planning

| ID | Requirement | Class | Priority | Milestone | Decisions |
|---|---|---|---|---|---|
| FR-13.1 | **AI priority recommendation.** The AI ranks open work from academic, personal, preference and scheduling information. It is not limited to explaining a rule-based order. | Confirmed | Must | EM-04 | PD-04, PD-05 |
| FR-13.2 | **Weekly schedule generation.** The AI creates a personal weekly learning schedule. | Confirmed | Must | EM-04 | - |
| FR-13.3 | **"What should I study right now?".** Return one action that fits the time available, with the reason. | Confirmed | Must | EM-04 | - |
| FR-13.4 | **Availability and estimates.** Users define shifts, lectures, commitments, unavailable periods and study periods, and correct time and difficulty estimates. | Confirmed | Must | EM-04 | - |
| FR-13.5 | **Adaptive rescheduling.** Reconsider the schedule when tasks stay unfinished or priorities change. Small changes apply with undo; larger ones are proposed. | Confirmed | Must | EM-04 | - |
| FR-13.6 | **Progress against the plan.** Show planned and completed study. Completion is never shown as submission. | Confirmed | Must | EM-04 | - |
| FR-13.7 | **Personal goals.** Optional goals: desired grades, preferred courses, courses needing attention, prerequisites and personal objectives. | Confirmed | Must | EM-04 | - |
| FR-13.8 | **Manual override.** Users override any recommendation and edit the schedule by hand. The AI never moves manual blocks or uses unavailable periods. | Confirmed | Must | EM-04 | - |
| FR-13.9 | **Natural-language schedule changes.** Users change the schedule with a written instruction and see the result before larger changes apply. | Confirmed | Must | EM-04 | - |
| FR-13.10 | **Overdue assignments.** Show overdue work clearly, ask whether late submission is possible, and replan only if it is. | Confirmed | Must | EM-04 | - |
| FR-13.11 | **Plan validation.** Check every AI plan against free time, verified deadlines and manual blocks before it is shown. | Confirmed | Must | EM-04 | PD-05 |

### FR-14 Personalized AI learning assistant

| ID | Requirement | Class | Priority | Milestone | Decisions |
|---|---|---|---|---|---|
| FR-14.1 | **Contextual assistant.** Help based on the user's own courses, tasks and plan. | Confirmed | Must | EM-05 | PD-04 |
| FR-14.2 | **Sources, facts and estimates.** Give relevant references, separate facts from estimates, and say when information is missing. | Confirmed | Must | EM-05 | PD-22 |
| FR-14.3 | **Confirm data changes.** Ask for confirmation before changing data outside the schedule. | Proposed | Should | EM-05 | - |
| FR-14.4 | **Explanations and conversations.** Explain topics, provide additional material and hold interactive educational conversations. | Confirmed | Must | EM-05 | - |
| FR-14.5 | **Optional diagnostic assessments.** Offer diagnostics. The product stays usable without them. | Confirmed | Must | EM-05 | - |
| FR-14.6 | **Practice exams and exercises.** Generate practice exams and personal exercises for learning, never for official grading. | Confirmed | Must | EM-05 | - |
| FR-14.7 | **Strengths, gaps and difficulties.** Identify possible strengths, gaps and difficulties with advice, shown as inferences and not facts. | Confirmed | Must | EM-05 | - |
| FR-14.8 | **Tell the student.** Tell the student when a possible difficulty is identified. | Confirmed | Must | EM-05 | - |
| FR-14.9 | **Permission to record.** Ask explicitly before recording a difficulty found in a private conversation. This is not permission to disclose it. | Confirmed | Must | EM-05 | - |
| FR-14.10 | **Review and dispute.** The student reviews and disputes a finding. Several observations and a confidence indicator are required. | Confirmed | Must | EM-05 | - |
| FR-14.11 | **Academic integrity mode.** Recognize graded work and guide with questions, hints and similar examples instead of a full answer. Lecturers can set a stricter limit. | Confirmed | Must | EM-05 | PD-21 |
| FR-14.12 | **Report and withdraw content.** Users report wrong AI content. The team withdraws it and informs the users who received it. | Confirmed | Must | EM-05 | - |

### FR-15 Academic data and content

| ID | Requirement | Class | Priority | Milestone | Decisions |
|---|---|---|---|---|---|
| FR-15.1 | **Browser extension import.** Student-started import through the browser extension where the institution permits it. Never reads passwords. Can be paused per institution. | Confirmed | Must | EM-03 | PD-25 |
| FR-15.2 | **Official Moodle integration.** Synchronize courses, assignments, quizzes, deadlines and submissions through authorized Moodle APIs. | Confirmed | Must | EM-08 | - |
| FR-15.3 | **Structured import and manual entry.** File import and manual entry for all supported academic items. | Confirmed | Must | EM-03 | - |
| FR-15.4 | **Syllabus extraction.** Extract credits, hours, assessments, weights and dates from syllabi, with the source passage. | Confirmed | Must | EM-03 | PD-27 |
| FR-15.5 | **Source labels.** Label each item as structured, extracted, inferred or user-provided, with its source and date. | Confirmed | Must | EM-03 | - |
| FR-15.6 | **Data problems.** Show missing, outdated, contradictory and wrongly extracted information. Never fill a gap or settle a conflict silently. | Confirmed | Must | EM-03 | PD-24 |
| FR-15.7 | **Document uploads.** Upload documents, presentations, notes and summaries. Uploads stay private to the user. | Confirmed | Must | EM-03 | PD-22 |
| FR-15.8 | **Personal digital notebook.** A notebook that keeps student material separate from official lecturer material. The detailed design is open. | Confirmed | Must | EM-05 | PD-22, PD-23 |
| FR-15.9 | **External sources.** Use external educational sources, with references and a source policy. | Confirmed | Must | EM-05 | PD-22 |
| FR-15.10 | **High-impact confirmation.** Short confirmation of exam dates, major deadlines and weights. Unchanged data is not confirmed again. | Confirmed | Must | EM-03 | PD-24 |
| FR-15.11 | **Exams and quizzes.** Store exams and quizzes as academic items with date, availability window, weight and source, next to assignments. | Confirmed | Must | EM-03 | - |

### FR-16 Independent learning

| ID | Requirement | Class | Priority | Milestone | Decisions |
|---|---|---|---|---|---|
| FR-16.1 | **Register without an institution.** Register independently and define goal, level, available time and target date. | Confirmed | Must | EM-06 | PD-20 |
| FR-16.2 | **Personal syllabus and path.** Generate a personal syllabus and a structured learning path. | Confirmed | Must | EM-06 | - |
| FR-16.3 | **Generated exercises.** Generate exercises and assignments, marked as AI-generated. | Confirmed | Must | EM-06 | - |
| FR-16.4 | **Goal progress.** Track progress towards the goal. | Confirmed | Must | EM-06 | - |
| FR-16.5 | **Guided goal discovery.** Ask guiding questions about objectives, knowledge, proficiency, time, preferences and scope. | Confirmed | Must | EM-06 | - |
| FR-16.6 | **Generated lessons.** Generate lessons, topics and educational material. | Confirmed | Must | EM-06 | - |
| FR-16.7 | **Progress assessments.** Generate diagnostic and progress assessments. | Confirmed | Must | EM-06 | - |
| FR-16.8 | **Adaptive path.** Adapt the path and weekly schedule to progress, performance and availability with the FR-13 mechanisms. | Confirmed | Must | EM-06 | - |
| FR-16.9 | **Unrealistic goals.** Say when a goal does not fit the available time, and offer a smaller scope or a later date. | Proposed | Should | EM-06 | - |

### FR-17 Institutions and lecturers

| ID | Requirement | Class | Priority | Milestone | Decisions |
|---|---|---|---|---|---|
| FR-17.1 | **Authorized course material.** Lecturers provide or mark authorized material without repeating work done in Moodle. | Confirmed | Must | EM-08 | PD-22 |
| FR-17.2 | **Course and institution management.** Manage courses, members and settings of an institution. | Confirmed | Must | EM-08 | - |
| FR-17.3 | **Combined workload analysis.** Analyse workload across courses for an institution. | Future opportunity | Won't | Not in the MVP | - |
| FR-17.4 | **Class analytics.** Class-level common difficulties, topics needing explanation, aggregated performance, gaps and submission trends. Small groups are suppressed. | Confirmed | Must | EM-09 | PD-18 |
| FR-17.5 | **Individual AI-derived insights.** Show a lecturer individual AI-derived difficulties and support opportunities. Built only after the sharing rule (PD-09) and the validation gate (G-11). | Conditional | Should | EM-14 | PD-09 |
| FR-17.6 | **Institution accounts, roles and licences.** Institution accounts, roles, permissions and licences. | Confirmed | Must | EM-08 | PD-13, PD-16 |
| FR-17.7 | **Missing submissions.** Show missing submissions from verified academic data only, never from self-reported completion. | Confirmed | Must | EM-08 | - |
| FR-17.8 | **Private conversations.** Private AI conversations never appear in lecturer or institution views. | Confirmed | Must | EM-09 | - |
| FR-17.9 | **Practice scores stay private.** Individual practice scores are not automatically shown to lecturers. | Confirmed | Must | EM-09 | - |
| FR-17.10 | **Teaching effectiveness insights.** Show which topics still cause difficulty after teaching, and whether a follow-up helped, at class level only. | Confirmed | Must | EM-09 | - |
| FR-17.11 | **Official individual information.** Show a lecturer verified academic records of students in the lecturer's own courses, within existing authorization. | Confirmed | Must | EM-08 | - |
| FR-17.12 | **Disclosure controls.** A privacy centre shows what is recorded, processed, aggregated and disclosed, and lets the student change each permission that is the student's to give. | Confirmed | Must | EM-09 | PD-09 |

### FR-18 Plans, usage and payments

| ID | Requirement | Class | Priority | Milestone | Decisions |
|---|---|---|---|---|---|
| FR-18.1 | **Free plan.** Basic functionality with limits on courses and content. | Confirmed | Must | EM-07 | PD-10 |
| FR-18.2 | **Monthly AI subscription.** Monthly subscription with a renewable AI allowance. | Confirmed | Must | EM-07 | PD-11, PD-12 |
| FR-18.3 | **Usage packages.** Buy additional allowance. | Confirmed | Must | EM-07 | PD-12 |
| FR-18.4 | **Institutional licence access.** Students of a licensed institution receive access, including AI, within the licence limits. | Confirmed | Must | EM-08 | PD-13, PD-16 |
| FR-18.5 | **Remaining allowance and cost preview.** Show the remaining allowance, and the cost of a large action before it runs. | Proposed | Should | EM-07 | - |
| FR-18.6 | **Protected basics.** Deadlines, the last valid plan, basic replanning and manual editing work when the allowance is used up. | Confirmed | Must | EM-07 | PD-14 |
| FR-18.7 | **Institutional AI allowance.** Manage an institution's allowance: limit, warnings and agreed behaviour at the limit. | Confirmed | Must | EM-08 | PD-13 |
| FR-18.8 | **Subscription and payment management.** Pay, renew, cancel, refund and receive invoices through a payment provider. Card data never reaches our servers. | Confirmed | Must | EM-07 | PD-11 |
| FR-18.9 | **Usage and cost monitoring.** The team sees usage, cost and margin per action, plan and institution, with alerts. | Confirmed | Must | EM-07 | - |

## 6. Non-functional requirements

Values marked A-10 or A-31 are provisional until measured.

| ID | Category | Requirement | Measure | Class | Milestone |
|---|---|---|---|---|---|
| NFR-01 | Usability | Intuitive, with minimal onboarding. | At least 80% of pilot users create or import a course without help (PT-1). | Confirmed | EM-13 |
| NFR-02 | Performance | Common interactions respond promptly. | Dashboard with 200 assignments under 2 s (A-10). AI actions show progress within 2 s (A-31). | Confirmed | EM-11 |
| NFR-03 | Security | Accounts and academic information are protected by real authentication and access control. | No open critical or high finding in the internal and the independent security test. | Confirmed | EM-11 |
| NFR-04 | Privacy | Collect only necessary data, with clear disclosure of purpose. | Every stored personal field has a purpose in the data inventory; events contain no content. | Confirmed | EM-09 |
| NFR-05 | Reliability | Course and assignment data stay consistent. | All CRUD and migration tests pass after reload and a new sign-in. | Confirmed | EM-02 |
| NFR-06 | Scalability | The architecture supports growth beyond the pilot. | Load model of NFR-19 passes without a design change. | Confirmed | EM-11 |
| NFR-07 | Explainability | Each recommendation shows its main reasons and the information used. | 100% of sampled recommendations show two or three reasons that match the input. | Confirmed | EM-04 |
| NFR-08 | Graceful degradation | Without AI, deadlines, the last valid plan and manual editing work. | All three work with every AI provider blocked. | Proposed | EM-07 |
| NFR-09 | Cost control | AI usage and cost are measured per action, user and institution, with limits. | Metered cost within 5% of the provider's test invoice; hard limits stop usage. | Confirmed | EM-07 |
| NFR-10 | Data minimisation | Send the AI provider only what an action needs, under terms that forbid training on it. | Payload review finds no unneeded personal field; terms reviewed before real data is sent. | Proposed | EM-05 |
| NFR-11 | Roles and tenant isolation | Student, learner, lecturer, institution and operator data are separated and tested. | 100% of role and route combinations have a passing negative test. | Confirmed | EM-02 |
| NFR-12 | AI quality | Evaluation sets for planning, extraction, content and difficulty detection run before each model or prompt change. | All sets meet their thresholds (A-31) in the release candidate. | Confirmed | EM-10 |
| NFR-13 | Source traceability | Each reference opens the passage it supports. Unsupported references are not shown. | At least 95% of sampled references support the claim; 0 broken links (A-31). | Proposed | EM-05 |
| NFR-14 | Confidential conversations | Conversations are technically separated from analytics. | Analytics and institution services have no credentials for the conversation store. | Confirmed | EM-09 |
| NFR-15 | Permission records | Permissions to record, process, aggregate and disclose are separate, dated and reviewable. | Changing one permission never changes another; each change is dated. | Confirmed | EM-09 |
| NFR-16 | Language | AI quality is checked in each supported language. | Every evaluation set exists in each language chosen in PD-27. | Proposed | EM-10 |
| NFR-17 | Accessibility | Usable with keyboard and screen reader, on phone and desktop. | WCAG 2.1 AA automated checks clean; manual keyboard check of main journeys. | Proposed | EM-11 |
| NFR-18 | Backup and recovery | Data can be restored after a failure. | Restore drill succeeds with at most 24 h of data loss and 8 h of recovery time (A-31). | Proposed | EM-11 |
| NFR-19 | Exam-week capacity | The service handles the exam-week peak. | Load test at three times the modelled average passes (A-31). | Proposed | EM-11 |
| NFR-20 | Access audit | Access to individual student data is logged. | Each lecturer or administrator view of individual data creates an audit record. | Proposed | EM-09 |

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

| ID | KPI | Measurement | Frequency |
|---|---|---|---|
| KPI-01 | New user registrations | New registered users | Monthly |
| KPI-02 | User retention | Activated users returning after four weeks | Monthly |
| KPI-03 | Academic performance | Change in students' grades | Semester |
| KPI-04 | User engagement | Meaningful actions per active user | Weekly |
| KPI-05 | Institutional partnerships | Active institutional partnerships | Quarterly |
| KPI-06 | On-time submission | Tracked assignments submitted on time | Monthly |
| KPI-07 | Session duration | Active time per session | Weekly |
| KPI-08 | Recommendation acceptance | Recommendations followed / shown, with override reasons | Weekly |
| KPI-09 | Plan adherence | Planned blocks completed / planned | Weekly |
| KPI-10 | AI cost per active user | AI cost / weekly active users, by plan | Weekly |
| KPI-11 | Learning-path progress | Learners reaching the first milestone / paths started | Monthly |
| KPI-12 | Institutional discovery | Structured interviews completed | Monthly |
| KPI-13 | Paid conversion and renewal | Free to paid, and renewals after a semester break | Semester |
| KPI-14 | Contribution margin | Income - variable cost, by plan and institution | Monthly |
| KPI-15 | Extraction accuracy | Values corrected / values extracted | Per evaluation |
| KPI-16 | Learning gain | Change between comparable assessments taken without AI help | Semester |
| KPI-17 | Difficulty accuracy | Identified difficulties confirmed / reviewed | Per evaluation |

Pilot targets from PRD v1.1 stay: at least 80% of pilot users create or import a course (PT-1), and at least 60% of activated users return in the fourth week (PT-2). The v4 student pilot is long enough to observe the fourth week for users who join at the start.

## 11. Open decisions

| Gate | Decision | PD | Decided by | Planned week | Latest week without delay | Blocks |
|---|---|---|---|---|---|---|
| G-01 | Scope, architecture and requirements baseline approved | PD-01 | PM | 2.0 | 3.8 | Start of feature work beyond the platform (EM-01) |
| G-02 | AI provider and test budget | PD-04 | PM | 3.7 | 6.3 | Production AI integration (WP-15) and every AI function |
| G-03 | Free plan, prices, allowances and institutional limits | PD-10, PD-11, PD-12, PD-13 | PM | 11.3 | 31.7 | Plans and payments (WP-30, WP-31), licences (WP-33) |
| G-04 | Notification channels | PD-08 | PM | 5.0 | 10.0 | Notification service (WP-09) |
| G-05 | Retention, data ownership, distress response and minimum age | PD-15, PD-16, PD-19, PD-20 | PM, after legal advice | 19.8 | 20.2 | Deletion, retention, distress response and membership rules |
| G-06 | Source and content rights policy | PD-22 | PM, after IP advice | 19.8 | 23.1 | External sources, notebook, course generation, authorized material |
| G-07 | Minimum group size and analytics limits | PD-18 | PM, after privacy advice | 19.8 | 38.3 | Class analytics (WP-35) |
| G-08 | Notebook design | PD-23 | PM | 8.9 | 23.1 | Notebook build (WP-25) |
| G-09 | Supported languages | PD-27 | PM | 5.0 | 10.7 | Content evaluation sets (WP-16) |
| G-10 | Can students refuse to share AI-derived learning insights with lecturers? | PD-09 | Project team with the course instructor | 20.2 | 44.3 | Individual insights (WP-36) only |
| G-11 | Accuracy, fairness and disclosure validated for individual insights | FR-17.5 condition | PM with an independent reviewer | 35.8 | 44.3 | Individual insights (WP-36) only |
| G-12 | Pilot design with real users | PD-03 | PM | 19.8 | 30.7 | Student pilot recruitment (WP-41) |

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
