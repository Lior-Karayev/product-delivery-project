// Starts the app on a fresh database for the end-to-end tests.
import fs from "node:fs";
const db = process.env.DATABASE_PATH;
for (const f of [db, `${db}-wal`, `${db}-shm`]) fs.rmSync(f, { force: true });
await import("../src/server.js");
