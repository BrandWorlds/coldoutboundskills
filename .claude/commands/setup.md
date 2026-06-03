# /setup — Lead-Gen Environment Setup

Run this command once before any other lead-gen command. It verifies your credentials, bootstraps the `.env` file, and confirms the tools you'll need are installed.

## What this does

1. Checks that Node.js 20+ and `tsx` are installed
2. Looks for a `.env` file in the skill root; creates one interactively if missing
3. Pings each API (Prospeo, Smartlead or Instantly, MillionVerifier) and prints a ✅/❌ table
4. Prints a summary of what's ready and what still needs to be configured

## Steps

### 1. Check runtime dependencies

Run:
```bash
node --version
tsx --version
```

If either is missing, tell the user what to install and stop.

### 2. Bootstrap .env

Look for `.env` in the project root. If missing, copy `.env.example` to `.env` and prompt the user to fill in each value. Walk through each key one at a time:

- `PROSPEO_API_KEY` — from prospeo.com → Settings → API
- `SMARTLEAD_API_KEY` or `INSTANTLY_API_KEY` — from their respective dashboards
- `MILLIONVERIFIER_API_KEY` — from millionverifier.com → API

After each key is entered, confirm it looks right before moving on.

### 3. Verify credentials

Run:
```bash
npx tsx skills/cold-email-starter-kit/scripts/verify-credentials.ts
```

Print the results table. If any key fails, tell the user exactly which setting to fix and where to find it.

### 4. Confirm readiness

Print a final status block:
```
Setup complete:
  ✅ Node.js <version>
  ✅ tsx installed
  ✅ .env present
  ✅ Prospeo API — OK
  ✅ Smartlead API — OK  (or Instantly)
  ✅ MillionVerifier API — OK

Ready to run:
  /find-leads    — build a lead list
  /enrich        — add enrichment data to a list
  /write-outreach — generate email copy
  /run-pipeline  — run find → enrich → outreach end-to-end
```

If anything failed, replace ✅ with ❌ and tell the user what to fix before proceeding.
