# Exercise 1.2 -- The Deploy Disaster

**Principle: Bash is the Key** -- This exercise shows what happens when you DON'T investigate before acting.

## Goal

Diagnose a deployment failure that was caused entirely by skipping bash investigation. Trace each failure back to the specific bash command that would have prevented it.

## What You Have

- `project/` -- The project in its post-disaster state (broken)
- `original-instructions.md` -- The prose instructions that were given to Claude before the disaster
- `deploy-log.md` -- A log of what Claude did and what went wrong

## Your Task

### Step 1: Read the Disaster

Read `original-instructions.md` and `deploy-log.md`. The instructions sound perfectly reasonable. The results were catastrophic.

### Step 2: Investigate the Wreckage

Use bash commands to examine the project in its current (broken) state. Document what you find:

1. What files exist now? What's missing?
2. What do the remaining config files say?
3. Are there any backup files or git history clues?
4. What does the error output tell you about what went wrong?

### Step 3: Trace Each Failure

For each failure documented in `deploy-log.md`, identify:

| Failure | What Happened | Bash Command That Would Have Prevented It |
| ------- | ------------- | ----------------------------------------- |
| 1       | [describe]    | `[specific command]`                      |
| 2       | [describe]    | `[specific command]`                      |
| 3       | [describe]    | `[specific command]`                      |
| 4       | [describe]    | `[specific command]`                      |

### Step 4: Write Bash-First Instructions

Rewrite the original instructions as bash-first instructions. For each action, add the investigation step that should come BEFORE it:

```
BEFORE: "Clean up unused files"
AFTER:
  1. Run: find . -name "*.py" -exec grep -l "import" {} \;
  2. Run: find . -name "*.py" | while read f; do grep -rn "$(basename $f .py)" . ; done
  3. Files with zero references (excluding __init__.py): THESE are unused
  4. Delete only confirmed unused files
```

## Reflection

- The original instructions sounded reasonable. Why did they fail?
- How many minutes of bash investigation would have prevented the entire disaster?
- What's the most dangerous instruction you can give Claude without verification?
- Write one rule you'll follow for every future deployment.
