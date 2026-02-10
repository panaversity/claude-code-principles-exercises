# Seven Principles of Agent Problem Solving: Exercise Guide

**A Hands-On Guide to the Operational Principles That Make AI Agents Effective**

_By Panaversity -- Principles First, Tools Second_

---

## How This Guide Works

Every exercise in this guide teaches one of the Seven Principles of General Agent Problem Solving -- the operational patterns that separate effective AI agent directors from those who struggle. The principles aren't abstract theory. They are concrete working habits that you practice until they become automatic.

**The exercise pattern:**

Each module covers one principle with two exercises. Exercise X.1 is **Guided** -- the principle is identified upfront and you apply it to a realistic scenario. Exercise X.2 is **Discovery** -- you're given a messy situation and must diagnose which principle would have prevented the problem.

**The three skills you'll develop:**

1. **Investigation before action** -- Learning to understand a situation fully before changing it
2. **Precision in communication** -- Expressing requirements so precisely that misinterpretation becomes impossible
3. **Systematic verification** -- Building the habit of checking every output against expectations

**Tool Guide:**

- Use **Claude Code** (terminal-based) for exercises involving bash commands, file manipulation, and git operations
- Use **Cowork** (desktop app) for exercises focused on writing specs, analyzing scenarios, and creating documentation
- Most exercises work with either tool -- the instructions will note when one is strongly preferred

---

## Module 1: Bash is the Key

> **Core Principle:** Claude can DO things through the terminal, not just SAY things. Use bash commands to verify state before acting on assumptions.

### Exercise 1.1 -- The Server Detective (Guided)

**The Problem:**
You've been handed a web application project by a departing colleague. No documentation, no handoff meeting -- just a directory full of files. Before you ask Claude to make ANY changes, you need to understand what you're working with.

**Your Task:**

1. Use bash commands (`ls`, `find`, `wc`, `grep`, `cat`, `head`) to build a complete picture of the project
2. Answer specific investigation questions about the codebase
3. Write a project summary document based entirely on what bash commands revealed

**The Principle at Work:**
Bash lets you gather FACTS about a project -- file counts, line counts, dependency lists, configuration values -- before forming opinions. Investigation before action prevents the most common agent mistakes.

**What You'll Learn:**

- Bash commands are your eyes into a project's actual state
- Investigation before action prevents costly mistakes
- A 5-minute bash survey saves hours of wrong-direction work
- Claude is dramatically more helpful when you give it verified facts, not assumptions

---

### Exercise 1.2 -- The Deploy Disaster (Discovery)

**The Problem:**
A developer gave Claude prose instructions to "clean up and deploy" a project without any bash investigation first. The result: deleted files that were still in use, wrong environment variables, and a broken deployment. You have the project in its post-disaster state plus the original instructions.

**Your Task:**

1. Examine the disaster aftermath and identify what went wrong
2. Trace each failure back to a missing bash investigation step
3. Write the bash-first instructions that would have prevented each failure

**The Twist:**
The original prose instructions sound perfectly reasonable. The failures are invisible without bash verification.

**What You'll Learn:**

- Prose instructions hide assumptions that bash commands would have surfaced
- "Looks right" is not a verification strategy
- Every deployment failure in this scenario maps to a bash command that wasn't run
- The gap between "what you think is there" and "what IS there" is where bugs live

---

## Module 2: Code as Universal Interface

> **Core Principle:** Express specifications and requirements as code (schemas, templates, interfaces), not natural language. Precise inputs produce precise outputs.

### Exercise 2.1 -- The Report Spec (Guided)

**The Problem:**
Your manager asks: "Can you get Claude to make me a nice weekly sales report?" That's it. No format, no data sources, no audience, no delivery schedule. You need to turn this vague request into a precise specification.

**Your Task:**

1. First, give Claude the vague request and save the output
2. Then write a structured spec (JSON schema, template, or interface definition) for the report
3. Give Claude the code spec and compare both outputs
4. Document every difference

**The Principle at Work:**
Natural language is ambiguous by nature. Code is not. A JSON schema for a report leaves zero room for interpretation -- every field, type, and constraint is explicit.

**What You'll Learn:**

