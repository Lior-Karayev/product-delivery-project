# Technical handoff — Study Planner MVP

**Date:** 2026-12-03 · **Branch:** `feature/mvp-app` (PR #4, based on PR #2 / baseline v3) · **Issue:** #3
**Audience:** the developer or team taking over the MVP: the next release, the pilot, or a move to production.

This document explains how the app works inside, which rules must not be broken, and where to make the next changes. For setup and the demo, read [`../README.md`](../README.md) first. Other references:

- Design choices and the security model: [`ARCHITECTURE.md`](ARCHITECTURE.md)
- Import format: [`IMPORT_SCHEMA.md`](IMPORT_SCHEMA.md)
- Test evidence: [`ACCEPTANCE_RESULTS.md`](ACCEPTANCE_RESULTS.md)

---

## 1. Status at handoff

| Item | State |
|---|---|
| **Scope** | **Done.** The MVP of baseline v3: FR-01.1–FR-01.4, FR-02.1–FR-02.3, FR-03.1–FR-03.3, FR-04.1–FR-04.2, FR-05.1, NFR-04, with the PM decisions DEC-22 and DEC-23 |
| **Acceptance** | **Done.** AT-01–AT-18 pass. AT-24 (performance) passes early |
| **Tests** | **Done.** `npm test`: 44 passed. `npm run test:e2e`: 10 passed (desktop + mobile, with axe) |
| **Authentication** | **Simulated by design (DEC-23).** Not production security; see §7 |
| **Deployment** | Local (`127.0.0.1:3000`), plus an optional demo copy on Render's free plan from `render.yaml` (README, "Deploy to Render"): data is wiped when it sleeps and the demo data reloads on start. No CI |
| **Post-MVP** | **Not started:** KPI report FR-05.2, submission record FR-03.4, reminders FR-03.5, filtering FR-04.3, completion summary FR-04.4 |
| **Known defects** | **None known** |

Code size: about 1,600 lines in `src/` and `public/`. Runtime dependency: `express` only. Dev dependencies: `@playwright/test`, `@axe-core/playwright`.

---

## 2. Run, test, reset

```bash
cd study-planner-app
npm install
npm start                 # http://127.0.0.1:3000  (DATABASE_PATH defaults to data/study-planner.db)
npm run seed:demo         # optional demo data (idempotent)
npm test                  # unit + HTTP integration, in-memory DB, < 1 s
npm run test:e2e          # Playwright (system Chrome), fresh DB in test-results/e2e.db
npm run events            # print stored analytics events
rm -rf data/              # reset all data (schema is re-created at start)
```

- **Node version:** 22.13 or later; developed on 24.16. `node:sqlite` may print an "experimental" warning on Node 22, which is harmless.
- **Configuration:** set through `.env` (see `.env.example`). The full list is in `src/config.js`.
- **No secrets.** The analytics salt is generated at first start and stored in the `meta` table.

---

## 3. Request flow

```
request
  → securityHeaders          (auth.js)  CSP, X-Frame-Options, no-store for pages
  → /static                  (public/)  CSS + progressive-enhancement JS
  → express.urlencoded       body limit 1.1 MB
  → sessionMiddleware        (auth.js)  cookie → session row → req.user; idle/absolute expiry; active-time counter
  → csrfProtection           (auth.js)  every POST: _csrf == session token (signed in) or sp_csrf cookie (anonymous)
  → public routes            /, /privacy, /healthz, /signin, /register, /recover…, /demo/reset (hidden; wipes and reseeds, src/demo.js)
  → requireUser              everything below needs a session (GET → redirect to /signin)
  → app routes               (app.js)   validate → query with user_id → track event → 303 redirect (PRG)
  → views                    (views.js) html`` template, auto-escaped, wrapped in layout()
  → notFound / error handler 404 / 413 / 500 pages, no stack traces to the client
```

**Pattern:** every successful POST answers with a **303 redirect** (Post/Redirect/Get). Short confirmation messages travel as `?msg=<code>`. The text for each code is a fixed string in `FLASH` in `views.js`, so user input is never reflected in it. A failed validation re-renders the form with status **422**, an `error-summary` box (`role="alert"`) and the values the user entered.

### Routes

| Method & path | Purpose | Notes |
|---|---|---|
| `GET /` | Redirect to dashboard or sign-in | |
| `GET /privacy`, `GET /healthz` | Privacy notice, health check | Public |
| `GET/POST /signin` | Choose a demo account | Unknown id → 401 |
| `POST /signout` | End session | Logs `session_end` with `active_seconds` |
| `GET/POST /register` | Create simulated account | Display name only; notice must be accepted |
| `GET/POST /recover` | Request recovery link | Shows the link once, in the "simulated outbox" |
| `GET/POST /recover/:token` | Use recovery link | GET only confirms; POST consumes the link and ends all other sessions |
| `GET /dashboard` | Prioritized list | |
| `GET/POST /courses` | List / create course | |
| `GET /courses/:id`, `GET /courses/:id/edit`, `POST /courses/:id` | View / edit course | |
| `POST /courses/:id/delete` | Delete course | Asks to confirm (409) when the course has assignments; `confirm=yes` deletes |
| `POST /courses/:id/sections` | Add section | |
| `POST /sections/:id`, `POST /sections/:id/delete` | Rename / delete section | Assignments stay (`ON DELETE SET NULL`) |
| `GET /assignments/new`, `POST /assignments` | Create assignment | `?course_id=` preselects the course |
| `GET /assignments/:id/edit`, `POST /assignments/:id` | Edit assignment | Sets `user_edited = 1` |
| `POST /assignments/:id/delete` | Delete assignment | |
| `POST /assignments/:id/complete` and `/reopen` | Change status | `return_to` must be on an allow-list |
| `GET/POST /import`, `POST /import/preview`, `GET /import/sample.json` | JSON import | Request body in the `json` field. The preview is a dry run (`applyImport(..., { dryRun: true })`, rolled back) that renders the review pop-up; its **Import** button posts the same JSON to `/import`, plus one `exclude` field per item the user excluded (`c:<course>`, `s:<course>:<section>`, `a:<course>:<assignment>`, positions in the file), which `excludeItems()` removes before `applyImport()` |

---

## 4. Module map

| File | Responsibility | Change it when… |
|---|---|---|
| `src/server.js` | Entry point, binds `HOST:PORT` | You change how the app is hosted |
| `src/config.js` | Environment variables to config | You add a setting |
| `src/app.js` | Routes, validation, ownership checks, event calls | You add a feature or page |
| `src/auth.js` | Sessions, CSRF, `requireUser`, security headers | You replace simulated auth (§7) |
| `src/db.js`, `src/schema.sql` | Opens SQLite, applies the schema, seeds demo accounts, `transaction()` | You change the data model (§5) |
| `src/importer.js` | `validateImport()` (pure), `applyImport()` (one transaction; returns counts and per-item statuses; `dryRun` rolls back) | The import format or merge rules change |
| `src/priority.js` | `classify()`, `prioritize()` | The dashboard order changes |
| `src/analytics.js` | Event catalogue, `track()`, pseudonymous `actorId()` | You add an event or a KPI |
| `src/time.js` | Deadline parsing, formatting, `localNow()` | Time-zone or deadline rules change |
| `src/views.js`, `src/html.js` | Pages, layout, escaping helper | The UI changes |
| `public/styles.css`, `public/app.js` | Responsive styles; file-to-textarea reader; section filter by course | The UI changes; keep pages working without JS |
| `scripts/` | Demo seed, events dump, e2e server | |

---

## 5. Data model (`src/schema.sql`)

| Table | Key columns | Invariants |
|---|---|---|
| `users` | `display_name`, `kind` (`seed` or `simulated`), `privacy_accepted_at` | No e-mail or password columns, by design (DEC-23) |
| `sessions` | `id_hash` (SHA-256 of the cookie), `csrf_token`, `last_seen`, `expires_at`, `active_ms` | The raw cookie value is never stored |
| `recovery_links` | `token_hash`, `expires_at` (15 min), `used_at` | Single use; the raw token is never stored |
| `courses` | `user_id`, `name`, `code`, `external_id`, `user_edited` | `UNIQUE(user_id, external_id)` |
| `sections` | `user_id`, `course_id`, `name`, `external_id`, `user_edited` | `UNIQUE(course_id, external_id)`; cascade-deleted with the course |
| `assignments` | `user_id`, `course_id`, `section_id?`, `title`, `notes?`, `deadline?`, `status` (`open` or `completed`), `completed_at`, `external_id`, `user_edited` | `section_id` is set to NULL when the section is deleted; the section must belong to the same course (enforced in `validateAssignment`) |
| `deleted_imports` | `(user_id, kind, course_external_id, external_id)` | Tombstones, so a re-import does not restore deleted items |
| `events` | `actor`, `type`, `meaningful`, `props` (JSON), `created_at` | No content: `track()` rejects unknown property names and free text |
| `meta` | `analytics_salt` | Created once per database |

**Rules to keep:**

1. **Isolation.** Every query on user data includes `user_id = ?`. Use the `ownCourse`, `ownSection` and `ownAssignment` helpers. When a record is not the user's, answer **404**, never 403.
2. **Deadline format.** Deadlines are stored as `'YYYY-MM-DDTHH:MM'` in local time in `APP_TIMEZONE`. Ordering compares these strings. Do not store UTC instants in this column unless you also change `priority.js` and `time.js`.
3. **Edits are tracked.** Any change a user makes to imported content sets `user_edited = 1`. Status changes do not. The import merge depends on this flag.
4. **Completion is not submission** (PRD §7). Never derive a submission from `status`.

**Migrations.** There is no migration tool yet. `schema.sql` uses `CREATE TABLE IF NOT EXISTS`, which is enough while the schema only grows by new tables. The first time a column changes:

1. Add a `schema_version` key to `meta`.
2. Add numbered SQL files, for example `migrations/002_submission.sql`, applied in order in `openDatabase()`.

---

## 6. Core behaviour

### Dashboard order (`priority.js`, FR-04.2, PM decision Q5)

| Group | Rule | Order within the group |
|---|---|---|
| `overdue` | Open, and the deadline is before now | Deadline ascending, then title, then id |
| `upcoming` | Open, and the deadline is now or later | Deadline ascending, then title, then id |
| `undated` | Open, no deadline | `created_at` ascending |
| `completed` | Completed | `completed_at` descending |

`top` (shown as "Next up") is the first open item. "Now" comes from the injected clock (`createApp({ clock })`), so tests can move time.

### Import merge (`importer.js`)

**Step 1.** `validateImport()` checks the whole file and returns either errors or normalized data. Nothing is written in this step.

**Step 2.** `applyImport()` matches items by external id, in one transaction:

| Situation | Result |
|---|---|
| Tombstone exists | Not restored |
| New item | Created |
| `user_edited` is set | Kept as the user left it |
| Same values | Unchanged |
| Different values | Updated |

The route logs a single `course_imported` event that carries the created counts. Moving an imported assignment to another course clears its `external_id` and writes a tombstone, so a later import cannot create a duplicate.

### Analytics (`analytics.js`, FR-05.1, PM decision Q6)

| Event type | Meaningful | When |
|---|---|---|
| `course_created`, `course_imported` | yes | Manual create, or a successful import |
| `section_created`, `section_edited`, `section_deleted` | yes | |
| `assignment_created`, `assignment_edited`, `assignment_deleted` | yes | |
| `assignment_completed`, `assignment_reopened` | yes | Only when the status actually changes |
| `registration` | no | Simulated account created (KPI-01) |
| `activation` | no | First course of a user, created or imported (KPI-02) |
| `sign_in` | no | Sign-in, registration or recovery |
| `session_end` | no | Sign-out; `active_seconds` counts gaps of 5 minutes or less (KPI-07) |

Course edits and deletions are deliberately not tracked: they are not in the PM's list of meaningful actions. `actor` is `HMAC-SHA256(salt, "user:<id>")`, cut to 24 hex characters.

**Deleting the database `meta` row changes every actor ID.**

---

## 7. Simulated authentication and the way to production

**What is real now:**

- Session tokens and their expiry
- CSRF protection
- Cookie flags
- Data isolation

**What is simulated:**

- Who you are: anyone can choose any account listed on `/signin`.
- Recovery: the link is shown on screen instead of being e-mailed.

The PM decided this for the academic MVP (DEC-23). **Do not deploy this app to a public URL as it is.** The Render demo copy is for the team and the presentation only: synthetic data, `SITE_PASSWORD` as a shared gate, `noindex`, and the hidden Reset demo protected by `DEMO_RESET_CODE`.

To make authentication real later (this needs a new PM decision that reverses DEC-23):

1. **Identity provider.** Add an authentication provider, or e-mail + password with a slow hash (argon2id or scrypt), plus e-mail verification.
2. **Sign-in and registration.**
   - Replace `GET/POST /signin`: no account list; check credentials.
   - Replace `/register`.
   - Keep `startSession()` and `endSession()` unchanged.
3. **Recovery.** Send the link by e-mail instead of `outboxPage()`. Keep the token hashing, single use, expiry and "end all sessions" logic in `app.js`.
4. **Protection.** Add rate limiting on sign-in and recovery. Set `COOKIE_SECURE=true` and serve over HTTPS behind a proxy, configuring `trust proxy` accordingly.
5. **Unchanged.** Isolation, CSRF and analytics stay as they are.
6. **Docs to update:** FR-01.1–FR-01.3, AT-01–AT-05, PRD §8, A-11. Add an e-mail service to constraints C-08 and R-06.

---

## 8. Testing

| Suite | Location | How it works |
|---|---|---|
| Unit | `test/unit/` | Pure functions: time, priority, importer (in-memory DB), HTML escaping |
| Integration | `test/integration/` | `startApp()` in `test/helpers.js` starts the real app with an in-memory DB and a fixed clock (2027-03-09 10:00 Asia/Jerusalem) on a random port. `Client` keeps cookies, reads the CSRF token from the last page, and follows 303 redirects. |
| End-to-end | `test/e2e/` | Playwright with the system Chrome (`channel: "chrome"`), desktop and Pixel 7, fresh DB per run, axe WCAG 2.1 AA |

- **Naming:** test names start with the AT ID they verify.
- **New feature:** add one integration test per new acceptance test (e.g. AT-20 submission record) in the same style.
- **Fixtures:** `fixtures/*.json`.
- **No Chrome installed:** run `npx playwright install chromium` and remove `channel` from `playwright.config.js`.

---

## 9. Next work (from the backlog)

| Backlog / FR | Suggested implementation | Watch out for |
|---|---|---|
| **B-12 / FR-05.2 KPI report** (Must, Final) | A team-only CSV export built from `events`:<ul><li>registrations per month</li><li>activation rate</li><li>2-week return (DEC-09)</li><li>meaningful actions per active user</li><li>average `active_seconds`</li></ul>Run it as a CLI script, e.g. extend `scripts/events.js` | Keep it away from user pages. Don't join events back to users |
| **B-13 / FR-03.4 Submission record** (Should) | Add `submitted_at` and `submission_status` columns through the first migration (§5); a form on the edit page; an `assignment_submitted` meaningful event; an on-time flag computed from `deadline` | Never set it from completion. Add AT-20 |
| **B-15 / FR-04.3 Filtering** (Should) | `GET /dashboard?course=&status=`; filter after `prioritize()`; keep the order | Validate ids against the user's own courses |
| **B-16 / FR-04.4 Completion summary** (Should) | Count completed out of total per course on the dashboard and courses pages (`courseList()` already returns the counts) | |
| **B-14 / FR-03.5 Reminders** (stretch) | In-app only: an "upcoming in 48 h" banner | E-mail conflicts with DEC-23; needs a PM decision |
| **Hosting for the pilot** | A small VM or PaaS with a persistent disk for the SQLite file, HTTPS, `HOST=0.0.0.0` behind a proxy | Real pilot users need real authentication first (§7), or the pilot stays supervised and local |
| **CI** | GitHub Actions: `npm ci && npm test`, then `npx playwright install --with-deps chromium && npm run test:e2e` | Remove `channel: "chrome"` in CI |

---

## 10. Operations notes

- **Backup:** copy `data/study-planner.db` while the app is stopped, or use `sqlite3 .backup` (the database runs in WAL mode, which also writes `-wal` and `-shm` files).
- **Browser caching:** static files are cached for 1 hour, so their URLs carry a content hash (`?v=…`, computed at start-up in `app.js`). Restart the server after changing `public/` and browsers load the new files at once.
- **Logs:** set `LOG_REQUESTS=true` for one line per request. Unexpected errors are written to stderr; users see a generic 500 page.
- **Time zone:** `APP_TIMEZONE` changes how deadlines are shown and how they are compared with "now". Existing stored deadlines are not converted. Set it once, before real data exists.
- **Limits:** import 1 MB; 200 courses / 2,000 assignments per file. The dashboard renders 200 assignments in about 6 ms locally. No pagination yet; add it if a user has more than about 1,000 assignments.

---

## 11. Traceability

| Requirement | Code | Tests |
|---|---|---|
| FR-01.1–FR-01.3 (simulated) | `app.js` (`/signin`, `/register`, `/recover`), `auth.js` | `integration/auth.test.js` (AT-01–AT-05) |
| FR-01.4 isolation | `own*` helpers and `user_id` filters in `app.js` | `integration/isolation.test.js` (AT-06) |
| FR-02.1, FR-02.2 | `app.js` course and section routes, `views.coursePage` | `integration/courses.test.js` (AT-07, AT-08) |
| FR-02.3 | `importer.js`, `/import` | `unit/importer.test.js`, `integration/import.test.js` (AT-09, AT-10) |
| FR-03.1–FR-03.3 | `app.js` assignment routes | `integration/assignments.test.js` (AT-11–AT-14) |
| FR-04.1, FR-04.2 | `priority.js`, `views.dashboardPage` | `unit/priority.test.js`, `integration/dashboard.test.js` (AT-15, AT-16) |
| FR-05.1, NFR-04 | `analytics.js`, `track()` calls | `integration/analytics.test.js` (AT-17, AT-18) |
| NFR-01 (UI part), NFR-02 | `styles.css`, `views.js` | `e2e/mvp.spec.js` (axe, layout), AT-24 in `dashboard.test.js` |

**Planning and product documents** (repository root):

- `KPIS & PRD.docx` (v1.1)
- `01_FRD.xlsx`, `02_Acceptance_Matrix.xlsx`, `03_Backlog_Detailed.xlsx`
- `04_Constraints_and_Resources.xlsx` (DEC-22–DEC-24)
- `DOCUMENTATION_AUDIT.md` §7

## 12. Open decisions for the PM

1. **Reminders (FR-03.5).** The FRD says "e-mail reminders", which DEC-23 rules out. Confirm in-app reminders or drop them.
2. **Pilot hosting and authentication.** A pilot with about 20 remote students needs a hosted app. Simulated authentication is not safe on a public URL. The choice is between a supervised local pilot and approving real authentication.
3. **KPI report format and audience** (FR-05.2): confirm "CSV for the team only".
