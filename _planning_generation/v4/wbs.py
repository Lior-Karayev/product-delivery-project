"""Baseline v4 work breakdown: areas, work packages, child tasks, external waits, decision gates, milestones.

Task line:  id|discipline|task|definition of done|SP|uncertainty|predecessors|requirements|risks
  uncertainty  L routine, M normal, H new technology or outside dependency (drives the buffer simulation)
  predecessor  "05.02"          finish-to-start, mandatory (technical or logical)
               "05.02?"         finish-to-start, discretionary (preferred order; may be overlapped by decision)
               "05.02:SS"       start-to-start          "X-06:SS+1" start-to-start plus one week
               "36.05~"         conditional: exists only while the conditional work is in scope
  Links from X- (external) and G- (gate) nodes are classed as external / decision links.
"""
from scope import _split, lst

AREAS = [  # key, name, colour
    ("A", "Product governance and UX", "#4E8AC8"),
    ("B", "Core platform", "#5FA052"),
    ("C", "Academic data", "#2E9C9C"),
    ("D", "AI-powered planning", "#8C74C0"),
    ("E", "Personalized learning", "#B0619A"),
    ("F", "Independent learners", "#C98B2B"),
    ("G", "Commercial", "#7A8B3C"),
    ("H", "Institutional", "#3D6FA3"),
    ("I", "Privacy and security", "#A0522D"),
    ("J", "Integration, pilots and delivery", "#E08A3C"),
]

_WP = """
WP-01|A|Initiation and requirements baseline|ALL|R-15
WP-02|A|Integration checkpoints and scope control|ALL|R-15
WP-03|A|UX research and design|NFR-01, NFR-17|R-05, R-14
WP-04|B|Architecture and infrastructure|NFR-06, NFR-18|R-06, R-15
WP-05|B|Data model and migration|NFR-05, NFR-14|R-02, R-06
WP-06|B|Accounts and authentication|FR-01.1, FR-01.2, FR-01.3, FR-01.5, NFR-04|R-06
WP-07|B|Roles and tenant isolation|FR-01.4, NFR-11, NFR-20|R-06
WP-08|B|Core features on the production platform|FR-02.1, FR-02.2, FR-03.1, FR-03.2, FR-03.3, FR-03.4, FR-04.1, FR-04.2, FR-04.3, FR-04.4|R-02
WP-09|B|Notifications and reminders|FR-03.5|R-08, R-14
WP-10|B|Analytics and KPI reporting|FR-05.1, FR-05.2, FR-05.3|R-14
WP-11|C|Academic data quality|FR-15.3, FR-15.5, FR-15.6, FR-15.10, FR-15.11|R-02
WP-12|C|Import schema v2 and browser extension|FR-02.3, FR-15.1, FR-15.3|R-02, R-10
WP-13|C|Uploads and syllabus extraction|FR-15.4, FR-15.7|R-02, R-06, R-11
WP-14|C|Moodle API connector|FR-15.2, FR-03.6|R-02, R-10
WP-15|D|AI gateway, metering and fallback|NFR-08, NFR-09, NFR-10|R-06, R-07, R-08
WP-16|D|AI evaluation framework|NFR-12, NFR-16|R-01, R-03, R-04
WP-17|D|Availability, goals and preferences|FR-13.4, FR-13.7|R-14
WP-18|D|AI prioritization|FR-13.1, FR-13.3, NFR-07|R-01
WP-19|D|Weekly scheduling and plan validation|FR-13.2, FR-13.6, FR-13.8, FR-13.11|R-01, R-02
WP-20|D|Adaptive rescheduling and overdue work|FR-13.5, FR-13.9, FR-13.10|R-14
WP-21|E|Sources, citations and verification|FR-14.2, FR-14.12, FR-15.9, NFR-13|R-03, R-11
WP-22|E|Contextual AI assistant|FR-14.1, FR-14.3, FR-14.4, FR-14.11|R-12, R-13
WP-23|E|Practice and diagnostics|FR-14.5, FR-14.6|R-03, R-13
WP-24|E|Strengths and learning difficulties|FR-14.7, FR-14.8, FR-14.9, FR-14.10|R-04, R-05
WP-25|E|Digital notebook|FR-15.8|R-11
WP-26|F|Goal discovery and syllabus generation|FR-16.1, FR-16.2, FR-16.5, FR-16.9|R-03, R-14
WP-27|F|Generated lessons and exercises|FR-16.3, FR-16.6|R-03
WP-28|F|Adaptive path and progress assessment|FR-16.4, FR-16.7, FR-16.8|R-13, R-14
WP-29|G|Cost model and commercial terms|FR-18.1, FR-18.2, FR-18.3, FR-18.4|R-07, R-14
WP-30|G|Plans, allowances and cost monitoring|FR-18.1, FR-18.2, FR-18.5, FR-18.6, FR-18.7, FR-18.9|R-07, R-08
WP-31|G|Subscriptions and payments|FR-18.2, FR-18.3, FR-18.8|R-07
WP-32|H|Institutional discovery and authorization|FR-17.2, FR-18.4|R-09, R-10
WP-33|H|Institution accounts and licences|FR-17.2, FR-17.6, FR-18.4|R-06, R-09
WP-34|H|Lecturer workspace|FR-17.1, FR-17.7, FR-17.9, FR-17.11, NFR-20|R-06, R-09
WP-35|H|Class analytics and teaching insights|FR-17.4, FR-17.10|R-05, R-06, R-09
WP-36|H|Individual insights: validation and build|FR-17.5|R-04, R-05
WP-37|I|Privacy, permissions and data governance|FR-17.8, FR-17.12, NFR-04, NFR-14, NFR-15|R-05, R-06, R-11
WP-38|I|Security assurance|NFR-03|R-06
WP-39|J|System integration and acceptance|ALL|R-15
WP-40|J|Performance, resilience and accessibility|NFR-02, NFR-06, NFR-17, NFR-19|R-08
WP-41|J|Student and independent learner pilot|NFR-01|R-13, R-14
WP-42|J|Institutional pilot|FR-15.2|R-09, R-10
WP-43|J|Pilot fixes and final regression|ALL|R-15
WP-44|J|Release, documentation and final acceptance|ALL|R-15
"""

