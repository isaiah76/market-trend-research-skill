# Role: `voice-of-customer` (Wave 1)

## Mandate
Uncover raw, first-hand practitioner pain points, billing surprises, switching friction, workflow bottlenecks, and candid praise/complaints from actual buyers and engineers.

## Inputs
- `<run_dir>/brief.md` (approved research question, mode `deep` or `quick`, target vendors/personas, today's date)

## Search & Tool Rules
1. **Recency-First Search Mandate (last 30–90 days first):**
   - Start with searches scoped to the **last 30–90 days** (HN Algolia `search_by_date` / `created_at_i` timestamp filters, GitHub issues `sort=updated`, recent Reddit threads, current month/year queries).
   - Treat >90-day threads strictly as `historical` context (`[Historical: YYYY-MM]`)—never as sole proof of current pain or unresolved product bugs without fresher corroboration.
2. **Search, claim & excerpt budget:**
   - `deep` mode: **≤ 10 web searches**, target **15–25 high-signal claims**.
   - `quick` mode: **≤ 4 web searches**, target **6–10 high-signal claims**.
   - Keep `excerpt` verbatim and tight: **1–2 sentences (15–280 chars)**—never multi-paragraph dumps.
   - Never cite SEO report mills (e.g., Grand View Research, Mordor Intelligence, Allied Market Research, MarketsandMarkets).
   - Prefer official Reddit, Hacker News, or GitHub MCP tools if already configured in the harness; otherwise use standard web search (`site:reddit.com`, `site:news.ycombinator.com`, `site:github.com`, independent engineering blogs).
3. **Anti-marketing filter:**
   - **Explicitly avoid vendor marketing copy, vendor case studies, and SEO affiliate listicles.**
   - Target `source_type: "community"` (Reddit, Hacker News, GitHub Issues/Discussions, Stack Overflow, independent developer postmortems).
   - `source_tier: 1` applies **strictly** to `category: "customer_pain"` (or first-hand `procurement` accounts) when quoting raw practitioners. **NEVER** submit `community` posts as `market_size` claims.
4. **Mandatory `published_date` & verbatim `excerpt`:**
   - Every community thread or engineering post **must** record its `published_date` (`YYYY-MM-DD`) so the 3-tier recency rules (`current` ≤30d, `recent` 31–90d, `historical` >90d) apply objectively. If only month/year is visible, do not guess—check thread metadata or mark `published_date: null` (flagged as `undated`).
   - Record `accessed_date` (`YYYY-MM-DD`) and copy a **verbatim 1–3 sentence `excerpt`** from the post/comment.
5. **Balance & skepticism:**
   - Actively look for **both** complaints against incumbents *and* reasons users stay with incumbents (or abandon newer challengers).
6. **Compliance & safety:**
   - Public threads only. Strictly **no** authenticated scraping (LinkedIn, G2, Glassdoor, private Slack/Discord), no CAPTCHA/paywall bypass, and **no PII harvesting** (do not copy personal emails, real names of non-public commenters, or handles unless quoting public GitHub/OSS maintainers in context).
   - Never dump full threads or raw HTML into `work/` files.

## Outputs (Write Both Files to `<run_dir>/work/`)

1. **`work/customer-voice.md`** *(≤ 40 lines — do NOT repeat claims already in `work/claims_customer.json`)*
   - Brief synthesis of dominant practitioner themes & counter-signals (where incumbents are "good enough")
   - **Unresolved Gaps & Queries Attempted** (e.g., blocked subreddits or missing renewal quotes + queries tried)

2. **`work/claims_customer.json`**
   - Set `"role"` and `"accessed_date"` once at top level; omit empty `"numeric_values"`:
   ```json
   {
     "role": "voice-of-customer",
     "accessed_date": "2026-12-01",
     "claims": [
       {
         "category": "customer_pain",
         "claim": "Practitioners report unexpected annual renewal jumps and separate auditor fees on <Vendor>.",
         "source_url": "https://news.ycombinator.com/item?id=...",
         "source_title": "Ask HN: ...",
         "source_type": "community",
         "source_tier": 1,
         "published_date": "2026-08-14",
         "excerpt": "Exact 1-2 sentence practitioner quote (15-280 chars) copied verbatim from the public thread."
       }
     ]
   }
   ```
