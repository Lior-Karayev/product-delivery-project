"""Baseline v4 planning context: constraints, resources, assumptions, decisions, risks and scenarios."""

BASELINE, BASELINE_DATE = "v4", "2026-12-17"
COURSE = "Product Delivery and Management"

CONSTRAINTS = [
    ("C-01", "Time", "The eight-week limit applies to baseline v3 only. Baseline v4 has no imposed deadline.", "Duration is calculated from work, people, dependencies and waiting times."),
    ("C-02", "People", "Four members. Actual availability is unconfirmed.", "15 h per member per week (A-01), 85% planned (A-30). Scenarios S-01 and S-02."),
    ("C-03", "Budget", "No budget is confirmed for AI usage, hosting, e-mail, legal advice, the security test or payment fees.", "G-02 and 38.04 need a PM budget decision. Costs are measured in 15.01 and 29.01 before any commitment."),
    ("C-04", "Moodle access", "No institution has authorized API access. An administrator must enable web services.", "Connector built on our own Moodle test site (A-38). Request filed early (32.04)."),
    ("C-05", "Privacy and regulation", "Student data, AI-derived findings and possibly minors. Legal advice is needed; this plan is not legal advice.", "37.01, 37.02, X-01, G-05, G-07. PD-09 stays open (G-10)."),
    ("C-06", "Pilots", "No pilot users or pilot institution are recruited.", "41.01 and 32.03. Student pilot does not depend on an institution."),
    ("C-07", "Academic calendar", "Exams and holidays reduce availability, and the plan is longer than one academic year. No start date is known.", "Project weeks count only weeks in which the team works (A-37). Calendar scenario in the sensitivity sheet."),
    ("C-08", "AI provider", "Not selected. Price, limits, models and terms can change.", "Gateway with a second provider (15.02, 15.05). Terms review X-02."),
    ("C-09", "Payments", "Live payments need a legal entity, a merchant account and tax handling. None exists.", "Built in test mode; live activation after X-03 (A-28)."),
    ("C-10", "Content rights", "Rights to process course material and external sources are unclear.", "G-06 after legal advice. Uploads stay private."),
]

RESOURCES = [
    ("RS-01", "People", "Member 1", "Product owner, requirements, AI quality evaluation, pilots, documentation; covers UX and screens"),
    ("RS-02", "People", "Member 2", "UX/UI and frontend; covers requirements, evaluation and pilots"),
    ("RS-03", "People", "Member 3", "Architecture, backend, data and AI; covers integration and security"),
    ("RS-04", "People", "Member 4", "Infrastructure, security, integration and payments; covers backend, data and AI"),
    ("RS-05", "Expertise gap", "Learning science, legal, privacy, IP", "Not in the team. External advice X-01; outside reviewers X-11 and X-12"),
    ("RS-06", "AI services", "Two AI providers", "Not selected (G-02). Cost per action is unknown until 15.01"),
    ("RS-07", "Infrastructure", "Managed database, hosting, storage, jobs, monitoring, e-mail", "Free demo hosting of v3 is not enough: it has no persistent disk. Cost unconfirmed (C-03)"),
    ("RS-08", "Moodle", "Own test site; later one pilot institution", "Test site is inside the team's control; the institution is not"),
    ("RS-09", "Testing", "Staging environment, sample syllabi, evaluation reviewers, independent security tester", "13.01, X-05, X-11, X-12"),
    ("RS-10", "Pilots", "About 20 students, 5 to 10 independent learners, one faculty", "Not recruited"),
    ("RS-11", "Payment provider", "Test account, later merchant account", "Live use needs A-28"),
    ("RS-12", "Academic", "Course instructor", "Takes part in PD-09 (G-10); accepts the final delivery (A-15)"),
]

