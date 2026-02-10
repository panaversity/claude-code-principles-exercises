# Deployment Log -- What Claude Did

## Actions Taken

### 1. "Remove unused files"

Claude identified `seed-data.json` as "test data, not needed in production" and deleted it.

**Result:** The application's setup script (`src/setup.js`) reads from `seed-data.json` to initialize default task categories on first run. Without it, new deployments crash on startup with `ENOENT: no such file or directory, open 'seed-data.json'`.

### 2. "Update config to production settings"

Claude modified `config/settings.json` to change the port from 3000 to 8080 and updated the database host from `localhost` to `db.production.internal`.

**Result:** The application also reads the port from the `PORT` environment variable, which was set to 3000 in the `.env` file. The config file change was overridden by the env var, so the app still ran on port 3000 -- but the load balancer expected port 8080. Traffic never reached the application.

### 3. "Set environment variables correctly"

Claude saw a `.env.example` file and created a `.env` file from it. But the project ALREADY had a `.env` file with correct values (it was a dotfile, so it wasn't visible in the developer's casual file listing). Claude's new `.env` overwrote the existing one with example/placeholder values.

**Result:** The database connection string was replaced with `postgres://user:password@localhost:5432/taskdb` (the example placeholder). The real production database at `db.production.internal` was no longer referenced.

### 4. "Remove test files"

Claude deleted the `tests/` directory entirely.

**Result:** The `tests/` directory contained `tests/fixtures/sample-tasks.json`, which was imported by `src/task-validator.js` as a validation reference schema. With the fixtures deleted, the validation module throws `MODULE_NOT_FOUND` on every API request.

### 5. "Update database URL"

Claude found a hardcoded database URL in `src/legacy-migration.js` and updated it to match the (now incorrect) `.env` value.

**Result:** The migration script, which was scheduled to run once during deployment, now pointed to localhost instead of the production database. The migration ran successfully against an empty local database, doing nothing, while the production database remained un-migrated.

## Summary of Damage

- **seed-data.json**: Deleted (needed by setup script)
- **.env**: Overwritten with placeholder values (lost real credentials)
- **tests/fixtures/**: Deleted (contained runtime validation schema)
- **config/settings.json**: Changed but irrelevant (overridden by env var)
- **src/legacy-migration.js**: Updated with wrong URL (pointed to localhost)

All five actions sounded reasonable. All five caused failures. Zero bash investigation was performed before any action.
