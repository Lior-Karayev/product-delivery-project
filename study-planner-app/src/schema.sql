-- Study Planner MVP schema v1. Every user-owned row carries user_id; every query filters on it.
CREATE TABLE IF NOT EXISTS meta (
  key   TEXT PRIMARY KEY,
  value TEXT NOT NULL
);

-- Simulated accounts only (DEC-23): a synthetic display name, no e-mail, no password.
CREATE TABLE IF NOT EXISTS users (
  id                  INTEGER PRIMARY KEY,
  display_name        TEXT NOT NULL,
  kind                TEXT NOT NULL CHECK (kind IN ('seed', 'simulated')),
  privacy_accepted_at TEXT,
  created_at          TEXT NOT NULL
);

-- Server-side sessions. Only a SHA-256 hash of the cookie value is stored.
CREATE TABLE IF NOT EXISTS sessions (
  id_hash    TEXT PRIMARY KEY,
  user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  csrf_token TEXT NOT NULL,
  created_at INTEGER NOT NULL,
  last_seen  INTEGER NOT NULL,
  expires_at INTEGER NOT NULL,
  active_ms  INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX IF NOT EXISTS sessions_user ON sessions(user_id);

-- Simulated access recovery: one-time links, stored as hashes.
CREATE TABLE IF NOT EXISTS recovery_links (
  token_hash TEXT PRIMARY KEY,
  user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  created_at INTEGER NOT NULL,
  expires_at INTEGER NOT NULL,
  used_at    INTEGER
);

CREATE TABLE IF NOT EXISTS courses (
  id          INTEGER PRIMARY KEY,
  user_id     INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  name        TEXT NOT NULL,
  code        TEXT,
  external_id TEXT,
  user_edited INTEGER NOT NULL DEFAULT 0,
  created_at  TEXT NOT NULL,
  updated_at  TEXT NOT NULL,
  UNIQUE (user_id, external_id)
);
CREATE INDEX IF NOT EXISTS courses_user ON courses(user_id);

CREATE TABLE IF NOT EXISTS sections (
  id          INTEGER PRIMARY KEY,
  user_id     INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  course_id   INTEGER NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
  name        TEXT NOT NULL,
  external_id TEXT,
  user_edited INTEGER NOT NULL DEFAULT 0,
  created_at  TEXT NOT NULL,
  updated_at  TEXT NOT NULL,
  UNIQUE (course_id, external_id)
);
CREATE INDEX IF NOT EXISTS sections_user ON sections(user_id);

-- status: open | completed. Completion is never a submission (PRD section 7); submission is Post-MVP.
CREATE TABLE IF NOT EXISTS assignments (
  id           INTEGER PRIMARY KEY,
  user_id      INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  course_id    INTEGER NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
  section_id   INTEGER REFERENCES sections(id) ON DELETE SET NULL,
  title        TEXT NOT NULL,
  notes        TEXT,
  deadline     TEXT,            -- local wall time 'YYYY-MM-DDTHH:MM' in APP_TIMEZONE, or NULL
  status       TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'completed')),
  completed_at TEXT,
  external_id  TEXT,
  user_edited  INTEGER NOT NULL DEFAULT 0,
  created_at   TEXT NOT NULL,
  updated_at   TEXT NOT NULL,
  UNIQUE (course_id, external_id)
);
CREATE INDEX IF NOT EXISTS assignments_user ON assignments(user_id);

-- Imported items the user deleted: a repeated import does not bring them back.
CREATE TABLE IF NOT EXISTS deleted_imports (
  user_id            INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  kind               TEXT NOT NULL CHECK (kind IN ('course', 'section', 'assignment')),
  course_external_id TEXT NOT NULL,
  external_id        TEXT NOT NULL,
  deleted_at         TEXT NOT NULL,
  PRIMARY KEY (user_id, kind, course_external_id, external_id)
);

-- Product analytics (FR-05.1): pseudonymous actor, event type, no content.
CREATE TABLE IF NOT EXISTS events (
  id         INTEGER PRIMARY KEY,
  actor      TEXT NOT NULL,
  type       TEXT NOT NULL,
  meaningful INTEGER NOT NULL CHECK (meaningful IN (0, 1)),
  props      TEXT,
  created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS events_actor ON events(actor);
