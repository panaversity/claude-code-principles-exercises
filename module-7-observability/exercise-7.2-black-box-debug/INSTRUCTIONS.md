# Exercise 7.2 -- The Black Box Debug

**Principle: Observability** -- This exercise shows the difficulty of debugging when you can't see what happened. Without observability, you're doing forensic reconstruction.

## Goal

Debug a failed multi-step Claude session using only raw activity data. Then design the observability instructions that would have made the failure immediately obvious.

## What You Have

- `activity-log.md` -- Raw, unstructured log of what happened during the failed session (file modifications, timestamps, terminal output)
- `task-description.md` -- The original task that was given to Claude
- `final-error.md` -- The error message that appeared at the end

## Your Tasks

### Step 1: Reconstruct the Story

Read `activity-log.md` and reconstruct what Claude was attempting to do. Map the raw events to a narrative:

```
Timeline:
14:00 -- Claude started by...
14:03 -- Then it modified...
14:07 -- This caused...
14:10 -- Attempting to fix, it...
14:15 -- The error at this point was...
```

### Step 2: Identify the Failure Point

The activity log contains the moment where things went wrong. Identify:

- **The exact action** that caused the failure
- **The preceding action** that set up the failure condition
- **The first visible symptom** vs the actual root cause
- **How many steps happened between the cause and the symptom**

### Step 3: Design Observability That Would Have Caught It

Write the observability instructions that, if included in the original task, would have:

1. Made the failure point immediately obvious
2. Prevented the cascading steps that made debugging harder
3. Provided enough context to fix the issue without forensic reconstruction

### Step 4: Create a Minimum Observability Template

Write a reusable "minimum observability template" that should be included in every multi-step task:

```markdown
## Minimum Observability (include in all multi-step tasks)

Before starting:

- [ ] List all planned steps

After each step:

- [ ] Report: what changed, what was verified, any issues

On error:

- [ ] STOP immediately
- [ ] Report: what was attempted, what failed, current state
- [ ] Do NOT attempt to fix without reporting first

After completion:

- [ ] Summary: all changes made, all verifications passed
```

## Reflection

- How long did forensic reconstruction take vs how long structured progress reports would have taken?
- What's the difference between "activity data" and "observability data"?
- At what point in the timeline would observability have changed the outcome?
- Is there a multi-step task where observability ISN'T worth the overhead?
