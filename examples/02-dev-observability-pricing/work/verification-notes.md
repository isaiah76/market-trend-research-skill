# Wave 2 Verification & Adversarial Audit Notes

- **Run ID:** `02-dev-observability-pricing`
- **Audit Date:** `2026-12-02`
- **Ledger Audited:** `work/checked_claims.json` (`73` claims: `E01`–`E73`; `recency_warning: false`, `denylist_hits: 0`, `laundered_hits: 0`)
- **Final Counts:** **62 `verified`**, **10 `disputed`**, **1 `rejected`** (`retry_requests: []`)

---

## 1. Fresh Counter-Evidence Web Searches (5 Executed)

1. **Datadog Cost-Control Levers & Committed Spend Discounts**
   - *Query:* `Datadog "Metrics without Limits" OR "Logs without Limits" cost reduction OR "committed" pricing discount 2026`
   - *Findings:* Datadog's **Metrics without Limits** and **Logs without Limits** decouple raw ingestion from indexed/queryable volume via tag allowlists, exclusion filters, and log-to-metric conversion—meaning disciplined teams can prune custom metric cardinality and noisy INFO/200-OK logs rather than paying unmitigated list rates. Annual/multi-year Committed Use Discounts (CUDs) also substantially undercut on-demand list prices, though overages remain punitive and unspent commitments do not roll over.
   - *Impact on Thesis:* Confirms Wave 1 list-pricing traps (`E05`, `E07`) reflect unoptimized/on-demand exposure and validates that vendor TCO calculators assuming list pricing (`E34`) overstate optimized Datadog enterprise spend.

2. **Better Stack Startup Credits, Collector Issues & Overage Philosophy**
   - *Query:* `"Better Stack" pricing overage OR "startup" credits OR "BetterStackHQ/collector/issues/201" 2026`
   - *Findings:* Confirmed Better Stack markets transparent low entry tiers and Vector/VRL log filtering in `BetterStackHQ/collector` rather than a formal application-based startup credit program. Could not independently corroborate the quoted `excerpt` from `BetterStackHQ/collector#201` (`E68`), reinforcing the automated `excerpt_match: "not_found"` rejection.

3. **Honeycomb 2026 Pro Plan ($3.00/M Events) & Legacy Migration**
   - *Query:* `"Honeycomb" "2026 Pro Plan" OR "$3.00" OR "per million events" pricing migration 2026`
   - *Findings:* Multiple independent pricing trackers confirm Honeycomb's $150/month Pro starting tier (50M events, 250M DP, 750M event ceiling) and $3.00/M effective event rate (up from $1.30/M legacy), plus the necessity of Honeycomb Refinery tail-sampling or splitting metrics into DPPM to stay under Pro caps. Corroborates `E19`–`E21`.

4. **SigNoz Datadog Migration Challenges & ClickHouse CVE-2026-116366**
   - *Query:* `"SigNoz" Datadog migration challenges OR "CVE-2026-116366" OR "$4000" enterprise pricing 2026`
   - *Findings:* Confirmed **CVE-2026-116366** was disclosed in late October 2026 as a critical unauthenticated RCE (integer overflow/wraparound in ClickHouse HTTP/brotli decoder paths) and patched in ClickHouse `v26.3.62.3-lts`, `v26.8.36.3`, `v26.9.27.3`, and `v26.10.3.7`. This independently corroborates `E70`'s warning that self-hosted SigNoz deployments pinned to EOL ClickHouse `25.12.x` face a real patch-compatibility gap. Also confirms Datadog-to-SigNoz migrations still face proprietary query/dashboard translation friction (mitigated partially by SigNoz's LLM dashboard translator) and no direct historical data import.

5. **Sentry for Startups & SAML Business Plan Jump**
   - *Query:* `"Sentry" "for startups" credits OR "SAML" "Business" pricing jump 2026`
   - *Findings:* Third-party startup perk aggregators cite "up to $5,000 in Sentry credits for 12 months (<$5M raised)", but because `sentry.io/for/startups/` only rendered a JS loader (`Startup Terminal Loading`), official Sentry startup credit terms remain unverified Tier-1 evidence and are logged in `evidence_gaps`. Meanwhile, `sentry.io/pricing/` (`E26`, accessed `2026-12-02`) directly refutes stale third-party blogs claiming Team base pricing already rose to $80/mo—Team remains $26/mo annual and Business ($80/mo) is the SAML2/SCIM gate (`E27`, `E28`).

---

## 2. Citation-Laundering & Authority Audit

- `denylist_hits: 0` and `laundered_hits: 0` across all 73 claims.
- No `market_size` claims exist in the ledger (the brief explicitly excluded TAM/SAM/SOM), and no `community` or `blog` sources were misused for market sizing.
- All 41 `competitor-pricing` claims (`E01`–`E41`) cite Tier-1 `official` vendor pricing pages, billing docs, or changelogs (`http_status: 200`, `excerpt_match: "matched"`).
- All 32 `voice-of-customer` claims (`E42`–`E73`) cite Tier-1 `community` sources (Hacker News comments/threads or GitHub Issues).

