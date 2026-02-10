# Exercise 3.1 -- The Data Audit

**Principle: Verification as Core Step** -- "Looks right" is not verification. Always check output systematically using objective measures.

## Goal

Learn to systematically verify data transformations using bash commands instead of visual inspection. You'll audit Claude's output and discover that "looks correct" hides real errors.

## What You Have

- `input-customers.csv` -- The original customer dataset (50 records)
- `output-customers.csv` -- Claude's "cleaned" version of the dataset
- `transformation-claims.md` -- What Claude claims it did to the data

## Your Tasks

### Step 1: Read the Claims

Read `transformation-claims.md`. Claude says it performed these transformations:

1. Standardized all phone numbers to +92-XXX-XXXXXXX format
2. Fixed email format errors (lowercase, valid domains)
3. Merged duplicate records (same email = same person)
4. Sorted by region (alphabetical), then by name within region
5. Removed records with no email AND no phone
6. Added a `status` column: "active" if last_purchase within 6 months, "inactive" otherwise

### Step 2: Verify Each Claim with Bash

For EACH claim, write and run the bash command(s) that verify it:

**Claim 1 -- Phone format:**

```
# Are ALL phone numbers in +92-XXX-XXXXXXX format?
grep -cvP '^\+92-\d{3}-\d{7}' output-customers.csv  # Should return 1 (header only)
```

**Claim 2 -- Email format:**

```
# Any uppercase emails?
# Any invalid domain patterns?
```

**Claim 3 -- Duplicates:**

```
# Count unique emails in input vs output
# Were the right records merged?
```

Continue for all 6 claims.

### Step 3: Document Discrepancies

For each verification that fails, document:

| Claim        | Verification Command | Expected | Actual | Discrepancy |
| ------------ | -------------------- | -------- | ------ | ----------- |
| Phone format | `grep -cvP ...`      | 1        | [?]    | [describe]  |
| ...          | ...                  | ...      | ...    | ...         |

### Step 4: Write a Reusable Verification Checklist

Create `verification-checklist.md` -- a checklist that could be used for ANY data transformation task:

```
DATA TRANSFORMATION VERIFICATION
=================================
[ ] Row count: input=___ output=___ expected=___
[ ] Column count: input=___ output=___ expected=___
[ ] Format compliance: [specific regex check]
[ ] Sort order: sort -c [column]
[ ] Duplicate check: unique values match expected
[ ] No data loss: all required fields present
[ ] Boundary values: min/max within expected range
```

## Reflection

- How many of the 6 claims turned out to be incorrect?
- Would you have caught these issues by visual inspection?
- How long did systematic verification take vs how long manual review would take?
- What's the risk of shipping unverified data to stakeholders?
