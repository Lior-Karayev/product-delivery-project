// Simulated authentication (DEC-23) with real server-side sessions.
// There are no passwords and no e-mail: a visitor picks a demo account or creates a simulated one.
// What IS enforced: an unguessable session cookie (only its SHA-256 hash is stored), idle and absolute
// expiry, CSRF tokens on every POST, and per-user data isolation in every query (see routes).
import crypto from "node:crypto";
import { track } from "./analytics.js";

export const SESSION_COOKIE = "sp_session";
export const CSRF_COOKIE = "sp_csrf";
const ACTIVE_GAP_MS = 5 * 60 * 1000; // gaps longer than 5 minutes count as idle (KPI-07)

export const sha256 = (s) => crypto.createHash("sha256").update(s).digest("hex");
export const randomToken = (bytes = 32) => crypto.randomBytes(bytes).toString("base64url");

export function parseCookies(header = "") {
  const out = {};
  for (const part of header.split(";")) {
    const i = part.indexOf("=");
    if (i < 0) continue;
    const k = part.slice(0, i).trim();
    if (!k || k in out) continue;
    try { out[k] = decodeURIComponent(part.slice(i + 1).trim()); } catch { /* ignore malformed */ }
  }
  return out;
}

function cookie(res, name, value, cfg, { maxAgeSec, sameSite = "Lax" } = {}) {
  const parts = [`${name}=${encodeURIComponent(value)}`, "Path=/", "HttpOnly", `SameSite=${sameSite}`];
  if (cfg.cookieSecure) parts.push("Secure");
  if (maxAgeSec !== undefined) parts.push(`Max-Age=${maxAgeSec}`);
  res.append("Set-Cookie", parts.join("; "));
}

export function startSession(db, cfg, res, userId) {
  const token = randomToken();
  const now = Date.now();
  db.prepare("INSERT INTO sessions (id_hash, user_id, csrf_token, created_at, last_seen, expires_at) VALUES (?, ?, ?, ?, ?, ?)")
    .run(sha256(token), userId, randomToken(24), now, now, now + cfg.sessionMaxHours * 3600 * 1000);
  cookie(res, SESSION_COOKIE, token, cfg, { maxAgeSec: cfg.sessionMaxHours * 3600 });
}

export function endSession(db, cfg, req, res) {
  if (req.session) {
    track(db, req.user.id, "session_end", { active_seconds: Math.round(req.session.active_ms / 1000) });
    db.prepare("DELETE FROM sessions WHERE id_hash = ?").run(req.session.id_hash);
  }
  cookie(res, SESSION_COOKIE, "", cfg, { maxAgeSec: 0 });
}

/** Ends every session of a user (used by simulated access recovery). */
export function endAllSessions(db, userId) {
  db.prepare("DELETE FROM sessions WHERE user_id = ?").run(userId);
}

export function sessionMiddleware(db, cfg) {
  const idleMs = cfg.sessionIdleMinutes * 60 * 1000;
  return (req, res, next) => {
    req.cookies = parseCookies(req.headers.cookie);
    req.user = null;
    req.session = null;
    const token = req.cookies[SESSION_COOKIE];
    if (token) {
      const s = db.prepare("SELECT * FROM sessions WHERE id_hash = ?").get(sha256(token));
      const now = Date.now();
      if (s && s.expires_at > now && s.last_seen + idleMs > now) {
        const gap = now - s.last_seen;
        const active = s.active_ms + (gap <= ACTIVE_GAP_MS ? gap : 0);
        db.prepare("UPDATE sessions SET last_seen = ?, active_ms = ? WHERE id_hash = ?").run(now, active, s.id_hash);
        req.session = { ...s, active_ms: active };
        req.user = db.prepare("SELECT id, display_name, kind FROM users WHERE id = ?").get(s.user_id);
      } else {
        if (s) db.prepare("DELETE FROM sessions WHERE id_hash = ?").run(s.id_hash);
        cookie(res, SESSION_COOKIE, "", cfg, { maxAgeSec: 0 });
      }
    }
    // Anonymous visitors get a double-submit CSRF token (sign-in, registration and recovery forms).
    let pre = req.cookies[CSRF_COOKIE];
    if (!pre || pre.length < 20) {
      pre = randomToken(24);
      cookie(res, CSRF_COOKIE, pre, cfg, { sameSite: "Strict" });
    }
    req.csrfToken = req.session ? req.session.csrf_token : pre;
    res.locals.user = req.user;
    res.locals.csrfToken = req.csrfToken;
    next();
  };
}

/** Shared-password gate (HTTP Basic auth) for a demo deployment. Any user name; only the password is checked. */
export function sitePasswordGate(password) {
  const expected = sha256(password);
  return (req, res, next) => {
    if (!password || req.path === "/healthz") return next();
    const m = /^Basic ([A-Za-z0-9+/=]+)$/.exec(req.get("authorization") || "");
    const sent = m ? Buffer.from(m[1], "base64").toString("utf8").split(":").slice(1).join(":") : null;
    if (sent !== null && crypto.timingSafeEqual(Buffer.from(sha256(sent)), Buffer.from(expected))) return next();
    res.set("WWW-Authenticate", 'Basic realm="Study Planner demo", charset="UTF-8"');
    res.status(401).type("text").send("This demo is password protected. Ask the team for the password.");
  };
}

export function csrfProtection(renderError) {
  return (req, res, next) => {
    if (req.method !== "POST") return next();
    const sent = String((req.body && req.body._csrf) || "");
    const expected = req.csrfToken || "";
    const ok = sent.length === expected.length && sent.length > 0 &&
      crypto.timingSafeEqual(Buffer.from(sent), Buffer.from(expected));
    if (!ok) return renderError(req, res, 403, "This form has expired. Go back, reload the page and try again.");
    next();
  };
}

export function requireUser(req, res, next) {
  if (req.user) return next();
  if (req.method === "GET") return res.redirect(303, "/signin?msg=signin_required");
  return res.redirect(303, "/signin?msg=signin_required");
}

export function securityHeaders(req, res, next) {
  res.set({
    "Content-Security-Policy": "default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'; object-src 'none'",
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "same-origin",
    "Cross-Origin-Opener-Policy": "same-origin",
    "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
    "X-Robots-Tag": "noindex, nofollow", // a demo: keep it out of search engines
  });
  if (req.method === "GET" && !req.path.startsWith("/static/")) res.set("Cache-Control", "no-store");
  next();
}