- Vague requests produce outputs that match Claude's assumptions, not yours
- A code spec eliminates guesswork -- Claude knows exactly what to produce
- The effort of writing a spec is front-loaded but pays off on every subsequent run
- Code specs are reusable -- prose instructions are not

---

### Exercise 2.2 -- Lost in Translation (Discovery)

**The Problem:**
Two team members asked Claude to create the same deliverable -- an employee directory page for the company intranet. One used a prose description, the other used a code specification. Both outputs exist. One is what the company wanted; the other required three rounds of revision.

**Your Task:**

1. Read both the prose instructions and the code spec
2. Examine both outputs Claude produced
3. For each difference between the outputs, trace it back to the ambiguity in the prose that the code spec resolved
4. Write a "translation guide" that shows how to convert each type of prose ambiguity into a code constraint

**What You'll Learn:**

- The same English sentence can produce wildly different implementations
- Code specs resolve ambiguity at write-time instead of debug-time
- Common prose ambiguities have standard code-spec solutions
- Building a personal library of "prose-to-spec translations" makes you faster over time

---

## Module 3: Verification as Core Step

> **Core Principle:** "Looks right" is not verification. Always check output systematically using objective measures -- diffs, checksums, counts, tests.

### Exercise 3.1 -- The Data Audit (Guided)

**The Problem:**
Claude was asked to clean and transform a customer dataset -- standardize phone numbers, fix email formats, merge duplicate records, and sort by region. The output "looks correct" at first glance. Your job: verify it systematically.

**Your Task:**

1. Use bash commands to verify every transformation claim
2. Check row counts (input vs output), format compliance, duplicate detection, and sort order
3. Document every discrepancy you find
4. Write a verification checklist that could be reused for any data transformation

**The Principle at Work:**
Verification isn't optional -- it's a core step in every agent workflow. Bash gives you objective tools: `wc -l` for counts, `sort -c` for order, `grep` for format compliance, `diff` for change tracking.

**What You'll Learn:**

- Visual inspection misses systematic errors (off-by-one counts, format edge cases)
- Bash verification commands are fast and definitive
- A verification checklist is reusable across similar tasks
- The cost of verification is tiny compared to the cost of shipping wrong data

---

### Exercise 3.2 -- Silent Corruption (Discovery)

**The Problem:**
A "completed" project was delivered after Claude processed it. The project lead glanced at it, said "looks great," and shipped it. Two weeks later, three separate bugs surfaced. All three would have been caught by basic verification.

**Your Task:**

1. Examine the delivered project files
2. Find the three bugs that verification would have caught
3. For each bug, write the specific verification command that would have detected it
4. Write a post-mortem explaining how "looks right" failed

**What You'll Learn:**

- Surface-level correctness hides systematic errors
- Each bug maps to a specific verification command that takes seconds to run
- "Trust but verify" is the right mental model for AI-generated output
- Post-mortems are most useful when they identify the verification step that was skipped

---

## Module 4: Small, Reversible Decomposition

> **Core Principle:** Break big changes into small, atomic steps. Commit after each. If something breaks, revert the last step -- don't debug a tangled mess.

### Exercise 4.1 -- The Migration Steps (Guided)

**The Problem:**
A project needs to migrate from one configuration format to another. The migration touches 6 files, changes 3 naming conventions, and updates 2 dependency references. If done as a single change, any failure is nearly impossible to debug.

**Your Task:**

1. Read the current project and the target format
2. Design a 5-step migration plan where each step is independently verifiable
3. Execute each step with Claude, committing after each
4. Verify each step before moving to the next
5. Document the dependency chain between steps

**The Principle at Work:**
Each step should change exactly one thing and be verifiable in isolation. If step 3 breaks, you revert to step 2 -- you don't spend an hour figuring out which of 47 changes caused the failure.

**What You'll Learn:**

- Atomic steps make failures easy to locate and fix
- "Commit after each step" creates a safety net of revert points
- Step ordering matters -- dependencies between changes dictate the sequence
- Small steps feel slower but are actually faster because debugging time drops to near zero

---

### Exercise 4.2 -- The Big Bang Failure (Discovery)

**The Problem:**
A developer asked Claude to "refactor the entire project" in one go. Claude produced a single massive commit that changed 8 files, renamed 12 functions, updated 3 config files, and modified the build script. The project now fails to build, and the error messages are unhelpful because everything changed at once.

