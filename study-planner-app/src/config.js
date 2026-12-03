// Runtime configuration from environment variables (see .env.example). No secrets are required:
// the analytics salt is generated once per database and stored in it (see db.js).
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));

export function loadConfig(env = process.env) {
  return {
    root: ROOT,
    host: env.HOST || "127.0.0.1",
    port: Number(env.PORT || 3000),
    databasePath: env.DATABASE_PATH || path.join(ROOT, "data", "study-planner.db"),
    timeZone: env.APP_TIMEZONE || "Asia/Jerusalem",
    cookieSecure: env.COOKIE_SECURE === "true",
    sessionIdleMinutes: Number(env.SESSION_IDLE_MINUTES || 120),
    sessionMaxHours: Number(env.SESSION_MAX_HOURS || 12),
    logRequests: env.LOG_REQUESTS === "true",
  };
}
