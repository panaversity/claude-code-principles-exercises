// Task validation module
// Uses the fixture schema as the validation reference
const schema = require("../tests/fixtures/sample-tasks.json");

function validateTask(task) {
  const errors = [];

  if (!task.title || typeof task.title !== "string") {
    errors.push("title is required and must be a string");
  }

  if (!schema.categories.includes(task.category)) {
    errors.push(`category must be one of: ${schema.categories.join(", ")}`);
  }

  if (task.priority && !schema.priorities.includes(task.priority)) {
    errors.push(`priority must be one of: ${schema.priorities.join(", ")}`);
  }

  return errors;
}

module.exports = { validateTask };
