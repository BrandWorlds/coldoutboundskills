# Outreach Writing — Copywriting Principles and Formulas

## The fundamentals

Cold email copy that converts shares four traits:
1. **Short** — 50–80 words for Email 1. Nobody reads long cold emails.
2. **Specific** — One company, one problem, one ask. No "synergy" or "leverage."
3. **Human** — Write like you're talking to a colleague, not pitching a product.
4. **One CTA** — One action per email. "Book a call, reply for more info, or check out our site" is three asks and gets zero responses.

## Subject line formulas

Keep subjects under 6 words. No punctuation at the end. No ALL CAPS.

| Formula | Example |
|---|---|
| Question (low friction) | "quick question about [topic]" |
| Observation | "[company] + [what you noticed]" |
| Direct | "intro — [sender first name]" |
| Specific outcome | "2x pipeline in 90 days" |
| Name drop | "[mutual] suggested I reach out" |

Avoid: "Following up", "Checking in", "Re:" on Email 1, emojis, excessive punctuation.

## Email 1 — The opener

**Structure:**
1. Hook (1 sentence) — specific observation about them or their company
2. Problem (1 sentence) — the pain you solve, stated as their experience
3. Bridge (1 sentence) — what you do / the outcome
4. CTA (1 sentence) — one simple ask

**Example:**
> Subject: quick question about {company_name}'s outbound
>
> Noticed {company_name} just expanded the sales team — congrats.
>
> Most companies at your stage struggle to get new reps ramped on outbound before they start burning leads.
>
> We built a system that cuts ramp time in half by doing the prospecting for them.
>
> Worth a 15-minute call this week?

**Personalization variables:**
- `{first_name}` — contact's first name
- `{company_name}` — company name
- `{ai_hook}` — AI-generated hook from enrichment
- `{recent_news_headline}` — company news hook (if enriched)
- `{job_title}` — their title (use sparingly; can feel surveillance-y)

## Emails 2–4 structure

**Email 2 (Day 3) — Reframe:**
Short. New angle on the same problem. Or a different use case. 40–60 words.

**Email 3 (Day 7) — Resource:**
Offer something free: a relevant case study, a short audit, a template. 50–70 words. The CTA is "reply Y and I'll send it" — not a calendar link.

**Email 4 (Day 11) — Breakup:**
Honest and brief. "Last email on this. Let me know if timing improves." 20–35 words. No guilt-tripping. Breakup emails often get the highest reply rates.

## Spam words to avoid

These trigger spam filters or feel salesy:

- Free, guarantee, no obligation, limited time, act now
- Unsubscribe, opt-out (fine in footer, not in body)
- Click here, visit our website
- Congratulations, you've been selected
- Dollar signs, excessive exclamation marks
- "I wanted to reach out" (filler)
- "Hope this finds you well" (noise)
- Em dashes (—) — Gmail flags these

For a full automated check, invoke `/spam-word-checker` on any email before sending.

## A/B testing guidance

Test one variable at a time. Priority order:

1. **Subject line** — biggest lever on open rate
2. **Email 1 opener** — problem-led vs outcome-led vs social proof
3. **CTA format** — calendar link vs "reply Y" vs specific question

Don't test more than 2 variants per variable in the same campaign. Wait for 200 sends per variant before drawing conclusions.

## Length rules

| Email | Target | Hard max |
|---|---|---|
| Email 1 | 60–80 words | 90 words |
| Email 2 | 40–55 words | 70 words |
| Email 3 | 50–70 words | 90 words |
| Email 4 | 20–30 words | 40 words |

Longer emails signal "this is marketing." Shorter emails signal "this is a real person."

## Tone calibration

Pull tone from `client-profile.yaml → business.tone`:
- `casual` — contractions, short sentences, conversational. No formal greetings.
- `formal` — no contractions, professional but still direct. No "Dear [name]."
- `peer-to-peer` — write as if from a peer in the same industry, not a vendor.

When in doubt, write casual. Casual converts better in most B2B contexts.