ASSUMPTIONS = [  # id, text, basis, how it is checked, effect if wrong
    ("A-01", "Each member gives 15 hours per week.", "PM instruction, unchanged", "Effort log (01.03), reviewed weekly", "S-01, S-02"),
    ("A-02", "One story point is 2.0 focused hours.", "Unchanged starting value. No measured hours exist in the repository, so it is neither confirmed nor rejected", "01.04 compares the first 100 SP with real hours", "S-07, S-08, S-09"),
    ("A-03", "Target utilization is at most 85%.", "Unchanged from v3", "Weekly load in the Gantt workbook", "-"),
    ("A-10", "Dashboard threshold: 200 assignments under 2 seconds.", "Unchanged from v3", "AT-24", "-"),
    ("A-15", "The course lecturer accepts the final delivery.", "Unchanged from v3, not confirmed", "Ask the lecturer", "Approver of EM-15 changes"),
    ("A-17", "Students value a recommended priority, not only a list.", "Addendum", "03.09, KPI-08", "R-14"),
    ("A-18", "Students enter and maintain their availability.", "Addendum", "03.09, 41.04", "R-14"),
    ("A-19", "Independent learners prefer a structured product to a general AI assistant.", "Addendum", "03.01, 29.02", "R-14"),
    ("A-21", "The extension can collect more than schema v1.", "Addendum", "12.03", "Exams and quizzes need manual entry"),
    ("A-22", "Syllabi are available and detailed enough.", "Addendum", "13.01, 13.02", "Extraction becomes a manual aid"),
    ("A-23", "Income per user can cover AI usage.", "Addendum", "29.01, 29.04", "R-07"),
    ("A-24", "Students use the assistant openly although an institution pays.", "Addendum", "03.01, 42.03", "R-05"),
    ("A-25", "Lecturers have time to act on insights.", "Addendum", "32.01, 42.04", "R-09"),
    ("A-26", "A maintained sign-in component and an e-mail delivery service can be used.", "Replaces A-11 (simulated sign-in) for v4", "04.01", "More work in WP-06"),
    ("A-27", "The browser extension is built inside the project. v3 assumed an outside extension (A-06), but none is in the repository.", "Safe choice: avoids a hidden gap in confirmed scope", "PM confirms", "If one exists, 12.03 (8 SP) can shrink"),
    ("A-28", "A legal entity will be available before live payments. None exists today.", "Needed for a merchant account", "PM decision before 31.07", "Commercial launch stays in test mode; EM-15 cannot close"),
    ("A-29", "Members can cover the second skill listed in the resource plan.", "Extends v3 roles", "Team confirms in 01.01", "Longer plan. S-03 shows the effect of less backend capacity"),
    ("A-30", "12.75 h per week per member go to backlog tasks. The other 2.25 h cover coordination, reviews and unplanned work.", "15 h x 85%; keeps the v3 target", "Effort log", "S-01"),
    ("A-31", "Quality thresholds in the tests are provisional. The PRD addendum set none because nothing is measured.", "Needed for measurable acceptance", "16.01 and first evaluation runs", "Thresholds change by change request"),
    ("A-32", "A pilot institution uses Moodle and can enable web services.", "No institution has been asked", "32.01", "EM-12 and EM-14 cannot be reached"),
    ("A-33", "Estimate ranges: routine -15/+20%, normal -20/+40%, new technology -30/+80%, plus a shared error of -10/+25%.", "Planning judgement, not statistics", "01.04, reviews 02.06 and 02.07", "Size of the buffers"),
    ("A-34", "The v3 application is a working starting point. Its behaviour and tests are reused; its sign-in and SQLite data layer are replaced.", "study-planner-app README and acceptance results", "04.01", "S-10"),
    ("A-35", "Conditional work (36.03-36.05) is included in the planned time, but not in the commitment to deliver it.", "Finish date holds for any answer to PD-09", "G-10, G-11", "S-11"),
    ("A-36", "External waiting times are allowances, not confirmed dates.", "No external party has been contacted", "Updated when a party answers", "S-05, S-06"),
    ("A-37", "A project week is a week in which all four members can work. Exams, holidays and breaks are extra.", "Course start date unknown (DEC-14)", "Replace by a real calendar", "Calendar scenario"),
    ("A-38", "The team can run its own Moodle test site.", "Moodle is open source", "14.01", "EM-08 waits for an institution"),
]
RETIRED = [
    ("A-04", "Free tiers are enough", "Replaced by RS-07 and C-03"),
    ("A-06", "Extension exists or is built outside", "Replaced by A-27"),
    ("A-08", "Priority means deadline urgency", "Kept for the deadline view only; FR-13.1 ranks with AI"),
    ("A-11", "Authentication is simulated", "Replaced by A-26 and DEC-28"),
    ("A-14", "Project management fits in the 15% reserve", "Coordination still does; product management deliverables are now estimated tasks"),
]

