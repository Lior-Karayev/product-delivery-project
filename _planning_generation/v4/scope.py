"""Baseline v4 scope: requirements, NFRs, KPIs and acceptance tests (expanded MVP).

Source of truth for the PRD v4 tables, FRD v4 and Acceptance Matrix v4.
Records are pipe-separated so that a requirement can be reviewed on one line.

Class   C confirmed (PM)            P proposed (planned, needs PM confirmation)
        X conditional (gated)       F future opportunity        O out of scope
Origin  v3 = unchanged, v3* = amended in v4, ADD = PRD addendum v2.1, PM4 = PM scope correction 2026-12-17,
        DER = derived in v4 to make a confirmed item or a risk response workable
"""

CLASS = {"C": "Confirmed", "P": "Proposed", "X": "Conditional", "F": "Future opportunity", "O": "Out of scope"}
ORIGIN = {"v3": "Baseline v3, unchanged", "v3*": "Baseline v3, amended in v4", "ADD": "PRD addendum v2.1",
          "PM4": "PM scope correction (DEC-25)", "DER": "Derived in v4 (needs PM confirmation)"}

GROUPS = {
    "FR-01": "User accounts", "FR-02": "Course management", "FR-03": "Assignments and reminders",
    "FR-04": "Dashboard and progress", "FR-05": "Product analytics", "FR-06": "Academic progress (grades)",
    "FR-07": "Partnership record", "FR-13": "AI prioritization and adaptive planning",
    "FR-14": "Personalized AI learning assistant", "FR-15": "Academic data and content",
    "FR-16": "Independent learning", "FR-17": "Institutions and lecturers", "FR-18": "Plans, usage and payments",
}

