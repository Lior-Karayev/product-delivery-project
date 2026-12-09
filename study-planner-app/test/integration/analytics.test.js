// AT-17 event logging and AT-18 privacy notice / content-free events.
import { test, before, after } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { startApp } from "../helpers.js";

let env;
before(async () => { env = await startApp(); });
after(() => env.close());
const allEvents = () => env.db.prepare("SELECT * FROM events ORDER BY id").all();

test("AT-18 the privacy notice is shown before the account exists and its acceptance is stored", async () => {
  const c = env.client();
  const form = await c.get("/register");
  assert.match(form.text, /<dialog id="privacy-dialog"[\s\S]*never contain your course names, assignment titles[\s\S]*<\/dialog>/);
  assert.match(form.text, /never contain your course names, assignment titles/);
  assert.equal(env.db.prepare("SELECT COUNT(*) n FROM users WHERE display_name = 'Privacy Student'").get().n, 0);
  await c.post("/register", { display_name: "Privacy Student", accept_privacy: "yes" });
  assert.ok(env.db.prepare("SELECT privacy_accepted_at FROM users WHERE display_name = 'Privacy Student'").get().privacy_accepted_at);
});

test("AT-17 meaningful actions are logged with a pseudonymous ID; browsing adds nothing", async () => {
  const c = env.client();
  await c.register("Event Student");
  const uid = env.db.prepare("SELECT id FROM users WHERE display_name = 'Event Student'").get().id;
  const start = allEvents().length;

  const course = String((await c.createCourse("Marketing")).id);
  await c.post(`/courses/${course}/sections`, { name: "Cases" });
  await c.createAssignment({ title: "Case study: Acme", course_id: course, deadline_date: "2027-03-20", notes: "private note" });
  const aid = env.db.prepare("SELECT id FROM assignments WHERE title = 'Case study: Acme'").get().id;
  await c.get("/dashboard");
  await c.post(`/assignments/${aid}/complete`, { return_to: "/dashboard" });

  const logged = allEvents().slice(start);
  assert.deepEqual(logged.map((e) => [e.type, e.meaningful]), [
    ["course_created", 1], ["activation", 0], ["section_created", 1], ["assignment_created", 1], ["assignment_completed", 1],
  ]);
  const actor = logged[0].actor;
  assert.match(actor, /^[0-9a-f]{24}$/);
  assert.ok(logged.every((e) => e.actor === actor));
  assert.notEqual(actor, String(uid));

  const count = allEvents().length;
  for (const path of ["/dashboard", "/courses", `/courses/${course}`, `/assignments/${aid}/edit`, "/import", "/privacy"]) await c.get(path);
  assert.equal(allEvents().length, count, "page views are not recorded");

  await c.post("/signout", {});
  const end = allEvents().at(-1);
  assert.equal(end.type, "session_end");
  assert.equal(end.meaningful, 0);
  assert.ok(Number.isInteger(JSON.parse(end.props).active_seconds));
});

test("AT-18 stored events contain no names, titles, notes or deadlines (including imports)", async () => {
  const c = env.client();
  await c.register("Import Student");
  await c.get("/import");
  await c.post("/import", { json: fs.readFileSync(new URL("../../fixtures/sample-import.json", import.meta.url), "utf8") });
  const imported = allEvents().filter((e) => e.type === "course_imported").at(-1);
  assert.equal(imported.meaningful, 1);
  assert.deepEqual(JSON.parse(imported.props), { source: "json", courses: 2, sections: 3, assignments: 5 });

  const dump = JSON.stringify(allEvents());
  for (const secret of ["Event Student", "Privacy Student", "Import Student", "Marketing", "Cases", "Case study", "private note",
    "2027-03-20", "Product Delivery", "PRD outline", "kin-pdm-301"]) {
    assert.ok(!dump.includes(secret), `events contain "${secret}"`);
  }
  const cols = env.db.prepare("PRAGMA table_info(events)").all().map((r) => r.name);
  assert.deepEqual(cols, ["id", "actor", "type", "meaningful", "props", "created_at"]);
});
