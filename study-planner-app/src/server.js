// Starts the Study Planner MVP. Binds to 127.0.0.1 by default (local demo only).
import { createApp } from "./app.js";
import { loadConfig } from "./config.js";
import { seedDemo } from "./demo.js";

const cfg = loadConfig();
const app = createApp({ config: cfg });
if (cfg.seedDemoOnStart && !app.locals.db.prepare("SELECT 1 FROM courses LIMIT 1").get()) {
  seedDemo(app.locals.db, cfg);
  console.log("Empty database: loaded the demo data for Demo Student A and Demo Student B.");
}
const server = app.listen(cfg.port, cfg.host, () => {
  console.log(`Study Planner MVP running at http://${cfg.host}:${cfg.port}  (database: ${cfg.databasePath})`);
  if (cfg.sitePassword) console.log("Site password is on (SITE_PASSWORD).");
  console.log("Authentication is SIMULATED (demo accounts only). Do not use real personal data.");
});
for (const sig of ["SIGINT", "SIGTERM"]) process.on(sig, () => server.close(() => process.exit(0)));
