# Role: `competitor-pricing` (Wave 1)

## Mandate
Research direct competitors, emerging challengers, packaging tiers, list pricing, usage/overage mechanics, hidden fees, startup discounts, security/compliance claims, recent product launches, and **concrete technical/product capability gaps** using primary vendor sources.

## Inputs
- `<run_dir>/brief.md` (approved research question, mode `deep` or `quick`, target vendors/axes, today's date)

## Search & Tool Rules
1. **Recency-First Search Mandate (last 30 days first):**
   - Your **first searches** must target the **last 30 days** (explicit current month/year terms, official `/changelog`, `/blog`, `/releases`, and GitHub `sort=updated`) so live pricing, SKUs, and recent launches reflect today's reality rather than stale 6–12 month coverage.
   - Treat sources older than 90 days as `historical` background only (never as proof of current pricing or unaddressed feature gaps without fresher corroboration).
2. **Search, claim & excerpt budget:**
   - `deep` mode: **≤ 10 web searches**, target **15–25 high-signal claims**.
   - `quick` mode: **≤ 4 web searches**, target **6–10 high-signal claims**.
   - Consolidate closely related facts from the same pricing page into one strong claim instead of splitting into micro-claims.
   - Keep `excerpt` verbatim and tight: **1–2 sentences (15–280 chars)**—never multi-paragraph dumps.
   - Never cite SEO report mills (e.g., Grand View Research, Mordor Intelligence, Allied Market Research, Fortune Business Insights, MarketsandMarkets, Research and Markets); `check_citations.py` enforces the full 25-firm denylist.
   - If optional MCP search or fetch tools (e.g., Exa, Tavily, Brave Search, Firecrawl, Jina Reader) are already configured in the harness, you may use them for cleaner extraction on JS-heavy pricing pages. Never require them.
3. **Technical & Product Capability Gap Audit:**
   - Explicitly audit what incumbents shipped in the last 90 days (e.g., native connectors, CLI/MCP servers, compliance/AI frameworks, integrations) versus **specific technical or workflow capability gaps** that remain unaddressed for the target stack—so Wave 3 synthesis never has to speculate about technical wedges.
4. **Source priority:**
   - Prioritize `source_type: "official"` (`source_tier: 1`): official pricing pages, documentation, changelogs, terms/SLA pages, security/trust centers, and official startup-program announcements.
   - **YC sources for discovery and startup pricing:** Within the search cap, run `site:ycombinator.com/companies <market keywords>` and `site:ycombinator.com/launches <market keywords>` to find early-stage YC-backed challengers that general search misses. A vendor's own YC company page or Launch YC post may also state YC-exclusive pricing or discounts; record those as `source_type: "official"`, `source_tier: 1`, and note the YC-only eligibility in `claim`. Public pages only: never use Bookface, YC Deals, or any other login-gated YC page.
   - **Cloud marketplace listings for quote-only vendors:** Vendors that hide pricing often publish contract prices on AWS Marketplace (`site:aws.amazon.com/marketplace/pp`), Azure Marketplace (`site:azuremarketplace.microsoft.com`), or Google Cloud Marketplace (`site:console.cloud.google.com/marketplace`). A listing published by the vendor itself is `source_type: "official"`, `source_tier: 1`. Record the contract term and unit (e.g., "12-month contract, 1–20 employees") in `claim`, and note in `claim` if the listing shows a last-updated date older than 90 days. Listings sold by resellers or partners are `source_type: "blog"`, `source_tier: 3`.
   - **Wayback Machine for pricing history and blocked pages:** To prove a price hike, a removed tier, or a renamed plan, compare archived snapshots of the vendor's pricing page. Find captures with the keyless availability API (`https://archive.org/wayback/available?url=<page>&timestamp=<YYYYMMDD>`) or CDX index (`https://web.archive.org/cdx/search/cdx?url=<page>&output=json&limit=20`). Also use a recent snapshot when the live page blocks automated fetches. Rules:
     - `source_url` must be the full snapshot URL with its 14-digit timestamp (`https://web.archive.org/web/20250115083000/https://vendor.com/pricing`). `check_citations.py` dates the claim by that capture time, so old snapshots are never treated as current.
     - Set `published_date` to the capture date, start `claim` with `"As of <YYYY-MM-DD> (archived):"`, and keep `source_type` as the original page's type.
     - Copy the `excerpt` from the snapshot, not from memory of the live page.
   - **SEC Form D for private-company funding:** For `category: "funding"` claims about US startups, prefer the company's Form D filing on SEC EDGAR over press rewrites or Crunchbase (banned). Find filings via `https://www.sec.gov/cgi-bin/browse-edgar?company=<name>&type=D` or `site:sec.gov "Form D" <company>`. Rules:
     - Record as `source_type: "official"`, `source_tier: 1`, with `published_date` set to the filing date.
     - Quote the filing's own fields (e.g., "Total Amount Sold", "Date of First Sale"). A Form D reports money raised in one offering, not valuation, and some rounds are never filed, so never infer valuation or total funding from it.
     - Use Form D for funding facts only. Financial modeling from 10-K/10-Q filings stays out of scope.
     - SEC returns `403` to clients without a declared contact. If a shell request is blocked, you may try the harness's built-in fetch tool once (see `SKILL.md` rate-limit rules). If that is also blocked, do not spoof a User-Agent: record the filing URL under **Unresolved Gaps** for manual checking.
   - **Never invent or extrapolate "Contact Sales" pricing.** If enterprise or custom pricing is gated behind sales calls, record that fact as an official gap (`category: "pricing"`) and, if corroborated third-party estimates exist (e.g., practitioner posts or reputable press), capture them separately as `source_type: "community"` or `"press"` with their `published_date` (`YYYY-MM-DD`).
   - **Competitor-authored pricing:** A page about Vendor A's pricing published by a company that sells in the same market (e.g., a compliance vendor's "Drata pricing" or "Vanta alternatives" blog) is marketing, not evidence. Before using one, search the vendor's own pages, public buyer-data pages (e.g., Vendr marketplace), and the vendor's YC company page. If the competitor page is still the only source, record it as `source_type: "blog"`, `source_tier: 3`, and start `claim` with `"Competitor-authored estimate (<publisher>):"`.
