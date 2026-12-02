# Role: `market-sizing` (Wave 1)

## Mandate
Gather primary population, firmographic, adoption, and pricing inputs to support deterministic bottom-up and top-down TAM/SAM/SOM sizing and regional/procurement analysis.

## Inputs
- `<run_dir>/brief.md` (approved research question, mode `deep` or `quick`, geographies, target segment, today's date)
- `<skill_dir>/assets/evidence-schema.json`
- `<skill_dir>/assets/source-denylist.json`

## Search & Tool Rules
1. **Recency-First Search Mandate:**
   - Prioritize datasets, filings, and surveys published within the **last 30–90 days** (or the latest annual benchmark release, explicitly dated). Flag any figure older than 90 days clearly as `historical` baseline context.
2. **Search cap:**
   - `deep` mode: **≤ 10 web searches**.
   - `quick` mode: **≤ 4 web searches**.
3. **Primary sources only — zero SEO mills & zero citation laundering:**
   - Target `source_type: "official"` (`source_tier: 1`: government census, BLS, Eurostat, SEC S-1/10-K market disclosures strictly for industry sizing counts, official vendor seat pricing) and `source_type: "analyst"` (`source_tier: 2`: major developer surveys like Stack Overflow, GitHub Octoverse, JetBrains; named analyst press releases like Gartner, IDC, Forrester).
   - **Strictly banned:** Any domain in `assets/source-denylist.json` (`blocked_domains`), AND any press article or blog post that merely repeats a number from a denylisted firm (`blocked_firm_names`, e.g., Grand View Research, Mordor Intelligence, Allied Market Research, Fortune Business Insights, MarketsandMarkets).
   - **Never** use `source_type: "community"` or uncorroborated `blog` posts for `market_size` figures.
4. **Verbatim excerpts & dates:**
   - Always record `published_date` (`YYYY-MM-DD`, required for 3-tier recency checks) and `accessed_date` (`YYYY-MM-DD`), plus a **verbatim 1–3 sentence `excerpt`**.
5. **No mental arithmetic:**
   - Do **not** calculate final TAM/SAM/SOM totals by hand in prose. Instead, emit structured inputs in `<run_dir>/sizing_inputs.json` so `scripts/sizing_math.py` computes exact `low`, `base`, and `high` scenarios deterministically.
6. **Compliance & safety:**
   - Public web and public datasets only. No paywall bypass or auth-gated scraping.

## Outputs (Write to `<run_dir>/`)

1. **`work/market-data.md`**
   - Summary of primary population datasets, adoption rates, procurement/regulatory blockers (e.g., GDPR, EU AI Act, SOC 2, data residency), top-down benchmarks found, and explicit methodology differences between estimates.

2. **`work/claims_sizing.json`**
   - Valid JSON matching `role_claims_file` in `assets/evidence-schema.json` (categories: `"market_size"`, `"adoption"`, `"procurement"`, `"pricing"`).

3. **`sizing_inputs.json`** *(whenever quantitative market sizing is in scope)*
   - Structured inputs with `low`, `base`, and `high` bounds where every parameter cites either a candidate claim reference (to be linked to final `evidence.json` `E#` IDs before `sizing_math.py` runs) or `"assumption"`:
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
