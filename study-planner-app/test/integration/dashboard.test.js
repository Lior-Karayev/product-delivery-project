// AT-15 dashboard content, AT-16 priority order, AT-24 performance (Final gate, checked early).
import { test, before, after } from "node:test";
import assert from "node:assert/strict";
import { startApp, dashboardTasks } from "../helpers.js";

let env;
before(async () => { env = await startApp({ now: "2027-03-09T10:00:00+02:00" }); });
after(() => env.close());

test("AT-15 empty state when there are no assignments", async () => {
  const c = env.client();
  await c.register("Empty Student");
  const res = await c.get("/dashboard");
  assert.match(res.text, /data-testid="empty-dashboard"/);
  assert.match(res.text, /No assignments yet/);
});

test("AT-15/AT-16 several courses: all open assignments with course, section and deadline, in priority order", async () => {
  const c = env.client();
  await c.register("Busy Student");
  const math = String((await c.createCourse("Calculus")).id);
  const hist = String((await c.createCourse("History")).id);
  await c.post(`/courses/${math}/sections`, { name: "Problem sets" });
  const ps = String(env.db.prepare("SELECT id FROM sections WHERE name = 'Problem sets'").get().id);
  await c.createAssignment({ title: "Essay draft", course_id: hist, deadline_date: "2027-03-12" });
  await c.createAssignment({ title: "Reading log", course_id: hist });
  await c.createAssignment({ title: "Set 1", course_id: math, section_id: ps, deadline_date: "2027-03-08" });          // overdue
  await c.createAssignment({ title: "Set 2", course_id: math, section_id: ps, deadline_date: "2027-03-10", deadline_time: "09:00" });
  await c.createAssignment({ title: "Old quiz", course_id: math, deadline_date: "2027-03-01" });
  await c.createAssignment({ title: "Due right now", course_id: math, deadline_date: "2027-03-09", deadline_time: "10:00" });
  const done = env.db.prepare("SELECT id FROM assignments WHERE title = 'Old quiz'").get().id;
  await c.get("/dashboard");
  await c.post(`/assignments/${done}/complete`, { return_to: "/dashboard" });

  const res = await c.get("/dashboard");
  const tasks = dashboardTasks(res.text);
  assert.deepEqual(tasks.map((t) => [t.title, t.group]), [
    ["Set 1", "overdue"],
    ["Due right now", "upcoming"],
    ["Set 2", "upcoming"],
    ["Essay draft", "upcoming"],
    ["Reading log", "undated"],
    ["Old quiz", "completed"],
  ]);
  assert.deepEqual(tasks.filter((t) => t.top).map((t) => t.title), ["Set 1"]);
  assert.match(res.text, /Next up/);
  const set1 = res.text.split('data-group="overdue"')[1].split("</li>")[0];
  assert.match(set1, /Calculus/);
  assert.match(set1, /Problem sets/);
  assert.match(set1, /Mon 8 Mar 2027, 23:59/);
  assert.match(set1, /Overdue by 1 day/);
  assert.match(res.text, /5 open · 1 overdue · 1 completed/);
});

test("AT-16 the order follows the clock: an upcoming item becomes overdue", async () => {
  const c = env.client();
  await c.register("Clock Student");
  const id = String((await c.createCourse("Chemistry")).id);
  await c.createAssignment({ title: "Lab A", course_id: id, deadline_date: "2027-03-09", deadline_time: "12:00" });
  assert.equal(dashboardTasks((await c.get("/dashboard")).text)[0].group, "upcoming");
  env.clock.date = new Date("2027-03-09T12:01:00+02:00");
  assert.equal(dashboardTasks((await c.get("/dashboard")).text)[0].group, "overdue");
  env.clock.date = new Date("2027-03-09T10:00:00+02:00");
});

test("AT-24 dashboard with 200 assignments responds in under 2 seconds", async () => {
  const c = env.client();
  await c.register("Load Student");
  const uid = env.db.prepare("SELECT id FROM users WHERE display_name = 'Load Student'").get().id;
  const course = (await c.createCourse("Big course")).id;
  const ins = env.db.prepare("INSERT INTO assignments (user_id, course_id, title, deadline, status, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?)");
  for (let i = 0; i < 200; i++) {
    const day = String((i % 28) + 1).padStart(2, "0");
    ins.run(uid, course, `Task ${i}`, i % 5 === 0 ? null : `2027-03-${day}T12:00`, i % 7 === 0 ? "completed" : "open", "2027-03-01T00:00:00Z", "2027-03-01T00:00:00Z");
  }
  const t0 = performance.now();
  const res = await c.get("/dashboard");
  const ms = performance.now() - t0;
  assert.equal(dashboardTasks(res.text).length, 200);
  assert.ok(ms < 2000, `took ${ms.toFixed(0)} ms`);
  console.log(`AT-24: dashboard with 200 assignments rendered in ${ms.toFixed(0)} ms`);
});
