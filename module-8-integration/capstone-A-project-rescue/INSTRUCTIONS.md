# Capstone A -- Project Rescue

**Integration of All Seven Principles**

## Goal

Rescue a broken project where multiple principles were violated. This capstone tests your ability to identify which principles are missing, apply them systematically, and produce a project that follows all seven.

## What You Have

`broken-project/` -- A project in crisis. A team used Claude extensively but:

- Never investigated with bash before making changes (Principle 1 violated)
- Gave prose-only instructions (Principle 2 violated)
- Never verified outputs (Principle 3 violated)
- Made all changes in massive commits (Principle 4 violated)
- Saved nothing between sessions (Principle 5 violated)
- Set no constraints on agent behavior (Principle 6 violated)
- Had no progress tracking (Principle 7 violated)

The project has several concrete problems that need fixing.

## Your Task

Apply all seven principles to rescue the project:

### Phase 1: Investigation (Principle 1 -- Bash is the Key)

Use bash commands to understand the current state:

- What files exist? What's their condition?
- Are there configuration errors?
- What does the dependency state look like?
- Are there files that shouldn't be there?

Produce: `investigation-report.md` with bash-generated facts.

### Phase 2: Issue Specification (Principle 2 -- Code as Interface)

Document every issue as a structured record, not prose:

```json
{
  "issues": [
    {
      "id": "ISS-001",
      "file": "path/to/file",
      "type": "config_error|missing_file|wrong_format|broken_reference",
      "description": "specific problem",
      "verification_command": "bash command to confirm"
    }
  ]
}
```

Produce: `issues.json` with all identified problems.

### Phase 3: Verification (Principle 3 -- Verification as Core Step)

For each issue, verify it exists with a specific bash command. Document:

- The command used
- The expected output
- The actual output

Produce: `verification-results.md`

### Phase 4: Rescue Plan (Principle 4 -- Small, Reversible Decomposition)

Break the rescue into atomic steps:

- Each step fixes exactly one issue
- Each step is independently verifiable
- Each step can be reverted

Produce: `rescue-plan.md`

### Phase 5: Persistence (Principle 5 -- Persisting State)

Create all missing persistence artifacts:

- `CLAUDE.md` for the project
- ADRs for key decisions
- Session journal documenting your rescue work

### Phase 6: Constraints (Principle 6 -- Constraints and Safety)

Add safety guardrails:

- File permission rules in CLAUDE.md
- Escalation paths for sensitive operations
- Pre-commit checks

### Phase 7: Observability (Principle 7 -- Observability)

As you execute the rescue, produce structured progress reports:

- What was fixed at each step
- Verification results
- Running issue count (total, fixed, remaining)

Produce: `rescue-log.md`

## Deliverables

1. `investigation-report.md` -- Bash-generated project state
2. `issues.json` -- Structured issue catalog
3. `verification-results.md` -- Verified issue confirmations
4. `rescue-plan.md` -- Atomic rescue steps
5. `CLAUDE.md` -- Project configuration
6. `adrs/` -- Architecture Decision Records
7. `rescue-log.md` -- Progress tracking

## Estimated Time

2-4 hours

## Reflection

After completing the rescue:

- Which principle, if applied from the start, would have prevented the most damage?
- Which principle was hardest to apply retroactively?
- What's your "minimum viable principles" set for any new project?
