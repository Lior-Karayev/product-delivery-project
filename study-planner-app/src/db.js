// SQLite access through Node's built-in driver (node:sqlite). No native add-ons to install.
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { DatabaseSync } from "node:sqlite";

const SCHEMA = fs.readFileSync(new URL("./schema.sql", import.meta.url), "utf8");
export const SEED_ACCOUNTS = ["Demo Student A", "Demo Student B"];

export function openDatabase(file) {
  if (file !== ":memory:") fs.mkdirSync(path.dirname(file), { recursive: true });
  const db = new DatabaseSync(file);
  db.exec("PRAGMA foreign_keys = ON;");
  if (file !== ":memory:") db.exec("PRAGMA journal_mode = WAL;");
  db.exec(SCHEMA);
  const salt = db.prepare("SELECT value FROM meta WHERE key = 'analytics_salt'").get();
  if (!salt) {
    db.prepare("INSERT INTO meta (key, value) VALUES ('analytics_salt', ?)").run(crypto.randomBytes(32).toString("hex"));
  }
  ensureSeedAccounts(db);
  return db;
}

export function ensureSeedAccounts(db) {
  const now = new Date().toISOString();
  for (const name of SEED_ACCOUNTS) {
    const row = db.prepare("SELECT id FROM users WHERE kind = 'seed' AND display_name = ?").get(name);
    if (!row) {
      db.prepare("INSERT INTO users (display_name, kind, privacy_accepted_at, created_at) VALUES (?, 'seed', ?, ?)")
        .run(name, now, now);
    }
  }
}

/** Run fn inside a transaction; roll back on any error. */
export function transaction(db, fn) {
  db.exec("BEGIN IMMEDIATE");
  try {
    const result = fn();
    db.exec("COMMIT");
    return result;
  } catch (err) {
    db.exec("ROLLBACK");
    throw err;
  }
}