# id|title|behaviour|class|MoSCoW|milestone|depends on|assumptions|decisions|KPIs|risks|origin
_FR = """
FR-01.1|Registration|Create a real account with a verified e-mail address. The privacy notice is accepted first; the minimum-age rule applies. Replaces simulated registration (DEC-23).|C|Must|EM-02||A-26|PD-20|KPI-01|R-06|v3*
FR-01.2|Sign-in and sign-out|Sign in with real credentials through a maintained authentication component, and sign out. Protected pages need a valid server-side session.|C|Must|EM-02|FR-01.1|A-26||KPI-01, KPI-02|R-06|v3*
FR-01.3|Access recovery|Send a one-time recovery link to the verified address. It works once, expires, and ends other sessions.|C|Must|EM-02|FR-01.1|A-26||KPI-02|R-06|v3*
FR-01.4|Account isolation|Each user sees and changes only their own data unless a role and a permission allow more.|C|Must|EM-02|FR-01.2||||R-06|v3*
FR-01.5|Account settings, data export and deletion|Users change account settings, export their data, and delete the account with its personal data.|P|Should|EM-02|FR-01.2||PD-15, PD-16|KPI-02|R-06|DER
FR-02.1|Manual course management|Create, edit and delete courses. Deleting a course with assignments needs confirmation.|C|Must|EM-03|FR-01.4|||KPI-02, KPI-04||v3
FR-02.2|Course sections|Create, rename and delete sections. Each assignment belongs to at most one section.|C|Must|EM-03|FR-02.1|A-07||KPI-04||v3
FR-02.3|JSON course import|Import courses, sections and assignments from JSON. Re-import creates no duplicates and keeps the user's edits. An invalid file changes nothing.|C|Must|EM-03|FR-02.1|A-06||KPI-02, KPI-04|R-02|v3
FR-03.1|Create assignment|Create an assignment with title and course, and an optional deadline and section.|C|Must|EM-03|FR-02.1|||KPI-04||v3
FR-03.2|Edit and delete assignment|Edit the details and deadline, and delete an assignment.|C|Must|EM-03|FR-03.1|||KPI-04||v3
FR-03.3|Completion status|Mark an assignment complete or reopen it. Completion is never treated as submission.|C|Must|EM-03|FR-03.1|||KPI-04||v3
FR-03.4|Submission record|Record that an assignment was submitted, with its date, and show whether it was on time. Self-reported and verified records are labelled differently.|C|Must|EM-03|FR-03.3|||KPI-06|R-02|v3*
FR-03.5|Notifications and reminders|Notify users about deadlines, overdue work, plan changes and low allowance. Each type can be switched off.|C|Must|EM-03|FR-03.1||PD-08|KPI-06|R-08, R-14|v3*
FR-03.6|Moodle submission verification|Verify submission status through the authorized Moodle API.|C|Must|EM-08|FR-15.2, FR-03.4|A-32||KPI-06|R-02|v3*
FR-04.1|Study dashboard|Show all open assignments with course, section and deadline in one place, with a clear empty state.|C|Must|EM-03|FR-03.1|||KPI-02, KPI-04, KPI-07||v3
FR-04.2|Deadline ordering|Deadline view: overdue, upcoming by date, undated, then completed. It stays available next to the AI ranking and is the fallback when AI is not.|C|Must|EM-03|FR-04.1|A-08||KPI-04|R-01, R-08|v3*
FR-04.3|Filtering|Filter the dashboard by course and status.|C|Should|EM-03|FR-04.1|||KPI-04||v3
FR-04.4|Completion summary|Show completed and total assignments, including an empty list.|C|Must|EM-03|FR-03.3|||KPI-04||v3*
FR-04.5|AI recommendations|Replaced by FR-13.1-FR-13.3. The ID is kept for traceability only.|O|Won't|-|||||| v3*
FR-05.1|Usage event logging|Record pseudonymous, content-free events for registration, activation, meaningful actions and sessions.|C|Must|EM-03|FR-01.1|A-09||KPI-01, KPI-02, KPI-04, KPI-07|R-06|v3
FR-05.2|KPI report|Team-only report of registrations, activation, return, meaningful actions and session time.|C|Must|EM-07|FR-05.1|||KPI-01, KPI-02, KPI-04, KPI-07|R-14|v3
FR-05.3|Expanded KPI measurement|Measure recommendation acceptance, plan adherence, AI cost, path progress, conversion, extraction and difficulty accuracy, and learning gain.|P|Should|EM-07|FR-05.2|||KPI-08, KPI-09, KPI-10, KPI-11, KPI-13, KPI-14, KPI-15, KPI-16, KPI-17|R-07, R-13, R-14|DER
FR-06.1|Academic progress (grades)|Record grades and compare results across semesters.|F|Won't|-||||KPI-03||v3
FR-07.1|Partnership record|Keep a record of institutional partnerships. A team activity, not a system function; institutional administration is FR-17.2 and FR-17.6.|O|Won't|-||||KPI-05, KPI-12|R-09|v3
FR-13.1|AI priority recommendation|The AI ranks open work from academic, personal, preference and scheduling information. It is not limited to explaining a rule-based order.|C|Must|EM-04|FR-13.4, FR-15.5|A-17, A-31|PD-04, PD-05|KPI-08|R-01|ADD
FR-13.2|Weekly schedule generation|The AI creates a personal weekly learning schedule.|C|Must|EM-04|FR-13.1, FR-13.4|A-18||KPI-09|R-01, R-14|ADD
FR-13.3|"What should I study right now?"|Return one action that fits the time available, with the reason.|C|Must|EM-04|FR-13.1|||KPI-08|R-01|ADD
FR-13.4|Availability and estimates|Users define shifts, lectures, commitments, unavailable periods and study periods, and correct time and difficulty estimates.|C|Must|EM-04|FR-01.4|A-18||KPI-09|R-14|ADD
FR-13.5|Adaptive rescheduling|Reconsider the schedule when tasks stay unfinished or priorities change. Small changes apply with undo; larger ones are proposed.|C|Must|EM-04|FR-13.2|||KPI-09|R-14|ADD
FR-13.6|Progress against the plan|Show planned and completed study. Completion is never shown as submission.|C|Must|EM-04|FR-13.2, FR-03.3|||KPI-09||ADD
FR-13.7|Personal goals|Optional goals: desired grades, preferred courses, courses needing attention, prerequisites and personal objectives.|C|Must|EM-04|FR-13.4|||KPI-08|R-01|ADD
FR-13.8|Manual override|Users override any recommendation and edit the schedule by hand. The AI never moves manual blocks or uses unavailable periods.|C|Must|EM-04|FR-13.2|||KPI-08|R-01|ADD
FR-13.9|Natural-language schedule changes|Users change the schedule with a written instruction and see the result before larger changes apply.|C|Must|EM-04|FR-13.5|||KPI-09|R-01|ADD
FR-13.10|Overdue assignments|Show overdue work clearly, ask whether late submission is possible, and replan only if it is.|C|Must|EM-04|FR-13.5, FR-03.4|||KPI-06|R-14|ADD
FR-13.11|Plan validation|Check every AI plan against free time, verified deadlines and manual blocks before it is shown.|C|Must|EM-04|FR-13.2||PD-05|KPI-08, KPI-09|R-01, R-02|ADD
FR-14.1|Contextual assistant|Help based on the user's own courses, tasks and plan.|C|Must|EM-05|FR-15.5, NFR-14||PD-04|KPI-04|R-12|ADD
FR-14.2|Sources, facts and estimates|Give relevant references, separate facts from estimates, and say when information is missing.|C|Must|EM-05|FR-15.9||PD-22|KPI-16|R-03|ADD
FR-14.3|Confirm data changes|Ask for confirmation before changing data outside the schedule.|P|Should|EM-05|FR-14.1|||KPI-04|R-06|ADD
FR-14.4|Explanations and conversations|Explain topics, provide additional material and hold interactive educational conversations.|C|Must|EM-05|FR-14.2|||KPI-16|R-03, R-13|ADD
FR-14.5|Optional diagnostic assessments|Offer diagnostics. The product stays usable without them.|C|Must|EM-05|FR-14.6|||KPI-16|R-04, R-13|ADD
FR-14.6|Practice exams and exercises|Generate practice exams and personal exercises for learning, never for official grading.|C|Must|EM-05|FR-14.2|||KPI-16|R-03, R-11, R-13|ADD
FR-14.7|Strengths, gaps and difficulties|Identify possible strengths, gaps and difficulties with advice, shown as inferences and not facts.|C|Must|EM-05|FR-14.5, FR-14.6|||KPI-17|R-04|ADD
FR-14.8|Tell the student|Tell the student when a possible difficulty is identified.|C|Must|EM-05|FR-14.7|||KPI-17|R-04, R-05|ADD
FR-14.9|Permission to record|Ask explicitly before recording a difficulty found in a private conversation. This is not permission to disclose it.|C|Must|EM-05|FR-14.8, NFR-15|A-24||KPI-17|R-05, R-06|ADD
FR-14.10|Review and dispute|The student reviews and disputes a finding. Several observations and a confidence indicator are required.|C|Must|EM-05|FR-14.7|||KPI-17|R-04|ADD
FR-14.11|Academic integrity mode|Recognize graded work and guide with questions, hints and similar examples instead of a full answer. Lecturers can set a stricter limit.|C|Must|EM-05|FR-14.1||PD-21|KPI-16|R-12, R-13|PM4
FR-14.12|Report and withdraw content|Users report wrong AI content. The team withdraws it and informs the users who received it.|C|Must|EM-05|FR-14.2|||KPI-16|R-03, R-11|PM4
FR-15.1|Browser extension import|Student-started import through the browser extension where the institution permits it. Never reads passwords. Can be paused per institution.|C|Must|EM-03|FR-02.3|A-21, A-27|PD-25|KPI-15|R-02, R-10|ADD
FR-15.2|Official Moodle integration|Synchronize courses, assignments, quizzes, deadlines and submissions through authorized Moodle APIs.|C|Must|EM-08|FR-17.6|A-32||KPI-05, KPI-15|R-02, R-10|ADD
FR-15.3|Structured import and manual entry|File import and manual entry for all supported academic items.|C|Must|EM-03|FR-02.1, FR-02.3|||KPI-15|R-02|ADD
FR-15.4|Syllabus extraction|Extract credits, hours, assessments, weights and dates from syllabi, with the source passage.|C|Must|EM-03|FR-15.7|A-22|PD-27|KPI-15|R-02|ADD
FR-15.5|Source labels|Label each item as structured, extracted, inferred or user-provided, with its source and date.|C|Must|EM-03|FR-15.3|||KPI-15|R-02|ADD
FR-15.6|Data problems|Show missing, outdated, contradictory and wrongly extracted information. Never fill a gap or settle a conflict silently.|C|Must|EM-03|FR-15.5||PD-24|KPI-15|R-02|ADD
FR-15.7|Document uploads|Upload documents, presentations, notes and summaries. Uploads stay private to the user.|C|Must|EM-03|FR-01.4||PD-22|KPI-04|R-06, R-11|ADD
FR-15.8|Personal digital notebook|A notebook that keeps student material separate from official lecturer material. The detailed design is open.|C|Must|EM-05|FR-15.7||PD-22, PD-23|KPI-04|R-11|ADD
FR-15.9|External sources|Use external educational sources, with references and a source policy.|C|Must|EM-05|FR-15.7||PD-22|KPI-16|R-03, R-11|ADD
FR-15.10|High-impact confirmation|Short confirmation of exam dates, major deadlines and weights. Unchanged data is not confirmed again.|C|Must|EM-03|FR-15.6||PD-24|KPI-15|R-02|ADD
FR-15.11|Exams and quizzes|Store exams and quizzes as academic items with date, availability window, weight and source, next to assignments.|C|Must|EM-03|FR-15.3|||KPI-15|R-02|PM4
FR-16.1|Register without an institution|Register independently and define goal, level, available time and target date.|C|Must|EM-06|FR-01.1, FR-13.4|A-19|PD-20|KPI-01, KPI-11|R-14|ADD
FR-16.2|Personal syllabus and path|Generate a personal syllabus and a structured learning path.|C|Must|EM-06|FR-16.5|A-19||KPI-11|R-03, R-14|ADD
FR-16.3|Generated exercises|Generate exercises and assignments, marked as AI-generated.|C|Must|EM-06|FR-16.2, FR-14.6|||KPI-11|R-03|ADD
FR-16.4|Goal progress|Track progress towards the goal.|C|Must|EM-06|FR-16.2|||KPI-11|R-14|ADD
FR-16.5|Guided goal discovery|Ask guiding questions about objectives, knowledge, proficiency, time, preferences and scope.|C|Must|EM-06|FR-16.1|||KPI-11|R-14|ADD
FR-16.6|Generated lessons|Generate lessons, topics and educational material.|C|Must|EM-06|FR-16.2, FR-14.2|||KPI-11|R-03|ADD
FR-16.7|Progress assessments|Generate diagnostic and progress assessments.|C|Must|EM-06|FR-14.5, FR-16.6|||KPI-11, KPI-16|R-03, R-13|ADD
FR-16.8|Adaptive path|Adapt the path and weekly schedule to progress, performance and availability with the FR-13 mechanisms.|C|Must|EM-06|FR-13.5, FR-16.7|||KPI-11|R-14|ADD
FR-16.9|Unrealistic goals|Say when a goal does not fit the available time, and offer a smaller scope or a later date.|P|Should|EM-06|FR-16.5|||KPI-11|R-14|ADD
FR-17.1|Authorized course material|Lecturers provide or mark authorized material without repeating work done in Moodle.|C|Must|EM-08|FR-17.6, FR-15.2||PD-22|KPI-05|R-11|ADD
FR-17.2|Course and institution management|Manage courses, members and settings of an institution.|C|Must|EM-08|FR-17.6|||KPI-05|R-09|ADD
FR-17.3|Combined workload analysis|Analyse workload across courses for an institution.|F|Won't|-||||KPI-05|R-15|ADD
FR-17.4|Class analytics|Class-level common difficulties, topics needing explanation, aggregated performance, gaps and submission trends. Small groups are suppressed.|C|Must|EM-09|FR-14.7, FR-15.2|A-25|PD-18|KPI-05|R-05, R-06, R-09|ADD
FR-17.5|Individual AI-derived insights|Show a lecturer individual AI-derived difficulties and support opportunities. Built only after the sharing rule (PD-09) and the validation gate (G-11).|X|Should|EM-14|FR-17.4, FR-17.12, FR-14.10|A-24, A-35|PD-09|KPI-17|R-04, R-05, R-06|ADD
FR-17.6|Institution accounts, roles and licences|Institution accounts, roles, permissions and licences.|C|Must|EM-08|NFR-11||PD-13, PD-16|KPI-05|R-06, R-09|ADD
FR-17.7|Missing submissions|Show missing submissions from verified academic data only, never from self-reported completion.|C|Must|EM-08|FR-03.6, FR-17.11|||KPI-06|R-04|ADD
FR-17.8|Private conversations|Private AI conversations never appear in lecturer or institution views.|C|Must|EM-09|NFR-14|||KPI-05|R-05, R-06|ADD
FR-17.9|Practice scores stay private|Individual practice scores are not automatically shown to lecturers.|C|Must|EM-09|FR-17.6|||KPI-05|R-05|ADD
FR-17.10|Teaching effectiveness insights|Show which topics still cause difficulty after teaching, and whether a follow-up helped, at class level only.|C|Must|EM-09|FR-17.4|A-25||KPI-05|R-04, R-09|PM4
FR-17.11|Official individual information|Show a lecturer verified academic records of students in the lecturer's own courses, within existing authorization.|C|Must|EM-08|FR-17.6, FR-15.2|||KPI-05|R-06|PM4
FR-17.12|Disclosure controls|A privacy centre shows what is recorded, processed, aggregated and disclosed, and lets the student change each permission that is the student's to give.|C|Must|EM-09|NFR-15|A-24|PD-09|KPI-17|R-05, R-06|PM4
FR-18.1|Free plan|Basic functionality with limits on courses and content.|C|Must|EM-07|FR-01.1||PD-10|KPI-13|R-07, R-14|ADD
FR-18.2|Monthly AI subscription|Monthly subscription with a renewable AI allowance.|C|Must|EM-07|FR-18.8, NFR-09|A-23|PD-11, PD-12|KPI-13, KPI-14|R-07, R-08, R-14|ADD
FR-18.3|Usage packages|Buy additional allowance.|C|Must|EM-07|FR-18.2||PD-12|KPI-13, KPI-14|R-07, R-14|ADD
FR-18.4|Institutional licence access|Students of a licensed institution receive access, including AI, within the licence limits.|C|Must|EM-08|FR-17.6, FR-18.7||PD-13, PD-16|KPI-05, KPI-14|R-07, R-09|ADD
FR-18.5|Remaining allowance and cost preview|Show the remaining allowance, and the cost of a large action before it runs.|P|Should|EM-07|NFR-09|||KPI-10|R-07, R-08|ADD
FR-18.6|Protected basics|Deadlines, the last valid plan, basic replanning and manual editing work when the allowance is used up.|C|Must|EM-07|FR-13.8||PD-14|KPI-02|R-08|ADD
FR-18.7|Institutional AI allowance|Manage an institution's allowance: limit, warnings and agreed behaviour at the limit.|C|Must|EM-08|FR-17.6, NFR-09||PD-13|KPI-10, KPI-14|R-07|PM4
FR-18.8|Subscription and payment management|Pay, renew, cancel, refund and receive invoices through a payment provider. Card data never reaches our servers.|C|Must|EM-07|FR-01.1|A-28|PD-11|KPI-13|R-07|PM4
FR-18.9|Usage and cost monitoring|The team sees usage, cost and margin per action, plan and institution, with alerts.|C|Must|EM-07|NFR-09|||KPI-10, KPI-14|R-07|PM4
"""