DECISIONS = [  # id, decision, reason, status
    ("DEC-25", "One expanded MVP contains all confirmed product expansions. There are no commercial releases V1.1, V1.2 or V2.0. Internal milestones show testable capability.", "PM scope correction, 2026-12-17. Replaces DEC-02, DEC-03 and the staged order of PD-02 in v4.", "Decided by PM"),
    ("DEC-26", "Baseline v3 and all submitted files stay unchanged in place. Baseline v4 lives in planning_baseline_v4/ with its generator in _planning_generation/v4/.", "The v3 deck, the risk presentation and the app's acceptance evidence read the v3 files.", "Planning decision"),
    ("DEC-27", "Requirement and test IDs continue. Work packages use WP-01 onward and milestones EM-01 onward, so B-01 to B-18 and M1 to M7 keep their v3 meaning. Resources use RS- to avoid the clash with risks (D-38).", "No ID has two meanings.", "Planning decision"),
    ("DEC-28", "Real registration and authentication replace simulated accounts in v4.", "PM scope correction. DEC-23 stays valid for v3.", "Decided by PM"),
    ("DEC-29", "Institutional functions are built and tested on our own Moodle site first.", "Separates engineering readiness (EM-11) from outside approval (EM-12).", "Planning decision"),
    ("DEC-30", "Individual AI-derived insights (FR-17.5) are conditional. Options, study and disclosure controls are planned; the lecturer function starts only after G-10 (PD-09) and G-11.", "Confirmed as scope, but subject to privacy and validation.", "Follows PM instruction"),
    ("DEC-31", "Order of work: platform, trustworthy data, planning AI, privacy controls, Moodle connector, learning assistant, commercial, independent learning, institution, analytics.", "The riskiest promises are tested early; the order does not change the scope.", "Planning decision"),
    ("DEC-32", "Usage metering and data minimisation are finished before the first AI function that uses personal data.", "PM instruction not to postpone cost, privacy and security.", "Follows PM instruction"),
    ("DEC-33", "Commitment dates use the 80% value of the simulation. The difference from the planned date is the schedule buffer.", "The planned dates use most likely values and have almost no slack.", "Planning decision"),
    ("DEC-34", "A quality task is not done by the member who wrote the part it tests, when another member is available.", "Extends DEC-11.", "Planning decision"),
    ("DEC-35", "FR-06.1 (grades), FR-17.3 (combined workload) and FR-07.1 (partnership record) are not in the MVP. FR-04.5 is replaced by FR-13.1.", "Not in the PM's scope list; FR-17.3 is marked Future in the addendum.", "Needs PM confirmation"),
    ("DEC-36", "2.0 h/SP stays until it is measured. Task 01.04 recalculates the plan with real hours.", "No effort data exists to justify another value.", "Planning decision"),
    ("DEC-37", "Proposed requirements are planned with their area and marked Proposed. The PM can remove them by a change request.", "They make confirmed items safe or workable.", "Needs PM confirmation"),
    ("DEC-38", "The student pilot starts after the internal security test. The institutional pilot also waits for the independent test.", "R-06 response: independent test before the first institution.", "Follows R-06 response"),
]

