# Overview — Lead-Gen Skill in Context

The lead-gen skill is a thin orchestration layer over four existing skills in this repo. It doesn't add new logic; it packages the most common workflow (find → enrich → write → export) behind short commands so you don't have to remember which scripts to run in which order.

## How it fits in the system

```
/icp-onboarding         → defines WHO you're targeting
  ↓
lead-gen skill
  /find-leads           → builds the list (Prospeo)
  /enrich               → adds personalization data
  /write-outreach       → generates email copy
  /run-pipeline         → all three in sequence
  ↓
/smartlead-campaign-upload-public   → uploads to Smartlead
/auto-research-public               → fully automated alternative
```

## When to use this skill vs alternatives

**Use lead-gen commands when:**
- You want step-by-step control over each phase
- You're building a list for a client and want to review before enriching
- You're iterating on copy and don't need to re-pull the list

**Use `/auto-research-public` instead when:**
- You've done this before and want the whole thing in one shot
- You're comfortable with the defaults from `client-profile.yaml`
- You want Claude to run subagents in parallel for fast personalization

**Use `/cold-email-starter-kit` instead when:**
- You're learning cold email for the first time
- You need a step-by-step tutorial with explanations of why each step matters

## Cost reference (2026)

| Step | Tool | Approx cost per 2,000 leads |
|---|---|---|
| List building | Prospeo | ~$4 (2,000 contact exports) |
| AI enrichment | OpenRouter (GPT-4o-mini) | ~$4 |
| News enrichment | OpenWebNinja | ~$4 |
| Email verification | MillionVerifier | ~$2 |
| **Total** | | **~$14 per campaign** |

Sending platform (Smartlead ~$39/mo or Instantly ~$37/mo) is a separate recurring cost.

## File locations

All output files default to the project root unless a path is specified. To keep things tidy, create a `campaigns/<campaign-slug>/` folder and pass that as the output directory.
