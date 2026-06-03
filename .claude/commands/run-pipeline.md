# /run-pipeline — Full Lead-Gen Pipeline

Runs the complete end-to-end flow: find leads → enrich → write outreach → export to Google Sheets. One command instead of four.

## Prerequisites

- `/setup` completed successfully
- `client-profile.yaml` exists (run `/icp-onboarding` first)
- Active inboxes in Smartlead or Instantly (run `/zapmail-domain-setup-public` + `/smartlead-inbox-manager` if not)

## Steps

### 1. Confirm parameters

Print a pre-flight summary and ask the user to confirm before spending any credits:

```
Pipeline parameters:
  ICP:              <summary from client-profile.yaml>
  Lead target:      2,000 leads
  Enrichments:      AI company analysis + company news
  Sequence:         4 emails (Day 0, 3, 7, 11)
  Output:           leads-final.csv + Google Sheet

Estimated cost:     ~$12 (Prospeo: ~$4, enrichment: ~$8)
Estimated time:     ~15 minutes

Proceed? (yes / adjust / cancel)
```

Wait for confirmation. If "adjust", walk through each parameter one at a time.

### 2. Find leads

Run the Prospeo export:
```bash
npx tsx skills/cold-email-starter-kit/scripts/prospeo-full-export.ts \
  --output=pipeline-leads-raw.csv \
  --limit=2000
```

Print progress. When done, report row count and key fill rates.

### 3. Enrich

Run AI analysis and company news in parallel:
```bash
npx tsx skills/cold-email-starter-kit/scripts/enrichments/ai-company-analysis.ts \
  --input=pipeline-leads-raw.csv --output=pipeline-leads-enriched.csv

npx tsx skills/cold-email-starter-kit/scripts/enrichments/company-news.ts \
  --input=pipeline-leads-enriched.csv --output=pipeline-leads-enriched.csv
```

Print enrichment fill rates.

### 4. Generate copy

Follow the full `/write-outreach` flow with the enriched list. Write the sequence interactively, then merge into the leads CSV.

Output: `pipeline-leads-final.csv`

### 5. Export to Google Sheets

Create a Google Sheet with the final list:
```bash
python3 .claude/skills/lead-gen/references/create_spreadsheet.py \
  --input=pipeline-leads-final.csv \
  --title="<campaign name> — <date>"
```

Print the Google Sheet URL.

### 6. Pipeline summary

```
Pipeline complete:
  Leads built:      <n>
  Enrichment rate:  <x>%
  Sequence:         4 emails written
  Output CSV:       pipeline-leads-final.csv
  Google Sheet:     <url>

Next steps:
  Upload to Smartlead:  npx tsx skills/cold-email-starter-kit/scripts/smartlead-add-leads.ts
  Upload to Instantly:  npx tsx skills/cold-email-starter-kit/scripts/instantly-add-leads.ts
```

## Reference

See `.claude/skills/lead-gen/SKILL.md` for the full skill overview, decision tree, and troubleshooting guidance.
