# /write-outreach — Generate Email Copy

Writes a complete cold email sequence for a campaign. Produces subject lines, email bodies, and follow-ups using the ICP and any enrichment data available.

## Prerequisites

- `client-profile.yaml` exists (run `/icp-onboarding` first)
- A leads CSV (enriched preferred; raw is fine for non-personalized copy)

## Steps

### 1. Load context

Read `client-profile.yaml`. Print a one-paragraph summary of what you're writing for:
- Sender's offer and value prop
- Target persona
- Tone (casual/formal)
- CTA

Ask: "Any campaign-specific angle or hook I should lean into? (e.g. a seasonal offer, a specific pain point, a recent industry event)"

### 2. Generate campaign direction

Propose 3 distinct campaign angles. Each angle is a one-sentence positioning statement:

- **Angle A** — lead with the problem
- **Angle B** — lead with the outcome
- **Angle C** — lead with social proof or a specific insight

Ask the user which angle to develop (or "mix them" for A/B variants).

### 3. Write the sequence

Write a 4-step email sequence for the chosen angle:

**Email 1 (Day 0) — The opener**
- Subject line (max 6 words, no punctuation at end)
- Body: 50–80 words. Problem → solution → CTA. No em dashes. No buzzwords.
- Personalization hook: one line that uses `{{company_name}}` or `{{ai_summary}}` if enrichment data is available.

**Email 2 (Day 3) — The follow-up**
- New subject or "Re:" thread
- 40–60 words. Reframe the angle. Add one more proof point.

**Email 3 (Day 7) — The resource**
- Offer the lead magnet or a specific free resource
- 50–70 words

**Email 4 (Day 11) — The breakup**
- 25–40 words. Honest close.

### 4. Run quality checks

For each email, verify:
- [ ] Under 90 words (warn if over)
- [ ] No em dashes (—)
- [ ] No spam trigger words (check `skills/spam-word-checker/SKILL.md`)
- [ ] One clear CTA per email
- [ ] No more than 1 link
- [ ] Preview text doesn't repeat subject line

### 5. Output the sequence

Write the full sequence to `outreach-sequence.md` with one section per email. Include:
- Subject line
- Preview text (first 100 chars that appear in inbox)
- Body
- Personalization variables used

Then ask: "Want me to write 2 variants of Email 1 for A/B testing?"

### 6. Upload-ready CSV

If a leads CSV is present, write `leads-with-copy.csv` that merges the sequence fields so Smartlead/Instantly can import it directly.

## Reference

See `.claude/skills/lead-gen/references/03-outreach-writing.md` for copywriting principles, spam word list, subject line formulas, and what makes a breakup email convert.
