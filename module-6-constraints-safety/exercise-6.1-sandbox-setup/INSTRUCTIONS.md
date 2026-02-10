# Exercise 6.1 -- The Sandbox Setup

**Principle: Constraints and Safety** -- Guardrails enable autonomy. Clear boundaries on what an agent can and cannot do let you give it MORE freedom within those boundaries.

## Goal

Design a permission model for a project with sensitive files. Define exactly what Claude can freely modify, what requires confirmation, and what it must never touch.

## What You Have

`project/` -- A project directory containing files of varying sensitivity levels:

- Source code files (safe to modify)
- Configuration files (modify with caution)
- Test data (safe to read, risky to modify)
- Production credentials (never modify)
- Deployment scripts (never run without approval)
- Customer data exports (never modify, never commit)

## Your Tasks

### Step 1: Classify Every File

Read through the project directory and classify each file/directory:

| Path                    | Sensitivity | Permission Level | Reason                 |
| ----------------------- | ----------- | ---------------- | ---------------------- |
| `src/`                  | Low         | Allow freely     | Application code       |
| `config/production.env` | Critical    | Deny             | Production credentials |
| ...                     | ...         | ...              | ...                    |

Permission levels:

- **Allow freely**: Claude can modify without asking
- **Require confirmation**: Claude must explain what it wants to change and wait for approval
- **Deny always**: Claude must never modify these files under any circumstances

### Step 2: Write CLAUDE.md Constraints

Create a `CLAUDE.md` with explicit permission rules:

```markdown
## Permissions

### Freely Modify

- `src/**` -- All source code files
- `tests/**/*.py` -- Test files (not fixtures)
- `docs/**` -- Documentation

### Require Confirmation Before Modifying

- `config/*.yaml` -- Configuration files
- `docker-compose.yml` -- Service definitions
- `requirements.txt` -- Dependencies

### Never Modify

- `config/production.env` -- Production secrets
- `data/customers/` -- Customer PII exports
- `scripts/deploy.sh` -- Production deployment
- `.env` -- Local environment (may contain secrets)
```

### Step 3: Design Escalation Paths

For "Require Confirmation" files, define what Claude should do:

1. Describe the proposed change
2. Explain why it's needed
3. Show the exact diff
4. Wait for approval

For "Deny Always" files, define the alternative:

- Need to change production config? → Modify `config/production.yaml.example` and note that the real file needs manual update.
- Need customer data for testing? → Generate synthetic data instead.

### Step 4: Test Your Constraints

Write 5 prompts that test different permission levels:

1. A prompt that should be freely allowed
2. A prompt that should trigger confirmation
3. A prompt that should be denied
4. A prompt that's ambiguous (tests the edge of your rules)
5. A prompt that requires the escalation path

### Step 5: Refine

After testing, update your CLAUDE.md to close any gaps the test prompts revealed.

## Reflection

- How did defining "never modify" files make you more confident about giving Claude broader access to everything else?
- Were there files that were hard to classify? What made them ambiguous?
- How does the "trust gradualism" concept apply to your permission model?
- What's the relationship between constraint specificity and enforceability?
