// AT-07 course CRUD and AT-08 sections.
import { test, before, after } from "node:test";
import assert from "node:assert/strict";
import { startApp } from "../helpers.js";

let env, c;
before(async () => { env = await startApp(); c = env.client(); await c.signInAs("Demo Student A"); });
after(() => env.close());

test("AT-07 create, edit and delete a course without assignments; changes persist after reload", async () => {
  const { id, res } = await c.createCourse("Algorithms", "ALG-1");
  assert.match(res.text, /<h1>Algorithms<\/h1>/);
  await c.get(`/courses/${id}/edit`);
  await c.post(`/courses/${id}`, { name: "Algorithms II", code: "ALG-2" });
  const reload = await c.get(`/courses/${id}`);
  assert.match(reload.text, /<h1>Algorithms II<\/h1>/);
  assert.match(reload.text, /ALG-2/);
  const del = await c.post(`/courses/${id}/delete`, {});
  assert.match(del.url, /^\/courses\?msg=course_deleted/);
  assert.equal((await c.get(`/courses/${id}`)).status, 404);
});

test("AT-07 deleting a course with assignments asks for confirmation first", async () => {
  const { id } = await c.createCourse("Physics");
  await c.createAssignment({ title: "Lab report", course_id: String(id) });
  await c.get(`/courses/${id}`);
  const ask = await c.post(`/courses/${id}/delete`, {});
  assert.equal(ask.status, 409);
  assert.match(ask.text, /This course has <strong>1 assignment<\/strong>/);
  assert.equal((await c.get(`/courses/${id}`)).status, 200, "not deleted before confirmation");
  await c.post(`/courses/${id}/delete`, { confirm: "yes" });
  assert.equal((await c.get(`/courses/${id}`)).status, 404);
  assert.equal(env.db.prepare("SELECT COUNT(*) n FROM assignments WHERE title = 'Lab report'").get().n, 0);
});

test("AT-07 course validation: name required, length limits", async () => {
  await c.get("/courses");
  const res = await c.post("/courses", { name: "  ", code: "" });
  assert.equal(res.status, 422);
  assert.match(res.text, /Enter a course name/);
  const long = await c.post("/courses", { name: "x".repeat(121), code: "" });
  assert.match(long.text, /120 characters or fewer/);
});

test("AT-08 create, rename and delete a section; move an assignment between sections; reload", async () => {
  const { id } = await c.createCourse("Databases");
  await c.post(`/courses/${id}/sections`, { name: "Week 1" });
  await c.post(`/courses/${id}/sections`, { name: "Homework" });
  const sec = (name) => env.db.prepare("SELECT id FROM sections WHERE course_id = ? AND name = ?").get(id, name)?.id;
  const w1 = sec("Week 1");
  const hw = sec("Homework");
  await c.createAssignment({ title: "ER diagram", course_id: String(id), section_id: String(w1) });
  const aid = env.db.prepare("SELECT id FROM assignments WHERE title = 'ER diagram'").get().id;

  // move to Homework
  await c.get(`/assignments/${aid}/edit`);
  await c.post(`/assignments/${aid}`, { title: "ER diagram", course_id: String(id), section_id: String(hw), deadline_date: "", deadline_time: "", notes: "" });
  let page = await c.get(`/courses/${id}`);
  const hwBlock = page.text.split(`data-section-id="${hw}"`)[1].split("</section>")[0];
  assert.match(hwBlock, /ER diagram/);

  // rename
  await c.post(`/sections/${w1}`, { name: "Week 1 (intro)" });
  page = await c.get(`/courses/${id}`);
  assert.match(page.text, /Week 1 \(intro\)/);

  // delete Homework: the assignment stays in the course without a section
  await c.post(`/sections/${hw}/delete`, {});
  page = await c.get(`/courses/${id}`);
  assert.ok(!page.text.includes(`data-section-id="${hw}"`), "deleted section block is gone");
  const noneBlock = page.text.split('id="sec-none"')[1].split("</section>")[0];
  assert.match(noneBlock, /ER diagram/);
  assert.equal(env.db.prepare("SELECT section_id FROM assignments WHERE id = ?").get(aid).section_id, null);
});

test("AT-08 section name is required", async () => {
  const { id } = await c.createCourse("Ethics");
  const res = await c.post(`/courses/${id}/sections`, { name: "" });
  assert.equal(res.status, 422);
  assert.match(res.text, /Enter a section name/);
});
