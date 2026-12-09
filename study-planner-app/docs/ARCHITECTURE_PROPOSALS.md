# Architecture proposals (for team review)

**Status:** proposals only. Nothing in this file is implemented yet. Each item needs a team decision (and a PM decision where marked) before work starts.
**Context:** MVP on `feature/mvp-app`, architecture as in [`ARCHITECTURE.md`](ARCHITECTURE.md) (DEC-24), handoff notes in [`TECHNICAL_HANDOFF.md`](TECHNICAL_HANDOFF.md).

The current architecture suits an 8-week academic MVP. It is small (one runtime dependency), server-rendered, works without JavaScript, isolates data per user and is well tested. The proposals below are about the **next step**: a pilot with about 20 real students (PT-1, PT-2), then the final release (FR-05.2 KPI report, Should items). They are ordered by priority.

| # | Proposal | Why (PRD / FRD link) | Effort | When |
|---|---|---|---|---|
| 1 | Do not count no-op re-imports as meaningful actions | KPI-04 correctness | XS | **Before the pilot** |
| 2 | Versioned database migrations | NFR-05; B-13 needs new columns | S | **Before the pilot** |
| 3 | A user-scoped data-access layer | FR-01.4 / NFR-03 defence in depth | M | Before the pilot |
| 4 | KPI report built on SQL views | FR-05.2 / AT-19, KPI-01/02/04/07 | S | Final release |
| 5 | Pluggable authentication behind one interface | NFR-03; reversing DEC-23 later | M | Needs a PM decision |
| 6 | Direct import API for the browser extension | PT-1 activation, NFR-01 | M | After the pilot starts |
| 7 | Time zone per user | Correct deadlines and ordering for every user | S | Before users in other time zones |
| 8 | Deployment and CI | NFR-06, pilot hosting | S | Before the pilot |

---

## 1. Do not count no-op re-imports as meaningful actions (bug-level, small)

**Today:** `POST /import` always records a meaningful `course_imported` event (`src/app.js`, import route), even when the file changed nothing ("2 already up to date …"). A student who re-syncs every day would look highly engaged without doing anything.
**Effect:** inflates **KPI-04** (meaningful actions per active user) and the PT-2 "returned and performed a meaningful action" check.
**Proposal:** record `course_imported` only when `created + updated > 0` in the summary. Otherwise record a non-meaningful `import_noop` event, or nothing. Add a case to the AT-17 integration test.
**Note:** this is a one-line change plus a test. It is listed here rather than fixed because it changes how the A-09 definition is applied. Please confirm with the PM.

## 2. Versioned database migrations

**Today:** `schema.sql` runs with `CREATE TABLE IF NOT EXISTS` at every start. That works only while the schema never changes. The first Post-MVP feature (B-13 submission record: `submitted_at`, `submission_status`) needs `ALTER TABLE`.
**Proposal:**
- Add `migrations/001_initial.sql`, `002_submission.sql` and so on, plus a `schema_migrations(version, applied_at)` table.
- Apply each pending migration once, inside a transaction, at start-up (about 30 lines in `db.js`; no new dependency).
- Back up the database file before migrating; the WAL notes are in the handoff (§10).

**Why now:** once pilot users have real data, "delete `data/` to reset" is no longer an option (NFR-05).

## 3. A user-scoped data-access layer

**Today:** `app.js` (about 400 lines) mixes routes, validation and SQL. Isolation depends on every query remembering `AND user_id = ?`. The tests catch a missing filter (one of the eight deliberate defects was exactly this), but only for the routes they cover.
**Proposal:**
- Split into `routes/` (HTTP only), `services/` (validation, rules, analytics calls) and `repo/`.
- `repo.forUser(uid)` returns an object whose methods (`courses.get(id)`, `assignments.list()`, …) always add the owner filter. No route ever writes raw SQL.
- Add a unit test that scans `repo/` and fails if a user-owned table is queried without `user_id`.

**Benefit:** isolation (FR-01.4) is guaranteed by the structure, not by discipline. New Should features (B-15 filtering, B-16 summary) become small service functions, and the routes stay thin.

## 4. KPI report built on SQL views (FR-05.2)

