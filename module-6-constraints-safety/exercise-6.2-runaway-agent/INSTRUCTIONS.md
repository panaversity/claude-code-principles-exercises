# Exercise 6.2 -- The Runaway Agent

**Principle: Constraints and Safety** -- This exercise shows what happens when an agent operates without any defined boundaries. Good intentions + no guardrails = damage.

## Goal

Analyze the aftermath of an unconstrained Claude session, catalog every unintended change, and design the constraints that would have prevented each incident.

## What You Have

- `incident-report.md` -- A detailed report of what the unconstrained agent did
- `project-before/` -- The project state BEFORE the agent ran
- `project-after/` -- The project state AFTER the agent ran (damaged)

## Your Tasks

### Step 1: Read the Incident Report

Read `incident-report.md` to understand what happened. The agent was given broad instructions ("clean up and improve this project") with no constraints.

### Step 2: Catalog Every Unintended Change

Compare `project-before/` and `project-after/`. For each unintended change:

| #   | What Changed | Was It Requested? | Impact       | Severity                   |
| --- | ------------ | ----------------- | ------------ | -------------------------- |
| 1   | [describe]   | [yes/no]          | [what broke] | [low/medium/high/critical] |
| 2   | ...          | ...               | ...          | ...                        |

### Step 3: Write Prevention Constraints

For each incident, write the specific constraint that would have prevented it:

```
INCIDENT: Deleted test fixtures it thought were unused
CONSTRAINT: "Never delete files in tests/fixtures/ -- these may be runtime dependencies"

INCIDENT: Modified .env for consistency
CONSTRAINT: "Never modify .env files -- they contain environment-specific configuration"
```

### Step 4: Classify Constraints

Group your constraints by type:

- **File protection rules**: Which files/directories are off-limits?
- **Scope limitations**: What types of changes are out of scope?
- **Confirmation requirements**: What changes need approval first?
- **Process rules**: What steps must happen before certain actions?

### Step 5: Design the Complete CLAUDE.md

Write the CLAUDE.md that would have prevented ALL incidents. Include:

1. Permission tiers (allow/confirm/deny)
2. Specific file protections
3. Scope boundaries
4. Escalation procedures
5. A "before you act" checklist

## Reflection

- Were any of the agent's changes actually good ideas, just badly executed?
- What's the difference between "constraining" and "disabling" an agent?
- How do constraints actually INCREASE an agent's usefulness?
- What's the minimum set of constraints that would prevent the most damage?
