// AT-01-AT-05 (simulated authentication, DEC-23) and session/CSRF security checks.
import { test, before, after } from "node:test";
import assert from "node:assert/strict";
import { startApp } from "../helpers.js";

let env;
before(async () => { env = await startApp(); });
after(() => env.close());
const events = (type) => env.db.prepare("SELECT * FROM events WHERE type = ?").all(type);

test("AT-01 valid simulated registration: no e-mail/password fields, account created, dashboard opens, event recorded", async () => {
  const c = env.client();
  const form = await c.get("/register");
  assert.equal(form.status, 200);
  assert.doesNotMatch(form.text, /type="(email|password)"/);
  assert.doesNotMatch(form.text, /name="(email|password)"/);
  assert.match(form.text, /I accept the <a[^>]*>Privacy Policy<\/a>/);
  const before = events("registration").length;
  const res = await c.post("/register", { display_name: "Demo Student 7", accept_privacy: "yes" });
  assert.equal(res.status, 200);
  assert.match(res.url, /^\/dashboard/);
  assert.match(res.text, /Demo Student 7/);
  assert.doesNotMatch(res.text, /class="badge">simulated</);
  const user = env.db.prepare("SELECT * FROM users WHERE display_name = 'Demo Student 7'").get();
  assert.equal(user.kind, "simulated");
  assert.ok(user.privacy_accepted_at);
  assert.equal(events("registration").length, before + 1);
});

test("AT-02 invalid simulated registration: empty name, e-mail-like name, notice not accepted -> error, no account", async () => {
  const c = env.client();
  await c.get("/register");
  const n = () => env.db.prepare("SELECT COUNT(*) n FROM users").get().n;
  const start = n();
  for (const [fields, message] of [
    [{ display_name: "", accept_privacy: "yes" }, /Enter a display name/],
    [{ display_name: "someone@example.com", accept_privacy: "yes" }, /not an e-mail address/],
    [{ display_name: "Demo Student 8" }, /Accept the Privacy Policy/],
    [{ display_name: "x", accept_privacy: "yes" }, /2–40 characters/],
    [{ display_name: "<script>", accept_privacy: "yes" }, /letters, digits/],
  ]) {
    const res = await c.post("/register", fields);
    assert.equal(res.status, 422);
    assert.match(res.text, message);
    assert.match(res.text, /role="alert"/);
  }
  assert.equal(n(), start);
});

test("AT-03 sign in as a demo account, sign out, protected page redirects to sign-in", async () => {
  const c = env.client();
  const res = await c.signInAs("Demo Student A");
  assert.match(res.url, /^\/dashboard/);
  assert.match(res.text, /<h1>Dashboard<\/h1>/);
  const out = await c.post("/signout", {});
  assert.match(out.url, /^\/signin\?msg=signed_out/);
  const again = await c.get("/dashboard", { follow: false });
  assert.equal(again.status, 303);
  assert.match(again.location, /^\/signin/);
});

test("AT-04 invalid sign-in: unknown account, forged and expired sessions are denied without data", async () => {
  const c = env.client();
  await c.get("/signin");
  const bad = await c.post("/signin", { account_id: "999999" });
  assert.equal(bad.status, 401);
  assert.match(bad.text, /does not exist/);
  assert.doesNotMatch(bad.text, /Dashboard<\/h1>/);

  const forged = env.client();
  forged.jar.set("sp_session", "forged-token-value-that-does-not-exist");
  const r1 = await forged.get("/dashboard", { follow: false });
  assert.equal(r1.status, 303);
  assert.match(r1.location, /^\/signin/);

  const victim = env.client();
  await victim.signInAs("Demo Student A");
  env.db.prepare("UPDATE sessions SET last_seen = last_seen - 3 * 3600 * 1000").run(); // idle > 120 min
  const r2 = await victim.get("/dashboard", { follow: false });
  assert.equal(r2.status, 303);
});

test("AT-05 simulated recovery: link only in the on-screen outbox, works once, ends other sessions", async () => {
  const other = env.client();
  await other.signInAs("Demo Student B");
  assert.equal((await other.get("/dashboard", { follow: false })).status, 200);

  const c = env.client();
  await c.get("/recover");
  const id = /<option value="(\d+)">Demo Student B</.exec(c.html)[1];
  const outbox = await c.post("/recover", { account_id: id });
  assert.match(outbox.text, /Simulated outbox/);
  assert.match(outbox.text, /Nothing was e-mailed/);
  const link = /href="(\/recover\/[A-Za-z0-9_-]+)" id="recovery-link"/.exec(outbox.text)[1];
  assert.equal(env.db.prepare("SELECT COUNT(*) n FROM recovery_links WHERE token_hash = ?").get(link.split("/")[2]).n, 0, "raw token not stored");

  await c.get(link);
  const used = await c.post(link, {});
  assert.match(used.url, /^\/dashboard\?msg=recovered/);
  assert.match(used.text, /Demo Student B/);
  assert.equal((await other.get("/dashboard", { follow: false })).status, 303, "other session ended");

  const second = env.client();
  const again = await second.get(link);
  assert.equal(again.status, 400);
  assert.match(again.text, /invalid, expired or already used/);
});

test("AT-05 an expired recovery link is rejected", async () => {
  const c = env.client();
  await c.get("/recover");
  const id = /<option value="(\d+)">Demo Student A</.exec(c.html)[1];
  const outbox = await c.post("/recover", { account_id: id });
  const link = /href="(\/recover\/[A-Za-z0-9_-]+)"/.exec(outbox.text)[1];
  env.db.prepare("UPDATE recovery_links SET expires_at = 0").run();
  assert.equal((await c.get(link)).status, 400);
});

test("security: CSRF token required, cookies HttpOnly + SameSite, security headers set", async () => {
  const c = env.client();
  await c.signInAs("Demo Student A");
  c.csrf = "wrong";
  const res = await c.post("/courses", { name: "CSRF test" });
  assert.equal(res.status, 403);
  assert.equal(env.db.prepare("SELECT COUNT(*) n FROM courses WHERE name = 'CSRF test'").get().n, 0);

  const raw = await fetch(env.base + "/signin");
  const cookies = raw.headers.getSetCookie().join("\n");
  assert.match(cookies, /HttpOnly/);
  assert.match(cookies, /SameSite=/);
  assert.match(raw.headers.get("content-security-policy"), /default-src 'self'/);
  assert.equal(raw.headers.get("x-frame-options"), "DENY");
  assert.equal(raw.headers.get("x-powered-by"), null);
});
