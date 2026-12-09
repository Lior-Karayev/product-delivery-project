# Study Planner: academic MVP

This is a working MVP of the Study Planner web app, built for the *Product Delivery and Management* course (issue #3). It follows the PRD v1.1, the FRD and the acceptance matrix of planning baseline v3 (PR #2), plus the PM decisions DEC-22 (MVP questions, option A) and DEC-23 (simulated authentication).

> ⚠️ **Authentication is simulated.** There is no real registration, e-mail or password. You pick a demo account or create a simulated one with a made-up name. Recovery links are shown in an on-screen "simulated outbox", and nothing is e-mailed. Data separation between demo users is enforced, but this is **not production security**. Use synthetic data only.

## What the MVP does

| Area | Features | Requirements |
|---|---|---|
| Accounts (simulated) | <ul><li>Demo accounts "Demo Student A/B"</li><li>Create a simulated account (display name; accepting the Privacy Policy, shown in a pop-up, is required)</li><li>Sign out</li><li>One-time recovery link in a simulated outbox</li><li>Each user sees only their own data</li></ul> | FR-01.1–FR-01.4 |
| Courses and sections | <ul><li>Create, edit and delete courses; deleting a course with assignments asks for confirmation</li><li>Free, named sections: create, rename, delete (the section's assignments stay in the course)</li></ul> | FR-02.1, FR-02.2 |
| JSON import | <ul><li>Schema v1 of the browser-extension export</li><li>Choose or drop the file, then review a preview pop-up (collapsible courses with their sections and assignments, and what will be new, updated or kept) before choosing **Import** or **Cancel**</li><li>**Exclude** any course, section or assignment in the preview to leave it out (excluding a course or section excludes everything in it; existing data is never deleted)</li><li>Validation with clear errors and no partial writes</li><li>Re-import creates no duplicates, keeps the user's edits, and does not restore deleted items</li></ul> | FR-02.3 |
| Assignments | <ul><li>Title and course required; section, deadline (date with optional time) and notes optional</li><li>Edit, delete, complete and reopen</li><li>Completion is not submission</li></ul> | FR-03.1–FR-03.3 |
| Dashboard | <ul><li>Order: overdue → upcoming by nearest deadline → undated → completed</li><li>The most urgent open item is highlighted as "Next up"</li><li>Each item shows the course, the section, and the deadline with a relative label (red when overdue, amber within 3 days)</li><li>A "Your courses" panel with open counts (PRD FR-04: relevant courses)</li></ul> | FR-04.1, FR-04.2 |
| Analytics | Pseudonymous, content-free events: <ul><li>Meaningful actions (A-09): course create/import, section and assignment create/edit/delete, complete/reopen</li><li>Supporting events: registration, activation, sign-in, session time</li><li>Page views are not logged</li></ul> | FR-05.1, NFR-04 |
| UI | Responsive (phone and desktop), keyboard accessible, works without JavaScript | NFR-01, A-12 |

**Not built (Post-MVP, by decision):**

- submission record
- reminders
- filtering
- completion summary
- KPI report
- the browser extension itself

## Prerequisites

- **Node.js 22.13 or later** (tested on 24.16). The built-in `node:sqlite` module is used, so there is no database server to install.
- For the browser tests only: Google Chrome, or run `npx playwright install chromium` and remove `channel: "chrome"` from `playwright.config.js`.

## Install and run

```bash
cd study-planner-app
npm install
cp .env.example .env        # optional; defaults work without it
npm run seed:demo           # optional: sample courses for Demo Student A, a small course for Demo Student B
npm start                   # http://127.0.0.1:3000
```

- **Configuration** (`.env`): `PORT`, `HOST`, `DATABASE_PATH` (default `data/study-planner.db`), `APP_TIMEZONE` (default `Asia/Jerusalem`), `COOKIE_SECURE`, session timeouts, and for a shared copy `DEMO_RESET_CODE`, `SEED_DEMO_ON_START` and `SITE_PASSWORD` (see `.env.example`). No secrets are needed to run it locally.
- **Database setup:** the schema (`src/schema.sql`) is applied automatically at start. To reset everything, delete the `data/` folder, or use **Reset demo** (below).

### Reset demo (hidden)

Select the words **Synthetic data only** at the end of the footer (they look like plain text), or open `/demo/reset`. Tick the confirmation (and type the reset code when `DEMO_RESET_CODE` is set), then select **Reset demo**. Every account, course, assignment, session and analytics event is deleted, and Demo Student A and Demo Student B are loaded with their starting data, as after `npm run seed:demo`. Use it just before the presentation. Five wrong codes lock the page for 15 minutes.

## Deploy to Render (free)

The repository root has a Render Blueprint, `render.yaml`, for one free web service in Frankfurt that deploys `main`.

1. Sign in at https://dashboard.render.com with GitHub and allow Render to read this repository.
2. Choose **New → Blueprint**, pick the repository and select **Apply**.
3. When asked, enter `DEMO_RESET_CODE` (the code for Reset demo) and, to keep strangers out, `SITE_PASSWORD` (any user name works in the browser's prompt; leave it empty for an open site).
4. Wait for the first deploy (2–3 minutes) and share the `https://study-planner-demo….onrender.com` address and the site password with your team.

What to expect on the free plan:

- After 15 minutes without visitors the service sleeps; the next visit takes about 30–60 seconds to load.
- There is no persistent disk: each sleep or redeploy wipes the data. On start the demo data is loaded again, so Demo Student A and B are always there, but accounts created by visitors do not last between sessions.
- Every push to `main` redeploys automatically.
- Pages send `X-Robots-Tag: noindex`, so search engines do not list the site. Sign-in is still simulated (DEC-23): use synthetic data only.

## Tests

```bash
npm test            # unit + HTTP integration tests (in-memory database)
npm run test:e2e    # Playwright: desktop + mobile, includes axe accessibility checks
npm run events      # print the stored analytics events (to inspect AT-17 / AT-18 by hand)
```

Results and AT-by-AT evidence: [`docs/ACCEPTANCE_RESULTS.md`](docs/ACCEPTANCE_RESULTS.md).

## Demo walk-through (about 5 minutes)

1. **Start the app.** Open http://127.0.0.1:3000. The sign-in card explains that sign-in is simulated (no password).
2. **Create a simulated account.** Choose **Create a simulated account**, type a made-up name (e.g. "Demo Student 7"), open the **Privacy Policy** link (it opens in a pop-up), choose **Accept and close** and create the account. The button stays disabled until the name is valid and the policy is accepted. The dashboard shows an empty state.
3. **Import.** Open **Import** and choose (or drop) `fixtures/sample-import.json`. A preview pop-up lists the 2 courses with their sections and assignments; select **Import**. The summary shows 2 courses, 3 sections and 5 assignments added. Without JavaScript, paste the JSON under "Paste the JSON instead" and select **Preview import**.
4. **Dashboard.** The items are ordered by deadline, the undated item is last, and "Next up" is highlighted. Select **Complete** on the top item: it moves to *Completed*.
5. **Courses → Product Delivery and Management.**
   - Rename the "Week 1" section.
   - Edit "Homework 1" and change its title or deadline.
   - Import the same file again. Nothing is duplicated, and the edit is reported as "kept with your edits".
6. **Validation.** Import `fixtures/invalid-wrong-version.json` or `fixtures/invalid-malformed.json`. A clear error appears and nothing changes.
7. **Account isolation.** Sign out and continue as **Demo Student B**: none of the first user's data is visible. Opening a URL of the first user's course (e.g. `/courses/1`) shows "Not found".
8. **Simulated recovery.** On the sign-in page, choose **Lost access? Simulated recovery**, pick an account and open the link from the simulated outbox. It works once; a second use is rejected.
9. **Analytics.** Run `npm run events` to see the pseudonymous, content-free events.

## Documentation

- [`docs/TECHNICAL_HANDOFF.md`](docs/TECHNICAL_HANDOFF.md): handoff for the next developer: request flow, data model invariants, how to replace simulated auth, next backlog items.
- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md): stack, structure, security and privacy design.
- [`docs/ARCHITECTURE_PROPOSALS.md`](docs/ARCHITECTURE_PROPOSALS.md): proposed next architecture steps (for team review, not implemented).
- [`docs/IMPORT_SCHEMA.md`](docs/IMPORT_SCHEMA.md) and [`schema/`](schema/): JSON import format v1.
- [`docs/ACCEPTANCE_RESULTS.md`](docs/ACCEPTANCE_RESULTS.md): test results against AT-01–AT-18.
- Project documents (PRD, FRD, acceptance matrix, backlog, plan): the repository root.

## Assumptions made during implementation

- **Deadlines** are stored as local wall time in `APP_TIMEZONE`. A date without a time means 23:59 that day. Import values with an offset or `Z` are converted to that zone.
- **Course edits and deletions** are not analytics events, because they are not in the PM list of meaningful actions. Section and assignment edits are.
- **Moving an imported assignment to another course** detaches it from the import, so a re-import does not duplicate it.
- **Deleted imported items** are remembered per account, so a re-import does not bring them back.
- **The app binds to 127.0.0.1 by default.** It is meant for a local demo, not public hosting.

## Known limitations

- Simulated authentication: anyone who can reach the app can choose any listed demo account. On a shared deployment, set `SITE_PASSWORD`.
- No KPI report yet (FR-05.2, Final release). Events can be inspected with `npm run events`.
- Reminders (FR-03.5) are written in the FRD as e-mail reminders. Under DEC-23 there is no e-mail, so if they are built later they need to be in-app.
