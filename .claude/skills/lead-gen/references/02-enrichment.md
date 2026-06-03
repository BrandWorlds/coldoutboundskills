# Enrichment — Modules, Pricing, and When to Use Each

## Why enrich

Raw Prospeo data gives you name, title, company, email, and LinkedIn URL. That's enough to send a generic campaign. Enrichment adds:
- A reason to reference the company specifically ("I saw you just launched X")
- Pain points Claude can weave into copy
- Signals that let you sort leads by fit before sending

The tradeoff: enrichment costs money and time. Use it when personalization will meaningfully lift reply rates. Skip it for high-volume, low-personalization campaigns.

## Module reference

### 1. AI Company Analysis (`ai-company-analysis.ts`)

**What it does:** Fetches the company website, runs it through GPT-4o-mini, and produces:
- `ai_summary`: 2-sentence company description
- `ai_pain_points`: 2–3 likely pain points relevant to your offer
- `ai_hook`: A one-line personalization hook for Email 1

**Cost:** ~$0.002/lead (OpenRouter GPT-4o-mini pricing)

**When to use:** Almost always. The hook alone lifts Email 1 open-to-reply rates significantly. At $0.002/lead, it's $4 for a 2,000-person list.

**Script:**
```bash
npx tsx skills/cold-email-starter-kit/scripts/enrichments/ai-company-analysis.ts \
  --input=leads-raw.csv --output=leads-enriched.csv
```

### 2. Company News (`company-news.ts`)

**What it does:** Queries OpenWebNinja for recent news about each company. Adds:
- `recent_news_headline`: Most recent relevant headline
- `recent_news_date`: Date of the article

**Cost:** ~$0.004/lead

**When to use:** When your offer is tied to growth, change, or business events (e.g. "I saw you just raised a Series B" or "Congrats on the new product launch"). High-value if you're selling into the C-suite. Skip for SMBs that don't generate news.

**Script:**
```bash
npx tsx skills/cold-email-starter-kit/scripts/enrichments/company-news.ts \
  --input=leads-enriched.csv --output=leads-enriched.csv
```

### 3. Company Phone (`company-phone.ts`)

**What it does:** Looks up the main company phone number.

**Cost:** ~$0.001/lead

**When to use:** If your follow-up sequence includes a phone call step, or if you're building a list for an SDR team that will also cold-call.

**Script:**
```bash
npx tsx skills/cold-email-starter-kit/scripts/enrichments/company-phone.ts \
  --input=leads-enriched.csv --output=leads-enriched.csv
```

### 4. LinkedIn Profile (`linkedin-profile.ts`)

**What it does:** Fetches the contact's LinkedIn headline, connection count, and last activity.

**Cost:** ~$0.01/lead (RapidAPI LinkedIn endpoint)

**When to use:** When copy references the person's background specifically ("I saw you used to be at Salesforce before joining..."). High-cost; use for ABM-style campaigns with < 500 targets, not broad lists.

**Script:**
```bash
npx tsx skills/cold-email-starter-kit/scripts/enrichments/linkedin-profile.ts \
  --input=leads-enriched.csv --output=leads-enriched.csv
```

## Cost summary

| Module | Cost/lead | 2,000 leads | 5,000 leads |
|---|---|---|---|
| AI company analysis | $0.002 | $4 | $10 |
| Company news | $0.004 | $8 | $20 |
| Company phone | $0.001 | $2 | $5 |
| LinkedIn profile | $0.01 | $20 | $50 |

## Recommended stack

**For most campaigns:** AI company analysis only. Best ROI.

**For C-suite / enterprise campaigns:** AI analysis + company news.

**For ABM (< 500 hyper-targeted accounts):** All four modules.

## Handling failures

Scripts are idempotent — re-running won't re-fetch rows that already have enrichment data. If a company website is down or a news query returns nothing, the script leaves those columns empty (not null) and logs the failures to `enrichment-errors.log`.

After enrichment, spot-check 10 random rows before writing copy to make sure the AI summaries are sensible.
