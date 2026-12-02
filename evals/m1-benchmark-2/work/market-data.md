# Market Data: SOC 2 / ISO 27001 Automation for <50-Person Software/AI Firms (US + EU)

Role: `market-sizing` (Wave 1, mode `deep`). Accessed 2026-12-02. Claim indices refer to `work/claims_sizing.json`.

## 1. Population (official statistics)

**US: Census Statistics of U.S. Businesses (SUSB), data year 2022, released April 2025 (historical).** Source: the [2022 SUSB annual tables page](https://www.census.gov/data/tables/2022/econ/susb/2022-susb-annual.html). Figures come from the "U.S. and states, NAICS, detailed employment sizes" file (`us_state_naics_detailedsizes_2022.txt`, the plain-text twin of the `.xlsx`) and are copied verbatim into the excerpts. These are employer firms by enterprise size, under 2017 NAICS. SUSB 2022 is the latest year; www2.census.gov has no 2023 tables directory.

| NAICS | Industry | <50 emp | 5-49 emp | 10-49 emp | Claim |
|---|---|---|---|---|---|
| 511210 | Software Publishers | 12,103 | 4,246 | 2,428 | 0 |
| 518210 | Data Processing, Hosting, and Related Services | 9,812 | 3,314 | 1,968 | 1 |
| 541511 | Custom Computer Programming Services | 59,603 | 13,628 | 7,390 | 2 |
| 541512 | Computer Systems Design Services | 47,289 | 9,402 | 4,770 | 3 |
| | **US total** (script sum) | 128,807 | 30,590 | 16,556 | |

**EU27: Eurostat SBS `sbs_sc_ovw`, data year 2024, updated 2026-09-30 (recent).** Retrieved from the keyless dissemination API (claim 4). Counts are enterprises by persons employed:

| NACE | Activity | 10-19 | 20-49 |
|---|---|---|---|
| J582 | Software publishing | 1,370 (est.) | 1,161 |
| J62 | Computer programming, consultancy and related | 20,789 | 14,989 |
| J631 | Data processing, hosting; web portals | 2,821 | 1,611 |
| | **EU 10-49 total** (script sum) | 42,741 | |

The EU 2-9 band is excluded from all scenarios. J62 + J631 alone hold 187,833 enterprises in that band in 2024, mostly freelance and micro consultancies. The J582 2-9 value for 2024 is confidential (`C`) in the dataset.

**Methodology differences:**
- SUSB counts *employer firms* by employees. Eurostat counts *enterprises* by *persons employed*, which includes owners. Treat the two as similar in scale, not identical.
- The SUSB size bands (<5, 5-9) do not line up with Eurostat's (0-1, 2-9). For that reason the base scenario uses US 5-49 with EU 10-49.
- The US data is 2022, so it misses the 2023-2026 wave of AI startups. AI-native startups coded to NAICS 5417 (scientific R&D) are not counted either.
- NAICS 541512 and NACE J62 include IT consultancies and MSPs. These are service organizations that also receive SOC 2 requests, but they are not "AI startups". The `sam_share` assumption does the narrowing; the official counts are not adjusted.

## 2. Sizing inputs (see `sizing_inputs.json`; totals computed by `sizing_math.py`)

- **population:** low 59,297 / base 73,331 / high 171,548 firms. Low is US 10-49 plus EU 10-49. Base is US 5-49 plus EU 10-49. High is all US <50 plus EU 10-49. `source_ref` is `claims_sizing:4`, the largest single component; claims 0-3 supply the US parts.
- **sam_share:** 0.10 / 0.20 / 0.35, set as an `assumption` (no official count of SOC 2 reports exists).
- **som_share_of_sam:** 0.01 / 0.03 / 0.06, set as an `assumption`.
- **annual_arpu:** $7,500 / $14,000 / $23,000. `source_ref` is `claims_sizing:5` (Vanta), with claims 6-9 as corroboration.

## 3. Pricing benchmarks (official AWS Marketplace listings, 12-month list prices)

| Vendor | Package | Price / 12 mo | Claim |
|---|---|---|---|
| Vanta | Essentials, starting cost 1-20 employees | $14,000 | 5 |
| Vanta | Professional, 1-20 employees | $23,000 | 5 |
| Vanta | Plus, 1-20 employees | $21,500 | 5 |
| Drata | Foundation Package, 1-50 FTE | $15,000 | 6 |
| Sprinto | Starter Platform, up to 100 employees, plus a $2,000 first framework | $7,500 | 7 |
| Secureframe | Platform, up to 100 employees, plus a $7,500 first framework | $7,500 | 8 |
| Thoropass | Platform incl. first framework, plus a $5,800 SOC 2 audit subscription | $8,700 | 9 |

All of these are starting or list prices. Negotiated deals, startup-program discounts and renewal escalation are not captured here (the competitor-pricing role covers them). Auditor fees are excluded except where a vendor bundles them (Thoropass).

## 4. Top-down comparables (vendor disclosures, global, all company sizes)

- **Vanta:** crossed $300M ARR with 16,000 customers (2026-04-29; claim 10).
- **Drata:** $100M ARR and 7,000+ customers (2025-02-19, historical; claim 11).

These are single-vendor figures for all sizes and all products, worldwide. They are not a measure of the <50-employee US+EU segment. Even so, roughly 23,000 customers across just two vendors suggests that small software firms already buy paid platforms at a meaningful rate.

## 5. Adoption and procurement signals

- **AI adoption:** US Census BTOS reports Information-sector AI use at 39.7%, against 19.8% nationally (as of 2026-05-03). AI use grew among firms with 20 or more employees but not significantly among firms with fewer than 20 (claim 12). This is relevant to the AI-native sub-segment, but it does not show compliance need.
- **SOC 2 criteria refresh:** On 2026-11-16, AICPA published exposure drafts of the proposed 2027 SOC 2 Trust Services Criteria and Description Criteria (claim 13). Evidence-collection tools will need to re-map controls, which may be an opening for new entrants.

## 6. Unresolved Gaps

- **ISO Survey (iso.org/the-iso-survey.html): HTTP 403.** I did not get ISO/IEC 27001 certificate counts by country, so there is no official measure of ISO 27001 penetration.
- **NIS2 Directive text (EUR-Lex):** both `eur-lex.europa.eu/eli/dir/2022/2555/oj/eng` and the `legal-content/.../TXT/HTML` URL returned empty (JS) content to the fetcher. The Article 21(2)(d) supply-chain requirement is therefore not cited.
- **Drata press release:** a direct fetch with curl returned HTTP 403. The harness fetch tool did return the page, and the excerpt is a verbatim fragment from it.
- **No official count of SOC 2 reports.** AICPA does not publish one, so `sam_share` is an assumption.
- **Census SUSB 2022:** these figures are in the `.txt`/`.xlsx` downloads, not in the page HTML, so expect `excerpt_match: "unconfirmed"`. AWS Marketplace pages are JS-rendered, so expect the same.
- **BLS OEWS:** not used. The population is a firm count, not a developer headcount.
