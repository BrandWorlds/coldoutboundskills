# /enrich — Enrich a Lead List

Adds personalization data to an existing leads CSV. Runs one or more enrichment modules in sequence and writes a new file ready for copywriting or direct upload.

## Prerequisites

- `/setup` completed successfully
- A leads CSV file (from `/find-leads` or another source)

## Steps

### 1. Identify the input file

Ask the user which CSV to enrich. Default: `leads-raw.csv`. Confirm the path exists before continuing.

### 2. Show enrichment menu

Print the available enrichment modules with cost per lead:

```
Available enrichments (choose one or more):

  [1] AI company analysis      ~$0.002/lead   Generates a 2-sentence company summary + pain points
  [2] Company news             ~$0.004/lead   Pulls recent news for personalization hooks
  [3] Company phone            ~$0.001/lead   Adds main company phone number
  [4] LinkedIn profile         ~$0.01/lead    Adds LinkedIn URL + headline for the contact

Enter the numbers you want (e.g. "1 2" for AI analysis + news):
```

Calculate and confirm the estimated total cost before running.

### 3. Run selected enrichments

Run each selected module:

```bash
# AI company analysis
npx tsx skills/cold-email-starter-kit/scripts/enrichments/ai-company-analysis.ts \
  --input=leads-raw.csv --output=leads-enriched.csv

# Company news
npx tsx skills/cold-email-starter-kit/scripts/enrichments/company-news.ts \
  --input=leads-enriched.csv --output=leads-enriched.csv

# Company phone
npx tsx skills/cold-email-starter-kit/scripts/enrichments/company-phone.ts \
  --input=leads-enriched.csv --output=leads-enriched.csv

# LinkedIn profile
npx tsx skills/cold-email-starter-kit/scripts/enrichments/linkedin-profile.ts \
  --input=leads-enriched.csv --output=leads-enriched.csv
```

Show progress as each module completes.

### 4. Report results

Print fill rates for each new column added:
```
Enrichment complete:
  AI analysis:    <n> leads enriched (<x>% fill rate)
  Company news:   <n> leads with recent news (<x>% fill rate)

Saved to: leads-enriched.csv

Next steps:
  /write-outreach — generate personalized email copy
```

### 5. Spot-check

Print 3 random rows from the enriched file so the user can verify the data quality before spending on copywriting.

## Reference

See `.claude/skills/lead-gen/references/02-enrichment.md` for enrichment module details, API cost breakdown, and when each enrichment is worth using.
