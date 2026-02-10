# Capstone B -- Workflow Design

**Integration of All Seven Principles**

## Goal

Design a complete "Director's Playbook" for a new project that embeds all seven principles from day one. This is a proactive exercise -- you're building the system BEFORE problems occur.

## What You Have

`project-brief.md` -- A description of the project you'll be designing the workflow for. (You may also choose your own project if you prefer.)

## Your Task

Create a comprehensive Director's Playbook -- the complete set of artifacts that ensure every Claude session on this project follows all seven principles.

### Part 1: Investigation Protocol (Principle 1)

Design the standard investigation procedure for this project:

- What bash commands should run at the START of every session?
- What questions must be answered before any changes are made?
- Create an `investigate.sh` script that automates the standard investigation

### Part 2: Specification Templates (Principle 2)

Create code-based templates for common request types:

- Feature request template (JSON schema)
- Bug fix template (structured format)
- Refactoring template (with before/after spec)
- Documentation update template

### Part 3: Verification Checklists (Principle 3)

Create verification checklists for each type of change:

- Code change verification (tests pass, lint clean, imports correct)
- Config change verification (valid format, no secrets, environments consistent)
- Data change verification (row counts, format compliance, no corruption)

### Part 4: Decomposition Guidelines (Principle 4)

Write guidelines for breaking work into atomic steps:

- Maximum commit size rules
- Step dependency documentation format
- Checkpoint and revert procedures
- Example decomposition for a common task type

### Part 5: Persistence Artifacts (Principle 5)

Create all persistence files:

- `CLAUDE.md` with all seven principles embedded
- ADR template with examples
- Session journal template
- `KNOWN-ISSUES.md` template
- Decision log format

### Part 6: Constraint Definitions (Principle 6)

Define the complete permission model:

- File classification (allow/confirm/deny)
- Escalation paths
- Pre-commit safety checks
- Trust graduation plan (how permissions expand over time)

### Part 7: Observability Requirements (Principle 7)

Define what visibility looks like:

- Progress report format for multi-step tasks
- Error reporting template
- Checkpoint definitions (when to report, what to include)
- Session summary format

## Deliverables

1. `CLAUDE.md` -- Complete project configuration with all 7 principles
2. `templates/` -- Specification templates for common request types
3. `checklists/` -- Verification checklists by change type
4. `guidelines/decomposition.md` -- How to break work into steps
5. `templates/session-journal.md` -- Session journal template
6. `templates/adr-template.md` -- ADR template
7. `workflow-diagram.md` -- How the seven principles integrate
8. `quick-start.md` -- Onboarding guide for new contributors

## Estimated Time

2-4 hours

## Reflection

- Which principle was easiest to design proactively? Which was hardest?
- How much time does upfront workflow design add vs. the time it saves?
- Would you use this playbook on a real project? What would you change?
- What's the minimum viable playbook (fewest files that capture the most value)?
