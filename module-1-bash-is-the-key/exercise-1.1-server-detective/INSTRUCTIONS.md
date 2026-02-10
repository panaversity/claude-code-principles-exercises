# Exercise 1.1 -- The Server Detective

**Principle: Bash is the Key** -- Use terminal commands to verify state before acting.

## Goal

Learn to investigate a project systematically using bash commands before asking Claude to make any changes. The commands you run in the first 5 minutes determine whether the next 2 hours go smoothly or sideways.

## What You Have

`mystery-project/` -- A web application project handed off by a departing colleague. No documentation, no README, no comments. Just files.

The project contains:

- Multiple programming languages
- Configuration files for at least 2 different services
- Some files that are clearly outdated or unused
- A dependency file that doesn't match what's actually imported
- Hidden files with important configuration

## Your Tasks

### Step 1: The File Survey

Using ONLY bash commands (no opening files in an editor), answer these questions:

1. How many files are in the project? How many in each subdirectory?
2. What programming languages are used? (Hint: check file extensions)
3. What's the largest file? What's the smallest non-empty file?
4. Are there any hidden files or directories? What do they contain?
5. When was each file last modified? Which files haven't been touched in over 6 months?

**Commands to try:** `find`, `wc`, `ls -la`, `ls -R`, `du`, `stat`, `sort`

### Step 2: The Dependency Check

1. Find the dependency/package file(s)
2. List all declared dependencies
3. Use `grep` to check which dependencies are actually imported/used in the code
4. Identify dependencies that are declared but never imported (dead dependencies)
5. Identify imports that reference packages NOT in the dependency file

### Step 3: The Configuration Audit

1. Find all configuration files (`.env`, `.yml`, `.yaml`, `.json`, `.toml`, `.cfg`, `.ini`)
2. Check for any files that reference `localhost`, port numbers, or API URLs
3. Identify any hardcoded values that look like they should be environment variables
4. Check if there are different configs for different environments (dev, staging, prod)

### Step 4: Write the Project Summary

Based on ONLY what your bash commands revealed, write a structured summary:

```
PROJECT SUMMARY (Generated from bash investigation)
====================================================
Language(s): [list]
Total files: [count] across [N] directories
Dependencies: [declared] declared, [used] actually used, [dead] unused
Config files: [count], environments: [list]
Last active: [most recent file modification date]
Potential issues found:
  1. [issue from investigation]
  2. [issue from investigation]
  ...
```

## Bonus Challenge

Write a single bash script (`investigate.sh`) that automates your entire investigation and produces the summary. This script becomes a reusable tool for any future project handoff.

## Reflection

- What did bash commands reveal that simply reading file names would have missed?
- How would your approach to modifying this project differ now versus if you'd just started editing?
- Which bash command was most valuable for understanding the project?
- Could you hand your investigation results to Claude and get better assistance than if you'd just said "help me with this project"?
