// Demo data for the presentation: "Demo Student A" gets the sample import, "Demo Student B" one
// manual course with an overdue and an undated assignment. Used by `npm run seed:demo` and by the
// hidden "Reset demo" page, which wipes every account and starts again from this data.
import fs from "node:fs";
import path from "node:path";
import { ensureSeedAccounts, transaction } from "./db.js";
import { validateImport, applyImport } from "./importer.js";
import { localNow } from "./time.js";

/** Load the demo data. Safe to run more than once: nothing is duplicated. */
export function seedDemo(db, cfg, clock = () => new Date()) {
  const user = (name) => db.prepare("SELECT id FROM users WHERE kind = 'seed' AND display_name = ?").get(name).id;
  const a = user("Demo Student A");
  const b = user("Demo Student B");
  const source = fs.readFileSync(path.join(cfg.root, "fixtures", "sample-import.json"), "utf8");
  const result = validateImport(source, { timeZone: cfg.timeZone });
  const importSummary = applyImport(db, a, result.data);

  let createdB = false;
  if (!db.prepare("SELECT 1 FROM courses WHERE user_id = ?").get(b)) {
    const t = clock().toISOString();
    const c = Number(db.prepare("INSERT INTO courses (user_id, name, code, created_at, updated_at) VALUES (?, 'Statistics', 'STAT-120', ?, ?)").run(b, t, t).lastInsertRowid);
    const yesterday = localNow(cfg.timeZone, new Date(clock().getTime() - 86400000)).slice(0, 10) + "T23:59";
    db.prepare("INSERT INTO assignments (user_id, course_id, title, deadline, created_at, updated_at) VALUES (?, ?, 'Problem set 1', ?, ?, ?)").run(b, c, yesterday, t, t);
    db.prepare("INSERT INTO assignments (user_id, course_id, title, created_at, updated_at) VALUES (?, ?, 'Choose a project dataset', ?, ?)").run(b, c, t, t);
    createdB = true;
  }
  return { importSummary, createdB };
}

const TABLES = ["events", "deleted_imports", "assignments", "sections", "courses", "recovery_links", "sessions", "users"];

/** Delete every account (demo and created), all their data, sessions and analytics events, then seed the demo again. */
export function resetDemo(db, cfg, clock) {
  transaction(db, () => {
    for (const t of TABLES) db.exec(`DELETE FROM ${t}`);
    if (db.prepare("SELECT 1 FROM sqlite_master WHERE name = 'sqlite_sequence'").get()) db.exec("DELETE FROM sqlite_sequence");
  });
  ensureSeedAccounts(db);
  return seedDemo(db, cfg, clock);
}
