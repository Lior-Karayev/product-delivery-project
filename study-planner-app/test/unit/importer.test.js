import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { openDatabase } from "../../src/db.js";
import { validateImport, applyImport, excludeItems, parseExcludes, LIMITS } from "../../src/importer.js";

const tz = "Asia/Jerusalem";
const fixture = (name) => fs.readFileSync(new URL(`../../fixtures/${name}`, import.meta.url), "utf8");
const counts = (db, uid) => ({
  courses: db.prepare("SELECT COUNT(*) n FROM courses WHERE user_id = ?").get(uid).n,
  sections: db.prepare("SELECT COUNT(*) n FROM sections WHERE user_id = ?").get(uid).n,
  assignments: db.prepare("SELECT COUNT(*) n FROM assignments WHERE user_id = ?").get(uid).n,
});
const userA = (db) => db.prepare("SELECT id FROM users WHERE display_name = 'Demo Student A'").get().id;

test("the sample fixture is valid and maps sections and deadlines", () => {
  const r = validateImport(fixture("sample-import.json"), { timeZone: tz });
  assert.equal(r.ok, true);
  const pdm = r.data.courses[0];
  assert.equal(pdm.assignments[0].deadline, "2027-03-08T23:59");
  assert.equal(pdm.assignments[1].deadline, "2027-03-14T23:59");
  assert.equal(pdm.assignments[1].section, "pdm-hw");
  assert.equal(pdm.assignments[2].deadline, null);
});

test("invalid files are rejected with clear messages", () => {
  const v = (s) => validateImport(s, { timeZone: tz });
  assert.match(v(fixture("invalid-malformed.json")).errors[0], /not valid JSON/);
  assert.match(v(fixture("invalid-wrong-version.json")).errors[0], /Unsupported schemaVersion 2/);
  assert.match(v("").errors[0], /empty/);
  assert.match(v("[]").errors[0], /JSON object/);
  assert.match(v('{"schemaVersion":1,"courses":[]}').errors[0], /non-empty/);
  assert.match(v("x".repeat(LIMITS.bytes + 1)).errors[0], /larger than/);
  const errs = v(fixture("invalid-fields.json")).errors.join("\n");
  assert.match(errs, /courses\[0\]\.name is required/);
  assert.match(errs, /assignments\[0\]\.section must be the externalId of a section/);
  assert.match(errs, /assignments\[1\]\.externalId "a1" appears more than once/);
  assert.match(errs, /assignments\[1\]\.deadline is not a valid date/);
  assert.match(errs, /assignments\[2\]\.title is required/);
  assert.match(errs, /assignments\[2\]\.deadline must be YYYY-MM-DD/);
});

test("re-import: no duplicates, user edits kept, updates applied, deleted items not restored", () => {
  const db = openDatabase(":memory:");
  const uid = userA(db);
  const data = validateImport(fixture("sample-import.json"), { timeZone: tz }).data;
  const first = applyImport(db, uid, data);
  assert.deepEqual([first.courses.created, first.sections.created, first.assignments.created], [2, 3, 5]);
  assert.deepEqual(counts(db, uid), { courses: 2, sections: 3, assignments: 5 });

  const again = applyImport(db, uid, data);
  assert.deepEqual([again.courses.unchanged, again.sections.unchanged, again.assignments.unchanged], [2, 3, 5]);
  assert.deepEqual(counts(db, uid), { courses: 2, sections: 3, assignments: 5 });

  // the user edits one assignment, completes another and deletes a third
  db.prepare("UPDATE assignments SET title = 'My own title', user_edited = 1 WHERE external_id = 'pdm-a2'").run();
  db.prepare("UPDATE assignments SET status = 'completed', completed_at = '2027-03-02' WHERE external_id = 'pdm-a1'").run();
  db.prepare("DELETE FROM assignments WHERE external_id = 'ds-q1'").run();
  db.prepare("INSERT INTO deleted_imports VALUES (?, 'assignment', 'kin-ds-210', 'ds-q1', 'now')").run(uid);

  const updated = validateImport(fixture("sample-import-updated.json"), { timeZone: tz }).data;
  const s = applyImport(db, uid, updated);
  assert.equal(s.assignments.kept, 1);          // pdm-a2 keeps the user's title (deadline change ignored)
  assert.equal(s.assignments.created, 1);       // pdm-a4 is new
  assert.equal(s.assignments.notRestored, 1);   // ds-q1 stays deleted
  assert.equal(s.sections.created, 1);          // Week 2
  const a2 = db.prepare("SELECT title, deadline FROM assignments WHERE external_id = 'pdm-a2'").get();
  assert.deepEqual({ ...a2 }, { title: "My own title", deadline: "2027-03-14T23:59" });
  assert.equal(db.prepare("SELECT status FROM assignments WHERE external_id = 'pdm-a1'").get().status, "completed");
  assert.deepEqual(counts(db, uid), { courses: 2, sections: 4, assignments: 5 });
});

test("an unedited item that changed in the file is updated", () => {
  const db = openDatabase(":memory:");
  const uid = userA(db);
  applyImport(db, uid, validateImport(fixture("sample-import.json"), { timeZone: tz }).data);
  const s = applyImport(db, uid, validateImport(fixture("sample-import-updated.json"), { timeZone: tz }).data);
  assert.equal(s.assignments.updated, 1);
  assert.equal(db.prepare("SELECT deadline FROM assignments WHERE external_id = 'pdm-a2'").get().deadline, "2027-03-15T23:59");
});

test("imports are per user: the same file for two users creates separate copies", () => {
  const db = openDatabase(":memory:");
  const a = userA(db);
  const b = db.prepare("SELECT id FROM users WHERE display_name = 'Demo Student B'").get().id;
  const data = validateImport(fixture("sample-import.json"), { timeZone: tz }).data;
  applyImport(db, a, data);
  applyImport(db, b, data);
  assert.deepEqual(counts(db, a), counts(db, b));
  assert.equal(db.prepare("SELECT COUNT(*) n FROM courses").get().n, 4);
});

test("excludeItems drops excluded courses, sections (with their assignments) and assignments; parseExcludes ignores bad keys", () => {
  const data = { courses: [
    { externalId: "c0", name: "A", sections: [{ externalId: "s0", name: "S0" }, { externalId: "s1", name: "S1" }],
      assignments: [{ externalId: "a0", title: "in s0", section: "s0" }, { externalId: "a1", title: "in s1", section: "s1" }, { externalId: "a2", title: "free", section: null }] },
    { externalId: "c1", name: "B", sections: [], assignments: [{ externalId: "b0", title: "b", section: null }] },
  ] };
  const out = excludeItems(data, ["s:0:1", "a:0:2", "c:1"]);
  assert.deepEqual(out.courses.map((c) => c.name), ["A"]);
  assert.deepEqual(out.courses[0].sections.map((s) => s.name), ["S0"]);
  assert.deepEqual(out.courses[0].assignments.map((a) => a.title), ["in s0"]);
  assert.equal(data.courses[0].sections.length, 2, "the input is not modified");
  assert.deepEqual(excludeItems(data, []).courses.length, 2);
  assert.deepEqual(parseExcludes(["c:0", "s:1:2", "a:3:4", "x:1", "c:", "c:0:1", 5, "a:1"]), ["c:0", "s:1:2", "a:3:4"]);
  assert.deepEqual(parseExcludes("c:2"), ["c:2"]);
  assert.deepEqual(parseExcludes(undefined), []);
});
