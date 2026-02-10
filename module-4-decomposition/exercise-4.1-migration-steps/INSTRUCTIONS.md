# Exercise 4.1 -- The Migration Steps

**Principle: Small, Reversible Decomposition** -- Break big changes into atomic steps. Commit after each. If something breaks, revert the last step -- don't debug a tangled mess.

## Goal

Practice decomposing a multi-file migration into atomic, independently verifiable steps. Each step changes exactly one thing and can be reverted without affecting others.

## What You Have

`project/` -- A project that uses an older configuration format and naming conventions. It needs to be migrated to a new standard.

**Current state (v1):**

- Config in `.ini` format
- Function names in `camelCase`
- Data files in CSV with `|` delimiter
- Import paths use relative references
- No type hints in Python files
- Logging uses `print()` statements

**Target state (v2):**

- Config in YAML format
- Function names in `snake_case`
- Data files in CSV with `,` delimiter (standard)
- Import paths use absolute package references
- Type hints on all public function signatures
- Logging uses the `logging` module

## Your Tasks

### Step 1: Plan the Decomposition

Before changing ANYTHING, plan the migration as 5-6 atomic steps. For each step:

```
Step N: [One-sentence description]
  Changes: [which files, which aspect]
  Verifies: [how to confirm this step worked]
  Depends on: [which previous steps, if any]
  Revert plan: [how to undo just this step]
```

**Rules for each step:**

- Changes exactly ONE type of thing (format OR names OR imports -- never mix)
- Has a verification command that confirms success
- Can be reverted independently
- The project should still work (or at least parse) after each step

### Step 2: Execute with Claude

For each step in your plan:

1. Give Claude the specific step instructions (not the whole migration)
2. Have Claude make the change
3. Run your verification command
4. If verification passes: commit with a descriptive message
5. If verification fails: revert and diagnose

### Step 3: Document the Dependency Chain

Create a diagram showing which steps depend on which:

```
Step 1 (config format) --> Step 3 (config references)
Step 2 (function names) --> Step 4 (import updates)
Step 5 (data format) --> independent
Step 6 (logging) --> independent
```

### Step 4: The Revert Test

Deliberately introduce an error in one of the later steps. Practice reverting JUST that step while keeping all previous steps intact. Document the revert process.

## Bonus Challenge

Can you reorder your steps to maximize parallel work? Which steps could be done simultaneously by different people?

## Reflection

- How does each step being independently verifiable change your confidence level?
- What would debugging look like if all 6 changes were made in a single commit?
- Which step had the trickiest dependency? How did you handle it?
- How does the "revert-don't-fix" mindset change your approach to errors?
