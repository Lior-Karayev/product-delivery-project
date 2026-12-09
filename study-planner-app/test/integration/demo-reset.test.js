// Hidden "Reset demo" page used to start the presentation from scratch.
import { test } from "node:test";
import assert from "node:assert/strict";
import { startApp } from "../helpers.js";

const count = (db, table) => db.prepare(`SELECT COUNT(*) AS n FROM ${table}`).get().n;

test("demo reset: needs the code and a confirmation, then deletes every account and reloads the demo data", async () => {
  const env = await startApp({ config: { demoResetCode: "open-sesame" } });
  try {
    const c = env.client();
    await c.get("/register");
    await c.post("/register", { display_name: "Partner Tester", accept_privacy: "yes" });
    const dash = await c.get("/dashboard");
    assert.match(dash.text, /Partner Tester/);
    assert.match(dash.text, /href="\/demo\/reset"/, "the footer links to the reset page");

    assert.match((await c.get("/demo/reset")).text, /Reset code/);
    assert.equal((await c.post("/demo/reset", { code: "wrong", confirm: "yes" })).status, 403);
    assert.equal((await c.post("/demo/reset", { code: "open-sesame" })).status, 422, "the confirmation box is required");
    assert.match((await c.get("/dashboard")).text, /Partner Tester/, "nothing was deleted yet");

    const r = await c.post("/demo/reset", { code: "open-sesame", confirm: "yes" });
    assert.match(r.url, /^\/signin\?msg=demo_reset$/);
    assert.match(r.text, /The demo was reset/);
    assert.doesNotMatch(r.text, /Partner Tester/, "created accounts are gone");
    assert.deepEqual(env.db.prepare("SELECT display_name FROM users ORDER BY id").all().map((u) => u.display_name), ["Demo Student A", "Demo Student B"]);
    assert.equal(count(env.db, "courses"), 3);
    assert.equal(count(env.db, "assignments"), 7);
    assert.equal(count(env.db, "events"), 0);
    assert.equal(count(env.db, "sessions"), 0);
    assert.match((await c.get("/dashboard")).url, /^\/signin/, "the person who reset is signed out");

    await c.signInAs("Demo Student A");
    const a = await c.get("/dashboard");
    assert.match(a.text, /Read chapter 2: product discovery/);
  } finally { await env.close(); }
});

test("demo reset: without a configured code only the confirmation is asked; five wrong codes lock it when a code is set", async () => {
  const open = await startApp();
  try {
    const c = open.client();
    assert.doesNotMatch((await c.get("/demo/reset")).text, /Reset code/);
    assert.match((await c.post("/demo/reset", { confirm: "yes" })).url, /msg=demo_reset/);
  } finally { await open.close(); }

  const env = await startApp({ config: { demoResetCode: "open-sesame" } });
  try {
    const c = env.client();
    await c.get("/demo/reset");
    for (let i = 0; i < 5; i++) assert.equal((await c.post("/demo/reset", { code: "nope", confirm: "yes" })).status, 403);
    assert.equal((await c.post("/demo/reset", { code: "open-sesame", confirm: "yes" })).status, 429);
  } finally { await env.close(); }
});

test("deployment: an optional site password guards every page except the health check, and pages ask not to be indexed", async () => {
  const env = await startApp({ config: { sitePassword: "team pass" } });
  try {
    const basic = (p) => ({ authorization: "Basic " + Buffer.from("anyone:" + p).toString("base64") });
    let r = await fetch(env.base + "/signin");
    assert.equal(r.status, 401);
    assert.match(r.headers.get("www-authenticate"), /^Basic/);
    assert.equal((await fetch(env.base + "/static/styles.css")).status, 401);
    assert.equal((await fetch(env.base + "/signin", { headers: basic("wrong") })).status, 401);
    r = await fetch(env.base + "/signin", { headers: basic("team pass") });
    assert.equal(r.status, 200);
    assert.equal(r.headers.get("x-robots-tag"), "noindex, nofollow");
    assert.equal((await fetch(env.base + "/healthz")).status, 200);
  } finally { await env.close(); }
});