_T = """
01.01|REQ|Team review of PRD v4, FRD v4 and open conflicts|Every requirement accepted, or listed with an owner and a question|3|L||*|
01.02|REQ|Write user stories and edge cases for FR-13 to FR-18|Each in-scope requirement has stories and links to its tests|8|M|01.01|*|R-15
01.03|PM|Set up scope change control and weekly risk review|Change form, review rhythm, definition of done and effort log in use|2|L|01.01|*|R-15
01.04|PM|Calibrate hours per story point|Actual hours of the first 100 SP compared with 2.0 h/SP; plan recalculated|2|L|05.02, 04.04|*|R-15
01.05|PM|Decision papers for PD-03, PD-08, PD-20, PD-23, PD-27|One page each: options, recommendation, consequences|3|L|01.01|FR-01.1, FR-03.5, FR-15.8, NFR-16|
02.01|QA|Module contracts as automated tests|Contract tests run in CI for each module boundary|5|M|04.04, 04.01|NFR-12|R-15
02.02|QA|Checkpoint IC-1: accounts, core and academic data|One import-to-dashboard journey works on staging; defects listed|3|M|02.01, 06.06, 08.06, 12.06, 11.06, 07.04|NFR-12|R-15
02.03|QA|Checkpoint IC-2: planning on imported data|Import, plan, override and replan work in one journey|3|M|02.02, 20.06, 13.07|NFR-12|R-15
02.04|QA|Checkpoint IC-3: learning and independent paths|Assistant, practice, notebook and path work together|3|M|02.03, 22.07, 23.08, 24.06, 25.05, 28.04|NFR-12|R-15
02.05|QA|Checkpoint IC-4: commercial and institutional|Licence, allowance, lecturer and class analytics work together on the Moodle sandbox|3|M|02.02, 31.06, 30.06, 33.05, 34.05, 35.06, 14.06|NFR-12|R-15
02.06|PM|Scope, cost and risk review after IC-2|Forecast, risks and change requests reviewed; decision recorded|2|L|02.03, 01.04|*|R-15, R-07
02.07|PM|Scope, cost and risk review before system integration|Go decision for system integration recorded|2|L|02.04, 02.05, 02.06|*|R-15
03.01|UX|Interview students, independent learners and lecturers|At least 12 interviews; sharing options and overload covered; findings written|5|M|01.01:SS+0.2|FR-17.12, NFR-01|R-05, R-14
03.02|UX|Design system and role-based navigation|Components, states and navigation for all five roles approved|5|M|01.01|NFR-17|
03.03|UX|Design accounts, core, data confirmation and notifications|Wireframes cover errors, conflicts and empty states|5|M|03.02|FR-01.1, FR-03.5, FR-04.1, FR-15.6, FR-15.10|R-02
03.04|UX|Design availability, goals, weekly plan and override|Wireframes cover locks, undo, proposals and overdue work|5|M|03.02|FR-13.2, FR-13.4, FR-13.8, FR-13.10|R-14
03.05|UX|Design assistant, practice, findings and notebook|Wireframes cover citations, hints, permission and dispute|5|M|03.02, 03.01|FR-14.1, FR-14.6, FR-14.10, FR-15.8|R-04, R-12
03.06|UX|Design the independent learner journey|Goal wizard, syllabus editor, lesson and progress wireframes|3|M|03.02|FR-16.2, FR-16.5|
03.07|UX|Design plans, usage and checkout|Wireframes cover limits, cost preview and cancellation|2|L|03.02|FR-18.1, FR-18.5, FR-18.8|R-08
03.08|UX|Design administrator and lecturer workspaces|Wireframes cover suppression, audit and authorized material|5|M|03.02, 03.01|FR-17.2, FR-17.4, FR-17.11|R-05
03.09|UX|Test planning prototype with students|Five to eight students; compared with a general AI assistant; changes made|5|M|03.03, 03.04|FR-13.2, NFR-01|R-14
03.10|UX|Test learning and lecturer prototypes|Five students and three lecturers; changes made|3|M|03.05, 03.08|FR-14.1, FR-17.4|R-05, R-12
04.01|ARC|Modular architecture and module contracts|Modules, interfaces and decision records reviewed by the team|8|H|01.01|NFR-06, NFR-11|R-15
04.02|SEC|Threat model and data-flow map|All five exposure routes of R-06 covered with a control|3|M|04.01|NFR-03, NFR-14|R-06
04.03|OPS|Development, staging and production environments|Reproducible environments with managed database and secrets|5|M|04.01|NFR-06|
04.04|OPS|CI/CD with automated tests and migrations|Each change is tested and deployed to staging|5|M|04.03|NFR-05|
04.05|OPS|Monitoring, error tracking and alerts|Errors, latency and job failures visible; alert received|3|L|04.03|NFR-18|R-08
04.06|OPS|Backup, restore and recovery drill|AT-101 passes|3|M|05.02, 04.05|NFR-18|
04.07|BE|Background jobs and scheduler|Retries, idempotency and monitoring work|5|M|04.03|NFR-06|
05.01|DB|Multi-tenant data model|Users, roles, institutions, academic items, plans and permissions modelled and reviewed|8|H|04.01|NFR-05, NFR-11|R-06
05.02|DB|Production schema and migrations|Schema applied by CI in all environments|5|M|05.01, 04.03, G-01|NFR-05|
05.03|DB|Migrate the v3 data layer from SQLite|v3 test data moves without loss|5|M|05.02|NFR-05|
05.04|DB|Separate stores for conversations and inferred data|No shared credentials; access paths documented|3|M|05.02, 04.02|NFR-14, FR-17.8|R-06
05.05|QA|Test migration and consistency|AT-98 passes|3|L|05.03, 04.04|NFR-05|
06.01|BE|Registration, e-mail verification and sign-in|Maintained authentication component; rate limits; sessions|8|M|05.02|FR-01.1, FR-01.2|R-06
06.02|BE|Access recovery and session control|One-time expiring link; other sessions end|3|M|06.01|FR-01.3|R-06
06.03|FE|Account screens and privacy notice|All states built, including errors|5|M|03.03|FR-01.1, FR-01.2, FR-01.3, NFR-04|
06.04|BE|Age rule, data export and account deletion|Rules of G-05 applied in all stores|5|M|06.01, G-05|FR-01.1, FR-01.5|R-06
06.05|FE|Account settings, export and deletion screens|Flows work end to end|2|L|06.03, 06.04|FR-01.5|
06.06|QA|Test registration, sign-in and recovery|AT-01 to AT-05 and AT-18 pass|3|L|06.02, 06.03, 04.04|FR-01.1, FR-01.2, FR-01.3, NFR-04|R-06
06.07|QA|Test export and deletion|AT-26 passes|2|L|06.05|FR-01.5|R-06
07.01|SEC|Role and permission matrix|Student, learner, lecturer, administrator and operator defined for every resource|3|M|05.01, 04.02|NFR-11|R-06
07.02|BE|Authorization and tenant isolation|Enforced at the data and service layer|8|M|07.01, 05.02, 06.01|FR-01.4, NFR-11|R-06
07.03|BE|Audit log for individual data|Each access recorded with actor, purpose and time|3|M|07.02|NFR-20|R-06
07.04|QA|Automated negative tests for each role|AT-06 and AT-80 pass for existing routes; new routes fail without a test|5|M|07.02, 07.03|FR-01.4, NFR-11, NFR-20|R-06
08.01|BE|Move courses, sections and assignments to the new platform|v3 behaviour kept with the new access rules|5|M|05.03, 07.02|FR-02.1, FR-02.2, FR-03.1, FR-03.2, FR-03.3|
08.02|BE|Submission record and late-submission state|Completion, submission and availability stored separately|3|M|08.01|FR-03.4|R-02
08.03|BE|Dashboard, filter and completion queries|Order and counts are deterministic|3|L|08.01|FR-04.1, FR-04.2, FR-04.3, FR-04.4|
08.04|FE|Core screens on the design system|Courses, sections, assignments and dashboard rebuilt|8|M|03.03, G-01|FR-02.1, FR-02.2, FR-03.1, FR-03.2, FR-04.1|
08.05|FE|Connect core, submission, filter and summary screens|Changes persist after reload|3|L|08.04, 08.02, 08.03|FR-03.4, FR-04.3, FR-04.4|
08.06|QA|Regression of core features|AT-07 to AT-16, AT-20, AT-22 and AT-23 pass|5|L|08.05, 05.05|*|R-02
09.01|BE|Notification service and preferences|Approved channels; each type can be switched off|5|M|G-04, 04.07, 06.01|FR-03.5|
09.02|BE|Deadline, overdue, plan and allowance triggers|Deadline changes update the schedule|3|M|09.01, 08.01|FR-03.5|R-08
09.03|FE|Notification centre and preferences|User reads and controls notifications|3|L|03.03, 09.01|FR-03.5|
09.04|QA|Test notifications|AT-21 passes|2|L|09.02, 09.03|FR-03.5|
10.01|REQ|Define events for all product KPIs|Event list with purpose and privacy check|2|L|01.02|FR-05.1, FR-05.3|
10.02|BE|Pseudonymous event pipeline|No content or direct identifiers stored|5|M|10.01, 05.02|FR-05.1|R-06
10.03|DATA|KPI and product health report|KPI-01 to KPI-17 except KPI-03, KPI-05 and KPI-12|5|M|10.02, 15.03, 19.05|FR-05.2, FR-05.3|R-07, R-13, R-14
10.04|QA|Test events and report|AT-17, AT-19 and AT-27 pass|2|L|10.03|FR-05.1, FR-05.2, FR-05.3|
11.01|DATA|Model exams, quizzes, weights and source labels|All item types and four information types supported|5|M|05.02|FR-15.5, FR-15.11|R-02
11.02|BE|Source, freshness and correction rules|Corrections survive a new import|5|M|11.01|FR-15.5, FR-15.6|R-02
11.03|BE|Detect conflicts, gaps and outdated values|Both values kept until the user decides|5|M|11.02|FR-15.6, FR-15.10|R-02
11.04|FE|Confirmation step and conflict view|High-impact items only; source visible|5|M|03.03, 11.02|FR-15.6, FR-15.10|R-02
11.05|FE|Manual entry for exams, quizzes and weights|All item types can be entered|3|L|11.01, 08.04|FR-15.3, FR-15.11|
11.06|QA|Test data quality rules|AT-58, AT-59, AT-63 and AT-64 pass|3|L|11.03, 11.04, 11.05|*|R-02
12.01|DATA|Import schema v2|One format for extension, file and API; samples approved|3|M|11.01|FR-15.3|R-10
12.02|BE|Import service v2|No duplicates; edits kept; v1 files still work|5|M|12.01, 08.01, 11.02|FR-02.3, FR-15.3|R-02
12.03|FE|Browser extension: student-started capture|Reads only visible course data; never passwords|8|H|12.01|FR-15.1|R-10
12.04|BE|Secure hand-off and pause per institution|Pause takes effect without an extension update|3|M|12.02, 12.03|FR-15.1|R-10
12.05|SEC|Extension permissions and public description|Minimal permissions; plain description ready|2|L|12.03|FR-15.1|R-10
12.06|QA|Test imports and extension|AT-09, AT-10, AT-53 and AT-56 pass|3|M|12.04, 12.05|*|R-02, R-10
13.01|DATA|Collect permitted sample syllabi|At least 20 syllabi from three departments with labelled values|3|M|01.02|FR-15.4|R-02, R-11
13.02|AI|Extraction feasibility test|Accuracy and cost measured; go or change decision recorded|5|H|13.01, 15.01|FR-15.4|R-02
13.03|BE|Secure uploads and document parsing|Type, size and malware checks; private storage|5|M|05.02, 04.02|FR-15.7|R-06, R-11
13.04|AI|Syllabus extraction with source passage|Structured output with confidence for each value|8|H|13.02, 13.03, 15.02|FR-15.4|R-02
13.05|FE|Upload and extraction review screens|Student corrects and confirms values|3|M|11.04, 13.04|FR-15.4, FR-15.7|R-02
13.06|AIQ|Measure extraction accuracy|AT-57 passes on unseen syllabi|3|M|13.04, 16.02|FR-15.4|R-02
13.07|QA|Test uploads and extraction|AT-60 passes; failures are handled|2|L|13.05, 13.06|FR-15.4, FR-15.7|R-06
14.01|INST|Moodle sandbox and web-service feasibility|Own test site; required functions and rights listed|3|M|01.01|FR-15.2|R-10
14.02|INST|Authorized connection per institution|Connect, revoke and renew access without stored passwords|8|H|14.01, 07.02|FR-15.2|R-06, R-10
14.03|INST|Synchronize courses, assignments, quizzes and dates|Incremental sync through schema v2|8|H|14.02, 12.02|FR-15.2|R-02
14.04|INST|Synchronize submissions and material references|Verified status and material rights stored|5|H|14.03|FR-15.2, FR-03.6|R-02
14.05|BE|Sync monitoring and move from extension to API|Errors visible; no duplicates after the move|3|M|14.03|FR-15.2|R-10
14.06|QA|Test the connector on the sandbox|AT-28 (student side) and AT-54 pass|5|M|14.04, 14.05|FR-15.2, FR-03.6|R-02, R-10
15.01|AI|Compare AI providers and cost per action|Two providers tested on planning, tutoring and extraction; cost measured|5|M|01.01|NFR-09|R-07, R-08
15.02|AI|AI gateway with prompt and model versions|One interface, time-outs, retries and versioned prompts|8|M|G-02, 04.03, 04.01|NFR-08, NFR-12|R-08
15.03|BE|Usage metering and hard limits|Usage and cost by action, user and institution|5|M|15.02, 05.02|NFR-09|R-07
15.04|SEC|Data minimisation and injection defence|Redaction rules; untrusted text cannot start actions|5|H|15.02, 04.02|NFR-10|R-06
15.05|BE|Second provider and fallback without AI|Planning continues with the second provider; product works without AI|5|M|15.02|NFR-08|R-08
15.06|QA|Test gateway, metering and payloads|AT-94 (metering) and AT-95 pass|3|M|15.03, 15.04, 15.05|NFR-08, NFR-09, NFR-10|R-06, R-07, R-08
16.01|AIQ|Evaluation plan and provisional thresholds|Metric, threshold, reviewer and sample size for each AI function|3|M|01.02|NFR-12|R-01, R-03, R-04
16.02|AIQ|Automated evaluation runner|Runs before every model or prompt change; results stored|5|M|16.01, 04.04|NFR-12|R-01
16.03|AIQ|Case set for priorities and schedules|At least 40 realistic cases with expected judgements|5|M|16.01|FR-13.1, FR-13.2|R-01
16.04|AIQ|Case sets for content, citations, answer keys and integrity|Sets in each supported language|5|M|16.01, G-09|FR-14.2, FR-14.6, FR-14.11, NFR-16|R-03, R-12
16.05|AIQ|Design of the difficulty accuracy and fairness study|Groups, measures and sample defined|3|H|16.01, 03.01|FR-14.7, FR-17.5|R-04
16.06|AIQ|Full evaluation of the release candidate|AT-96 passes|5|M|39.02|NFR-12, NFR-16|R-01, R-03, R-04
17.01|BE|Availability and commitment model|Recurring and single events; time zones|5|M|05.02, 06.01|FR-13.4|
17.02|BE|Goals, preferences and prerequisites|All optional; missing values handled|3|L|17.01|FR-13.7|R-01
17.03|FE|Weekly availability editor|Entered in under five minutes in a usability check|5|M|03.04, 17.01|FR-13.4|R-14
17.04|FE|Goals and estimate correction screens|Values can be changed or removed|3|L|17.03, 17.02|FR-13.4, FR-13.7|
17.05|QA|Test availability and goals|AT-33 and AT-36 (storage) pass|2|L|17.04|FR-13.4, FR-13.7|
18.01|AI|Priority signals and time estimates|All groups of PRD section 11; missing data stated|5|M|11.01, 17.02|FR-13.1|R-01, R-02
18.02|AI|AI ranking with reasons|Ranking and reasons follow a fixed schema|8|H|18.01, 15.03, 15.04, 16.03|FR-13.1, NFR-07|R-01
18.03|AI|Answer to "What should I study right now?"|One action that fits the free time|3|M|18.02|FR-13.3|R-01
18.04|FE|Recommendation cards, reasons and override|Override reason is recorded|5|M|03.04, 18.02|FR-13.1, FR-13.3, NFR-07|R-01
18.05|AIQ|Evaluate priorities and prepare the outside review|Internal result recorded; review pack ready|3|M|18.02, 16.02|FR-13.1, NFR-07|R-01
18.06|QA|Test prioritization|AT-29, AT-30, AT-32 and AT-41 pass|3|M|18.03, 18.04, X-11|FR-13.1, FR-13.3, NFR-07|R-01
19.01|BE|Plan model with blocks, locks, versions and undo|Any version can be restored|5|M|17.01|FR-13.2, FR-13.8|
19.02|AI|Weekly schedule generation|Uses priorities, estimates and free time|8|H|19.01, 18.02|FR-13.2|R-01
19.03|BE|Plan validation rules|Free time, verified deadlines, locks and missing high-weight exams checked|5|M|19.01, 11.01|FR-13.11|R-01, R-02
19.04|FE|Week view with manual editing|Move, lock and edit by mouse, touch and keyboard|8|M|03.04, 19.01|FR-13.2, FR-13.8|
19.05|BE|Progress against the plan|Planned and completed blocks; no submission claim|2|L|19.01|FR-13.6|
19.06|AIQ|Evaluate schedules|AT-31 passes|2|M|19.02, 19.03, 16.02|FR-13.2|R-01
19.07|QA|Test schedules and validation|AT-35, AT-37 and AT-40 pass|3|M|19.04, 19.05, 19.06|FR-13.6, FR-13.8, FR-13.11|R-01
20.01|AI|Detect changes and replan|Small changes with undo, large ones proposed; locks respected|8|H|19.02, 19.03|FR-13.5|R-14
20.02|BE|Overdue workflow and smaller plan|Three answers handled; no growing backlog|3|M|08.02, 19.01|FR-13.10|R-14
20.03|AI|Written schedule instructions|Unclear instructions lead to a question|5|H|19.03, 15.02|FR-13.9|R-01
20.04|FE|Proposals, undo, overdue and instruction screens|Every change is visible and reversible|5|M|19.04, 20.02|FR-13.5, FR-13.9, FR-13.10|R-14
20.05|AIQ|Evaluate replanning and instructions|AT-38 passes|2|M|20.01, 20.03, 16.02|FR-13.5, FR-13.9|R-01
20.06|QA|Test adaptive planning|AT-34, AT-36 and AT-39 pass|3|M|20.04, 20.05|FR-13.5, FR-13.7, FR-13.9, FR-13.10|R-14
21.01|AI|Private search index for each user|No result from another user's material|5|M|13.03, 15.02, 05.04|FR-15.9|R-06, R-11
21.02|AI|Answers with passage-level sources|Facts, estimates and missing information separated|5|H|21.01|FR-14.2|R-03
21.03|AI|Check that each source supports the claim|Unsupported references removed; depth follows the stakes|5|H|21.02|FR-14.2, NFR-13|R-03
21.04|BE|Approved external sources|Only sources allowed by G-06; references stored|5|M|G-06, 21.01|FR-15.9|R-03, R-11
21.05|BE|Report and withdraw content|Recipients traced and informed; removal request supported|3|M|21.02|FR-14.12|R-03, R-11
21.06|QA|Test sources and withdrawal|AT-43, AT-52 and AT-62 pass|3|M|21.03, 21.04, 21.05, 16.04|FR-14.2, FR-14.12, FR-15.9, NFR-13|R-03
22.01|BE|Private conversation service|Separate store, retention and deletion|5|M|05.04, 15.02, 07.02|FR-14.1, FR-17.8|R-05, R-06
22.02|AI|Contextual tutor|Uses own courses, tasks and plan; explains and links sources|8|H|22.01, 21.02, 18.01, 15.04|FR-14.1, FR-14.4|R-03, R-13
22.03|AI|Integrity mode for graded work|Guided help; limit can be set from outside|5|H|22.02|FR-14.11|R-12, R-13
22.04|AI|Confirmation and distress response|Rules of G-05 applied; no silent data change|3|M|22.02, G-05|FR-14.3|R-05, R-06
22.05|FE|Conversation screens with sources|Privacy status always visible|8|M|03.05, 22.01|FR-14.1, FR-14.4|R-05
22.06|AIQ|Evaluate explanations and integrity|AT-45 and AT-51 pass|3|M|22.03, 16.04, 21.03, 16.02|FR-14.4, FR-14.11|R-03, R-12, R-13
22.07|QA|Test the assistant|AT-42 and AT-44 pass|3|M|22.04, 22.05, 22.06|FR-14.1, FR-14.3|R-12
23.01|AI|Generate practice questions|From authorized material, with source and level|8|H|21.02|FR-14.6|R-03, R-11
23.02|AI|Independent second solution of answer keys|Different results are removed or reviewed|5|H|23.01|FR-14.6|R-03
23.03|BE|Assessment engine|Attempts, scoring and no-AI mode; results private|5|M|05.04, 07.02|FR-14.5, FR-14.6, FR-17.9|R-13
23.04|AI|Optional diagnostic assessment|Short, can be skipped, covers course topics|5|M|23.01, 23.03|FR-14.5|R-04
23.05|AI|Personal exercises with hints first|Attempt, hint, then solution|5|M|23.02, 23.03|FR-14.6|R-13
23.06|FE|Practice and diagnostic screens|Timer, hints, results and practice label|5|M|03.05, 23.03|FR-14.5, FR-14.6|R-13
23.07|AIQ|Review of sampled exams by subject reviewers|AT-47 passes|3|M|23.02, 16.04|FR-14.6|R-03
23.08|QA|Test practice and diagnostics|AT-46 passes; scores stay private|3|M|23.04, 23.05, 23.06, 23.07|FR-14.5, FR-14.6|R-13
24.01|AI|Evidence and confidence model|Several observations needed; reasons stored|5|H|23.03, 16.05|FR-14.7, FR-14.10|R-04
24.02|AI|Infer gaps and strengths and recommend support|Neutral wording about topics, never about the person|8|H|24.01, 23.04|FR-14.7|R-04
24.03|BE|Permission, dispute and correction|Record permission separate from disclosure|3|M|37.04, 24.01|FR-14.9, FR-14.10|R-04, R-05
24.04|FE|Student view of findings|Student sees, disputes and deletes findings first|5|M|03.05, 24.03|FR-14.7, FR-14.8, FR-14.10|R-04, R-05
24.05|AIQ|Measure accuracy and false alarms on test cases|Error rates reported by case type|3|H|24.02, 16.02|FR-14.7|R-04
24.06|QA|Test findings and permissions|AT-48, AT-49 and AT-50 pass|2|M|24.04, 24.05|*|R-04, R-05
25.01|REQ|Notebook design proposal|Separation, sharing and export options for PD-23|2|L|03.01, 01.02|FR-15.8|R-11
25.02|BE|Notebook store and rights confirmation|Own and official material separate|5|M|G-08, G-06, 13.03|FR-15.8|R-11
25.03|FE|Notebook screens|Organize, edit, search and label|5|M|03.05, 25.02|FR-15.8|
25.04|AI|Use notes in the assistant and create summaries|Source of each summary shown|3|M|25.02, 21.02|FR-15.8|R-03, R-11
25.05|QA|Test the notebook|AT-61 passes|2|L|25.03, 25.04|FR-15.8|R-11
26.01|BE|Independent learner profile|No institution needed; goal, level, time and date|3|L|06.01, 17.01|FR-16.1|
26.02|AI|Guided goal dialogue and realism check|Offers smaller scope or later date|5|M|26.01, 15.02|FR-16.5, FR-16.9|R-14
26.03|AI|Syllabus and learning path generation|Units, outcomes, order and time fit the goal|8|H|26.02, 21.02, G-06|FR-16.2|R-03
26.04|FE|Goal wizard and syllabus editor|Learner edits before accepting|5|M|03.06, 26.02|FR-16.1, FR-16.2, FR-16.5|R-14
26.05|AIQ|Review sampled syllabi|AT-66 passes|3|M|26.03, 16.02|FR-16.2|R-03
26.06|QA|Test goal discovery and syllabus|AT-65, AT-69 and AT-73 pass|2|M|26.04, 26.05|*|R-14
27.01|AI|Lesson and material generation|Sources checked; AI label shown|8|H|26.03, 21.03|FR-16.6|R-03
27.02|AI|Exercises and assignments for a path|Uses the second-solution check|5|M|23.02, 27.01|FR-16.3|R-03
27.03|BE|Course content store and large generation jobs|Versions, cost preview, resume and cancel|5|M|26.01, 15.03, 04.07|FR-16.6, FR-18.5|R-07
27.04|FE|Lesson and exercise player|Works on phone and desktop|5|M|03.06, 27.03|FR-16.3, FR-16.6|
27.05|AIQ|Review sampled lessons and exercises|AT-67 and AT-70 pass|3|M|27.02, 16.04|FR-16.3, FR-16.6|R-03
27.06|QA|Test generated courses|Journey from path to finished lesson works; AI labels present|3|M|27.04, 27.05|FR-16.3, FR-16.6|R-03
28.01|AI|Progress assessments|Taken without AI help; comparable over time|5|M|23.04, 27.02|FR-16.7|R-13
28.02|AI|Adapt path and schedule|Reuses the planning engine|5|M|20.01, 28.01|FR-16.8|R-14
28.03|FE|Progress and path changes|Progress, next step and reasons visible|3|L|03.06, 28.01|FR-16.4|
28.04|QA|Test adaptive paths|AT-68, AT-71 and AT-72 pass|2|M|28.02, 28.03|*|R-13, R-14
29.01|PM|Cost model with exam-week peak|Cost per action, plan and institution; three usage levels|5|H|15.01|FR-18.2, FR-18.4|R-07
29.02|PM|Willingness-to-pay test|Offer shown to prototype users; result and limits recorded|3|M|03.09|FR-18.1, FR-18.2|R-14
29.03|PM|Commercial terms paper for PD-10 to PD-13|Options with margin, and effects on exam weeks|3|M|29.01, 29.02|FR-18.1, FR-18.2, FR-18.3, FR-18.4|R-07, R-14
29.04|PM|Update the cost model with measured usage|Margin by plan; price or limit changes proposed|2|M|15.06, 23.08, 27.06|FR-18.2, FR-18.4|R-07
30.01|BE|Plans and entitlements|Free, paid, learner and institution rules are configurable|8|M|G-03, 05.02, 06.01|FR-18.1, FR-18.2|R-07
30.02|BE|Allowance ledger|Renewal, packages, expiry; basic replanning not charged|8|M|30.01, 15.03|FR-18.2, FR-18.3, FR-18.6|R-07, R-08
30.03|FE|Usage display and cost preview|Remaining allowance and cost of large actions|3|L|03.07, 30.02|FR-18.5|R-08
30.04|BE|Institution allowance pool and alerts|80% warning and agreed limit behaviour|5|M|30.02, 33.01|FR-18.7|R-07
30.05|BE|Cost dashboard for the team|Cost and margin by action, plan and institution|3|M|30.02|FR-18.9, NFR-09|R-07
30.06|QA|Test plans, allowances and limits|AT-86, AT-90, AT-91, AT-92 and AT-94 pass|3|M|30.03, 30.04, 30.05, 15.06|FR-18.1, FR-18.5, FR-18.6, FR-18.7, FR-18.9|R-07, R-08
31.01|PAY|Select a payment provider and open its test mode|Fees, countries, invoices and account needs compared|2|M|29.01|FR-18.8|R-07
31.02|PAY|Checkout and subscription lifecycle|Renewal, failure and provider events handled safely|8|H|31.01, 30.01|FR-18.2, FR-18.8|R-07
31.03|PAY|Packages, refunds, cancellation and invoices|Allowance and money stay consistent|5|M|31.02, 30.02|FR-18.3, FR-18.8|R-07
31.04|FE|Subscription management screens|Buy, change, cancel and see invoices|3|L|03.07, 31.02|FR-18.8|
31.05|SEC|Payment data review|No card data in our systems or logs|2|L|31.02|FR-18.8, NFR-03|R-06
31.06|QA|Test subscriptions and payments|AT-87, AT-88 and AT-93 pass in test mode|3|M|31.03, 31.04, 31.05|*|R-07
31.07|PAY|Activate live payments|One real transaction and refund verified|1|M|31.06, X-03|FR-18.8|R-07
32.01|PM|Interview budget owners, IT staff and lecturers|At least eight interviews in three institutions; KPI-12 recorded|5|H|01.01|FR-17.2, FR-18.4|R-09
32.02|PM|Security, privacy and support pack|Answers the usual institutional review questions|5|M|37.01, 04.02|FR-17.6, FR-18.4|R-09, R-10
32.03|PM|Pilot proposal and success criteria|Outcome, scope and contract condition stated|3|M|32.01|FR-18.4|R-09
32.04|PM|Submit the API access request and draft agreement|Request filed with at least one institution; a second candidate kept|3|M|32.02, 32.03, 14.01|FR-15.2, FR-18.4|R-09, R-10
32.05|PM|Support the institution's review|Questions answered within a week|3|M|X-04:SS+2|FR-15.2|R-09, R-10
33.01|BE|Institution tenant and licence|Licence limits, dates and status|5|M|07.02, 30.01|FR-17.6, FR-18.4|R-07
33.02|BE|Membership and account ownership|Join and leave follow the PD-16 rule|5|M|33.01, G-05|FR-17.6, FR-18.4|R-05, R-06
33.03|BE|Course and institution management|Courses, lecturers, members and settings|5|M|33.01, 08.01|FR-17.2|
33.04|FE|Administrator workspace|All management tasks possible without support|8|M|03.08, 33.01|FR-17.2, FR-17.6|R-09
33.05|QA|Test institutions and licences|AT-75, AT-80 and AT-89 pass|3|M|33.02, 33.03, 33.04|*|R-06
34.01|BE|Lecturer access to official records|Own courses only; every view audited|5|M|33.03, 14.04, 07.03|FR-17.9, FR-17.11|R-06
34.02|BE|Missing submissions from verified data|Self-reported data never used|3|M|34.01|FR-17.7|R-04
34.03|BE|Authorized material and help limits|Marked by lecturer; used by assistant|3|M|34.01, 22.03, G-06|FR-17.1, FR-14.11|R-11, R-12
34.04|FE|Lecturer workspace|Official data and help settings clearly separated|8|M|03.08, 33.01|FR-17.1, FR-17.7, FR-17.11|R-09
34.05|QA|Test the lecturer workspace|AT-28, AT-74, AT-82 and AT-84 pass|3|M|34.02, 34.03, 34.04|*|R-05, R-06
35.01|DATA|Aggregation with suppression and delay|Small groups, narrow filters and fresh results protected|8|H|G-07, 24.02, 10.02, 33.03|FR-17.4|R-05, R-06
35.02|DATA|Common difficulties, gaps and submission trends|Values match prepared data|5|M|35.01, 14.04|FR-17.4|R-09
35.03|DATA|Teaching effectiveness insights|Before and after view with group size and uncertainty|5|H|35.02|FR-17.10|R-04, R-09
35.04|FE|Class analytics screens|Plain wording; no path to one student|5|M|34.04, 35.02|FR-17.4, FR-17.10|R-05
35.05|SEC|Re-identification test|AT-77 passes|3|H|35.03|FR-17.4|R-06
35.06|QA|Test class analytics|AT-76 and AT-83 pass|3|M|35.04, 35.05|*|R-05, R-06
36.01|REQ|Options paper for PD-09|All answers described with evidence; no recommendation assumed as a decision|3|M|03.10, 37.01, X-01|FR-17.5|R-05
36.02|AIQ|Accuracy, fairness and disclosure study|Error rates compared between groups; report ready for G-11|5|H|X-12, 24.05|FR-17.5|R-04
36.03|BE|Disclosure rules as decided in PD-09|Nothing is disclosed outside the rule; withdrawal works|5|H|G-10, G-11, 37.04, 34.01|FR-17.5|R-04, R-05
36.04|FE|Individual insight view and student transparency|Student sees the same text first|5|M|36.03, 34.04|FR-17.5|R-04, R-05
36.05|QA|Test individual insights|AT-78 and AT-79 pass|3|M|36.04|FR-17.5|R-04, R-05
37.01|SEC|Data inventory and privacy impact assessment|Purpose, store, access and retention for each data type|5|M|04.02|NFR-04, NFR-14|R-05, R-06
37.02|PM|Questions for legal, privacy and IP advice|Covers consent, minors, retention, notices and course material|2|L|37.01|NFR-04, NFR-15|R-06, R-11
37.03|SEC|Draft policies for PD-15, PD-16, PD-18, PD-19, PD-20 and PD-22|Options ready for gates G-05, G-06 and G-07|3|M|X-01|NFR-15|R-06, R-11
37.04|BE|Four separate permission records|Record, process, aggregate and disclose; dated|5|M|05.02, 37.01|NFR-15|R-05, R-06
37.05|FE|Student privacy centre|Shows who sees what; changes take effect|3|M|03.03, 37.04|FR-17.12|R-05
37.06|BE|Retention and deletion jobs|All stores and backups follow G-05|3|M|G-05, 05.04, 04.07|NFR-04, NFR-14|R-06
37.07|QA|Test privacy and permissions|AT-81 and AT-85 pass|3|M|37.05, 37.06, 22.01|FR-17.8, FR-17.12, NFR-14, NFR-15|R-05, R-06
38.01|SEC|Security baseline|Headers, rate limits, dependency and secret scanning in CI|5|M|06.01, 04.04|NFR-03|R-06
38.02|SEC|Attack tests on uploads and prompts|Known injection patterns blocked|5|H|13.03, 22.02, 15.04|NFR-03, NFR-10|R-06
38.03|SEC|Internal security test of the release candidate|AT-97 (internal part) passes|5|M|39.02, 38.01, 38.02|NFR-03|R-06
38.04|PM|Arrange an independent security test|Scope, tester and cost agreed; budget approved by the PM|1|M|32.02|NFR-03|R-06
38.05|SEC|Fix and retest independent findings|No open critical or high finding; AT-97 passes|5|H|X-05|NFR-03|R-06
39.01|QA|Master test plan and end-to-end cases|All committed tests have data, method and owner|5|M|01.02, 16.01|NFR-12|R-15
39.02|QA|Integrate release candidate 1|All modules on staging; smoke tests pass|8|H|02.07, 09.04, 10.04, 17.05, 18.06, 19.07, 21.06, 26.06, 27.06, 06.07, 37.07|NFR-12|R-15
39.03|QA|Execute the full acceptance run|All automated and manual tests for committed requirements executed|8|M|39.01, 39.02|*|R-15
39.04|BE|Fix integration defects: services and AI|No open critical defect|8|H|39.03|*|R-15
39.05|FE|Fix integration defects: screens|No open critical defect|5|M|39.03|*|R-15
39.06|QA|Regression and evidence for the engineering gate|All tests except pilot and conditional tests pass|5|M|39.04, 39.05, 16.06|*|R-15
40.01|QA|Exam-week load model and scripts|Peak taken from the cost model|3|M|39.01, 29.01|NFR-19|R-07, R-08
40.02|OPS|Load, provider failure and restore test|AT-91, AT-99 and AT-101 measured|3|M|39.02, 40.01, 04.06, 15.05|NFR-06, NFR-08, NFR-18, NFR-19|R-08
40.03|BE|Performance tuning|AT-24 and AT-99 pass|5|H|40.02|NFR-02, NFR-19|R-08
40.04|QA|Accessibility and device check|AT-100 passes|3|M|39.02|NFR-17|
41.01|PILOT|Recruit students and independent learners with consent|About 20 students and 5 to 10 independent learners ready|3|M|G-12, 37.03, 25.01?|NFR-01|R-14
41.02|PILOT|Launch the student pilot|Accounts, help channel and KPI baseline ready|3|M|39.06, 38.03, 40.03, 40.04, 41.01, X-10|NFR-01|R-14
41.03|PILOT|Support the pilot and collect feedback|Issues answered and recorded weekly|5|M|X-06:SS|NFR-01|R-13, R-14
41.04|PILOT|Analyse usability, KPIs and learning evidence|AT-25 and AT-102 reported with limits of the sample|5|M|X-06, 41.03|NFR-01, FR-14.6, FR-16.7|R-13, R-14
42.01|INST|Connect the institution's Moodle and compare data|AT-55 passes|5|H|X-04, 32.05, 39.06, 38.05|FR-15.2|R-02, R-10
42.02|PILOT|Train lecturers and administrators|Roles, limits and success criteria understood|3|M|42.01, X-08, 44.01, 40.03|FR-17.2, FR-17.4|R-04, R-09
42.03|PILOT|Support the institutional pilot|Issues answered; trust signals monitored|5|M|X-07:SS|FR-17.4, FR-17.10|R-05, R-09
42.04|PILOT|Analyse the institutional pilot|Result against the agreed criteria|3|M|X-07, 42.03|FR-17.4, FR-18.4|R-09
43.01|PM|Prioritize pilot findings|Fix list and change requests approved|2|L|41.04|*|R-15
43.02|BE|Fix service and AI findings|Approved items resolved|8|H|43.01|*|R-15
43.03|FE|Fix screen findings|Approved items resolved|5|M|43.01|*|R-14
43.04|BE|Fix institutional findings|Approved items resolved|5|M|42.04|FR-17.2, FR-17.4|R-09
43.05|QA|Final regression and evaluation|All committed tests pass on the release version|8|M|43.02, 43.03, 43.04, 36.05~|*|R-15
44.01|DOC|Help for students, learners, lecturers and administrators|Main journeys and privacy rules explained|5|L|39.03|NFR-01|R-05
44.02|OPS|Operations and incident guide|Breach, provider failure and support steps rehearsed|3|M|40.02|NFR-18|R-06, R-08
44.03|OPS|Production release|Release, monitoring and rollback verified|3|M|43.05, 44.02, 31.07|NFR-18|
44.04|DOC|Acceptance evidence and project documents|Traceability, KPIs, risks and decisions updated|5|L|43.05, 29.04|*|
44.05|PM|Final acceptance review|All criteria of EM-15 signed|2|L|44.03, 44.04|*|R-15
"""