**Your Task:**

1. Examine the git history showing the single massive commit
2. Identify the 3 separate issues tangled together in the commit
3. Design the decomposed approach: break the one commit into 5+ atomic steps
4. Explain which step would have caught each issue before it tangled with the others

**What You'll Learn:**

- Big commits are debugging nightmares because errors compound
- Most "complex" failures are actually 2-3 simple failures tangled together
- Decomposition is a design activity -- the order and granularity of steps matters
- "Revert and decompose" is faster than "debug the tangled mess"

---

## Module 5: Persisting State in Files

> **Core Principle:** Claude forgets everything between sessions. CLAUDE.md files, Architecture Decision Records (ADRs), and session journals persist context across sessions so you never lose progress.

### Exercise 5.1 -- The Decision Journal (Guided)

**The Problem:**
You've inherited a project that has been developed across multiple Claude sessions over two months. There are no notes, no CLAUDE.md, no ADRs -- just code. You have five "decisions" that were made in past sessions (provided as transcript excerpts). Your job: create the persistence artifacts that should have existed from the start.

**Your Task:**

1. Read the transcript excerpts to understand what decisions were made and why
2. Create a CLAUDE.md with project conventions and rules
3. Create ADRs for the three most significant architectural decisions
4. Create a session journal template for future sessions
5. Write a "project onboarding" section in CLAUDE.md that would let a new session start productively

**The Principle at Work:**
Files are the bridge between sessions. A CLAUDE.md tells every future session what matters. ADRs explain WHY decisions were made, not just WHAT was decided. Session journals track progress so no work is repeated.

**What You'll Learn:**

- Without persistence artifacts, every session starts from zero
- CLAUDE.md is the single most impactful file for agent productivity
- ADRs prevent the "why did we do it this way?" question from recurring
- The effort of writing persistence files is repaid many times over

---

### Exercise 5.2 -- Groundhog Day (Discovery)

**The Problem:**
A developer used Claude across three sessions on the same project. Session 2 repeated a mistake from Session 1. Session 3 repeated mistakes from BOTH previous sessions. You have the session transcripts showing the repeated failures. Nothing was persisted between sessions.

**Your Task:**

1. Read the three session transcripts
2. Identify every repeated mistake and wasted effort
3. Create the files that would have prevented each repetition
4. Calculate the total time wasted on repeated work
5. Write a "persistence checklist" for ending any Claude session

**The Twist:**
The repeated mistakes aren't obvious -- they're subtle (same debugging dead-end explored, same configuration approach tried and abandoned, same architectural question re-debated).

**What You'll Learn:**

- Without persistence, sessions don't build on each other -- they restart
- The most expensive repetitions are subtle: re-exploring dead ends, re-debating decisions
- A 5-minute session-end checklist prevents hours of repeated work
- Persistence is a habit, not a project phase

---

## Module 6: Constraints and Safety

> **Core Principle:** Guardrails enable autonomy. Clear boundaries on what an agent can and cannot do let you give it MORE freedom within those boundaries, not less.

### Exercise 6.1 -- The Sandbox Setup (Guided)

**The Problem:**
You're setting up Claude Code to work on a project that contains sensitive files: production database credentials, customer data exports, deployment scripts that push to live servers, and test fixtures. You need to define what Claude can freely modify, what requires confirmation, and what it must never touch.

**Your Task:**

1. Review the project structure and classify every file/directory by sensitivity level
2. Write a CLAUDE.md with explicit permission rules (allow, confirm, deny)
3. Design an escalation path: what happens when Claude needs to modify a restricted file?
4. Test your constraints by writing 5 prompts that should trigger different permission levels
5. Refine the constraints based on any gaps the test prompts reveal

**The Principle at Work:**
Constraints aren't restrictions -- they're enablers. When Claude knows exactly what it CAN'T do, it can act autonomously on everything else. The narrower the guardrails, the wider the autonomy within them.

**What You'll Learn:**

- Permission models have three tiers: allow freely, require confirmation, deny always
- Constraints must be specific (file paths, not categories) to be enforceable
- Escalation paths prevent dead-ends when constraints are too tight
- Trust gradualism: start restrictive, widen as trust is earned

---

### Exercise 6.2 -- The Runaway Agent (Discovery)

