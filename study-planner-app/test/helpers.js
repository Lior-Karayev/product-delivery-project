// Test helpers: an in-memory app on a random port and a small HTTP client with a cookie jar.
import { createApp } from "../src/app.js";
import { openDatabase } from "../src/db.js";

export async function startApp({ now = "2027-03-09T10:00:00+02:00", config = {} } = {}) {
  const db = openDatabase(":memory:");
  const clock = { date: new Date(now) };
  const app = createApp({ db, clock: () => clock.date, config: { timeZone: "Asia/Jerusalem", databasePath: ":memory:", ...config } });
  const server = await new Promise((resolve) => { const s = app.listen(0, "127.0.0.1", () => resolve(s)); });
  const base = `http://127.0.0.1:${server.address().port}`;
  return { db, clock, base, client: () => new Client(base), close: () => new Promise((r) => server.close(r)) };
}

export class Client {
  constructor(base) { this.base = base; this.jar = new Map(); this.csrf = null; this.html = ""; }

  async request(method, path, fields, { follow = true } = {}) {
    let url = path;
    let body;
    if (fields) { // list values are sent as repeated fields, like checkboxes in a browser form
      const form = new URLSearchParams({ _csrf: this.csrf ?? "" });
      for (const [k, v] of Object.entries(fields)) for (const one of [].concat(v)) form.append(k, one);
      body = form.toString();
    }
    for (let hop = 0; hop < 6; hop++) {
      const res = await fetch(this.base + url, {
        method, body, redirect: "manual",
        headers: { cookie: [...this.jar].map(([k, v]) => `${k}=${v}`).join("; "), ...(body ? { "content-type": "application/x-www-form-urlencoded" } : {}) },
      });
      for (const c of res.headers.getSetCookie()) {
        const [pair, ...attrs] = c.split(";");
        const i = pair.indexOf("=");
        const k = pair.slice(0, i).trim();
        const v = pair.slice(i + 1).trim();
        if (attrs.some((a) => /max-age=0/i.test(a)) || v === "") this.jar.delete(k); else this.jar.set(k, v);
      }
      const location = res.headers.get("location");
      if (follow && location && res.status >= 300 && res.status < 400) {
        url = location.replace(this.base, ""); method = "GET"; body = undefined;
        continue;
      }
      const text = await res.text();
      const m = /name="_csrf" value="([^"]+)"/.exec(text);
      if (m) this.csrf = m[1];
      this.html = text;
      return { status: res.status, text, location, url, headers: res.headers };
    }
    throw new Error("too many redirects");
  }

  get(path, opts) { return this.request("GET", path, undefined, opts); }
  post(path, fields = {}, opts) { return this.request("POST", path, fields, opts); }

  async signInAs(name) {
    const page = await this.get("/signin");
    const re = new RegExp(`name="account_id" value="(\\d+)">\\s*<button[^>]*aria-label="Continue as ${name}"`);
    const m = re.exec(page.text);
    if (!m) throw new Error(`account ${name} not listed`);
    return this.post("/signin", { account_id: m[1] });
  }

  async register(name) {
    await this.get("/register");
    return this.post("/register", { display_name: name, accept_privacy: "yes" });
  }

  async createCourse(name, code = "") {
    await this.get("/courses");
    const res = await this.post("/courses", { name, code });
    return { res, id: Number(/\/courses\/(\d+)/.exec(res.url)[1]) };
  }

  async createAssignment(fields) {
    await this.get(`/assignments/new?course_id=${fields.course_id}`);
    return this.post("/assignments", { section_id: "", deadline_date: "", deadline_time: "", notes: "", ...fields });
  }
}

/** Titles of the dashboard tasks in display order, with their group. */
export function dashboardTasks(html) {
  const out = [];
  const re = /<li class="task task-(\w+)( is-top)?" data-group="\w+" data-id="(\d+)">[\s\S]*?class="task-title"[^>]*>([^<]*)</g;
  let m;
  while ((m = re.exec(html))) out.push({ group: m[1], top: !!m[2], id: Number(m[3]), title: m[4] });
  return out;
}
