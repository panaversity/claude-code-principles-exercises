# Exercise 3.2 -- Silent Corruption

**Principle: Verification as Core Step** -- This exercise shows what happens when output passes visual inspection but fails systematic verification.

## Goal

Find three bugs in a "completed" project that was approved without verification. Each bug is invisible to casual reading but detectable with simple bash commands.

## What You Have

- `project/` -- A completed configuration management project
  - `config.yaml` -- Main configuration file
  - `environments/dev.yaml` -- Development overrides
  - `environments/prod.yaml` -- Production overrides
  - `validator.py` -- Configuration validation script
  - `deploy-checklist.md` -- The checklist that was "completed"

The project was delivered with the note: "All configurations validated, environments set up, ready for deployment."

## Your Task

### Step 1: Visual Inspection

Read through the project files. Everything looks reasonable and professional at first glance.

### Step 2: Systematic Verification

Use bash commands to verify these properties:

1. **Consistency check**: Do all environment files define the same set of keys as `config.yaml`?
2. **Value validity**: Are all port numbers in valid range (1-65535)? Are all URLs well-formed?
3. **Cross-reference**: Does `deploy-checklist.md` match what actually exists in the files?
4. **Format integrity**: Is the YAML valid? Are there any invisible characters or encoding issues?

### Step 3: Find the Three Bugs

There are exactly 3 bugs hidden in these files. Each one:

- Looks correct on visual inspection
- Would cause a production failure
- Is detectable with a specific bash command

For each bug you find:

| Bug # | File   | What's Wrong  | How to Detect (bash command) | Production Impact |
| ----- | ------ | ------------- | ---------------------------- | ----------------- |
| 1     | [file] | [description] | `[command]`                  | [what breaks]     |
| 2     | [file] | [description] | `[command]`                  | [what breaks]     |
| 3     | [file] | [description] | `[command]`                  | [what breaks]     |

### Step 4: Write the Post-Mortem

Write a short post-mortem (in a new file `post-mortem.md`) explaining:

- What verification step was skipped for each bug
- Why visual inspection missed it
- The verification commands that should be standard for this type of project

## Reflection

- Were the bugs obvious once you found them?
- What's the difference between "reading" a config file and "verifying" it?
- How would you automate these verification steps?
- What's the cost of finding these bugs in production vs during verification?
