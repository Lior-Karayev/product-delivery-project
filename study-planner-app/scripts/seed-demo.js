// Loads synthetic demo data: the sample import for "Demo Student A" and one manual course with an
// overdue and an undated assignment for "Demo Student B". Safe to run more than once.
import fs from "node:fs";
import path from "node:path";
import { loadConfig } from "../src/config.js";
import { openDatabase } from "../src/db.js";
import { validateImport, applyImport } from "../src/importer.js";
import { localNow } from "../src/time.js";

const cfg = loadConfig();
const db = openDatabase(cfg.databasePath);
const user = (name) => db.prepare("SELECT id FROM users WHERE kind = 'seed' AND display_name = ?").get(name).id;
const a = user("Demo Student A");
const b = user("Demo Student B");

const source = fs.readFileSync(path.join(cfg.root, "fixtures", "sample-import.json"), "utf8");
const result = validateImport(source, { timeZone: cfg.timeZone });
console.log("Demo Student A import:", JSON.stringify(applyImport(db, a, result.data)));

if (!db.prepare("SELECT 1 FROM courses WHERE user_id = ?").get(b)) {
  const t = new Date().toISOString();
  const c = Number(db.prepare("INSERT INTO courses (user_id, name, code, created_at, updated_at) VALUES (?, 'Statistics', 'STAT-120', ?, ?)").run(b, t, t).lastInsertRowid);
  const yesterday = localNow(cfg.timeZone, new Date(Date.now() - 86400000)).slice(0, 10) + "T23:59";
  db.prepare("INSERT INTO assignments (user_id, course_id, title, deadline, created_at, updated_at) VALUES (?, ?, 'Problem set 1', ?, ?, ?)").run(b, c, yesterday, t, t);
  db.prepare("INSERT INTO assignments (user_id, course_id, title, created_at, updated_at) VALUES (?, ?, 'Choose a project dataset', ?, ?)").run(b, c, t, t);
  console.log("Demo Student B: created course 'Statistics' with 2 assignments");
}
console.log("Note: the sample deadlines are in March 2027, so they show as upcoming until then.");
