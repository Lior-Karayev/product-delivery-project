// AT-11-AT-14 assignments: create, validation, edit/delete, completion.
import { test, before, after } from "node:test";
import assert from "node:assert/strict";
import { startApp, dashboardTasks } from "../helpers.js";

let env, c, courseId;
before(async () => {
  env = await startApp();
  c = env.client();
  await c.signInAs("Demo Student A");
  courseId = String((await c.createCourse("Software Engineering")).id);
});
after(() => env.close());
const idOf = (title) => env.db.prepare("SELECT id FROM assignments WHERE title = ?").get(title)?.id;

test("AT-11 an assignment with title and course but no deadline appears as undated after reload", async () => {
  const res = await c.createAssignment({ title: "Pick a team name", course_id: courseId });
  assert.match(res.url, new RegExp(`^/courses/${courseId}\\?msg=assignment_created`));
  const dash = await c.get("/dashboard");
  const task = dashboardTasks(dash.text).find((t) => t.title === "Pick a team name");
  assert.equal(task.group, "undated");
  assert.match(dash.text, /No deadline/);
});

test("AT-12 an assignment without a title is rejected and not created", async () => {
  const before = env.db.prepare("SELECT COUNT(*) n FROM assignments").get().n;
  const res = await c.createAssignment({ title: "   ", course_id: courseId });
  assert.equal(res.status, 422);
  assert.match(res.text, /Enter a title/);
  assert.equal(env.db.prepare("SELECT COUNT(*) n FROM assignments").get().n, before);
  const bad = await c.createAssignment({ title: "Bad date", course_id: courseId, deadline_date: "2027-02-30" });
  assert.match(bad.text, /valid deadline date/);
  assert.equal(idOf("Bad date"), undefined);
});

test("AT-13 change a deadline (seen in every view), then delete the assignment", async () => {
  await c.createAssignment({ title: "Sprint review", course_id: courseId, deadline_date: "2027-03-20" });
  const id = idOf("Sprint review");
  await c.get(`/assignments/${id}/edit`);
  await c.post(`/assignments/${id}`, { title: "Sprint review", course_id: courseId, section_id: "", deadline_date: "2027-03-11", deadline_time: "14:30", notes: "" });
  for (const path of ["/dashboard", `/courses/${courseId}`, `/assignments/${id}/edit`]) {
    const page = await c.get(path);
    assert.match(page.text, path.endsWith("edit") ? /value="2027-03-11"[\s\S]*value="14:30"/ : /Thu 11 Mar 2027, 14:30/, path);
  }
  await c.post(`/assignments/${id}/delete`, {});
  assert.equal(idOf("Sprint review"), undefined);
  for (const path of ["/dashboard", `/courses/${courseId}`]) assert.doesNotMatch((await c.get(path)).text, /Sprint review/);
  assert.equal((await c.get(`/assignments/${id}/edit`)).status, 404);
});

test("AT-14 complete and reopen persist after reload and a new sign-in; never shown as submitted", async () => {
  await c.createAssignment({ title: "Retrospective notes", course_id: courseId, deadline_date: "2027-03-15" });
  const id = idOf("Retrospective notes");
  await c.get("/dashboard");
  await c.post(`/assignments/${id}/complete`, { return_to: "/dashboard" });
  let task = dashboardTasks((await c.get("/dashboard")).text).find((t) => t.id === id);
  assert.equal(task.group, "completed");

  await c.post("/signout", {});
  await c.signInAs("Demo Student A");
  task = dashboardTasks((await c.get("/dashboard")).text).find((t) => t.id === id);
  assert.equal(task.group, "completed");
  assert.doesNotMatch(c.html, /Submitted/);

  await c.post(`/assignments/${id}/reopen`, { return_to: "/dashboard" });
  await c.post("/signout", {});
  await c.signInAs("Demo Student A");
  task = dashboardTasks((await c.get("/dashboard")).text).find((t) => t.id === id);
  assert.equal(task.group, "upcoming");
  const row = env.db.prepare("SELECT * FROM assignments WHERE id = ?").get(id);
  assert.equal(row.status, "open");
  assert.equal(row.completed_at, null);
  assert.ok(!("submitted" in row) && !("submitted_at" in row), "no submission data in the MVP");
});

test("return_to only accepts internal paths (no open redirect)", async () => {
  await c.createAssignment({ title: "Redirect check", course_id: courseId });
  await c.get("/dashboard");
  const res = await c.post(`/assignments/${idOf("Redirect check")}/complete`, { return_to: "https://evil.example/" }, { follow: false });
  assert.match(res.location, /^\/dashboard\?msg=completed/);
});
