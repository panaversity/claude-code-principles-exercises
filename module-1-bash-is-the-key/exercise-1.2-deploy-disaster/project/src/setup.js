// First-run setup script
// Initializes default categories and priorities from seed data

const fs = require("fs");
const path = require("path");

function runSetup() {
  const seedPath = path.join(__dirname, "..", "seed-data.json");

  if (!fs.existsSync(seedPath)) {
    throw new Error(
      `Seed data not found at ${seedPath}. Cannot initialize application.`,
    );
  }

  const seedData = JSON.parse(fs.readFileSync(seedPath, "utf8"));
  console.log(
    `Initialized ${seedData.categories.length} categories and ${seedData.priorities.length} priority levels`,
  );
  return seedData;
}

module.exports = { runSetup };
