# Architecture and technology choices (DEC-24)

| Concern | Choice | Why |
|---|---|---|
| Runtime | Node.js 24 (ES modules) | One language for the server and the scripts. Free, and runs locally on Linux, macOS and Windows. |
| Web framework | Express 5 | Small and well known. It is the only runtime dependency. |
| Database | SQLite through the built-in `node:sqlite` | No database server and no native add-on to compile. The file lives in `data/`. Foreign keys are on and WAL mode is used. |
| UI | Server-rendered HTML with automatic escaping (`src/html.js`), one CSS file, and a small script used only for progressive enhancement | Works without JavaScript. Accessible form controls, a responsive layout, and a strict CSP (`script-src 'self'`) are easy to keep. |
| Authentication | **Simulated** (DEC-23) on top of real server-side sessions | The PM scope correction forbids real credentials. Sessions, CSRF protection and data isolation are still real, so data separation can be demonstrated. |
| Tests | `node:test` (unit and HTTP integration, in-memory DB) and Playwright with axe (browser, desktop and mobile) | No extra test runner for the main suite. The browser tests use the installed Chrome. |
| Paid services | None | Constraints C-03 and C-08. No auth provider and no e-mail service. |

## Layout

```
src/
  server.js      entry point (binds 127.0.0.1 by default)
  app.js         routes; every query filters on the signed-in user
  auth.js        sessions, CSRF, security headers
  db.js, schema.sql
  importer.js    schema v1 validation + merge rules
  priority.js    dashboard ordering
  analytics.js   pseudonymous, content-free events
  views.js, html.js, time.js
public/          styles.css, app.js
fixtures/        sample and invalid import files
schema/          JSON Schema of the import format
scripts/         seed-demo.js, events.js, e2e-server.js
test/            unit/, integration/, e2e/
```

## Security and privacy

- **Sessions:**
  - The session cookie is random (256 bits). The database stores only its SHA-256 hash.
  - The cookie is `HttpOnly` and `SameSite=Lax`, and also `Secure` when `COOKIE_SECURE=true`.
  - Sessions end after 120 minutes idle, or 12 hours in total.
- **CSRF:** every POST needs a CSRF token. That is the session token when signed in, and a `SameSite=Strict` double-submit cookie before sign-in.
- **Data isolation:** each course, section and assignment is loaded with `WHERE id = ? AND user_id = ?`. A record that belongs to someone else returns 404, which does not reveal that it exists. A section must belong to the chosen course.
- **Input handling:**
  - All SQL is parameterized and all output is escaped.
  - The request body limit is 1.1 MB.
  - Redirect targets are checked against an allow-list.
  - A failed request shows a generic error page; no stack trace reaches the browser.
- **Security headers:** CSP, `X-Frame-Options: DENY`, `nosniff`, a referrer policy, and no `X-Powered-By`.
- **Analytics:**
  - The actor ID is an HMAC-SHA256 of the user ID, with a random salt generated once per database (no secret in the repository).
  - Only the event type and numeric or code properties are stored. Names, titles, notes and deadlines are never stored, and page views are not logged.
- **Not production security.** Anyone who can reach the app can choose any demo account. The app is meant for a local demo on `127.0.0.1` with synthetic data.