# Risk reassessment: id, name, role, P, I, residual P, residual I (v1.0 values) | v4 values | change | response
RISKS = [  # id, name, v1 (p,i,rp,ri), v4 (p,i,rp,ri), strategy, change reason, response in v4, contingency (not scheduled)
    ("R-01", "The AI prioritizes the wrong work", (3, 4, 2, 3), (3, 4, 2, 3), "Mitigate", "No change.", "Case set, outside judges, plan validation, reasons and override are estimated tasks before EM-04.", "Return users to the deadline view until the failing case type is corrected."),
    ("R-02", "Plans are built on wrong academic data", (4, 4, 2, 4), (4, 4, 2, 4), "Mitigate", "No change.", "Source labels, conflict view, confirmation step and measured extraction accuracy.", "Mark the data unverified, warn affected users and rebuild their plans."),
    ("R-03", "The AI teaches something false, with a convincing source", (4, 3, 3, 2), (4, 3, 3, 2), "Mitigate", "No change. Generated courses enter the MVP, so review effort is planned for them as well.", "Source checks, second solution of answer keys, sampled expert review, withdrawal function.", "Withdraw the content, inform recipients and limit the topic to verified material."),
    ("R-04", "A student is wrongly identified as struggling", (4, 4, 2, 3), (4, 4, 2, 4), "Mitigate", "Residual impact 3 to 4. Version 1.0 assumed that lecturers receive no individual AI insights in the first version; the function is now a conditional part of the MVP.", "Evidence model, dispute, fairness study, gate G-11. Function stays off until the gate passes.", "Stop individual insights and correct the record for everyone who received it."),
    ("R-05", "Students hide difficulties they fear lecturers will see", (4, 4, 3, 3), (4, 4, 3, 3), "Mitigate", "No change. PD-09 is still open.", "Separate store, four permissions, privacy centre, suppression and delay, interviews for PD-09.", "Suspend individual sharing, keep aggregates, and tell students what was shared."),
    ("R-06", "Private learning information reaches the wrong person", (3, 5, 2, 5), (3, 5, 2, 5), "Mitigate", "No change in score. All exposure routes now open in one delivery, so isolation and security work comes first.", "Threat model, role matrix, negative tests, injection defence, internal and independent security test.", "Close the route, preserve evidence, inform people and follow legal duties."),
    ("R-07", "AI usage costs more than customers pay", (3, 4, 2, 3), (3, 4, 2, 3), "Mitigate", "No change.", "Cost measured in 15.01; metering before the first AI function; cost model with exam peak; terms gate G-03.", "Apply limits, use cheaper or delayed processing, renegotiate at renewal."),
    ("R-08", "AI help disappears in exam week", (3, 3, 2, 2), (3, 3, 2, 2), "Mitigate", "No change.", "Protected replanning, second provider, product without AI, exam-week load test.", "Switch provider and give planning priority over content generation."),
    ("R-09", "Institutions show interest but do not buy", (4, 3, 3, 3), (4, 4, 3, 4), "Mitigate", "Impact 3 to 4. Institutional functions are now built before any contract, and final acceptance needs a pilot institution.", "Interviews from week 1, two candidates, own Moodle site, written pilot criteria. Rule kept: no custom work for one institution.", "Accept the engineering-ready MVP and student pilot, and record the institutional part as open (PM decision)."),
    ("R-10", "The extension costs us the official Moodle partnership", (3, 3, 3, 2), (3, 4, 3, 3), "Mitigate", "Impact 3 to 4 and residual 2 to 3. Official Moodle access is now an MVP condition and can no longer be replaced by another import.", "Student-started capture, public description, pause per institution, one import format, early contact with IT.", "Stop the extension for that institution and offer file or manual import."),
    ("R-11", "Content owners object to our use of their material", (3, 3, 2, 3), (3, 3, 2, 3), "Mitigate", "No change.", "Rights gate G-06, private uploads, removal function, lecturer marking.", "Remove the material and derived content and rebuild affected plans."),
    ("R-12", "Lecturers see a homework machine, not a tutor", (3, 4, 2, 3), (3, 4, 2, 3), "Mitigate", "No change.", "Integrity mode, lecturer limit, evaluated on a case set.", "Limit help for the affected course and agree rules with the lecturer."),
    ("R-13", "Students feel prepared but have learned less", (3, 4, 2, 4), (3, 4, 2, 4), "Mitigate", "No change. The pilot gives first evidence only, not proof.", "Hints first, no-AI assessments, KPI-16 in the student pilot.", "Make guided mode the default and correct public claims."),
    ("R-14", "Users try it but do not stay or pay", (4, 4, 3, 4), (4, 4, 4, 4), "Mitigate", "Residual probability 3 to 4. Version 1.0 removed weak features after early tests. Now all confirmed functions are built before market evidence exists.", "Prototype comparison (03.09), willingness-to-pay test (29.02), smaller plan after a slip, four-week pilot with return use.", "Stop new work, interview users who left and ask the PM for a scope decision."),
    ("R-15", "We build four products before one works", (4, 5, 2, 4), (5, 5, 3, 4), "Mitigate", "Probability 4 to 5, residual 8 to 12, strategy Avoid to Mitigate. Delivering the student planner first is no longer the approved strategy.", "Modular architecture, capability order DEC-31, four integration checkpoints, scope change control, three forecast reviews, early tests of high-risk parts, 80% buffer.", "Freeze new work, keep finished modules usable and ask the PM to decide the scope."),
]
NEW_RISKS = [  # proposed delivery risks (need PM approval)
    ("R-16", "Two members carry most of the technical work", (5, 4, 4, 3), "Mitigate", "Backend, data, AI, integration and security tasks can only be done by Members 3 and 4. They set the end date.", "Cross-train Members 1 and 2 on AI and data tasks (S-12), keep interfaces small, review the load at each checkpoint."),
    ("R-17", "The work takes longer than 2 hours per story point", (4, 4, 3, 3), "Mitigate", "No real effort has been measured. The new functions are harder than v3.", "Measure the first 100 SP (01.04), recalculate, keep the 80% buffer."),
    ("R-18", "The team changes before the end", (4, 4, 3, 4), "Mitigate", "The plan is longer than one academic year. Exams, graduation or jobs can reduce the team.", "Module documentation, shared skills, independent testing and a decision at each review."),
    ("R-19", "No legal entity or budget for outside services", (4, 4, 2, 4), "Mitigate", "Payments, AI usage, legal advice and the security test need money and a contracting party.", "PM decisions at G-02, 38.04 and before 31.07; test mode until then."),
]