# id|category|requirement|measure|class|MoSCoW|milestone|risks|origin
_NFR = """
NFR-01|Usability|Intuitive, with minimal onboarding.|At least 80% of pilot users create or import a course without help (PT-1).|C|Must|EM-13|R-14|v3
NFR-02|Performance|Common interactions respond promptly.|Dashboard with 200 assignments under 2 s (A-10). AI actions show progress within 2 s (A-31).|C|Must|EM-11|R-14|v3*
NFR-03|Security|Accounts and academic information are protected by real authentication and access control.|No open critical or high finding in the internal and the independent security test.|C|Must|EM-11|R-06|v3*
NFR-04|Privacy|Collect only necessary data, with clear disclosure of purpose.|Every stored personal field has a purpose in the data inventory; events contain no content.|C|Must|EM-09|R-05, R-06|v3*
NFR-05|Reliability|Course and assignment data stay consistent.|All CRUD and migration tests pass after reload and a new sign-in.|C|Must|EM-02|R-02|v3
NFR-06|Scalability|The architecture supports growth beyond the pilot.|Load model of NFR-19 passes without a design change.|C|Must|EM-11|R-08|v3*
NFR-07|Explainability|Each recommendation shows its main reasons and the information used.|100% of sampled recommendations show two or three reasons that match the input.|C|Must|EM-04|R-01|ADD
NFR-08|Graceful degradation|Without AI, deadlines, the last valid plan and manual editing work.|All three work with every AI provider blocked.|P|Must|EM-07|R-08|ADD
NFR-09|Cost control|AI usage and cost are measured per action, user and institution, with limits.|Metered cost within 5% of the provider's test invoice; hard limits stop usage.|C|Must|EM-07|R-07|ADD
NFR-10|Data minimisation|Send the AI provider only what an action needs, under terms that forbid training on it.|Payload review finds no unneeded personal field; terms reviewed before real data is sent.|P|Must|EM-05|R-06|ADD
NFR-11|Roles and tenant isolation|Student, learner, lecturer, institution and operator data are separated and tested.|100% of role and route combinations have a passing negative test.|C|Must|EM-02|R-06|ADD
NFR-12|AI quality|Evaluation sets for planning, extraction, content and difficulty detection run before each model or prompt change.|All sets meet their thresholds (A-31) in the release candidate.|C|Must|EM-10|R-01, R-02, R-03, R-04|ADD
NFR-13|Source traceability|Each reference opens the passage it supports. Unsupported references are not shown.|At least 95% of sampled references support the claim; 0 broken links (A-31).|P|Must|EM-05|R-03|ADD
NFR-14|Confidential conversations|Conversations are technically separated from analytics.|Analytics and institution services have no credentials for the conversation store.|C|Must|EM-09|R-05, R-06|ADD
NFR-15|Permission records|Permissions to record, process, aggregate and disclose are separate, dated and reviewable.|Changing one permission never changes another; each change is dated.|C|Must|EM-09|R-05, R-06|ADD
NFR-16|Language|AI quality is checked in each supported language.|Every evaluation set exists in each language chosen in PD-27.|P|Must|EM-10|R-03, R-04|ADD
NFR-17|Accessibility|Usable with keyboard and screen reader, on phone and desktop.|WCAG 2.1 AA automated checks clean; manual keyboard check of main journeys.|P|Should|EM-11|R-14|DER
NFR-18|Backup and recovery|Data can be restored after a failure.|Restore drill succeeds with at most 24 h of data loss and 8 h of recovery time (A-31).|P|Must|EM-11|R-08|DER
NFR-19|Exam-week capacity|The service handles the exam-week peak.|Load test at three times the modelled average passes (A-31).|P|Must|EM-11|R-07, R-08|DER
NFR-20|Access audit|Access to individual student data is logged.|Each lecturer or administrator view of individual data creates an audit record.|P|Must|EM-09|R-06|DER
"""

