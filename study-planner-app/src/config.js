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
    // Code asked for on the hidden "Reset demo" page (/demo/reset). Empty: no code is asked (local use).
    demoResetCode: env.DEMO_RESET_CODE || "",
    // Load the demo data at start-up when the database has no courses (hosts whose disk is wiped on restart).
    seedDemoOnStart: env.SEED_DEMO_ON_START === "true",
    // When set, the browser asks for this password (any user name) before showing the site. /healthz stays open.
    sitePassword: env.SITE_PASSWORD || "",
  };
}
