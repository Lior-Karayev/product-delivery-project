// AT-09 valid JSON import (repeat import, edits kept) and AT-10 invalid files (no change).
import { test, before, after } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { startApp } from "../helpers.js";

const fixture = (name) => fs.readFileSync(new URL(`../../fixtures/${name}`, import.meta.url), "utf8");
let env, c, uid;
const snapshot = () => ({
  courses: env.db.prepare("SELECT id, name, code FROM courses WHERE user_id = ? ORDER BY id").all(uid).map((r) => ({ ...r })),
  sections: env.db.prepare("SELECT id, name FROM sections WHERE user_id = ? ORDER BY id").all(uid).map((r) => ({ ...r })),
  assignments: env.db.prepare("SELECT id, title, deadline, status, section_id FROM assignments WHERE user_id = ? ORDER BY id").all(uid).map((r) => ({ ...r })),
});

before(async () => {
  env = await startApp();
  c = env.client();
  await c.signInAs("Demo Student A");
  uid = env.db.prepare("SELECT id FROM users WHERE display_name = 'Demo Student A'").get().id;
});
after(() => env.close());

test("AT-09 import the sample, edit one item, import again: each item once, the edit kept", async () => {
  await c.get("/import");
  const first = await c.post("/import", { json: fixture("sample-import.json") });
  assert.equal(first.status, 200);
  assert.match(first.text, /data-count="courses-created">2</);
  assert.match(first.text, /data-count="assignments-created">5</);
  const courses = await c.get("/courses");
  assert.match(courses.text, /Product Delivery and Management/);
  assert.match(courses.text, /Data Structures/);

  const aid = env.db.prepare("SELECT id FROM assignments WHERE external_id = 'pdm-a2' AND user_id = ?").get(uid).id;
  const courseId = env.db.prepare("SELECT course_id FROM assignments WHERE id = ?").get(aid).course_id;
  await c.get(`/assignments/${aid}/edit`);
  await c.post(`/assignments/${aid}`, { title: "PRD outline (my version)", course_id: String(courseId), section_id: "", deadline_date: "2027-03-13", deadline_time: "", notes: "" });

  await c.get("/import");
  const second = await c.post("/import", { json: fixture("sample-import.json") });
  assert.match(second.text, /data-count="assignments-kept">1</);
  assert.doesNotMatch(second.text, /data-count="\w+-created"/);
  const s = snapshot();
  assert.equal(s.courses.length, 2);
  assert.equal(s.sections.length, 3);
  assert.equal(s.assignments.length, 5);
  const edited = s.assignments.find((a) => a.id === aid);
  assert.equal(edited.title, "PRD outline (my version)");
  assert.equal(edited.deadline, "2027-03-13T23:59");
});

test("AT-09 deleted imported items are not restored; new items in an updated file are added", async () => {
  const del = env.db.prepare("SELECT id FROM assignments WHERE external_id = 'ds-q1' AND user_id = ?").get(uid).id;
  await c.get(`/assignments/${del}/edit`);
  await c.post(`/assignments/${del}/delete`, {});
  await c.get("/import");
  const res = await c.post("/import", { json: fixture("sample-import-updated.json") });
  assert.match(res.text, /data-count="assignments-notRestored">1</);
  assert.match(res.text, /data-count="assignments-created">1</);
  const titles = snapshot().assignments.map((a) => a.title);
  assert.ok(titles.includes("Read chapter 3: roadmaps"));
  assert.ok(!titles.includes("Quiz 1 preparation"));
});

test("AT-10 a malformed file and a wrong schema version show a clear error and change nothing", async () => {
  const before = snapshot();
  for (const [file, msg] of [["invalid-malformed.json", /not valid JSON/], ["invalid-wrong-version.json", /Unsupported schemaVersion 2/], ["invalid-fields.json", /appears more than once/]]) {
    await c.get("/import");
    const res = await c.post("/import", { json: fixture(file) });
    assert.equal(res.status, 422, file);
    assert.match(res.text, /The file was not imported/);
    assert.match(res.text, /Nothing in your account was changed/);
    assert.match(res.text, msg);
  }
  assert.deepEqual(snapshot(), before);
});

test("AT-10 an over-size request is refused safely", async () => {
  await c.get("/import");
  const res = await c.post("/import", { json: "x".repeat(1_200_000) });
  assert.equal(res.status, 413);
});

test("the sample file can be downloaded from the import page", async () => {
  const res = await c.get("/import/sample.json");
  assert.equal(res.status, 200);
  assert.equal(JSON.parse(res.text).schemaVersion, 1);
});

