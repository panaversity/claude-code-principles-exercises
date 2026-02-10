# Exercise 4.2 -- The Big Bang Failure

**Principle: Small, Reversible Decomposition** -- This exercise shows the debugging nightmare that results from making too many changes at once.

## Goal

Analyze a single massive commit that broke a project, identify the separate issues tangled together, and design the decomposed approach that would have prevented the failure.

## What You Have

- `commit-message.md` -- The commit message from the massive change
- `git-diff.md` -- The full diff showing all changes made in one commit
- `error-log.md` -- The error output when trying to run the project after the commit
- `original-project/` -- The project state BEFORE the big commit (working)

## Your Tasks

### Step 1: Understand the Scope

Read `commit-message.md` and `git-diff.md`. Count:

- How many files were changed?
- How many different TYPES of changes were made? (renaming, restructuring, updating, adding, deleting)
- Are there changes that are clearly independent of each other?

### Step 2: Identify the Tangled Issues

The error log shows the project doesn't work. But the errors are confusing because multiple changes interact. Identify the 3 separate issues:

| Issue # | What's Wrong | Which Changes Caused It | How It Interacts with Other Changes |
| ------- | ------------ | ----------------------- | ----------------------------------- |
| 1       | [describe]   | [list changes]          | [how it tangles]                    |
| 2       | [describe]   | [list changes]          | [how it tangles]                    |
| 3       | [describe]   | [list changes]          | [how it tangles]                    |

### Step 3: Design the Decomposed Approach

Break the one massive commit into 5+ atomic commits. For each:

```
Commit 1: [title]
  Files changed: [list]
  Type of change: [one type only]
  Verification: [command to confirm it works]
  If it fails: [revert strategy]

Commit 2: [title]
  Depends on: Commit 1
  ...
```

### Step 4: Explain the Prevention

For each of the 3 issues, explain which atomic commit would have caught it BEFORE it tangled with the other issues.

## Reflection

- How much time would decomposition have saved vs the time spent debugging the tangled mess?
- What's the maximum number of files you'd change in a single commit? Why?
- How does "revert the last commit" compare to "figure out which of 8 file changes broke something"?
- Write one rule about commit size that you'll follow going forward.