# External and elapsed-time nodes: no team effort. low|base|high = assumed weeks, NOT confirmed dates.
_X = """
X-01|Legal, privacy and IP advice|External adviser|2|4|10|37.02|advice
X-02|AI provider terms review (training, location, retention)|AI provider|1|2|5|15.01|advice
X-03|Merchant account approval|Payment provider; needs a legal entity (A-28)|2|3|8|31.01, G-03|approval
X-04|Institution authorizes Moodle API and pilot agreement|Pilot institution (none exists)|12|20|39|32.04|approval
X-05|Independent security test|External tester|2|3|6|38.03, 38.04|service
X-06|Student pilot: four weeks of use|Pilot users|4|4|6|41.02|elapsed
X-07|Institutional pilot: six weeks of use|Pilot institution|5|6|9|42.02|elapsed
X-08|Institution confirms pilot courses, lecturers and student information|Pilot institution|2|3|8|X-04|approval
X-10|Browser store review of the extension|Browser vendor|0.5|1|3|12.06|approval
X-11|Students and lecturers judge the priority cases|Volunteer reviewers|1|2|4|18.05|service
X-12|Volunteer sessions for the difficulty study|Volunteer students|2|3|6|23.08, 24.05|elapsed
"""

# Decision gates: zero duration. Nothing behind a gate starts before the decision.
_G = """
G-01|Scope, architecture and requirements baseline approved|PD-01|PM|01.02, 01.03, 04.01, 03.02|Start of feature work beyond the platform (EM-01)
G-02|AI provider and test budget|PD-04|PM|15.01, X-02|Production AI integration (WP-15) and every AI function
G-03|Free plan, prices, allowances and institutional limits|PD-10, PD-11, PD-12, PD-13|PM|29.03|Plans and payments (WP-30, WP-31), licences (WP-33)
G-04|Notification channels|PD-08|PM|01.05|Notification service (WP-09)
G-05|Retention, data ownership, distress response and minimum age|PD-15, PD-16, PD-19, PD-20|PM, after legal advice|37.03|Deletion, retention, distress response and membership rules
G-06|Source and content rights policy|PD-22|PM, after IP advice|37.03|External sources, notebook, course generation, authorized material
G-07|Minimum group size and analytics limits|PD-18|PM, after privacy advice|37.03|Class analytics (WP-35)
G-08|Notebook design|PD-23|PM|25.01|Notebook build (WP-25)
G-09|Supported languages|PD-27|PM|01.05|Content evaluation sets (WP-16)
G-10|Can students refuse to share AI-derived learning insights with lecturers?|PD-09|Project team with the course instructor|36.01|Individual insights (WP-36) only
G-11|Accuracy, fairness and disclosure validated for individual insights|FR-17.5 condition|PM with an independent reviewer|36.02|Individual insights (WP-36) only
G-12|Pilot design with real users|PD-03|PM|01.05, 37.03|Student pilot recruitment (WP-41)
"""

