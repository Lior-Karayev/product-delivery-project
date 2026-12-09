// Express application. Every route that reads or changes user data filters on req.user.id, and a
// resource that belongs to another user answers 404 (its existence is not revealed): FR-01.4.
import path from "node:path";
import fs from "node:fs";
import express from "express";
import { openDatabase, transaction } from "./db.js";
import { loadConfig } from "./config.js";
import {
  sessionMiddleware, csrfProtection, requireUser, securityHeaders, sitePasswordGate,
  startSession, endSession, endAllSessions, randomToken, sha256,
} from "./auth.js";
import { track, trackActivationIfFirst } from "./analytics.js";
import { validateImport, applyImport, excludeItems, parseExcludes } from "./importer.js";
import { prioritize } from "./priority.js";
import { resetDemo } from "./demo.js";
import { localNow, deadlineFromForm } from "./time.js";
import * as V from "./views.js";

const RECOVERY_MINUTES = 15;
const NAME_RE = /^[\p{L}\p{N} .'-]+$/u;

export function createApp(options = {}) {
  const cfg = { ...loadConfig(), ...options.config };
  const db = options.db || openDatabase(cfg.databasePath);
  const clock = options.clock || (() => new Date());
  const now = () => localNow(cfg.timeZone, clock());
  const app = express();
  app.locals.db = db;
  app.locals.cfg = cfg;
  app.disable("x-powered-by");
  app.set("trust proxy", false);

  // Static files are cached by browsers; a content hash in their URLs makes every change load at once.
  const assetVersion = sha256(["app.js", "styles.css"].map((f) => fs.readFileSync(path.join(cfg.root, "public", f))).join("")).slice(0, 10);
  const page = (req, res, title, body, status = 200) =>
    res.status(status).type("html").send(String(V.layout({ title, user: req.user, csrf: req.csrfToken, body, msg: req.query.msg, path: req.path, assetVersion })));
  const fail = (req, res, status, message) => page(req, res, "Error", V.errorPage(status, message), status);
  const notFound = (req, res) => fail(req, res, 404, "This page does not exist, or it belongs to another account.");

  if (cfg.logRequests) app.use((req, res, next) => { console.log(req.method, req.path); next(); });
  app.use(securityHeaders);
  app.use(sitePasswordGate(cfg.sitePassword));
  app.use("/static", express.static(path.join(cfg.root, "public"), { maxAge: "1h", index: false }));
  app.use(express.urlencoded({ extended: false, limit: "1100kb", parameterLimit: 5000 }));
  app.use(sessionMiddleware(db, cfg));
  app.use(csrfProtection(fail));

  // ------------------------------------------------------------------ helpers
  const str = (v) => (typeof v === "string" ? v : "");
  const intId = (v) => (/^\d{1,12}$/.test(String(v)) ? Number(v) : null);
  const ownCourse = (uid, id) => db.prepare("SELECT * FROM courses WHERE id = ? AND user_id = ?").get(intId(id), uid);
  const ownSection = (uid, id) => db.prepare("SELECT * FROM sections WHERE id = ? AND user_id = ?").get(intId(id), uid);
  const ownAssignment = (uid, id) => db.prepare("SELECT * FROM assignments WHERE id = ? AND user_id = ?").get(intId(id), uid);
  const iso = () => clock().toISOString();
  const safeReturn = (v, fallback) => (/^\/(dashboard|courses\/\d{1,12}|assignments\/\d{1,12}\/edit)$/.test(str(v)) ? v : fallback);
  const accounts = () => db.prepare("SELECT id, display_name, kind FROM users ORDER BY kind = 'seed' DESC, id").all();
  const assignmentRows = (uid, where = "", ...params) => db.prepare(`
      SELECT a.*, c.name AS course_name, s.name AS section_name
      FROM assignments a JOIN courses c ON c.id = a.course_id LEFT JOIN sections s ON s.id = a.section_id
      WHERE a.user_id = ? ${where}`).all(uid, ...params);
  const tombstone = (uid, kind, courseExt, ext) => {
    if (!courseExt || !ext) return;
    db.prepare("INSERT OR IGNORE INTO deleted_imports (user_id, kind, course_external_id, external_id, deleted_at) VALUES (?, ?, ?, ?, ?)")
      .run(uid, kind, courseExt, ext, iso());
  };

  function validateCourse(body) {
    const values = { name: str(body.name).trim(), code: str(body.code).trim() };
    const errors = [];
    if (!values.name) errors.push("Enter a course name.");
    else if (values.name.length > 120) errors.push("The course name must be 120 characters or fewer.");
    if (values.code.length > 40) errors.push("The course code must be 40 characters or fewer.");
    return { values, errors };
  }

  function validateSectionName(name) {
    const v = str(name).trim();
    if (!v) return { error: "Enter a section name." };
    if (v.length > 80) return { error: "The section name must be 80 characters or fewer." };
    return { value: v };
  }

  function validateAssignment(uid, body) {
    const values = {
      title: str(body.title).trim(), course_id: str(body.course_id), section_id: str(body.section_id),
      deadline_date: str(body.deadline_date).trim(), deadline_time: str(body.deadline_time).trim(), notes: str(body.notes).trim(),
    };
    const errors = [];
    if (!values.title) errors.push("Enter a title.");
    else if (values.title.length > 200) errors.push("The title must be 200 characters or fewer.");
    const course = ownCourse(uid, values.course_id);
    if (!course) errors.push("Choose one of your courses.");
    let section = null;
    if (values.section_id) {
      section = ownSection(uid, values.section_id);
      if (!section || !course || section.course_id !== course.id) errors.push("The section must belong to the chosen course.");
    }
    const deadline = deadlineFromForm(values.deadline_date, values.deadline_time);
    if (deadline && deadline.error) errors.push(deadline.error);
    if (values.notes.length > 2000) errors.push("Notes must be 2000 characters or fewer.");
    return {
      values, errors,
      data: { title: values.title, course_id: course?.id, section_id: section?.id ?? null, deadline: deadline?.error ? null : deadline, notes: values.notes || null },
    };
  }

  // ------------------------------------------------------------------ public pages
  app.get("/", (req, res) => res.redirect(303, req.user ? "/dashboard" : "/signin"));
  app.get("/privacy", (req, res) => page(req, res, "Privacy Policy", V.privacyPage()));
  app.get("/healthz", (req, res) => res.type("text").send("ok"));

  // ------------------------------------------------------------------ hidden demo reset (presentation helper)
  // Deletes every account and all data, then loads the demo data again. Linked only from the footer's
  // "Synthetic data only". When DEMO_RESET_CODE is set the code must be entered; 5 wrong codes lock it for 15 minutes.
  const resetFails = [];
  const recentFails = () => { const cut = clock().getTime() - 15 * 60000; while (resetFails.length && resetFails[0] < cut) resetFails.shift(); return resetFails.length; };
  const resetView = (req, res, error, status = 200) =>
    page(req, res, "Reset demo", V.resetDemoPage({ csrf: req.csrfToken, needsCode: Boolean(cfg.demoResetCode), error }), status);
  app.get("/demo/reset", (req, res) => resetView(req, res));
  app.post("/demo/reset", (req, res) => {
    if (cfg.demoResetCode) {
      if (recentFails() >= 5) return resetView(req, res, "Too many wrong codes. Try again in 15 minutes.", 429);
      if (sha256(str(req.body.code)) !== sha256(cfg.demoResetCode)) {
        resetFails.push(clock().getTime());
        return resetView(req, res, "That reset code is not correct.", 403);
      }
    }
    if (str(req.body.confirm) !== "yes") return resetView(req, res, "Tick the box to confirm that everything will be deleted.", 422);
    resetDemo(db, cfg, clock);
    req.session = null; // its account no longer exists: drop the cookie without recording a session_end event
    endSession(db, cfg, req, res);
    res.redirect(303, "/signin?msg=demo_reset");
  });

  // ------------------------------------------------------------------ simulated authentication (DEC-23)
  app.get("/signin", (req, res) => {
    if (req.user) return res.redirect(303, "/dashboard");
    page(req, res, "Sign in", V.signinPage({ accounts: accounts(), csrf: req.csrfToken }));
  });

  app.post("/signin", (req, res) => {
    const user = db.prepare("SELECT id FROM users WHERE id = ?").get(intId(req.body.account_id));
    if (!user) {
      return page(req, res, "Sign in", V.signinPage({ accounts: accounts(), csrf: req.csrfToken, error: "That demo account does not exist. Choose one from the list." }), 401);
    }
    if (req.session) endSession(db, cfg, req, res);
    startSession(db, cfg, res, user.id);
    track(db, user.id, "sign_in");
    res.redirect(303, "/dashboard");
  });

  app.post("/signout", (req, res) => {
    endSession(db, cfg, req, res);
    res.redirect(303, "/signin?msg=signed_out");
  });

  app.get("/register", (req, res) => page(req, res, "Create a simulated account", V.registerPage({ csrf: req.csrfToken })));

  app.post("/register", (req, res) => {
    const values = { display_name: str(req.body.display_name).trim().replace(/\s+/g, " "), accept_privacy: req.body.accept_privacy === "yes" };
    const errors = [];
    const n = values.display_name;
    if (!n) errors.push("Enter a display name.");
    else if (n.includes("@")) errors.push("Use a made-up display name, not an e-mail address.");
    else if (n.length < 2 || n.length > 40) errors.push("The display name must be 2–40 characters.");
    else if (!NAME_RE.test(n)) errors.push("Use letters, digits, spaces and . ' - only.");
    if (!values.accept_privacy) errors.push("Accept the Privacy Policy to create an account.");
    if (errors.length) return page(req, res, "Create a simulated account", V.registerPage({ csrf: req.csrfToken, values, errors }), 422);
    const t = iso();
    const r = db.prepare("INSERT INTO users (display_name, kind, privacy_accepted_at, created_at) VALUES (?, 'simulated', ?, ?)").run(n, t, t);
    const id = Number(r.lastInsertRowid);
    track(db, id, "registration");
    if (req.session) endSession(db, cfg, req, res);
    startSession(db, cfg, res, id);
    track(db, id, "sign_in");
    res.redirect(303, "/dashboard?msg=welcome");
  });

  app.get("/recover", (req, res) => page(req, res, "Simulated recovery", V.recoverPage({ accounts: accounts(), csrf: req.csrfToken })));

  app.post("/recover", (req, res) => {
    const account = db.prepare("SELECT id, display_name FROM users WHERE id = ?").get(intId(req.body.account_id));
    if (!account) return page(req, res, "Simulated recovery", V.recoverPage({ accounts: accounts(), csrf: req.csrfToken, error: "Choose a demo account from the list." }), 422);
    const token = randomToken();
    const t = Date.now();
    db.prepare("INSERT INTO recovery_links (token_hash, user_id, created_at, expires_at) VALUES (?, ?, ?, ?)")
      .run(sha256(token), account.id, t, t + RECOVERY_MINUTES * 60 * 1000);
    // The raw token is shown once, in the simulated outbox; only its hash is stored.
    page(req, res, "Simulated outbox", V.outboxPage({ account, link: `/recover/${token}`, minutes: RECOVERY_MINUTES }));
  });

  const recoveryRow = (token) => {
    if (!/^[A-Za-z0-9_-]{20,100}$/.test(token)) return null;
    const row = db.prepare("SELECT * FROM recovery_links WHERE token_hash = ?").get(sha256(token));
    return row && !row.used_at && row.expires_at > Date.now() ? row : null;
  };
  const badLink = (req, res) => fail(req, res, 400, "This recovery link is invalid, expired or already used. Request a new one from the sign-in page.");

  app.get("/recover/:token", (req, res) => {
    if (!recoveryRow(req.params.token)) return badLink(req, res);
    page(req, res, "Recover access", V.recoverConfirmPage({ token: req.params.token, csrf: req.csrfToken }));
  });

  app.post("/recover/:token", (req, res) => {
    const row = recoveryRow(req.params.token);
    if (!row) return badLink(req, res);
    db.prepare("UPDATE recovery_links SET used_at = ? WHERE token_hash = ?").run(Date.now(), row.token_hash);
    endAllSessions(db, row.user_id);
    startSession(db, cfg, res, row.user_id);
    track(db, row.user_id, "sign_in");
    res.redirect(303, "/dashboard?msg=recovered");
  });

  // ------------------------------------------------------------------ everything below needs a session
  app.use(requireUser);

  const courseList = (uid) => db.prepare(`
      SELECT c.*, COUNT(a.id) AS total_count, COALESCE(SUM(a.status = 'open'), 0) AS open_count
      FROM courses c LEFT JOIN assignments a ON a.course_id = c.id
      WHERE c.user_id = ? GROUP BY c.id ORDER BY c.name COLLATE NOCASE, c.id`).all(uid);

  app.get("/dashboard", (req, res) => {
    const uid = req.user.id;
    const n = now();
    // PRD FR-04: the dashboard shows the user's courses next to the prioritized assignments.
    const courses = courseList(uid);
    page(req, res, "Dashboard", V.dashboardPage({ prioritized: prioritize(assignmentRows(uid), n), now: n, courses, csrf: req.csrfToken }));
  });

  app.get("/courses", (req, res) => page(req, res, "Courses", V.coursesPage({ courses: courseList(req.user.id), csrf: req.csrfToken })));

  app.post("/courses", (req, res) => {
    const uid = req.user.id;
    const { values, errors } = validateCourse(req.body);
    if (errors.length) return page(req, res, "Courses", V.coursesPage({ courses: courseList(uid), csrf: req.csrfToken, values, errors }), 422);
    const t = iso();
    const r = db.prepare("INSERT INTO courses (user_id, name, code, created_at, updated_at) VALUES (?, ?, ?, ?, ?)").run(uid, values.name, values.code || null, t, t);
    track(db, uid, "course_created", { source: "manual" });
    trackActivationIfFirst(db, uid);
    res.redirect(303, `/courses/${r.lastInsertRowid}?msg=course_created`);
  });

  const renderCourse = (req, res, course, extra = {}, status = 200) => {
    const uid = req.user.id;
    const sections = db.prepare("SELECT * FROM sections WHERE course_id = ? AND user_id = ? ORDER BY name COLLATE NOCASE, id").all(course.id, uid);
    const n = now();
    const assignments = prioritize(assignmentRows(uid, "AND a.course_id = ?", course.id), n).sorted;
    page(req, res, course.name, V.coursePage({ course, sections, assignments, now: n, csrf: req.csrfToken, ...extra }), status);
  };

  app.get("/courses/:id", (req, res) => {
    const course = ownCourse(req.user.id, req.params.id);
    if (!course) return notFound(req, res);
    renderCourse(req, res, course);
  });

  app.get("/courses/:id/edit", (req, res) => {
    const course = ownCourse(req.user.id, req.params.id);
    if (!course) return notFound(req, res);
    page(req, res, "Edit course", V.courseEditPage({ course, csrf: req.csrfToken }));
  });

  app.post("/courses/:id", (req, res) => {
    const course = ownCourse(req.user.id, req.params.id);
    if (!course) return notFound(req, res);
    const { values, errors } = validateCourse(req.body);
    if (errors.length) return page(req, res, "Edit course", V.courseEditPage({ course, csrf: req.csrfToken, values, errors }), 422);
    db.prepare("UPDATE courses SET name = ?, code = ?, user_edited = 1, updated_at = ? WHERE id = ? AND user_id = ?")
      .run(values.name, values.code || null, iso(), course.id, req.user.id);
    res.redirect(303, `/courses/${course.id}?msg=course_updated`);
  });

  app.post("/courses/:id/delete", (req, res) => {
    const uid = req.user.id;
    const course = ownCourse(uid, req.params.id);
    if (!course) return notFound(req, res);
    const count = db.prepare("SELECT COUNT(*) AS n FROM assignments WHERE course_id = ? AND user_id = ?").get(course.id, uid).n;
    if (count > 0 && req.body.confirm !== "yes") {
      return page(req, res, "Delete course", V.courseDeleteConfirmPage({ course, count, csrf: req.csrfToken }), 409);
    }
    transaction(db, () => {
      if (course.external_id) tombstone(uid, "course", course.external_id, course.external_id);
      db.prepare("DELETE FROM courses WHERE id = ? AND user_id = ?").run(course.id, uid);
    });
    res.redirect(303, "/courses?msg=course_deleted");
  });

  // sections (FR-02.2, PM decision Q2)
  app.post("/courses/:id/sections", (req, res) => {
    const uid = req.user.id;
    const course = ownCourse(uid, req.params.id);
    if (!course) return notFound(req, res);
    const v = validateSectionName(req.body.name);
    if (v.error) return renderCourse(req, res, course, { errors: [v.error], values: { section_name: str(req.body.name) } }, 422);
    const t = iso();
    db.prepare("INSERT INTO sections (user_id, course_id, name, created_at, updated_at) VALUES (?, ?, ?, ?, ?)").run(uid, course.id, v.value, t, t);
    track(db, uid, "section_created");
    res.redirect(303, `/courses/${course.id}?msg=section_created`);
  });

  app.post("/sections/:id", (req, res) => {
    const uid = req.user.id;
    const section = ownSection(uid, req.params.id);
    if (!section) return notFound(req, res);
    const v = validateSectionName(req.body.name);
    if (v.error) return renderCourse(req, res, ownCourse(uid, section.course_id), { errors: [v.error] }, 422);
    db.prepare("UPDATE sections SET name = ?, user_edited = 1, updated_at = ? WHERE id = ? AND user_id = ?").run(v.value, iso(), section.id, uid);
    track(db, uid, "section_edited");
    res.redirect(303, `/courses/${section.course_id}?msg=section_updated`);
  });

  app.post("/sections/:id/delete", (req, res) => {
    const uid = req.user.id;
    const section = ownSection(uid, req.params.id);
    if (!section) return notFound(req, res);
    const course = ownCourse(uid, section.course_id);
    transaction(db, () => {
      if (section.external_id) tombstone(uid, "section", course.external_id, section.external_id);
      // Assignments stay in the course without a section (ON DELETE SET NULL).
      db.prepare("DELETE FROM sections WHERE id = ? AND user_id = ?").run(section.id, uid);
    });
    track(db, uid, "section_deleted");
    res.redirect(303, `/courses/${section.course_id}?msg=section_deleted`);
  });

  // assignments (FR-03.1-FR-03.3)
  const formLists = (uid) => ({
    courses: db.prepare("SELECT id, name FROM courses WHERE user_id = ? ORDER BY name COLLATE NOCASE, id").all(uid),
    sections: db.prepare("SELECT id, course_id, name FROM sections WHERE user_id = ? ORDER BY name COLLATE NOCASE, id").all(uid),
  });

  app.get("/assignments/new", (req, res) => {
    const uid = req.user.id;
    const lists = formLists(uid);
    if (!lists.courses.length) return res.redirect(303, "/courses");
    const course = ownCourse(uid, req.query.course_id) || lists.courses[0];
    page(req, res, "Add assignment", V.assignmentFormPage({ mode: "new", ...lists, values: { course_id: course.id }, csrf: req.csrfToken }));
  });

  app.post("/assignments", (req, res) => {
    const uid = req.user.id;
    const { values, errors, data } = validateAssignment(uid, req.body);
    if (errors.length) {
      return page(req, res, "Add assignment", V.assignmentFormPage({ mode: "new", ...formLists(uid), values, errors, csrf: req.csrfToken }), 422);
    }
    const t = iso();
    db.prepare(`INSERT INTO assignments (user_id, course_id, section_id, title, notes, deadline, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)`).run(uid, data.course_id, data.section_id, data.title, data.notes, data.deadline, t, t);
    track(db, uid, "assignment_created");
    res.redirect(303, `/courses/${data.course_id}?msg=assignment_created`);
  });

  app.get("/assignments/:id/edit", (req, res) => {
    const uid = req.user.id;
    const a = ownAssignment(uid, req.params.id);
    if (!a) return notFound(req, res);
    page(req, res, "Edit assignment", V.assignmentFormPage({ mode: "edit", assignment: a, ...formLists(uid), values: V.assignmentFormValues(a), csrf: req.csrfToken }));
  });

  app.post("/assignments/:id", (req, res) => {
    const uid = req.user.id;
    const a = ownAssignment(uid, req.params.id);
    if (!a) return notFound(req, res);
    const { values, errors, data } = validateAssignment(uid, req.body);
    if (errors.length) {
      return page(req, res, "Edit assignment", V.assignmentFormPage({ mode: "edit", assignment: a, ...formLists(uid), values, errors, csrf: req.csrfToken }), 422);
    }
    // Moving an imported assignment to another course detaches it from the import (no re-import duplicate).
    const movedCourse = data.course_id !== a.course_id;
    db.prepare(`UPDATE assignments SET title = ?, course_id = ?, section_id = ?, deadline = ?, notes = ?, user_edited = 1,
                external_id = ?, updated_at = ? WHERE id = ? AND user_id = ?`)
      .run(data.title, data.course_id, data.section_id, data.deadline, data.notes, movedCourse ? null : a.external_id, iso(), a.id, uid);
    if (movedCourse && a.external_id) tombstone(uid, "assignment", ownCourse(uid, a.course_id).external_id, a.external_id);
    track(db, uid, "assignment_edited");
    res.redirect(303, `/courses/${data.course_id}?msg=assignment_updated`);
  });

  app.post("/assignments/:id/delete", (req, res) => {
    const uid = req.user.id;
    const a = ownAssignment(uid, req.params.id);
    if (!a) return notFound(req, res);
    transaction(db, () => {
      if (a.external_id) tombstone(uid, "assignment", ownCourse(uid, a.course_id).external_id, a.external_id);
      db.prepare("DELETE FROM assignments WHERE id = ? AND user_id = ?").run(a.id, uid);
    });
    track(db, uid, "assignment_deleted");
    res.redirect(303, `/courses/${a.course_id}?msg=assignment_deleted`);
  });

  for (const [action, status, event, msg] of [["complete", "completed", "assignment_completed", "completed"], ["reopen", "open", "assignment_reopened", "reopened"]]) {
    app.post(`/assignments/:id/${action}`, (req, res) => {
      const uid = req.user.id;
      const a = ownAssignment(uid, req.params.id);
      if (!a) return notFound(req, res);
      if (a.status !== status) {
        db.prepare("UPDATE assignments SET status = ?, completed_at = ?, updated_at = ? WHERE id = ? AND user_id = ?")
          .run(status, status === "completed" ? iso() : null, iso(), a.id, uid);
        track(db, uid, event);
      }
      res.redirect(303, `${safeReturn(req.body.return_to, "/dashboard")}?msg=${msg}`);
    });
  }

  // import (FR-02.3)
  const SAMPLE = path.join(cfg.root, "fixtures", "sample-import.json");
  app.get("/import", (req, res) => page(req, res, "Import", V.importPage({ csrf: req.csrfToken })));
  app.get("/import/sample.json", (req, res) => {
    res.type("application/json").set("Content-Disposition", 'attachment; filename="study-planner-sample.json"').send(fs.readFileSync(SAMPLE));
  });
  // Preview (dry run): validates the file and shows what an import would do, without writing anything.
  app.post("/import/preview", (req, res) => {
    const uid = req.user.id;
    const source = str(req.body.json);
    const result = validateImport(source, { timeZone: cfg.timeZone });
    if (!result.ok) return page(req, res, "Import", V.importPage({ csrf: req.csrfToken, errors: result.errors, source }), 422);
    const preview = applyImport(db, uid, result.data, { dryRun: true });
    page(req, res, "Import", V.importPage({ csrf: req.csrfToken, preview, source }));
  });
  app.post("/import", (req, res) => {
    const uid = req.user.id;
    const source = str(req.body.json);
    const result = validateImport(source, { timeZone: cfg.timeZone });
    if (!result.ok) return page(req, res, "Import", V.importPage({ csrf: req.csrfToken, errors: result.errors, source }), 422);
    // Items the user excluded in the preview are left out (they are neither created nor changed).
    const data = excludeItems(result.data, parseExcludes(req.body.exclude));
    if (!data.courses.length) {
      return page(req, res, "Import", V.importPage({ csrf: req.csrfToken, errors: ["You excluded every course, so there was nothing to import."], source }), 422);
    }
    const summary = applyImport(db, uid, data);
    track(db, uid, "course_imported", { source: "json", courses: summary.courses.created, sections: summary.sections.created, assignments: summary.assignments.created });
    if (db.prepare("SELECT 1 FROM courses WHERE user_id = ? LIMIT 1").get(uid)) trackActivationIfFirst(db, uid);
    page(req, res, "Import", V.importPage({ csrf: req.csrfToken, summary }));
  });

  // ------------------------------------------------------------------ errors
  app.use(notFound);
  // eslint-disable-next-line no-unused-vars
  app.use((err, req, res, next) => {
    if (err.type === "entity.too.large") return fail(req, res, 413, "The submitted data is too large (limit about 1 MB).");
    if (err.type === "entity.parse.failed" || err.status === 400) return fail(req, res, 400, "The request could not be read.");
    console.error(err);
    fail(req, res, 500, "An unexpected error occurred. Your data was not changed by the failed request.");
  });

  return app;
}