**The Problem:**
An unconstrained Claude session was given broad access to a project. Without any safety boundaries defined, it made well-intentioned but destructive changes: deleted test fixtures it thought were unused, modified environment files for "consistency," and reformatted a data file that other systems depended on. You have the project in its post-damage state.

**Your Task:**

1. Examine the damaged project and catalog every unintended change
2. For each incident, write the specific constraint that would have prevented it
3. Classify each constraint by type (file protection, scope limitation, confirmation requirement)
4. Design the complete CLAUDE.md that would have prevented ALL incidents
5. Write a "constraint audit" checklist for any new project

**What You'll Learn:**

- Without constraints, good intentions cause bad outcomes
- Every incident maps to a missing boundary rule
- Constraints should be written BEFORE work starts, not after damage occurs
- A constraint audit is cheaper than a damage recovery

---

## Module 7: Observability

> **Core Principle:** If you can't see what your agent is doing, you can't direct it. Progress reporting, activity logs, and structured output make agent behavior visible and debuggable.

### Exercise 7.1 -- The Progress Tracker (Guided)

**The Problem:**
You're asking Claude to refactor a multi-file project: rename functions across 4 files, update imports, add type annotations, and run tests. Without observability, you'll get a wall of text at the end with no idea what happened along the way.

**Your Task:**

1. Review the project that needs refactoring
2. Write instructions for Claude that include explicit observability requirements
3. Define progress checkpoints (what Claude should report after each step)
4. Define the output format for each report (structured, not prose)
5. Execute the refactoring with your observability-enhanced instructions
6. Compare the experience to running the same task without observability requirements

**The Principle at Work:**
Observability isn't about distrust -- it's about control. When you can see each step as it happens, you can course-correct early instead of discovering problems at the end.

**What You'll Learn:**

- Progress reporting transforms a black box into a visible pipeline
- Structured output formats (tables, checklists) are more useful than prose status updates
- Observability catches drift early -- before it compounds into larger problems
- The effort of adding observability instructions is repaid in debugging time saved

---

### Exercise 7.2 -- The Black Box Debug (Discovery)

**The Problem:**
A colleague ran Claude on a multi-step task and it failed partway through. They have no idea where or why. They didn't ask for progress reports, didn't set checkpoints, and the final output is just an error message. You have an activity log (what files were modified, in what order) but no structured progress data.

**Your Task:**

1. Read the activity log and reconstruct what Claude was attempting
2. Identify where the failure occurred and what caused it
3. Write the observability instructions that would have made the failure immediately obvious
4. Design a "minimum observability template" that should be included in every multi-step task

**The Twist:**
The activity log is raw and unstructured -- file modification timestamps, git diffs, and terminal output. Extracting the story requires detective work.

**What You'll Learn:**

- Without observability, debugging requires forensic reconstruction
- Raw activity data is not the same as structured progress reports
- A minimum observability template prevents "what happened?" investigations
- The cost of adding observability upfront is a fraction of the cost of debugging after the fact

---

## Module 8: Integration Capstones

> **Choose one. Spend real time on it. This is where all seven principles come together.**

### Capstone A -- Project Rescue

**The Problem:**
You receive a project in crisis. A team used Claude extensively but violated multiple principles: no bash investigation before changes, prose-only instructions, no verification of outputs, massive single commits, no persistence between sessions, no constraints on agent behavior, and no progress tracking. The project is broken in several ways.

**Your Task:**

1. Investigate the project state using bash (Principle 1)
2. Document what's wrong using code, not prose (Principle 2)
3. Verify each issue systematically (Principle 3)
4. Plan the rescue as atomic, reversible steps (Principle 4)
5. Create all missing persistence artifacts (Principle 5)
6. Set up constraints for the rescue work (Principle 6)
7. Track your rescue progress with structured reports (Principle 7)

**Deliverables:**

- Investigation report (bash-generated facts)
- Issue catalog (structured, not prose)
- Step-by-step rescue plan with revert points
- CLAUDE.md, ADRs, and session journal for the project
- Constraint definitions for ongoing work
- Progress log showing each rescue step and its verification

**Estimated Time:** 2-4 hours

---

### Capstone B -- Workflow Design