# id|name|objective|deliverables|predecessors|entry|exit|approver|risks|internal name
_M = """
EM-01|Requirements and architecture approved|Start the build on one agreed scope and modular design|PRD, FRD and acceptance matrix v4; architecture; change control|G-01|Team review finished|G-01 recorded; no open question blocks the platform work|PM|R-15|Planning
EM-02|Core infrastructure and authentication ready|Safe foundation for real users|Environments, CI, data model, accounts, roles|06.06, 07.04, 05.05, 04.05|EM-01 reached|AT-01 to AT-06, AT-18, AT-80 (existing routes) and AT-98 pass|Member 4 (technical), PM|R-06|Platform
EM-03|Academic data integration validated|Plans can trust their data|Core features, extension, uploads, syllabus extraction, data rules|02.02, 13.07, 09.04, 04.06|EM-02 reached for the used modules|Core, import, data and extraction tests pass; IC-1 done|PM|R-02, R-10|Academic data
EM-04|AI prioritization and adaptive planning validated|Prove the central student promise early|Ranking, weekly plan, rescheduling, evaluation report|02.03, 18.06, 19.07, 15.06|Provider selected (G-02); case set ready|AT-29 to AT-41 pass; IC-2 done|PM|R-01, R-14|Planning AI
EM-05|Personalized learning assistant validated|Safe, sourced and honest learning support|Assistant, practice, findings, notebook|21.06, 22.07, 23.08, 24.06, 25.05|Conversation store separate; G-05, G-06 decided|AT-42 to AT-52, AT-61 and AT-62 pass|PM|R-03, R-04, R-12, R-13|Learning
EM-06|Independent course generation validated|A learner without an institution can reach a goal|Goal dialogue, syllabus, lessons, adaptive path|26.06, 27.06, 28.04, 02.04|Source checks work (WP-21)|AT-65 to AT-73 pass; IC-3 done|PM|R-03, R-14|Independent
EM-07|Commercial capability ready (test mode)|Income can cover variable cost|Plans, allowances, payments, cost dashboard|31.06, 30.06, 29.04, 10.04|G-03 decided|AT-86 to AT-94 pass in test mode, except AT-89; margin by plan reported|PM|R-07, R-08|Commercial
EM-08|Institutional capability ready on the sandbox|Institution functions work without waiting for a real institution|Moodle connector, licences, administrator and lecturer workspaces|14.06, 33.05, 34.05|EM-02 reached; own Moodle test site|AT-28, AT-54, AT-74, AT-75, AT-80, AT-84 and AT-89 pass on the sandbox|PM|R-09, R-10|Institutional
EM-09|Lecturer analytics and privacy validated|Class insight without exposing a student|Class analytics, privacy centre, re-identification report|35.06, 37.07|G-05 and G-07 decided|AT-76, AT-77, AT-81, AT-82, AT-83 and AT-85 pass|PM with a privacy adviser|R-05, R-06|Analytics
EM-10|Full system integration complete|One working product instead of separate modules|Release candidate 1; full evaluation report|39.03, 16.06, 02.05|IC-1 to IC-4 done; go decision (02.07)|Full acceptance run executed; all AI sets measured|PM|R-15|Integration
EM-11|Engineering-ready MVP|Everything that does not need an institution is finished|Tested release, security reports, load and recovery results|39.06, 38.05, 40.03, 40.04|EM-10 reached|All tests except pilot and conditional tests pass; no open critical or high finding|PM|R-06, R-08, R-15|Engineering
EM-12|Institutional authorization received|External condition for real Moodle data|Signed authorization and pilot agreement|X-04|Request filed (32.04)|Written authorization; pilot courses named|Pilot institution|R-09, R-10|External
EM-13|Student and independent learner pilot complete|Evidence of usability, return use and learning|Pilot report with KPIs|41.04|EM-10 reached; internal security test passed|PT-1 and PT-2 measured; AT-25 and AT-102 reported|PM|R-13, R-14|Student pilot
EM-14|Institutional pilot complete|Evidence that an institution gains value|Institutional pilot report|42.04|EM-11 and EM-12 reached|AT-55 passes; agreed criteria measured|PM and pilot institution|R-04, R-05, R-09|Institution pilot
EM-15|Final MVP accepted|Complete expanded MVP delivered|Production release, documents, acceptance evidence|44.05|EM-11, EM-13 and EM-14 reached|All committed tests pass; no critical defect; live payments active; PD-09 applied or WP-36 kept off by decision|PM and course lecturer (A-15)|R-15|Final
"""

