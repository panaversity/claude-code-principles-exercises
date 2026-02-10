# Exercise 2.1 -- The Report Spec

**Principle: Code as Universal Interface** -- Express requirements as code, not natural language. Precise inputs produce precise outputs.

## Goal

Learn to transform a vague natural-language request into a precise, code-based specification that eliminates ambiguity and produces consistent results.

## What You Have

- `vague-request.md` -- The original request from a manager: "make me a nice weekly sales report"
- `sample-sales-data.csv` -- Real sales data to generate the report from

## Your Tasks

### Step 1: The Vague Attempt

Give Claude the exact text from `vague-request.md` along with the CSV data. Save the output as `output-vague.md`.

Observe:

- What format did Claude choose? Why that format?
- What data did it include vs exclude?
- What time period did it assume?
- How did it handle the "nice" requirement?

### Step 2: Write the Code Spec

Create a specification file (`report-spec.json`) that defines EXACTLY what the report should contain. Your spec should cover:

```json
{
  "report": {
    "title": "...",
    "period": { "type": "...", "format": "..." },
    "sections": [
      {
        "name": "...",
        "data_source": "...",
        "columns": ["..."],
        "sort_by": "...",
        "limit": "..."
      }
    ],
    "formatting": {
      "currency": "...",
      "decimals": "...",
      "date_format": "..."
    },
    "output_format": "..."
  }
}
```

### Step 3: The Precise Attempt

Give Claude your `report-spec.json` along with the same CSV data. Save the output as `output-spec.md`.

### Step 4: Compare

Create a `comparison.md` document:

| Aspect        | Vague Output        | Spec Output          | Difference |
| ------------- | ------------------- | -------------------- | ---------- |
| Format        | [what Claude chose] | [what you specified] | [the gap]  |
| Data included | ...                 | ...                  | ...        |
| Sorting       | ...                 | ...                  | ...        |
| Calculations  | ...                 | ...                  | ...        |

## Bonus Challenge

Make your `report-spec.json` reusable: parameterize the date range so anyone can generate next week's report by changing one value.

## Reflection

- How many assumptions did Claude make with the vague request?
- How long did it take to write the spec vs how long you'd spend fixing vague output?
- Could someone else use your spec to get identical results?
- What's the reusability difference between the prose request and the code spec?
