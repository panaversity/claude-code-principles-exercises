# Exercise 5.2 -- Groundhog Day

**Principle: Persisting State in Files** -- This exercise shows the cost of NOT persisting context between sessions. The same mistakes repeat because nothing was saved.

## Goal

Analyze three session transcripts where work was repeated and mistakes were re-made, then create the persistence files that would have prevented the repetition.

## What You Have

- `session-1-transcript.md` -- First session on the project
- `session-2-transcript.md` -- Second session, one week later
- `session-3-transcript.md` -- Third session, two weeks later

Each transcript shows the user and Claude working on the same project. Sessions 2 and 3 repeat mistakes and re-explore dead ends from previous sessions.

## Your Tasks

### Step 1: Read All Three Transcripts

As you read, keep a tally:

- Repeated mistakes (same error made in multiple sessions)
- Re-explored dead ends (same approach tried and abandoned)
- Re-debated decisions (same question asked and answered)
- Duplicated work (same task done from scratch)

### Step 2: Catalog the Repetitions

| #   | What Was Repeated | Sessions | Time Wasted (estimate) | Would Persistence Have Prevented It? |
| --- | ----------------- | -------- | ---------------------- | ------------------------------------ |
| 1   | [describe]        | 1, 2     | [minutes]              | [yes/no and which file]              |
| 2   | [describe]        | 1, 3     | [minutes]              | [yes/no and which file]              |
| ... | ...               | ...      | ...                    | ...                                  |

### Step 3: Create the Prevention Files

For each repetition, create the file that would have prevented it:

1. **CLAUDE.md** -- For conventions and rules that were re-discovered
2. **ADRs** -- For decisions that were re-debated
3. **Session journal entries** -- For progress that was lost
4. **KNOWN-ISSUES.md** -- For dead ends that were re-explored

### Step 4: Calculate the Cost

- Total estimated time wasted across sessions 2 and 3: \_\_\_ minutes
- Time it would take to write the persistence files at the end of session 1: \_\_\_ minutes
- ROI of persistence: \_\_\_x

### Step 5: Write a Session-End Checklist

Create a checklist that should be completed at the END of every Claude session:

```
SESSION-END CHECKLIST
=====================
[ ] Update CLAUDE.md with any new conventions or rules
[ ] Create ADRs for any new architectural decisions
[ ] Update session journal with today's work
[ ] Document any dead ends explored (and why they're dead ends)
[ ] Note the current project state for the next session
[ ] List open questions that need resolution
```

## Reflection

- Which type of repetition was most costly? (mistakes, dead ends, re-decisions, or duplicated work?)
- What's the minimum amount of writing needed at session end to prevent 80% of repetitions?
- How does the "Groundhog Day" experience change your attitude toward end-of-session documentation?
- Is there a repetition that persistence files would NOT have prevented? Why?