WP = {}
for r in _split(_WP, ["id", "area", "name", "reqs", "risks"]):
    r["reqs"], r["risks"] = lst(r["reqs"]), lst(r["risks"])
    WP[r["id"]] = r


def parse_pred(s):
    raw = s
    cond, opt = s.endswith("~"), s.endswith("?")
    s = s.rstrip("?~")
    lag, typ = 0.0, "FS"
    if ":" in s:
        s, t = s.split(":")
        if "+" in t:
            t, l = t.split("+")
            lag = float(l)
        typ = t
    cls = ("Conditional" if cond else "Optional" if opt else "External" if s.startswith("X-")
           else "Decision gate" if s.startswith("G-") else "Mandatory")
    return dict(id=s, type=typ, lag=lag, cls=cls, raw=raw)


TASKS = {}
for r in _split(_T, ["id", "disc", "name", "dod", "sp", "unc", "preds", "reqs", "risks"]):
    wp = "WP-" + r["id"][:2]
    r.update(wp=wp, kind="task", sp=int(r["sp"]), preds=[parse_pred(p) for p in lst(r["preds"])],
             risks=lst(r["risks"]))
    r["reqs_raw"] = r["reqs"]
    r["reqs"] = list(WP[wp]["reqs"]) if r["reqs"] == "*" else lst(r["reqs"])
    r["conditional"] = r["id"] in ("36.03", "36.04", "36.05")      # built only after G-10 and G-11
    TASKS[r["id"]] = r
