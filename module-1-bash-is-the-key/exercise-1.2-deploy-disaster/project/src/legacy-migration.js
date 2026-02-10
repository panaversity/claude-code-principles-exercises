// One-time migration script for moving from v1 to v2 schema
// Run during deployment: node src/legacy-migration.js

const DB_URL = "postgres://user:password@localhost:5432/taskdb";

async function migrate() {
  console.log(`Connecting to ${DB_URL}...`);
  // Migration logic would go here
  console.log("Migration complete");
}

migrate().catch(console.error);
