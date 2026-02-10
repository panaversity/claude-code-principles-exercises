# Exercise 2.2 -- Lost in Translation

**Principle: Code as Universal Interface** -- This exercise shows how the SAME request produces different results depending on whether it's expressed as prose or code.

## Goal

Analyze two outputs from the same task -- one generated from prose instructions, one from a code specification -- and understand exactly where prose ambiguity caused divergence.

## What You Have

- `prose-instructions.md` -- Natural language instructions given to Claude
- `code-spec.md` -- A structured specification for the same deliverable
- `output-from-prose.md` -- What Claude produced from the prose instructions
- `output-from-spec.md` -- What Claude produced from the code specification
- `company-data.json` -- The source data both outputs were generated from

## Your Tasks

### Step 1: Read Both Instructions

Read `prose-instructions.md` and `code-spec.md`. Notice: they describe the SAME deliverable (an employee directory page). But the prose version leaves many decisions to Claude's interpretation.

### Step 2: Compare the Outputs

Read both outputs side by side. For each difference you find, fill in this table:

| Difference | Prose Output          | Spec Output          | Root Cause (Ambiguity in Prose) |
| ---------- | --------------------- | -------------------- | ------------------------------- |
| 1          | [what prose produced] | [what spec produced] | [which phrase was ambiguous]    |
| 2          | ...                   | ...                  | ...                             |

Target: Find at least 8 differences.

### Step 3: Build a Translation Guide

For each type of ambiguity you found, write a "translation rule" -- how to convert that type of prose into a code constraint:

```
PROSE: "Make it look professional"
AMBIGUITY: What does "professional" mean? Font? Colors? Layout?
CODE TRANSLATION: { "style": { "font": "Inter", "colors": { "primary": "#1a1a2e", "accent": "#0066cc" }, "layout": "grid-3-column" } }
```

### Step 4: Write Your Own Spec

Pick a different deliverable (a project status dashboard, a meeting agenda template, or a customer feedback summary). Write BOTH a prose version and a code spec version. Predict where they'll diverge.

## Reflection

- Which differences between the outputs would have caused rework?
- Is there any case where the prose version produced a BETTER result than the spec?
- How many of your "translation rules" would apply to other tasks beyond this one?
- What's the cost of NOT writing a spec (measured in revision rounds)?