---

## 3. Rejected, Disputed & Flagged Claims

### Rejected (`1` claim)
- **`E68`** (`BetterStackHQ/collector#201`, `http_status: 200`, `excerpt_match: "not_found"`): Automated verification fetched HTTP 200 on the GitHub issue page without finding the quoted excerpt. Rejected per verification protocol.

### Disputed (`10` claims)
1. **Recency Policy — Historical (>90d) Claims Framed as Current Without <=90d Corroboration (`7` claims):**
   - **`E18`** (`2024-09-25`, >2 years old): Grafana Labs Startup Program terms (`$100k` credits, 20% post-credit discount) lack <=90d corroboration and are not a durable M&A/funding/incident fact.
   - **`E49`** (`2026-01-11`): Lean-team counter-signal accepting Datadog cost to avoid self-hosted ops; >90d old without <=90d corroboration.
   - **`E50`** (`2026-08-22`, plus `http_status: 503` / `excerpt_match: "unconfirmed"`): OTel DIY replacement complexity counter-signal; >90d old without <=90d corroboration and automated check hit HTTP 503.
   - **`E60`** (`2026-08-22`): Grafana LGTM correlation pain + SigNoz PromQL claim; >90d old, and the quoted excerpt does not substantiate the second clause regarding SigNoz PromQL support.
   - **`E61`** (`2026-04-16`): Counter-signal on adopting Grafana Cloud/BYOC to avoid operating LGTM in-house; >90d old without <=90d corroboration.
   - **`E65`** (`2026-08-23`): Developer frustration over Honeycomb deprecating native Python libraries for OTel; >90d old sentiment without <=90d corroboration.
   - **`E73`** (`2026-07-24`): Counter-signal claiming SigNoz's alerting is weak (paired with Sentry); >90d old sentiment predating SigNoz's Nov 2026 alerting updates (`v0.150.0` v3 alert rules API, `v0.152.0` AI trace alerts in `E41`).
2. **Recency Policy — Undated Procurement Claims (`2` claims):**
   - **`E24`** (`Honeycomb for Builders`, `published_date: null`, `freshness_status: "undated"`): Current validity of Pro500/Pro750 startup discounts lacks a published date or <=90d corroboration.
   - **`E40`** (`SigNoz Cloud for Startups`, `published_date: null`, `freshness_status: "undated"`): Current validity of $19/mo startup discount terms lacks a published date or <=90d corroboration.
3. **Methodology & Internal Pricing Conflict (`1` claim):**
   - **`E34`** (`betterstack.com/enterprise` 700 GB TCO comparison): Cites Better Stack's own marketing estimate (`~$449/mo` labeled EU in `competitors.md` vs `$3,277` Sentry, `$5,250` Grafana Cloud, `$38,640` Datadog). Directly conflicts with `E32`/`E33` (US Tera annual is $420 + $29 responder = $449, whereas EU Tera annual is $630 + $29 = $659, and Singapore jumps to $1,470/mo) and excludes Better Stack governance add-ons ($208/mo audit logs, $5/user Okta SSO) as well as competitor filtering/CUD discounts (`E07`, `E15`).

---

## 4. Logged Conflicts & Evidence Gaps

- **Conflicts (`4` logged in `work/verdicts.json`):**
  1. Better Stack Enterprise TCO calculator vs. regional/add-on reality and competitor optimization (`E34` vs. `E32`, `E33`, `E07`, `E12`, `E15`, `E26`, `E28`).
  2. Self-hosted / OTel migration savings vs. operational toil, CVE exposure, and upgrade regressions (`E42`, `E43` vs. `E49`, `E50`, `E56`–`E59`, `E61`, `E70`–`E72`).
  3. Honeycomb Refinery tail-sampling cost optimization vs. 2.3x Pro hike and production stress-relief data-loss bugs (`E62` vs. `E20`, `E63`, `E64`, `E65`).
  4. Mid-2026 SigNoz alerting criticism vs. Nov 2026 alerting releases (`E73` vs. `E41`).
- **Evidence Gaps (`5` logged in `work/verdicts.json`):**
  1. Datadog sales-gated pricing (Basic Infra, custom metrics overage rate, >15d log indexing, Flex Compute XS–L rates, CUD tiers).
  2. Sentry for Startups official credit/eligibility terms (JS-rendered widget) and Enterprise / >100 Size Analysis pricing.
  3. Better Stack startup credit availability (404) and in-app AI SRE per-model LLM pricing.
  4. Grafana Cloud, Honeycomb, and SigNoz Enterprise volume pricing above entry commitments ($25k/yr, 10B events/yr, $4k/mo) and SigNoz Teams BAA add-on price.
  5. Fresh (`<=90d`) practitioner counter-signals on incumbent renewals and OTel migration successes, plus manual verification of `BetterStackHQ/collector#201`.
