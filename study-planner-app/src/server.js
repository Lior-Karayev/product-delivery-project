// Starts the Study Planner MVP. Binds to 127.0.0.1 by default (local demo only).
import { createApp } from "./app.js";
import { loadConfig } from "./config.js";

const cfg = loadConfig();
const app = createApp({ config: cfg });
const server = app.listen(cfg.port, cfg.host, () => {
  console.log(`Study Planner MVP running at http://${cfg.host}:${cfg.port}  (database: ${cfg.databasePath})`);
  console.log("Authentication is SIMULATED (demo accounts only). Do not use real personal data.");
});
for (const sig of ["SIGINT", "SIGTERM"]) process.on(sig, () => server.close(() => process.exit(0)));
