// Loads synthetic demo data (see src/demo.js). Safe to run more than once.
import { loadConfig } from "../src/config.js";
import { openDatabase } from "../src/db.js";
import { seedDemo } from "../src/demo.js";

const cfg = loadConfig();
const db = openDatabase(cfg.databasePath);
const { importSummary, createdB } = seedDemo(db, cfg);
console.log("Demo Student A import:", JSON.stringify(importSummary));
if (createdB) console.log("Demo Student B: created course 'Statistics' with 2 assignments");
console.log("Note: the sample deadlines are in March 2027, so they show as upcoming until then.");