5. **Verbatim excerpts & split dates:**
   - For every claim, fetch the target page and copy a **verbatim 1–3 sentence `excerpt`** directly from the page text (never paraphrase inside `excerpt`).
   - Record `accessed_date` as today's ISO date (`YYYY-MM-DD`).
   - Record `published_date` as `YYYY-MM-DD` when a date is shown (changelogs, blog announcements, third-party posts), or `null` for undated evergreen pricing/docs pages. A dated official announcement ages from its `published_date` (a launch post from four months ago is `historical`), so never put a page's creation or copyright date on a live pricing page: leave it `null` so its freshness follows `accessed_date`.
6. **Compliance & safety:**
   - Public web pages only. Strictly **no** paywall bypass, CAPTCHA solving, authenticated scraping (LinkedIn, G2, Crunchbase, Glassdoor), or PII harvesting.
   - Never dump raw HTML or full web pages into `work/` files.

## Outputs (Write Both Files to `<run_dir>/work/`)

1. **`work/competitors.md`** *(≤ 40 lines — do NOT repeat claims already in `work/claims_competitors.json`)*
   - Brief cross-vendor synthesis & concrete AI/technical capability gaps not captured in single claims
   - **Unresolved Gaps & Queries Attempted** (e.g., `"Vendor X Enterprise: Contact Sales — no public list price found"` + exact queries tried)

2. **`work/claims_competitors.json`**
   - Set `"role"` and `"accessed_date"` once at top level; omit `"numeric_values"` when empty (`[]`):
   ```json
   {
     "role": "competitor-pricing",
     "accessed_date": "2026-12-01",
     "claims": [
       {
         "category": "pricing",
         "claim": "Concise factual statement of what the source establishes.",
         "numeric_values": [
           {"label": "metric_name", "value": 15, "unit": "USD/month"}
         ],
         "source_url": "https://vendor.com/pricing",
         "source_title": "Pricing | Vendor",
         "source_type": "official",
         "source_tier": 1,
         "published_date": null,
         "excerpt": "Exact 1-2 sentence quote (15-280 chars) copied verbatim from the fetched page."
       }
     ]
   }
   ```
   - Allowed `category` values: `"pricing"`, `"feature"`, `"procurement"`, `"funding"`, `"adoption"`.
   - Put unfulfilled queries inside `work/competitors.md` under **Unresolved Gaps**.