test("AT-09 / AT-10 preview: a dry run lists every course, section and assignment with its status and writes nothing", async () => {
  const p = env.client();
  await p.register("Preview Student");
  const pid = env.db.prepare("SELECT id FROM users WHERE display_name = 'Preview Student'").get().id;
  const count = (t) => env.db.prepare(`SELECT COUNT(*) n FROM ${t} WHERE user_id = ?`).get(pid).n;
  const eventsBefore = env.db.prepare("SELECT COUNT(*) n FROM events").get().n;

  await p.get("/import");
  const first = await p.post("/import/preview", { json: fixture("sample-import.json") });
  assert.equal(first.status, 200);
  assert.match(first.text, /<dialog id="import-preview"/);
  assert.match(first.text, /2 courses · 3 sections · 5 assignments\./);
  assert.match(first.text, /Data Structures[\s\S]*Lab 1: linked lists/);
  assert.match(first.text, /class="st st-created">New</);
  assert.match(first.text, /<form method="post" action="\/import" class="preview-form">/);
  assert.match(first.text, /name="exclude" value="c:1"/);
  assert.match(first.text, /name="exclude" value="s:0:1"/);
  assert.match(first.text, /name="exclude" value="a:1:0"/);
  assert.equal(count("courses") + count("sections") + count("assignments"), 0, "the preview wrote nothing");
  assert.equal(env.db.prepare("SELECT COUNT(*) n FROM events").get().n, eventsBefore, "the preview logged no events");

  // import for real, edit one assignment, preview again: the edit is reported as kept, nothing is new
  await p.post("/import", { json: fixture("sample-import.json") });
  const aid = env.db.prepare("SELECT id, course_id FROM assignments WHERE external_id = 'ds-l1' AND user_id = ?").get(pid);
  await p.get(`/assignments/${aid.id}/edit`);
  await p.post(`/assignments/${aid.id}`, { title: "Lab 1 (redo)", course_id: String(aid.course_id), section_id: "", deadline_date: "", deadline_time: "", notes: "" });
  await p.get("/import");
  const again = await p.post("/import/preview", { json: fixture("sample-import.json") });
  assert.match(again.text, /Lab 1 \(redo\)[\s\S]*?class="st st-kept">Keeps your edits</);
  assert.match(again.text, /This file adds nothing new/);
  assert.doesNotMatch(again.text, /class="st st-created"/);
  assert.equal(count("assignments"), 5);

  // an invalid file never reaches the preview
  await p.get("/import");
  const bad = await p.post("/import/preview", { json: fixture("invalid-wrong-version.json") });
  assert.equal(bad.status, 422);
  assert.match(bad.text, /The file was not imported/);
  assert.doesNotMatch(bad.text, /<dialog id="import-preview"/);
});

test("AT-09 exclusions: excluded courses, sections and assignments are left out of the import", async () => {
  const x = env.client();
  await x.register("Exclude Student");
  const xid = env.db.prepare("SELECT id FROM users WHERE display_name = 'Exclude Student'").get().id;
  const titles = () => env.db.prepare("SELECT title FROM assignments WHERE user_id = ? ORDER BY title").all(xid).map((r) => r.title);
  await x.get("/import");
  // s:0:1 = section "Homework" (and its assignment), a:0:2 = "Prepare questions...", c:1 = the whole "Data Structures" course
  const res = await x.post("/import", { json: fixture("sample-import.json"), exclude: ["s:0:1", "a:0:2", "c:1", "bogus", "a:99:99"] });
  assert.equal(res.status, 200);
  assert.match(res.text, /data-count="courses-created">1</);
  assert.match(res.text, /data-count="sections-created">1</);
  assert.match(res.text, /data-count="assignments-created">1</);
  assert.deepEqual(env.db.prepare("SELECT name FROM courses WHERE user_id = ?").all(xid).map((r) => r.name), ["Product Delivery and Management"]);
  assert.deepEqual(env.db.prepare("SELECT name FROM sections WHERE user_id = ?").all(xid).map((r) => r.name), ["Week 1"]);
  assert.deepEqual(titles(), ["Read chapter 2: product discovery"]);

  // a later import without exclusions adds the rest, and changes nothing that already exists
  await x.get("/import");
  const all = await x.post("/import", { json: fixture("sample-import.json") });
  assert.match(all.text, /data-count="courses-created">1</);
  assert.match(all.text, /data-count="assignments-created">4</);
  assert.equal(titles().length, 5);

  // excluding every course imports nothing
  const y = env.client();
  await y.register("Exclude All Student");
  await y.get("/import");
  const none = await y.post("/import", { json: fixture("sample-import.json"), exclude: ["c:0", "c:1"] });
  assert.equal(none.status, 422);
  assert.match(none.text, /You excluded every course/);
  const yid = env.db.prepare("SELECT id FROM users WHERE display_name = 'Exclude All Student'").get().id;
  assert.equal(env.db.prepare("SELECT COUNT(*) n FROM courses WHERE user_id = ?").get(yid).n, 0);
});