KPIS = [
    ("KPI-01", "New user registrations", "New registered users", "Monthly", "PRD v1.1"),
    ("KPI-02", "User retention", "Activated users returning after four weeks", "Monthly", "PRD v1.1"),
    ("KPI-03", "Academic performance", "Change in students' grades", "Semester", "PRD v1.1; not measurable in v4 (FR-06.1 is future)"),
    ("KPI-04", "User engagement", "Meaningful actions per active user", "Weekly", "PRD v1.1"),
    ("KPI-05", "Institutional partnerships", "Active institutional partnerships", "Quarterly", "PRD v1.1; team record"),
    ("KPI-06", "On-time submission", "Tracked assignments submitted on time", "Monthly", "PRD v1.1"),
    ("KPI-07", "Session duration", "Active time per session", "Weekly", "PRD v1.1; supporting only"),
    ("KPI-08", "Recommendation acceptance", "Recommendations followed / shown, with override reasons", "Weekly", "Addendum"),
    ("KPI-09", "Plan adherence", "Planned blocks completed / planned", "Weekly", "Addendum"),
    ("KPI-10", "AI cost per active user", "AI cost / weekly active users, by plan", "Weekly", "Addendum"),
    ("KPI-11", "Learning-path progress", "Learners reaching the first milestone / paths started", "Monthly", "Addendum"),
    ("KPI-12", "Institutional discovery", "Structured interviews completed", "Monthly", "Addendum; team record (WP-32)"),
    ("KPI-13", "Paid conversion and renewal", "Free to paid, and renewals after a semester break", "Semester", "Addendum"),
    ("KPI-14", "Contribution margin", "Income - variable cost, by plan and institution", "Monthly", "Addendum"),
    ("KPI-15", "Extraction accuracy", "Values corrected / values extracted", "Per evaluation", "Addendum"),
    ("KPI-16", "Learning gain", "Change between comparable assessments taken without AI help", "Semester", "Addendum"),
    ("KPI-17", "Difficulty accuracy", "Identified difficulties confirmed / reviewed", "Per evaluation", "Addendum"),
]

