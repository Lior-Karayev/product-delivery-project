// AT-06: user B can neither see nor change user A's data, through pages or direct requests.
import { test, before, after } from "node:test";
import assert from "node:assert/strict";
import { startApp } from "../helpers.js";

let env, a, b, courseId, sectionId, assignmentId;
before(async () => {
  env = await startApp();
  a = env.client();
  await a.signInAs("Demo Student A");
  courseId = (await a.createCourse("Secret Course A")).id;
  await a.post(`/courses/${courseId}/sections`, { name: "Secret Section" });
  sectionId = env.db.prepare("SELECT id FROM sections WHERE name = 'Secret Section'").get().id;
  await a.createAssignment({ title: "Secret Assignment", course_id: String(courseId) });
  assignmentId = env.db.prepare("SELECT id FROM assignments WHERE title = 'Secret Assignment'").get().id;
  b = env.client();
  await b.signInAs("Demo Student B");
});
after(() => env.close());

test("AT-06 user B cannot open user A's course, assignment or lists", async () => {
  for (const path of [`/courses/${courseId}`, `/courses/${courseId}/edit`, `/assignments/${assignmentId}/edit`]) {
    const res = await b.get(path);
    assert.equal(res.status, 404, path);
    assert.doesNotMatch(res.text, /Secret/);
  }
  for (const path of ["/dashboard", "/courses", `/assignments/new?course_id=${courseId}`]) {
    assert.doesNotMatch((await b.get(path)).text, /Secret/, path);
  }
});

test("AT-06 user B cannot change or delete user A's data with direct requests", async () => {
  await b.get("/dashboard");
  const attempts = [
    [`/courses/${courseId}`, { name: "Hacked" }],
    [`/courses/${courseId}/delete`, { confirm: "yes" }],
    [`/courses/${courseId}/sections`, { name: "Injected" }],
    [`/sections/${sectionId}`, { name: "Hacked" }],
    [`/sections/${sectionId}/delete`, {}],
    [`/assignments/${assignmentId}`, { title: "Hacked", course_id: String(courseId) }],
    [`/assignments/${assignmentId}/complete`, {}],
    [`/assignments/${assignmentId}/delete`, {}],
  ];
  for (const [path, fields] of attempts) assert.equal((await b.post(path, fields)).status, 404, path);
  // B cannot attach an assignment to A's course either
  const res = await b.post("/assignments", { title: "Into A's course", course_id: String(courseId), section_id: "", deadline_date: "", deadline_time: "", notes: "" });
  assert.equal(res.status, 422);
  assert.match(res.text, /Choose one of your courses/);

  const course = env.db.prepare("SELECT * FROM courses WHERE id = ?").get(courseId);
  assert.equal(course.name, "Secret Course A");
  assert.equal(env.db.prepare("SELECT name FROM sections WHERE id = ?").get(sectionId).name, "Secret Section");
  const asg = env.db.prepare("SELECT * FROM assignments WHERE id = ?").get(assignmentId);
  assert.equal(asg.title, "Secret Assignment");
  assert.equal(asg.status, "open");
  assert.equal(env.db.prepare("SELECT COUNT(*) n FROM sections WHERE name = 'Injected'").get().n, 0);
  assert.equal(env.db.prepare("SELECT COUNT(*) n FROM assignments WHERE title = ?").get("Into A's course").n, 0);
});

test("AT-06 user B cannot use A's section on B's own assignment", async () => {
  const own = (await b.createCourse("B course")).id;
  const res = await b.createAssignment({ title: "B task", course_id: String(own), section_id: String(sectionId) });
  assert.equal(res.status, 422);
  assert.match(res.text, /section must belong to the chosen course/);
});
