// Product analytics (FR-05.1, PM decision Q6). Events carry a pseudonymous actor ID (HMAC of the
// user ID with a per-database salt), the event type and small non-content properties (counts,
// source). Titles, names, notes and deadlines are never stored in events. Page views are not logged.
import crypto from "node:crypto";

export const EVENT_TYPES = {
  // meaningful academic actions (A-09)
  course_created: true,
  course_imported: true,
  section_created: true,
  section_edited: true,
  section_deleted: true,
  assignment_created: true,
  assignment_edited: true,
  assignment_deleted: true,
  assignment_completed: true,
  assignment_reopened: true,
  // supporting events, not meaningful
  registration: false,
  activation: false, // first course created or imported (KPI-02)
  sign_in: false,
  session_end: false, // carries active_seconds (KPI-07)
};

const ALLOWED_PROPS = new Set(["source", "courses", "sections", "assignments", "active_seconds", "reason"]);

export function actorId(db, userId) {
  const salt = db.prepare("SELECT value FROM meta WHERE key = 'analytics_salt'").get().value;
  return crypto.createHmac("sha256", salt).update(`user:${userId}`).digest("hex").slice(0, 24);
}

export function track(db, userId, type, props = {}) {
  if (!(type in EVENT_TYPES)) throw new Error(`Unknown event type: ${type}`);
  const clean = {};
  for (const [k, v] of Object.entries(props)) {
    if (!ALLOWED_PROPS.has(k)) throw new Error(`Event property not allowed: ${k}`);
    if (typeof v !== "number" && !/^[a-z_]{1,20}$/.test(String(v))) throw new Error(`Event property ${k} must be a number or a code`);
    clean[k] = v;
  }
  db.prepare("INSERT INTO events (actor, type, meaningful, props, created_at) VALUES (?, ?, ?, ?, ?)")
    .run(actorId(db, userId), type, EVENT_TYPES[type] ? 1 : 0,
      Object.keys(clean).length ? JSON.stringify(clean) : null, new Date().toISOString());
}

/** Records 'activation' the first time a user has a course (created or imported). */
export function trackActivationIfFirst(db, userId) {
  const actor = actorId(db, userId);
  const done = db.prepare("SELECT 1 FROM events WHERE actor = ? AND type = 'activation'").get(actor);
  if (!done) track(db, userId, "activation");
}
