# Task Manager API Specification

## Endpoints

### POST /api/tasks

Create a new task.

**Body:**

```json
{
  "title": "string (required)",
  "category": "string (must be a valid category from seed-data.json)",
  "priority": "string (must be a valid priority from seed-data.json)",
  "due_date": "ISO date string (optional)"
}
```

### GET /api/health

Health check endpoint. Returns `{ "status": "ok" }`.

## Setup

1. Copy `.env.example` to `.env` and fill in production values
2. Run `node src/setup.js` to initialize categories
3. Run `node src/legacy-migration.js` for database migration (one-time)
4. Start server: `node src/app.js`

## Important Notes

- The `seed-data.json` file is required at runtime (not just for testing)
- The `tests/fixtures/sample-tasks.json` file is imported by `task-validator.js`
- The `PORT` environment variable overrides `config/settings.json`
