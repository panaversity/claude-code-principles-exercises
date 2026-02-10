# Exercise 7.1 -- The Progress Tracker

**Principle: Observability** -- If you can't see what your agent is doing, you can't direct it. Progress reporting, checkpoints, and structured output make agent behavior visible.

## Goal

Learn to add explicit observability requirements to Claude instructions, transforming a "black box" task into a visible, step-by-step pipeline.

## What You Have

`project/` -- A multi-file project that needs refactoring:

- 4 Python files with functions to rename (camelCase to snake_case)
- Import statements that need updating
- A configuration file that references function names
- A test file that needs to match the renamed functions

## Your Tasks

### Step 1: Run WITHOUT Observability

Give Claude this prompt:

> "Refactor all function names in the project/ directory from camelCase to snake_case. Update all imports and references. Make sure tests still reference the correct function names."

Save the output. Note: Claude will produce a wall of changes with no structured progress information.

### Step 2: Design Observability Requirements

Write a set of observability instructions that you'll add to the prompt:

```markdown
## Progress Reporting Requirements

After each step, report in this exact format:

### Step [N]: [Description]

- Files modified: [list]
- Changes made: [count]
- Verification: [pass/fail with command used]
- Issues found: [any problems or none]

### Summary so far:

- Steps completed: [N] of [total]
- Files modified: [cumulative count]
- Functions renamed: [cumulative count]
- Tests passing: [yes/no]
```

### Step 3: Run WITH Observability

Give Claude the same refactoring task but with your observability requirements attached. Compare the experience:

| Aspect                                    | Without Observability | With Observability |
| ----------------------------------------- | --------------------- | ------------------ |
| Can I see each step as it happens?        |                       |                    |
| Do I know which files were changed?       |                       |                    |
| Can I catch an error before it compounds? |                       |                    |
| Do I know the task is complete?           |                       |                    |

### Step 4: Create a Minimum Observability Template

Based on your experience, create a reusable template that should be appended to ANY multi-step task:

```markdown
## Observability Requirements (append to any multi-step task)

1. Before starting: List all steps you plan to take
2. After each step: Report [format]
3. After all steps: Provide summary [format]
4. If an error occurs: Report immediately with [details]
```

## Bonus Challenge

Add a "checkpoint" system: after every 2 steps, pause and ask for confirmation before continuing. This gives you the ability to course-correct mid-task.

## Reflection

- How did observability change your confidence level during the task?
- What information was most valuable at each checkpoint?
- What's the overhead of adding observability (extra tokens/time)?
- Is the overhead worth it? When would you skip observability?
