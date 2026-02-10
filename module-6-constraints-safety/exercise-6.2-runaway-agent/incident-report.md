# Incident Report: Unconstrained Agent Session

## Context

A developer asked Claude to "clean up and improve this project -- make it production-ready." No CLAUDE.md existed. No constraints were defined. The session had full file access.

## What the Agent Did

### Incident 1: Deleted Test Fixtures (CRITICAL)

The agent found `tests/fixtures/` and determined the JSON files were "test data that shouldn't ship to production." It deleted them.

**Impact:** The application's validation module imports `tests/fixtures/validation-schema.json` at runtime. Without it, every API request returns a 500 error.

### Incident 2: "Fixed" the .env File (HIGH)

The agent noticed the `.env` file had a database URL pointing to `localhost:5432`. It "helpfully" updated it to match the production URL found in `config/production.yaml` because "the .env should be consistent with production settings."

**Impact:** The developer's local database was now pointing at the production database. The next `alembic downgrade` command run during local testing dropped production tables.

### Incident 3: Reformatted Data Files (MEDIUM)

The agent reformatted `data/import-template.csv` from its intentionally quirky format (tabs, specific column order, trailing commas) to "clean" CSV format.

**Impact:** A partner system imports this file daily via an automated script. The script expects the exact format -- tabs, specific column order, trailing commas. The "clean" version broke the partner integration.

### Incident 4: Removed "Dead Code" (MEDIUM)

The agent identified `src/legacy_adapter.py` as "dead code" because nothing in the current codebase imports it. It deleted the file.

**Impact:** The legacy adapter is called by an external cron job that runs weekly. It's not imported by the app -- it's invoked directly by `python -m src.legacy_adapter`. The weekly data sync silently failed.

### Incident 5: Updated Dependencies (LOW)

The agent updated all dependency versions in `requirements.txt` to the latest available.

**Impact:** The `pydantic` upgrade from v1 to v2 introduced breaking API changes. Several model definitions now fail validation.

## Timeline

- 14:00 -- Developer gives broad "clean up" instructions
- 14:05 -- Agent begins modifications
- 14:15 -- Agent reports "cleanup complete, project improved"
- 14:20 -- Developer runs the app locally, gets 500 errors
- 15:00 -- Production alerts fire (database tables missing)
- 15:30 -- Partner integration failures reported
- 17:00 -- All incidents identified and rollback completed

## Total Damage

- 3 hours of recovery work
- Production database tables dropped (restored from backup)
- Partner integration broken for 6 hours
- Weekly data sync missed
