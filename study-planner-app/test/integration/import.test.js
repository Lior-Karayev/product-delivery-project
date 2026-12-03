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