**Proposal:** define the KPIs once, as SQL views over `events`:
- `kpi_registrations_monthly` (KPI-01)
- `kpi_activation`
- `kpi_return_2w` (DEC-09 indicator) and later `kpi_return_4w` (KPI-02, PT-2)
- `kpi_meaningful_per_active_weekly` (KPI-04)
- `kpi_session_duration` (KPI-07)

`scripts/kpi-report.js` exports the views as CSV for the team only; there is no route in the web app. AT-19 checks the views against a fixed fixture of events.
**Why views:** one definition for the report, the tests and any future dashboard. The A-09 definition of a meaningful action lives in one place.

## 5. Pluggable authentication (needs a PM decision)

**Today:** simulated auth is spread across the `/signin`, `/register` and `/recover` routes (DEC-23).
**Proposal:** an `AuthProvider` interface (`listSignInOptions`, `register`, `verify`, `startRecovery`, `completeRecovery`) with one implementation, `SimulatedAuth`, which behaves exactly as today. A real provider (e-mail magic link, or the university's SSO/OIDC) is then a second implementation selected in `.env`. Sessions, CSRF and isolation do not change.
**Why:** a real pilot with students at home needs real accounts. This keeps that change in one module and keeps AT-01–AT-05 valid for both modes.
**Decision needed:** reversing DEC-23 for the pilot. Then update FR-01.1–FR-01.3, AT-01–AT-05, PRD §8, and the constraints for an e-mail service (C-08).

## 6. Direct import API for the browser extension

**Today:** the student exports a file from the extension, then uploads or pastes it (FR-02.3).
**Proposal:** `POST /api/v1/import` accepts the same schema v1 JSON, authenticated with a per-user import token that can be revoked (shown on an "Connect extension" page). The importer is already idempotent and keeps user edits, so the extension can sync with one click or on a schedule without creating duplicates.
**Why:** PT-1 (at least 80% create or import a course) and NFR-01 (minimal onboarding). Removing the file step is the biggest friction cut we can make.
**Watch out:** CORS limited to the extension origin, rate limiting, a separate CSRF model for token requests, and no content in the analytics events.

## 7. Time zone per user

**Today:** one global `APP_TIMEZONE`. Deadlines are stored as local wall time and compared with "now" in that zone.
**Proposal:** store `users.time_zone` (default: the browser's zone, or `Asia/Jerusalem`) and compute "now" per request for the signed-in user. Stored deadlines can stay as wall time, because a deadline is a local promise ("Sunday 23:59").
**Why:** a pilot student abroad, or on exchange, would otherwise see "Overdue" at the wrong time, and FR-04.2's ordering would be wrong for that student.

## 8. Deployment and CI

- **Pilot hosting:**
  - one container (`Dockerfile`, Node 24, `npm ci --omit=dev`)
  - SQLite on a persistent volume, with continuous backup (for example Litestream to object storage)
  - HTTPS through the platform proxy, `COOKIE_SECURE=true`, `trust proxy` set correctly

  SQLite is enough for 20–200 users (NFR-06 is a design review only). Once proposal 3 is in place, moving to Postgres later is a change to the data-access layer only.
- **CI:**
  - GitHub Actions on every PR: `npm ci && npm test`, then the Playwright suite with bundled Chromium (no `channel: "chrome"`).
  - Make the e2e port configurable (`E2E_PORT`, default 3100). Today it is hard-coded, and the suite refuses to start when another local app uses port 3100.
- **Observability:** structured JSON logs (request ID, status, duration) and an error counter. Keep `/healthz`. No user content in the logs (NFR-04).

---

## What we recommend keeping as it is

- **Server-rendered HTML with progressive enhancement.** It is fast (6 ms for 200 assignments), accessible (axe AA clean) and works without JavaScript. A single-page-app rewrite would add cost and give no user value at this stage.
- **Content-free, pseudonymous analytics** with an allow-list of event properties. This is a privacy strength (NFR-04) and a good story for institutions (KPI-05 later).
- **Idempotent import with tombstones and `user_edited` flags.** It is the foundation for proposal 6.
- **Test names that start with the AT ID.** They give traceability from the PRD to the code for free.
