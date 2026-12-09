# MVP acceptance results

**Run:** 2026-12-03 · Node.js v24.16.0 · Linux · Google Chrome (Playwright `channel: chrome`)
**Re-run:** 2026-12-09 after the UI design polish: same results (44 + 10 passed, axe clean). After the privacy-policy change (checkbox + pop-up): 44 + 14 passed; new browser tests cover AT-18 in the pop-up, the disabled "Create simulated account" button, and the server-side refusal with JavaScript turned off. After the import preview (dry run + pop-up): 45 + 18 passed; new tests cover the preview (nothing written, no events, statuses, kept edits), Cancel, the collapsible courses and the import without JavaScript. After the import redesign: 45 + 20 passed; a new test drops a file on the drop zone (and next to it, where the browser must not open the file). After adding exclusions to the preview: 47 + 22 passed (unit test of the filter, integration test of an import with exclusions and of excluding everything, browser test of the red excluded state and the disabled Import button). The browser suite was run on port 3177 because another local app was using 3100.
**Baseline:** v3 (`../02_Acceptance_Matrix.xlsx`). AT-01–AT-05 were reworded for simulated authentication (DEC-23); the IDs are unchanged.

| Suite | Command | Result |
|---|---|---|
| Unit + HTTP integration | `npm test` | **47 passed, 0 failed** |
| Browser end-to-end (desktop + mobile) | `npm run test:e2e` | **22 passed, 0 failed** (11 tests × 2 viewports) |

The test names start with the AT ID they verify. To check that the tests can fail, each of eight deliberate defects was introduced into the code and caught by at least one test:

- the user filter removed from a query
- the priority order swapped
- import overwriting the user's edits
- CSRF disabled
- reusable recovery links
- no delete confirmation
- a wrong analytics flag
- deleting a section deleting its assignments

## MVP gate AT-01–AT-18

| AT | Requirement | Verified by | Result |
|---|---|---|---|
| AT-01 | FR-01.1 simulated registration | `integration/auth.test.js`; e2e demo flow | Pass |
| AT-02 | FR-01.1 invalid registration (empty name, e-mail-like name, notice not accepted) | `integration/auth.test.js` | Pass |
| AT-03 | FR-01.2 sign in / sign out / protected page | `integration/auth.test.js`; e2e demo flow | Pass |
| AT-04 | FR-01.2 unknown account, forged or expired session | `integration/auth.test.js` | Pass |
| AT-05 | FR-01.3 simulated recovery (outbox, single use, expiry, other sessions ended) | `integration/auth.test.js`; e2e recovery | Pass |
| AT-06 | FR-01.4 account isolation (reads and direct writes) | `integration/isolation.test.js` | Pass |
| AT-07 | FR-02.1 course CRUD, delete confirmation | `integration/courses.test.js`; e2e delete test | Pass |
| AT-08 | FR-02.2 sections: create, rename, delete, move an assignment | `integration/courses.test.js` | Pass |
| AT-09 | FR-02.3 valid import, re-import without duplicates, edit kept | `integration/import.test.js`; `unit/importer.test.js`; e2e demo flow | Pass |
| AT-10 | FR-02.3 malformed file and wrong version: error, no change | `integration/import.test.js`; `unit/importer.test.js` | Pass |
| AT-11 | FR-03.1 undated assignment | `integration/assignments.test.js` | Pass |
| AT-12 | FR-03.1 missing title | `integration/assignments.test.js` | Pass |
| AT-13 | FR-03.2 change the deadline, delete | `integration/assignments.test.js` | Pass |
| AT-14 | FR-03.3 complete and reopen persist; not a submission | `integration/assignments.test.js`; e2e demo flow | Pass |
| AT-15 | FR-04.1 dashboard content and empty state | `integration/dashboard.test.js` | Pass |
| AT-16 | FR-04.2 order overdue → upcoming → undated → completed; top item highlighted | `integration/dashboard.test.js`; `unit/priority.test.js`; e2e demo flow | Pass |
| AT-17 | FR-05.1 meaningful events, pseudonymous ID, browsing not counted | `integration/analytics.test.js` | Pass |
| AT-18 | NFR-04 Privacy Policy (checkbox + pop-up) must be accepted before the account exists, acceptance stored, no content in events | `integration/analytics.test.js`; e2e policy test | Pass |

**Gate (DEC-05):** all 18 tests pass and no critical defect is known.

## Other checks

- **AT-24 (NFR-02, Final gate, checked early):** a dashboard with 200 assignments rendered in **6 ms** locally, against a limit of 2 s.
- **Accessibility:** axe (WCAG 2.1 A/AA) found no serious or critical violations on the following pages, on desktop and mobile:
  - sign-in, registration, recovery, privacy
  - empty and filled dashboard, courses, course page
  - assignment form with errors
- **Responsive layout:** no horizontal scrolling at 412 px width (Pixel 7) on the dashboard and the courses page.
- **Security:**
  - CSRF rejection is tested.
  - Cookie flags and security headers are tested.
  - There is no open redirect.
  - Over-size requests are refused (413).

## Not covered / limitations

- **AT-25** (pilot usability, NFR-01) needs real pilot users. It is not part of the MVP gate.
- **AT-19–AT-23** (KPI report and the Should features) are Post-MVP and not implemented.
- **Authentication is simulated** and is not production security (DEC-23).
- **Manual check:** a manual walk-through with a screen reader has not been done; only automated axe checks ran.
