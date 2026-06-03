---
name: lead-gen
description: End-to-end lead generation skill for cold outbound campaigns. Orchestrates ICP filtering, Prospeo list building, lead enrichment, and email copywriting via four focused commands. Use when a user needs to build a targeted prospect list, enrich it with personalization data, and generate a ready-to-send email sequence.
---

# Lead-Gen Skill

Turns an ICP definition into a ready-to-launch cold email campaign. This skill is the orchestration layer — it wires together the list-building, enrichment, and copywriting skills already in this repo into a single coherent workflow.

---

## Commands

| Command | What it does |
|---|---|
| `/setup` | Verify credentials, bootstrap `.env`, confirm tooling |
| `/find-leads` | Pull a targeted prospect list from Prospeo |
| `/enrich` | Add AI analysis, company news, and other personalization data |
| `/write-outreach` | Generate a 4-email sequence with subject lines and variants |
| `/run-pipeline` | Run the full flow end-to-end in one command |

---

## Typical workflow

```
/setup              → one-time environment check
/icp-onboarding     → define your ICP (produces client-profile.yaml)
/find-leads         → pull 2,000–5,000 prospects from Prospeo
/enrich             → add AI summaries and company news
/write-outreach     → generate 4-step sequence
                    → upload CSV to Smartlead or Instantly
```

Or, skip straight to `/run-pipeline` if you've already run `/icp-onboarding` and have active inboxes.

---

## Inputs

- `client-profile.yaml` — produced by `/icp-onboarding`. All commands read this file; none work well without it.
- `.env` — API keys for Prospeo, Smartlead/Instantly, MillionVerifier, and optionally OpenRouter (for AI enrichment).

---

## Outputs

| File | Produced by | Contains |
|---|---|---|
| `leads-raw.csv` | `/find-leads` | Prospeo export: name, title, company, email, LinkedIn |
| `leads-enriched.csv` | `/enrich` | Raw + AI summary, company news, optional phone |
| `outreach-sequence.md` | `/write-outreach` | 4-email sequence with subjects and preview text |
| `leads-final.csv` | `/write-outreach` or `/run-pipeline` | Enriched leads merged with sequence copy, ready for upload |
| Google Sheet | `/run-pipeline` | Shareable campaign sheet via `create_spreadsheet.py` |

---

## Decision tree

| If you need... | Use |
|---|---|
| A list from scratch | `/find-leads` |
| To enrich an existing list | `/enrich` |
| Copy only (list already built) | `/write-outreach` |
| Everything at once | `/run-pipeline` |
| Infrastructure (domains, inboxes) | `/zapmail-domain-setup-public` + `/smartlead-inbox-manager` |
| Fully automated campaign | `/auto-research-public` |

---

## References

| File | What it covers |
|---|---|
| `references/00-overview.md` | How this skill relates to the broader cold email system |
| `references/01-list-building.md` | Prospeo filters, state chunking, list size guidance |
| `references/02-enrichment.md` | Enrichment modules, pricing, and when each is worth it |
| `references/03-outreach-writing.md` | Copywriting principles, spam words, subject formulas |
| `references/create_spreadsheet.py` | Python script to export leads CSV to Google Sheets |