**The Problem:**
You're starting a brand-new project from scratch. Before writing a single line of code or content, design the complete agent workflow that applies all seven principles.

**Your Task:**

Create a "Director's Playbook" -- the complete set of artifacts that ensure every Claude session on this project follows all seven principles:

1. **Investigation protocol**: Standard bash commands to run at session start
2. **Specification templates**: Code-based templates for common request types
3. **Verification checklists**: What to check after every type of change
4. **Decomposition guidelines**: How to break work into atomic steps
5. **Persistence artifacts**: CLAUDE.md, ADR template, session journal template
6. **Constraint definitions**: Permission model, escalation paths, safety rules
7. **Observability requirements**: Progress reporting format, checkpoint definitions

**Deliverables:**

- Complete CLAUDE.md with all seven principles embedded
- Template library (spec templates, verification checklists, session journal)
- Workflow diagram showing how the seven principles integrate
- "Quick start" guide for any new contributor to follow the workflow

**Estimated Time:** 2-4 hours

---

### Capstone C -- Your Scenario

**The Problem:**
Take a real project you're working on (or want to start) and apply the seven principles assessment.

**Your Task:**

1. **Audit**: For each principle, rate your current project 1-4 using the rubric
2. **Gaps**: Identify the 3 largest principle gaps
3. **Implement**: Create the missing artifacts for your top 3 gaps
4. **Test**: Run a real Claude session using your new artifacts
5. **Reflect**: Compare the session quality before and after

**Deliverables:**

- Principle audit scorecard (7 principles x 4-point scale)
- Gap analysis with prioritized improvements
- Implemented artifacts for top 3 gaps
- Before/after comparison from a real session
- Personal "principles checklist" for future projects

**Estimated Time:** 2-4 hours (depends on project complexity)

---

## Assessment Rubric

For each exercise, evaluate yourself on:

| Criteria                    |          Beginner (1)          |       Developing (2)       |         Proficient (3)         |               Advanced (4)               |
| --------------------------- | :----------------------------: | :------------------------: | :----------------------------: | :--------------------------------------: |
| **Principle Understanding** |     Can name the principle     | Can explain why it matters | Can apply it to new situations |          Can teach it to others          |
| **Investigation Quality**   |     Skipped investigation      |   Partial investigation    | Systematic bash-first approach |      Reusable investigation scripts      |
| **Specification Precision** |    Prose-only instructions     |       Some structure       | Code specs with clear schemas  | Specs that prevent all misinterpretation |
| **Verification Rigor**      |   Trusted visual inspection    |     Manual spot-checks     |  Systematic bash verification  |     Automated verification pipeline      |
| **Decomposition Skill**     |      Single large changes      | Some breakdown into steps  | Atomic steps with checkpoints  |    Dependency-mapped reversible steps    |
| **Persistence Habit**       | Nothing saved between sessions |         Some notes         |     Full CLAUDE.md + ADRs      |     Complete context recovery system     |
| **Safety Awareness**        |     No constraints defined     |  Basic file restrictions   |    Layered permission model    |    Trust gradualism with audit trail     |
| **Observability Design**    |      No progress tracking      |   Basic status messages    | Structured checkpoint reports  |       Real-time monitoring system        |

---

## Quick Reference: The Seven Principles

Use this as a checklist for every Claude session:

### Before Starting

- [ ] **Bash First** -- Run investigation commands. Know the current state.
- [ ] **Constraints Set** -- Define what Claude can/can't modify.
- [ ] **Persistence Loaded** -- Read CLAUDE.md, ADRs, session journal.

### During Work

- [ ] **Code Specs** -- Express requirements as code, not prose.
- [ ] **Small Steps** -- One change per commit. Verify before continuing.
- [ ] **Progress Reports** -- Claude reports status at each checkpoint.

### After Each Step

- [ ] **Verify** -- Check output with bash commands. Don't trust "looks right."
- [ ] **Commit** -- Save the verified state. Create a revert point.

### Before Ending

- [ ] **Update Persistence** -- Session journal, CLAUDE.md updates, new ADRs.
- [ ] **Final Verification** -- Run all checks one more time.

---

_Built for Panaversity's AI-Native Development Curriculum. These exercises work with Claude Code (terminal) or Cowork (desktop app). Programming knowledge is helpful but not required -- the principles apply to any domain._
