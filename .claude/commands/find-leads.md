# /find-leads — Build a Lead List

Pulls a targeted prospect list from Prospeo based on ICP filters. Outputs a CSV ready for enrichment or direct upload to Smartlead/Instantly.

## Prerequisites

- `/setup` completed successfully
- `client-profile.yaml` exists (run `/icp-onboarding` first if not)

## Steps

### 1. Load the ICP

Read `client-profile.yaml` from the profiles directory. If it doesn't exist, tell the user to run `/icp-onboarding` first and stop.

Summarize the hard filters you're about to apply:
- Job titles
- Industries
- Headcount range
- Geography

Ask the user: "Any changes to these filters before I pull the list?"

### 2. Estimate list size

Before pulling, use the Prospeo search API to get a count:

```bash
npx tsx skills/cold-email-starter-kit/scripts/prospeo-full-export.ts --dry-run
```

Print the estimated result count. If it's under 500, warn the user and suggest loosening filters. If it's over 50,000, suggest tightening or chunking by state/industry.

### 3. Pull the list

Run the full export:

```bash
npx tsx skills/cold-email-starter-kit/scripts/prospeo-full-export.ts \
  --output=leads-raw.csv \
  --limit=5000
```

This paginates through Prospeo and writes all results to `leads-raw.csv`.

### 4. Validate output

Check the CSV:
- Confirm it has at least 200 rows (warn if under)
- Check that email, first name, company, and title columns are populated
- Report the fill rate for each key column

Print a summary:
```
List built:
  Total leads: <n>
  Email fill rate: <x>%
  Name fill rate: <x>%
  Company fill rate: <x>%

Saved to: leads-raw.csv

Next steps:
  /enrich        — add company news, phone, AI analysis
  /write-outreach — generate email copy
  /run-pipeline  — do both automatically
```

### 5. Soft filter pass (optional)

If `client-profile.yaml` has soft preferences (e.g. trigger signals, preferred persona), apply them now as a scored sort rather than a hard filter. Add a `soft_score` column (0–3) and sort descending. Higher-scored leads get emailed first.

## Reference

See `.claude/skills/lead-gen/references/01-list-building.md` for Prospeo filter tips, state-by-state chunking strategy, and how to handle large result sets.
