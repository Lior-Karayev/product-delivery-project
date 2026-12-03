// Prints the analytics events (for acceptance checks AT-17 and AT-18). Shows exactly what is stored.
import { loadConfig } from "../src/config.js";
import { openDatabase } from "../src/db.js";

const db = openDatabase(loadConfig().databasePath);
const rows = db.prepare("SELECT id, actor, type, meaningful, props, created_at FROM events ORDER BY id DESC LIMIT 50").all();
console.table(rows.reverse());
console.table(db.prepare("SELECT type, meaningful, COUNT(*) AS n FROM events GROUP BY type, meaningful ORDER BY type").all());