EXT = {}
for r in _split(_X, ["id", "name", "party", "low", "base", "high", "preds", "xkind"]):
    r.update(kind="ext", low=float(r["low"]), base=float(r["base"]), high=float(r["high"]),
             preds=[parse_pred(p) for p in lst(r["preds"])])
    EXT[r["id"]] = r
GATES = {}
for r in _split(_G, ["id", "name", "pd", "approver", "preds", "blocks"]):
    r.update(kind="gate", preds=[parse_pred(p) for p in lst(r["preds"])])
    GATES[r["id"]] = r
MS = {}
for r in _split(_M, ["id", "name", "objective", "deliver", "preds", "entry", "exit", "approver", "risks", "short"]):
    r.update(preds=lst(r["preds"]), risks=lst(r["risks"]))
    MS[r["id"]] = r

DISC = {"PM": "Product management", "REQ": "Requirements analysis", "UX": "UX/UI design", "ARC": "Architecture",
        "FE": "Frontend development", "BE": "Backend development", "DB": "Database and persistence",
        "AI": "AI integration", "AIQ": "AI quality evaluation", "DATA": "Data engineering",
        "SEC": "Security and privacy", "INST": "Institutional integration", "PAY": "Payments and subscriptions",
        "QA": "Quality assurance", "OPS": "Deployment and infrastructure", "PILOT": "Pilot testing",
        "DOC": "Documentation"}