PD_STATUS = [  # open product decision -> gate and status in v4
    ("PD-01", "Vision is product direction, no schedule change", "Schedule part replaced by DEC-25"),
    ("PD-02", "Academic students first, then evidence gates", "Replaced by DEC-25; the order of work is DEC-31"),
    ("PD-03", "How will the product be piloted?", "G-12"), ("PD-04", "AI provider and budget", "G-02"),
    ("PD-05", "AI ranks, safeguards validate", "Kept; design in 19.03"), ("PD-07", "Several import methods", "Kept"),
    ("PD-08", "Notification channels", "G-04"), ("PD-09", "Can students refuse to share AI-derived learning analytics or identified difficulties with their lecturers?", "G-10. Intentionally open"),
    ("PD-10", "Free plan limits and AI", "G-03"), ("PD-11", "Subscription price", "G-03"), ("PD-12", "Usage measure, allowance and packages", "G-03"),
    ("PD-13", "Institutional limits and overuse", "G-03"), ("PD-14", "Basic replanning does not use the allowance", "Kept; FR-18.6"),
    ("PD-15", "Retention", "G-05"), ("PD-16", "Account and data ownership", "G-05"), ("PD-17", "Student sees and disputes first", "Kept; FR-14.10"),
    ("PD-18", "Minimum group size", "G-07"), ("PD-19", "Response to distress", "G-05"), ("PD-20", "Minimum age", "G-05"),
    ("PD-21", "Guided help for graded work", "Kept; FR-14.11"), ("PD-22", "Allowed material and sources", "G-06"), ("PD-23", "Notebook design", "G-08"),
    ("PD-24", "Show conflicts, confirm high-impact items", "Kept; FR-15.6, FR-15.10"), ("PD-25", "Pause the extension on objection", "Kept; FR-15.1"),
    ("PD-26", "Small changes with undo, larger ones proposed", "Kept; FR-13.5"), ("PD-27", "Languages", "G-09"),
]

