# List Building — Prospeo Filters and Strategy

## The goal

Pull a list of 2,000–5,000 verified business email addresses that match your ICP. Bigger isn't always better: a tight list of 2,000 well-matched prospects outperforms a sloppy list of 10,000 every time.

## Prospeo filter reference

Prospeo's search API accepts these primary filters:

| Filter | Notes |
|---|---|
| `job_titles` | Exact match + synonyms. Always include at least 3 variants of each title. |
| `industries` | Must use exact Prospeo industry names. See `skills/icp-onboarding/references/prospeo-industries.md`. |
| `employee_count` | Buckets: 1-10, 11-50, 51-200, 201-500, 501-1000, 1001-5000, 5001-10000, 10001+ |
| `countries` | ISO 2-letter codes: US, CA, GB, AU, etc. |
| `states` | US only. Full state name ("California") or abbreviation ("CA"). |
| `company_name` | Partial match — useful for targeting named accounts. |
| `technologies` | Filter by tech stack (e.g. "Salesforce", "HubSpot"). |
| `keywords` | Broad keyword match against company description. Use sparingly. |

## State-by-state chunking

When targeting the US across many industries, a single query can return 100K+ results that Prospeo won't paginate past. Solution: chunk by state.

Run one export per state, then concatenate:

```bash
for state in "California" "Texas" "New York" "Florida" "Illinois"; do
  npx tsx skills/cold-email-starter-kit/scripts/prospeo-full-export.ts \
    --state="$state" \
    --output="leads-$state.csv"
done
cat leads-*.csv | sort -u -t, -k1,1 > leads-combined.csv
```

Prioritize states by market density for your ICP. For B2B SaaS buyers: CA, NY, TX, MA, WA account for ~55% of US tech buyers.

## List size guidance

| Result count | Recommendation |
|---|---|
| < 500 | Filters too tight. Loosen headcount range or add title synonyms. |
| 500 – 2,000 | Small but workable. Good for a hyper-targeted test. |
| 2,000 – 10,000 | Sweet spot. Run as-is. |
| 10,000 – 50,000 | Chunk into campaigns of 2,000–3,000. Don't send to all at once. |
| > 50,000 | Add a tighter filter (state, industry sub-segment, or tech stack) before exporting. |

## Deduplication

After combining or re-pulling lists, dedup on email address:

```bash
npx tsx -e "
const fs = require('fs');
const rows = fs.readFileSync('leads-combined.csv', 'utf8').split('\n');
const seen = new Set();
const deduped = rows.filter(row => {
  const email = row.split(',')[2]; // adjust column index
  if (seen.has(email)) return false;
  seen.add(email);
  return true;
});
fs.writeFileSync('leads-deduped.csv', deduped.join('\n'));
"
```

## Excluding existing customers and competitors

Load your exclusion list from `client-profile.yaml → icp_hard_filters.excluded_domains` and filter them out before enrichment:

```bash
npx tsx skills/cold-email-starter-kit/scripts/prospeo-full-export.ts \
  --exclude-domains=competitor.com,existing-customer.com
```

## Credit usage

Prospeo charges per export, not per search. A dry-run (`--dry-run` flag) shows result count without spending credits. Always dry-run first on new filter combinations.

Current rate (2026): ~1 credit per verified contact. Check your plan limits before large exports.
