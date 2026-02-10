# Exercise 5.1 -- The Decision Journal

**Principle: Persisting State in Files** -- Claude forgets everything between sessions. CLAUDE.md, ADRs, and session journals persist context so you never lose progress.

## Goal

Create the persistence artifacts that should have existed from the start for a project that was developed across multiple sessions without any documentation. You'll read transcript excerpts and extract the decisions into durable files.

## What You Have

- `project-files/` -- A minimal project directory (code exists but no documentation)
- `transcript-1.md` -- Excerpt from Session 1: Initial architecture decisions
- `transcript-2.md` -- Excerpt from Session 2: Database choice discussion
- `transcript-3.md` -- Excerpt from Session 3: Authentication approach
- `transcript-4.md` -- Excerpt from Session 4: Deployment strategy debate
- `transcript-5.md` -- Excerpt from Session 5: Error handling convention

## Your Tasks

### Step 1: Read All Transcripts

Read each transcript and extract:

- **Decisions made** (what was decided and WHY)
- **Alternatives considered** (what was rejected and why)
- **Conventions established** (coding patterns, naming, structure)
- **Open questions** (things discussed but not resolved)

### Step 2: Create CLAUDE.md

Write a `CLAUDE.md` file for the project that includes:

1. **Project overview** (2-3 sentences from what you can infer)
2. **Architecture decisions** (from transcripts)
3. **Coding conventions** (from transcript patterns)
4. **Rules** (things Claude should always/never do in this project)
5. **Current state** (what's been built, what's remaining)
6. **Onboarding section** ("If this is your first session on this project, start here")

### Step 3: Create ADRs

Create Architecture Decision Records for the 3 most significant decisions. Use this format:

```markdown
# ADR-001: [Decision Title]

## Status

Accepted

## Context

[Why this decision needed to be made]

## Decision

[What was decided]

## Alternatives Considered

[What else was considered and why it was rejected]

## Consequences

[What this decision means going forward]
```

### Step 4: Create Session Journal Template

Design a `SESSION-JOURNAL.md` template that future sessions should fill in:

```markdown
# Session Journal: [Date]

## Starting State

[What was the project state when this session began?]

## Goals for This Session

[What are we trying to accomplish?]

## Decisions Made

[Any new decisions with rationale]

## Changes Made

[What files were created/modified and why]

## Open Questions

[Things that still need resolution]

## Ending State

[What's the project state now? What should the next session start with?]
```

### Step 5: Write the Onboarding Section

Write the "onboarding" section of CLAUDE.md so thoroughly that a brand-new Claude session could start productively without reading any transcripts.

## Reflection

- How many decisions were buried in transcripts that would be lost between sessions?
- How much time would a new session waste re-discovering what's already been decided?
- Which ADR was the most important to document? Why?
- What's the minimum set of files needed to persist session state?