# The PM's scope list -> requirements (checked by the validator)
PM_SCOPE = [
    ("Core platform", [("User registration and authentication", "FR-01.1, FR-01.2, FR-01.3"), ("Persistent accounts and data storage", "FR-01.4, NFR-05"), ("Course management", "FR-02.1, FR-02.2"), ("Assignment management", "FR-03.1, FR-03.2, FR-03.3, FR-03.4"), ("Dashboard and progress tracking", "FR-04.1, FR-04.3, FR-04.4, FR-13.6"), ("Notifications and reminders", "FR-03.5"), ("Existing core MVP functionality", "FR-02.3, FR-04.2, FR-05.1, FR-05.2")]),
    ("Academic integration", [("Moodle integration through authorized APIs", "FR-15.2, FR-03.6"), ("Browser extension where permitted", "FR-15.1"), ("Structured academic data imports", "FR-15.3, FR-02.3"), ("Manual data entry", "FR-15.3"), ("Academic data validation", "FR-15.5, FR-15.6, FR-15.10"), ("Syllabus extraction and processing", "FR-15.4"), ("Assignment, examination and quiz information", "FR-15.11")]),
    ("AI-powered planning", [("Intelligent task prioritization", "FR-13.1, FR-13.3"), ("Personalized weekly scheduling", "FR-13.2"), ("User-defined availability", "FR-13.4"), ("Adaptive rescheduling", "FR-13.5"), ("Natural-language schedule modifications", "FR-13.9"), ("Personal academic preferences and goals", "FR-13.7"), ("Overdue assignment management", "FR-13.10"), ("Explainable recommendations and manual overrides", "NFR-07, FR-13.8, FR-13.11")]),
    ("Personalized learning", [("Contextual AI assistant", "FR-14.1, FR-14.3, FR-14.4"), ("Optional diagnostic assessments", "FR-14.5"), ("AI-generated practice examinations", "FR-14.6"), ("Personalized exercises and explanations", "FR-14.4, FR-14.6"), ("Learning difficulty identification", "FR-14.7, FR-14.8, FR-14.9, FR-14.10"), ("Strength and weakness analysis", "FR-14.7"), ("Source verification and citations", "FR-14.2, FR-15.9, NFR-13"), ("Personal digital notebook and document uploads", "FR-15.7, FR-15.8")]),
    ("Independent learners", [("AI-assisted course creation", "FR-16.1, FR-16.2"), ("Guided learning objective discovery", "FR-16.5, FR-16.9"), ("Personalized syllabus generation", "FR-16.2"), ("Structured learning paths", "FR-16.2, FR-16.4"), ("Generated lessons and exercises", "FR-16.3, FR-16.6"), ("Adaptive learning schedules", "FR-16.8"), ("Progress assessments", "FR-16.7")]),
    ("Institutional capabilities", [("Institutional licensing", "FR-17.6, FR-18.4"), ("Institutional management", "FR-17.2"), ("Official Moodle integration", "FR-15.2"), ("Lecturer interfaces", "FR-17.1, FR-17.7"), ("Aggregated classroom analytics", "FR-17.4"), ("Common learning difficulties", "FR-17.4"), ("Teaching effectiveness insights", "FR-17.10"), ("Individual academic information within permissions", "FR-17.11, FR-17.9"), ("Individual AI-derived insights (conditional)", "FR-17.5")]),
    ("Commercial capabilities", [("Limited free plan", "FR-18.1"), ("Monthly AI subscriptions", "FR-18.2"), ("Renewable usage allowances", "FR-18.2, FR-18.6"), ("Additional usage packages", "FR-18.3"), ("Institutional AI allowances", "FR-18.7"), ("Usage monitoring", "FR-18.5, FR-18.9"), ("Cost management", "FR-18.9, NFR-09"), ("Subscription and payment management", "FR-18.8")]),
    ("Security, privacy and quality", [("Role-based access control", "NFR-11, FR-17.6"), ("Student information protection", "NFR-03, NFR-04, NFR-10, NFR-20, FR-01.5"), ("Private AI conversations", "FR-17.8, NFR-14"), ("Data disclosure controls", "FR-17.12, NFR-15"), ("AI quality evaluation", "NFR-12, NFR-16, FR-05.3"), ("Academic integrity safeguards", "FR-14.11"), ("Educational content reliability", "FR-14.12, NFR-13"), ("Relevant risk mitigation capabilities", "NFR-01, NFR-02, NFR-06, NFR-08, NFR-17, NFR-18, NFR-19")]),
]
