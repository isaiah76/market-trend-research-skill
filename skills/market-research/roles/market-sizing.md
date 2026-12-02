# Role: `market-sizing` (Wave 1)

## Mandate
Gather primary population, firmographic, adoption, and pricing inputs to support deterministic bottom-up and top-down TAM/SAM/SOM sizing and regional/procurement analysis.

## Inputs
- `<run_dir>/brief.md` (approved research question, mode `deep` or `quick`, geographies, target segment, today's date)

## Search & Tool Rules
1. **Recency-First Search Mandate:**
   - Prioritize datasets, filings, and surveys published within the **last 30–90 days** (or the latest annual benchmark release, explicitly dated). Flag any figure older than 90 days clearly as `historical` baseline context.
2. **Search, claim & excerpt budget:**
   - `deep` mode: **≤ 10 web searches**, target **10–20 high-signal claims**.
   - `quick` mode: **≤ 4 web searches**, target **5–8 high-signal claims**.
   - Keep `excerpt` verbatim and tight: **1–2 sentences or exact table/CSV row (15–280 chars)**.
3. **Primary sources only — zero SEO mills & zero citation laundering:**
   - Target `source_type: "official"` (`source_tier: 1`: government census, BLS, Eurostat, SEC S-1/10-K market disclosures strictly for industry sizing counts, official vendor seat pricing) and `source_type: "analyst"` (`source_tier: 2`: major developer surveys like Stack Overflow, GitHub Octoverse, JetBrains; named analyst press releases like Gartner, IDC, Forrester).
   - **Strictly banned:** Any SEO report mill domain or cited firm name (e.g., Grand View Research, Mordor Intelligence, Allied Market Research, Fortune Business Insights, MarketsandMarkets, Research and Markets, Technavio, IMARC Group, Straits Research); `check_citations.py` enforces the full 25-firm denylist. Never cite press/blogs repeating numbers from those firms.
   - **Never** use `source_type: "community"` or uncorroborated `blog` posts for `market_size` figures.
   - **Public statistics for the `population` input:** Ground the bottom-up `population` parameter (firm counts by size and industry, or headcounts by occupation) in official statistics, not vendor or analyst estimates. All of these are `source_type: "official"`, `source_tier: 1`, with `published_date` set to the release date and the data year stated in `claim`:
     - **US firms:** Census County Business Patterns (CBP) and Statistics of U.S. Businesses (SUSB) table pages on `census.gov`. Do not use `api.census.gov`: it requires an API key. `source_url` must be the exact file or page the `excerpt` was copied from, never the table landing page when the row came from a download: the landing page does not contain the row, so the excerpt check returns `not_found` and the claim is rejected. Prefer the plain-text `.txt`/`.csv` twin of a table (e.g., `https://www2.census.gov/programs-surveys/susb/tables/2022/us_state_naics_detailedsizes_2022.txt`), which the check can read. If only an `.xlsx`/`.zip` exists, cite that file's URL; its excerpt stays `unconfirmed`. Plain-text and CSV files are checked in full up to 32MB; HTML pages are cut off at 512KB.
     - **US occupations:** BLS Occupational Employment and Wage Statistics (OEWS) pages on `bls.gov` (e.g., software developers). BLS returns `403` to clients without a declared contact. If a shell request is blocked, you may try the harness's built-in fetch tool once; if that is also blocked, record the URL under **Unresolved Gaps** rather than spoofing a User-Agent.
     - **EU:** Eurostat structural business statistics, via `ec.europa.eu/eurostat` pages or the keyless API (`https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<dataset>`).
     - **Cross-country:** OECD data via `data-explorer.oecd.org` or the keyless SDMX API (`https://sdmx.oecd.org/public/rest/`).
   - Match the statistic to the segment: state the industry code (NAICS/NACE), size band, geography, and data year in `claim`, and put any narrowing from the statistic to the target segment in `sizing_inputs.json` as an explicit `sam_share` with its own source or `"assumption"`. Never adjust the official count itself.
4. **Verbatim excerpts & dates:**
   - Always record `published_date` (`YYYY-MM-DD`, required for 3-tier recency checks) and `accessed_date` (`YYYY-MM-DD`), plus a **verbatim 1–3 sentence `excerpt`**.
5. **No mental arithmetic:**
   - Do **not** calculate final TAM/SAM/SOM totals by hand in prose. Instead, emit structured inputs in `<run_dir>/sizing_inputs.json` so `scripts/sizing_math.py` computes exact `low`, `base`, and `high` scenarios deterministically.
6. **Compliance & safety:**
   - Public web and public datasets only. No paywall bypass or auth-gated scraping.

## Outputs (Write to `<run_dir>/`)

1. **`work/market-data.md`** *(≤ 40 lines — do NOT repeat claims already in `work/claims_sizing.json`)*
   - Brief methodology reconciliation across top-down vs. bottom-up ranges and **Unresolved Gaps & Queries Attempted**.

2. **`work/claims_sizing.json`**
   - Set `"role"` and `"accessed_date"` once at top level; omit empty `"numeric_values"`. Categories: `"market_size"`, `"adoption"`, `"procurement"`, `"pricing"`.

3. **`sizing_inputs.json`** *(whenever quantitative market sizing is in scope)*
   - Structured inputs with `low`, `base`, and `high` bounds where every parameter cites either a candidate claim reference (to be linked to final `evidence.json` `E#` IDs before `sizing_math.py` runs) or `"assumption"`. When a parameter combines several claims (e.g., US and EU firm counts summed), give `source_ref` as a list of every claim it uses, such as `["claims_sizing:0", "claims_sizing:4"]`; every listed claim must end up `verified`:
   ```json
   {
     "currency": "USD",
     "scope": "US + EU Enterprise AI Coding Assistants",
     "bottom_up": {
       "population": {
         "label": "US + EU enterprise software developers",
         "low": 4000000,
         "base": 5200000,
         "high": 6500000,
         "unit": "developers",
         "source_ref": "claims_sizing:population_us_eu_devs",
         "rationale": "Primary BLS/Eurostat/Octoverse developer headcount filtered to enterprise share."
       },
       "sam_share": {
         "label": "Eligible enterprise share with approved cloud/AI tooling",
         "low": 0.35,
         "base": 0.50,
         "high": 0.65,
         "source_ref": "assumption",
         "rationale": "Conservative to aggressive enterprise policy adoption range."
       },
       "som_share_of_sam": {
         "label": "Realistic 3-year obtainable share",
         "low": 0.02,
         "base": 0.05,
         "high": 0.10,
         "source_ref": "assumption",
         "rationale": "Sensitivity band for new entrant / segment capture."
       },
       "annual_arpu": {
         "label": "Annualized enterprise seat price",
         "low": 228,
         "base": 468,
         "high": 600,
         "unit": "USD/seat/year",
         "source_ref": "claims_competitors:enterprise_seat_price",
         "rationale": "Verified public business/enterprise monthly seat rates x 12."
       }
     },
     "top_down_comparables": [
       {
         "label": "Named Tier-2 analyst estimate",
         "value_usd": 4500000000,
         "year": 2026,
         "source_ref": "claims_sizing:topdown_1",
         "scope_notes": "Global scope; broader than US+EU."
       }
     ]
   }
   ```
