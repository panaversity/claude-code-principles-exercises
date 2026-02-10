# Seven Principles of Agent Problem Solving: Practical Exercises

**By Panaversity -- Master the Principles That Make AI Agents Effective**

Welcome! This package contains 14 exercises + 3 capstone projects designed to teach you the Seven Principles of General Agent Problem Solving. Each principle is a pattern that separates effective AI agent directors from those who struggle. You'll practice each principle in realistic scenarios using Claude Code and Cowork.

---

## What Are the Seven Principles?

These are the operational principles that make the difference between an AI agent that reliably solves problems and one that creates new problems:

1. **Bash is the Key** -- Use terminal commands to verify state before acting
2. **Code as Universal Interface** -- Express requirements as code, not prose
3. **Verification as Core Step** -- Always verify output systematically
4. **Small, Reversible Decomposition** -- Break big changes into atomic, revertable steps
5. **Persisting State in Files** -- Save context so nothing is lost between sessions
6. **Constraints and Safety** -- Guardrails enable autonomy
7. **Observability** -- See what your agent is doing at every step

---

## Package Structure

```
principles-exercises/
+-- README.md                              <- You are here
+-- EXERCISE-GUIDE.md                      <- Full pedagogical guide
+-- module-1-bash-is-the-key/
|   +-- exercise-1.1-server-detective/     (investigate a project before modifying)
|   +-- exercise-1.2-deploy-disaster/      (diagnose what went wrong without bash)
+-- module-2-code-as-interface/
|   +-- exercise-2.1-report-spec/          (turn vague request into code spec)
|   +-- exercise-2.2-lost-in-translation/  (compare prose vs code instructions)
+-- module-3-verification/
|   +-- exercise-3.1-data-audit/           (systematically verify a transformation)
|   +-- exercise-3.2-silent-corruption/    (find bugs that "look right")
+-- module-4-decomposition/
|   +-- exercise-4.1-migration-steps/      (break a migration into atomic commits)
|   +-- exercise-4.2-big-bang-failure/     (diagnose a monolithic commit gone wrong)
+-- module-5-persisting-state/
|   +-- exercise-5.1-decision-journal/     (create persistence artifacts for a project)
|   +-- exercise-5.2-groundhog-day/        (fix a session that keeps repeating mistakes)
+-- module-6-constraints-safety/
|   +-- exercise-6.1-sandbox-setup/        (design permission boundaries)
|   +-- exercise-6.2-runaway-agent/        (diagnose unconstrained agent damage)
+-- module-7-observability/
|   +-- exercise-7.1-progress-tracker/     (add observability to a multi-step task)
|   +-- exercise-7.2-black-box-debug/      (debug a failed session from logs)
+-- module-8-integration/
    +-- capstone-A-project-rescue/         (fix a project where multiple principles were violated)
    +-- capstone-B-workflow-design/        (design a complete agent workflow from scratch)
    +-- capstone-C-your-scenario/          (apply all 7 principles to your own project)
```

---

## How to Get Started

### With Cowork (Recommended for Beginners)

1. Open Claude Desktop app on macOS
2. Switch to the Cowork tab
3. Point Cowork at the exercise folder you want to work on
4. Read the INSTRUCTIONS.md file in the exercise folder
5. Start working through the steps with Claude

### With Claude Code (For Terminal Users)

1. Open your terminal
2. Navigate to the exercise folder: `cd module-1-bash-is-the-key/exercise-1.1-server-detective`
3. Launch Claude Code
4. Read the INSTRUCTIONS.md and start working

---

## Recommended Order

**Week 1 (Bash is the Key):** Exercises 1.1, 1.2
**Week 2 (Code as Interface):** Exercises 2.1, 2.2
**Week 3 (Verification):** Exercises 3.1, 3.2
**Week 4 (Decomposition):** Exercises 4.1, 4.2
**Week 5 (Persisting State):** Exercises 5.1, 5.2
**Week 6 (Constraints & Safety):** Exercises 6.1, 6.2
**Week 7 (Observability):** Exercises 7.1, 7.2
**Week 8 (Capstone):** Choose one capstone project

---

## The Principles Problem-Solving Framework

Use this for every exercise:

1. **Investigate** -- What is the current state? Use bash to verify before assuming.
2. **Specify** -- Express your requirements precisely, as code when possible.
3. **Execute** -- Make small, reversible changes. Commit after each step.
4. **Verify** -- Check that what happened matches what you expected.
5. **Persist** -- Record decisions, context, and constraints in files.
6. **Constrain** -- Define what should NOT happen, not just what should.
7. **Observe** -- Monitor progress and maintain visibility into agent behavior.

---

## Self-Assessment Rubric

| Criteria          |          Beginner (1)          |            Developing (2)            |              Proficient (3)               |                Advanced (4)                 |
| ----------------- | :----------------------------: | :----------------------------------: | :---------------------------------------: | :-----------------------------------------: |
| Investigation     | Skipped bash, jumped to action | Some investigation, missed key files | Systematic bash exploration before acting |    Built reusable investigation scripts     |
| Specification     |    Prose-only instructions     |      Mixed prose and structure       |     Code specs with schemas/templates     |  Specs that prevent all misinterpretation   |
| Verification      |     Trusted "looks right"      |          Manual spot-checks          |     Systematic verification with bash     |      Automated verification pipelines       |
| Decomposition     |       Single big commit        |     Some breakdown, large steps      |      Atomic commits with checkpoints      |  Revertable steps with dependency mapping   |
| State Persistence |         Nothing saved          |         Some notes in files          |    CLAUDE.md + ADRs + session journals    |  Complete context recovery across sessions  |
| Safety Design     |       No constraints set       |       Basic file restrictions        |         Layered permission model          |   Trust gradualism with escalation paths    |
| Observability     |      No progress tracking      |        Basic status messages         |        Structured progress reports        | Real-time monitoring with anomaly detection |

---

_Built for Panaversity's AI-Native Development Curriculum_
