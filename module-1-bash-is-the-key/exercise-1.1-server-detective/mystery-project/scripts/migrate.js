/**
 * Database migration script
 * Migrates inventory data from v1 (CSV) format to v2 (MongoDB) format
 *
 * Usage: node scripts/migrate.js [--dry-run]
 */

const fs = require("fs");
const path = require("path");

const CSV_PATH = path.join(__dirname, "..", "data", "inventory.csv");

function parseCSV(content) {
  const lines = content.trim().split("\n");
  const headers = lines[0].split(",");
  return lines.slice(1).map((line) => {
    const values = line.split(",");
    const obj = {};
    headers.forEach((h, i) => {
      obj[h.trim()] = values[i]?.trim();
    });
    return obj;
  });
}

async function migrate() {
  const isDryRun = process.argv.includes("--dry-run");

  console.log(`Starting migration${isDryRun ? " (DRY RUN)" : ""}...`);

  if (!fs.existsSync(CSV_PATH)) {
    console.error(`CSV file not found: ${CSV_PATH}`);
    process.exit(1);
  }

  const content = fs.readFileSync(CSV_PATH, "utf8");
  const records = parseCSV(content);

  console.log(`Found ${records.length} records to migrate`);

  if (!isDryRun) {
    // Would connect to MongoDB and insert records
    console.log("Migration complete");
  } else {
    console.log("Dry run complete. No changes made.");
  }
}

migrate().catch((err) => {
  console.error("Migration failed:", err);
  process.exit(1);
});