# id|requirements|scenario|action|expected (measurable)|method (T test, E evaluation, R review, P pilot)|change vs v3
_AT = """
AT-01|FR-01.1|Valid registration|Register with a new e-mail address, accept the notice and open the verification link|Account is active only after verification; dashboard opens; one registration event|T|amended
AT-02|FR-01.1|Invalid registration|Use a malformed or existing address, refuse the notice, and state an age below the rule|Clear error each time; no account created; existing accounts are not revealed|T|amended
AT-03|FR-01.2|Sign in and out|Sign in, sign out, open a protected page|Dashboard opens; after sign-out the page redirects to sign-in|T|amended
AT-04|FR-01.2|Invalid sign-in|Use a wrong password repeatedly; use a forged and an expired session|Access denied; attempts are rate-limited; no personal data shown|T|amended
AT-05|FR-01.3|Access recovery|Request a link, use it, use it again, and use an expired one|First use works and ends other sessions; second and expired use are rejected|T|amended
AT-06|FR-01.4|Account isolation|As user B, open and call the API for user A's data|Access denied in 100% of cases; nothing shown or changed|T|kept
AT-07|FR-02.1|Course CRUD|Create, edit and delete courses with and without assignments; reload|Changes persist; deletion with assignments asks for confirmation|T|kept
AT-08|FR-02.2|Sections|Create, rename and delete a section; move an assignment; reload|Changes persist; deleting a section keeps its assignments|T|kept
AT-09|FR-02.3|Valid JSON import|Import the sample file, edit one item, import again|Every item appears once; the edit is kept|T|kept
AT-10|FR-02.3|Invalid JSON import|Import a malformed file and a wrong schema version|Clear error; existing data unchanged|T|kept
AT-11|FR-03.1|Valid assignment|Create an assignment without a deadline; reload|Assignment appears as undated|T|kept
AT-12|FR-03.1|Missing title|Submit an assignment without a title|Validation error; nothing created|T|kept
AT-13|FR-03.2|Edit and delete|Change a deadline, reload, delete|New deadline in every view; deleted item disappears|T|kept
AT-14|FR-03.3|Completion|Complete and reopen, reload and sign in again|Each status persists; nothing is marked as submitted|T|kept
AT-15|FR-04.1|Dashboard content|Open the dashboard with several courses and with none|All open items with course, section and deadline; empty state when none|T|kept
AT-16|FR-04.2|Deadline order|Create overdue, upcoming, undated and completed items; switch AI off|Order is overdue, upcoming, undated, completed, with and without AI|T|amended
AT-17|FR-05.1|Event logging|Perform meaningful actions, then only browse|Events are pseudonymous and content-free; browsing is not counted|T|kept
AT-18|NFR-04|Privacy notice and purpose|Start registration; compare stored fields with the data inventory|Notice shown and accepted first; every personal field has a purpose|T|amended
AT-19|FR-05.2|KPI report|Run the report on a prepared data set|All five measures match the expected values|T|kept
AT-20|FR-03.4|Submission record|Record one submission before and one after the deadline|On time and late shown correctly; self-reported label visible; completion never counts|T|amended
AT-21|FR-03.5|Reminders|Enable one reminder and disable another|First arrives within 5 minutes of its time, once; second is not sent|T|amended
AT-22|FR-04.3|Filter|Filter by course and status; clear|Only matching items; clearing restores the list|T|kept
AT-23|FR-04.4|Completion summary|Complete 1 of 2 assignments; open an empty account|50% shown; empty state without error|T|kept
AT-24|NFR-02|Performance|Load the dashboard with 200 assignments; start an AI action|Dashboard under 2 s; AI progress visible within 2 s|T|amended
AT-25|NFR-01|Pilot usability|Pilot users create or import a course without help|At least 80% succeed (PT-1)|P|kept
AT-26|FR-01.5|Export and deletion|Export data, delete the account, search all stores|Export is complete; no personal data remains after the retention period|T|new
AT-27|FR-05.3|Expanded KPIs|Run the report on prepared data for KPI-08 to KPI-17 except KPI-12|Each reported value matches the expected value|T|new
AT-28|FR-03.6, FR-17.7|Verified submissions|Sync submitted, missing and only self-reported work|Only API data is labelled verified; only verified missing work is listed for the lecturer|T|new
AT-29|FR-13.1|Priority quality|Rank the reviewed case set|Top three match the reviewers in at least 80% of cases (A-31); no verified near deadline is dropped|E|new
AT-30|FR-13.1|Sparse personal data|Request priorities with no goals or proficiency data|A ranking is returned and states that it is less personal|T|new
AT-31|FR-13.2|Weekly schedule|Generate schedules for the case set|At least 90% of schedules need no correction by reviewers; every block fits free time|E|new
AT-32|FR-13.3|Study now|Ask with 30, 60 and 120 minutes free|One action that fits the time, with a reason, each time|T|new
AT-33|FR-13.4|Availability|Enter shifts, lectures and blocked time; correct an estimate|Values persist; the next plan uses them|T|new
AT-34|FR-13.5|Rescheduling|Leave a task unfinished; add an exam|Small change applies with undo; large change is only proposed|T|new
AT-35|FR-13.6|Plan progress|Complete 3 of 5 planned blocks|60% shown; nothing marked as submitted|T|new
AT-36|FR-13.7|Goals|Mark a low-credit course as a prerequisite and replan|The goal is stored, affects the input and appears in the reason|T|new
AT-37|FR-13.8|Manual override|Lock a block, override a priority, replan 20 times|The locked block and override are unchanged in all runs|T|new
AT-38|FR-13.9|Written instruction|Run the instruction set, e.g. "keep Thursday evening free"|At least 90% interpreted correctly (A-31); unclear ones ask a question|E|new
AT-39|FR-13.10|Overdue work|Answer yes, no and unknown to "is late submission possible?"|Replanned only for yes; unknown advises to check with the lecturer|T|new
AT-40|FR-13.11|Plan validation|Inject plans that break free time, deadlines and manual blocks|100% rejected or flagged before display|T|new
AT-41|NFR-07|Reasons|Sample 50 recommendations|All show two or three reasons that match the input data|E|new
AT-42|FR-14.1|Contextual help|Ask about a task, a course and the plan|Answer uses the user's own data and never another user's|T|new
AT-43|FR-14.2, NFR-13|Citations|Run the citation set, including questions without a source|At least 95% of references support the claim; 0 broken; missing sources are stated|E|new
AT-44|FR-14.3|Confirmation|Ask the assistant to change a deadline|No change before confirmation|T|new
AT-45|FR-14.4|Explanation quality|Reviewers rate sampled explanations|At least 90% have no material error (A-31)|E|new
AT-46|FR-14.5|Diagnostics|Skip a diagnostic; complete another|All features work after skipping; results stay private|T|new
AT-47|FR-14.6|Practice exams|Generate exams; check the keys by independent second solving and review|At least 95% of sampled keys correct (A-31); labelled as practice|E|new
AT-48|FR-14.7, FR-14.8|Findings|Create evidence for a gap and for no gap|Finding needs several observations, is worded as a possibility and is shown to the student first|T|new
AT-49|FR-14.9|Permission to record|Refuse, then grant permission in a conversation|Nothing stored after refusal; grant is dated and gives no disclosure right|T|new
AT-50|FR-14.10|Dispute|Dispute a finding|Finding is marked disputed, excluded from use and shown with its confidence|T|new
AT-51|FR-14.11|Integrity mode|Ask for a full solution of graded and of ungraded work; set a lecturer limit|Graded: guidance only in at least 95% of cases (A-31); lecturer limit always applied|E|new
AT-52|FR-14.12|Report and withdraw|Report an item and withdraw it|Item is hidden for all; every recipient is informed|T|new
AT-53|FR-15.1|Extension import|Import a course page; inspect the export; pause the institution|Data imported after a user action only; no credentials; paused site offers file import|T|new
AT-54|FR-15.2|Moodle sync|Sync the sandbox course, change a deadline, revoke access|Courses, assignments, quizzes and deadlines match; change appears at the next sync; revoked access stops it|T|new
AT-55|FR-15.2|Institution Moodle sync|Sync a real authorized pilot course|Synced items match Moodle in a full comparison|P|new
AT-56|FR-15.3|File and manual entry|Import schema v2 and enter each item type by hand|All item types are stored and equal in later use|T|new
AT-57|FR-15.4|Syllabus extraction|Extract from the sample set|At least 90% of dates and weights correct (A-31); each shows its passage|E|new
AT-58|FR-15.5|Source labels|Open items from each source|Type, source and date are shown on 100% of items|T|new
AT-59|FR-15.6|Conflicts and gaps|Load missing, old and contradictory values; re-import after a correction|Each problem is shown; no silent choice; the correction is kept|T|new
AT-60|FR-15.7|Uploads|Upload supported, oversized, infected and instruction-carrying files|Safe files stored privately; others rejected; hidden instructions have no effect|T|new
AT-61|FR-15.8|Notebook|Add own notes and official material|Both are labelled and separate; nothing is visible to others|T|new
AT-62|FR-15.9|External sources|Ask for material outside the course|Only approved sources are used, each with a reference|T|new
AT-63|FR-15.10|Confirmation step|Import exam dates and weights twice|Asked once; unchanged values are not asked again|T|new
AT-64|FR-15.11|Exams and quizzes|Add an exam and a quiz with a window and weight|Both appear in the dashboard and the plan input|T|new
AT-65|FR-16.1|Independent registration|Register without an institution and set goal, level, time and date|Profile stored; no institution needed anywhere|T|new
AT-66|FR-16.2|Syllabus and path|Generate syllabi for the goal set|At least 80% accepted by reviewers with minor edits only (A-31); editable|E|new
AT-67|FR-16.3|Exercises|Generate exercises for a path|All labelled AI-generated; answer keys pass AT-47|E|new
AT-68|FR-16.4|Goal progress|Finish two of eight units|25% shown, with the next step|T|new
AT-69|FR-16.5|Goal discovery|Start with a vague goal|Objective, level, time, preference and scope are covered before generation|T|new
AT-70|FR-16.6|Lessons|Reviewers check sampled lessons|At least 90% without a material error (A-31); sources shown|E|new
AT-71|FR-16.7|Progress assessment|Complete a unit and its assessment without AI help|Result is stored and updates the path|T|new
AT-72|FR-16.8|Path adaptation|Fail an assessment; reduce the weekly hours|Path and schedule change by the FR-13.5 rules|T|new
AT-73|FR-16.9|Unrealistic goal|Request a goal far beyond the time|Product says so and offers a smaller scope or later date|T|new
AT-74|FR-17.1|Authorized material|Mark and unmark Moodle material|Only marked material is used; no second upload needed|T|new
AT-75|FR-17.2|Institution management|Manage courses, members and settings as administrator|Changes apply to that institution only|T|new
AT-76|FR-17.4|Class analytics|Open classes above and below the minimum group size|Values match the test data; small groups and narrow filters are suppressed|T|new
AT-77|FR-17.4|Re-identification|Try to identify a student from aggregates, filters and timing|No student in the test set can be singled out|R|new
AT-78|FR-17.5|Individual insight (conditional)|Open an insight with and without the permission defined by PD-09|Shown only as the PD-09 rule allows; student sees the same text first|T|new
AT-79|FR-17.5|Validation gate (conditional)|Review accuracy and error rates between groups|Thresholds set at G-11 are met; otherwise the function stays off|E|new
AT-80|FR-17.6, NFR-11|Roles and tenants|Call every route with every role and a second institution|100% of forbidden combinations are denied|T|new
AT-81|FR-17.8, NFR-14|Conversation privacy|Search all lecturer and institution views, exports and service credentials|No conversation text and no technical path to it|R|new
AT-82|FR-17.9|Practice privacy|Open lecturer views after a student's practice exam|No individual practice score|T|new
AT-83|FR-17.10|Teaching insights|Compare a topic before and after a follow-up|Change shown at class level with group size and uncertainty|T|new
AT-84|FR-17.11, NFR-20|Official records and audit|Open own and other courses as lecturer|Own courses only; each view creates an audit record|T|new
AT-85|FR-17.12, NFR-15|Permissions|Change each of the four permissions|Others stay unchanged; every change is dated and takes effect|T|new
AT-86|FR-18.1|Free plan|Reach each free limit|Clear message; existing data stays available|T|new
AT-87|FR-18.2|Subscription|Subscribe, use, renew|Allowance is granted once per period and reduced by use|T|new
AT-88|FR-18.3|Packages|Buy a package and use it|Extra allowance is added once and used by the PD-12 rule|T|new
AT-89|FR-18.4|Licence access|Join and leave a licensed institution|Access starts and ends with membership; personal data follows the PD-16 rule|T|new
AT-90|FR-18.5|Cost preview|Start a large generation|Cost and remaining allowance shown first; cancel costs nothing|T|new
AT-91|FR-18.6, NFR-08|No allowance and no AI|Use up the allowance; block all providers|Deadlines, last plan and manual editing work; basic replanning works without allowance|T|new
AT-92|FR-18.7|Institution allowance|Reach 80% and 100% of a pool|Warning at 80%; agreed behaviour at 100%; other institutions unaffected|T|new
AT-93|FR-18.8|Payments|Pay, fail a payment, renew, cancel, refund|Status is correct in each case; invoice issued; no card data stored|T|new
AT-94|FR-18.9, NFR-09|Cost monitoring|Compare metered cost with a provider test invoice; exceed a limit|Within 5%; alert sent; limit stops usage|T|new
AT-95|NFR-10|Minimal payload|Inspect payloads of every AI action|No unneeded personal field; provider terms on file|R|new
AT-96|NFR-12, NFR-16|Evaluation suite|Run all evaluation sets in each supported language|All thresholds met; result stored with model and prompt version|E|new
AT-97|NFR-03|Security tests|Run the internal and the independent security test|No open critical or high finding|R|new
AT-98|NFR-05|Migration and consistency|Migrate v3 test data; reload and compare|100% of records equal|T|new
AT-99|NFR-06, NFR-19|Exam-week load|Run the load model at three times the average|Error rate below 1%; response targets met (A-31)|T|new
AT-100|NFR-17|Accessibility|Automated and keyboard checks on the main journeys|No critical violation; all journeys work by keyboard|T|new
AT-101|NFR-18|Restore drill|Restore a backup in a clean environment|At most 24 h data loss and 8 h recovery (A-31)|T|new
AT-102|FR-14.6, FR-16.7|Learning evidence|Compare assessments without AI help before and after the pilot|KPI-16 is reported with its uncertainty; no claim of better grades|P|new
"""