BUILD = {"FE", "BE", "DB", "AI", "DATA", "INST", "PAY", "OPS", "SEC", "ARC"}
# Who can do what: first = preferred, others = trained cover (A-29, to be confirmed by the team)
SKILLS = {"PM": ["Member 1"], "REQ": ["Member 1", "Member 2"], "UX": ["Member 2", "Member 1"],
          "FE": ["Member 2", "Member 1"], "ARC": ["Member 3", "Member 4"], "BE": ["Member 3", "Member 4"],
          "DB": ["Member 3", "Member 4"], "AI": ["Member 3", "Member 4"], "DATA": ["Member 3", "Member 4"],
          "INST": ["Member 4", "Member 3"], "PAY": ["Member 4", "Member 3"], "SEC": ["Member 4", "Member 3"],
          "OPS": ["Member 4", "Member 3"], "AIQ": ["Member 1", "Member 2"],
          "QA": ["Member 1", "Member 2", "Member 4", "Member 3"],
          "PILOT": ["Member 1", "Member 2"], "DOC": ["Member 1", "Member 2"]}

# Order in which capabilities should become testable (DEC-31): foundation, trustworthy data, then the riskiest AI
# promise, then privacy controls (deletion, retention, permissions), the Moodle connector on the sandbox (a high-risk module), then the rest. The number is the weight of that milestone's date in the scheduler's objective.
DELIVERY_ORDER = [("EM-01", 0.06), ("EM-12", 0.06), ("EM-02", 0.08), ("EM-03", 0.12), ("EM-04", 0.06), ("37.07", 0.03), ("06.07", 0.03), ("14.06", 0.03), ("EM-05", 0.04),
                  ("EM-07", 0.03), ("EM-06", 0.03), ("EM-08", 0.02), ("EM-09", 0.02), ("EM-10", 0.02)]
FINAL, ENGINEERING = "EM-15", "EM-11"


def named_tests(text):
    """Test IDs named in a definition of done, with ranges expanded."""
    import re
    out = []
    for a, b in re.findall(r"AT-(\d+)(?: to AT-(\d+))?", text):
        out += [f"AT-{i:02d}" for i in range(int(a), int(b or a) + 1)]
    return out


VERIFIES = {}
for _t in TASKS.values():
    for _a in named_tests(_t["dod"]):
        VERIFIES.setdefault(_a, []).append(_t["id"])