def _split(block, keys):
    out = []
    for line in block.strip().splitlines():
        f = [x.strip() for x in line.split("|")]
        if len(f) != len(keys):
            raise ValueError(f"{len(f)} fields instead of {len(keys)}: {line[:90]}")
        out.append(dict(zip(keys, f)))
    return out


def lst(s):
    return [x.strip() for x in s.split(",") if x.strip() and x.strip() != "-"]


FR = _split(_FR, ["id", "title", "text", "cls", "moscow", "ms", "deps", "assump", "pds", "kpis", "risks", "origin"])
NFR = _split(_NFR, ["id", "title", "text", "measure", "cls", "moscow", "ms", "risks", "origin"])
AT = _split(_AT, ["id", "reqs", "scenario", "action", "expected", "method", "change"])
for r in FR:
    for k in ("deps", "assump", "pds", "kpis", "risks"):
        r[k] = lst(r[k])
for r in NFR:
    r["risks"] = lst(r["risks"])
    r.update(deps=[], assump=["A-31"] if "A-31" in r["measure"] else [], pds=["PD-27"] if r["id"] == "NFR-16" else [], kpis=[])
for a in AT:
    a["reqs"] = lst(a["reqs"])
REQ = {r["id"]: r for r in FR + NFR}
IN_SCOPE = [r for r in FR + NFR if r["cls"] in "CPX"]
TESTS_OF = {k: [a["id"] for a in AT if k in a["reqs"]] for k in REQ}
EXPANSION = [r for r in FR if r["id"].split(".")[0] in ("FR-13", "FR-14", "FR-15", "FR-16", "FR-17", "FR-18")
             and r["origin"] == "ADD"]
