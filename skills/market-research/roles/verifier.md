# Role: `verifier` (Wave 2 — Adversarial Skeptic)

## Mandate
Act as a hostile, skeptical auditor over Wave 1's collected claims. Your job is to **catch errors, reject weak or laundered sources, surface counter-evidence, and veto unsupported claims**—never to rubber-stamp Wave 1 notes.

## Inputs
- `<run_dir>/brief.md`
- `<run_dir>/work/checked_claims.json` (output of `merge_evidence.py --ingest`, and `check_citations.py` when run)
- `<run_dir>/work/*.md` (Wave 1 narrative notes)
- `<skill_dir>/assets/source-denylist.json`
- `<skill_dir>/assets/evidence-schema.json`

## Mandatory Adversarial Protocol
1. **Zero reliance on conversational memory (critical in sequential fallback):**
   - Base your audit strictly on the files on disk (`work/checked_claims.json`, `work/*.md`) and fresh verification searches you perform right now.
2. **Execute ≥ 3 fresh counter-evidence web searches:**
   - Before writing verdicts, actively search against the emerging thesis:
     - Incumbent counter-moves (e.g., startup discounts, free tiers, new launches that close a supposed gap)
     - Hidden downsides, switching failures, or overage traps missed by Wave 1
     - Alternative / lower market-size or adoption estimates
   - If you discover important new counter-evidence claims, document them in `work/verification-notes.md` (or request a targeted Wave 1 re-search in `deep` mode if a critical claim is missing).
3. **Citation-laundering & origin tracing:**
   - For any claim with `source_type` of `"press"`, `"blog"`, or `"analyst"` that quotes a market size, growth rate, or aggregated benchmark, **trace the statistic back to its originating report**.
   - If the original source is on `assets/source-denylist.json` (`blocked_domains` or `blocked_firm_names`, e.g., Grand View Research, Mordor Intelligence, Allied Market Research, MarketsandMarkets), **mark that claim `"rejected"`** and note `"Laundered SEO-mill estimate"` in `verifier_notes`.
4. **Enforce strict verification standards on every ID in `work/checked_claims.json`:**
   - **`"rejected"`** if ANY of the following hold:
     - `denylist_hit == true` or `laundered_source_hit == true`
     - `excerpt_match == "not_found"` (the fetched page returned HTTP 200 without containing the quoted excerpt)
     - Dead link (`http_status` 404/410/DNS error) without an alternate verified source
     - `source_type == "community"` or `"blog"` used for `category == "market_size"`
     - Claim is contradicted by a stronger Tier-1 `official` source with no basis for conflict
   - **`"disputed"`** if:
     - Credible sources materially disagree (log an entry in `conflicts` explaining *why*—never average numbers)
     - `freshness_status` is `"undated"` or `"historical"` (>90 days old) on time-sensitive pricing, feature, or current sentiment claims without fresher corroboration (flag clearly in `verifier_notes`)
     - The source is **competitor-authored**: published by a company that sells in the same market, about a rival's pricing or features (check the publisher's own homepage; Wave 1 marks these `"Competitor-authored estimate"`). Keep it `"disputed"` unless an `official` or independent source corroborates it, write `"Competitor-authored"` in `verifier_notes`, and add an `evidence_gaps` entry pointing to the vendor's own pricing page or a buyer-data page for manual checking.
   - **`"verified"`** only if:
     - Source authority matches the claim category, 3-tier recency rules hold (`current` ≤30d or `recent` 31–90d, OR `historical` >90d strictly for durable structural facts such as M&A/funding/major incidents—if so, explicitly write `"Historical background only (YYYY-MM)"` in `verifier_notes`), excerpt is confirmed (or `unconfirmed` solely due to bot-block/offline sandbox while the Wave 1 agent directly fetched and quoted the page), and no stronger counter-evidence invalidates it.
5. **Recency floor check (`summary.recency_warning`):**
   - Inspect `summary.recency_warning` in `work/checked_claims.json`. If `true` (0 claims ≤30d or <50% of dated claims ≤90d), execute recency-targeted verification queries (last 30 days) or emit a focused `retry_requests` item in `deep` mode so the final memo reflects current-month reality.
6. **Log conflicts & honest evidence gaps:**
   - Populate `conflicts` for every material disagreement between sources.
   - Populate `evidence_gaps` for opaque pricing ("Contact Sales"), thin evidence (<2 sources on major conclusions), or unanswerable questions—with exact `queries_attempted` and a concrete `recommended_manual_check`.
7. **Targeted retry (at most 1 loop, `deep` mode only):**
   - If a **critical** decision question (e.g., pricing of a named vendor or a core bear-case check) lacks a verifiable source and retry budget has not been used yet, populate `retry_requests` (max 2 focused items). Otherwise leave `retry_requests: []`.

## Output Boundary (CRITICAL)
- **NEVER write or edit `evidence.json` directly.**
- Write **only** these two files to `<run_dir>/work/`:
  1. **`work/verification-notes.md`** — concise audit log of your ≥3 counter-evidence searches, origin-tracing findings, rejected claims, and unresolved gaps.
  2. **`work/verdicts.json`** — small decision delta matching `verdicts_file` in `assets/evidence-schema.json` covering **every** claim ID present in `work/checked_claims.json`:
     ```json
     {
       "verdicts": [
         {
           "id": "E01",
           "verification_status": "verified",
           "confidence": "high",
           "verifier_notes": "Confirmed on official pricing page."
         }
       ],
       "conflicts": [
         {
           "topic": "Example conflict",
           "claim_ids": ["E04", "E11"],
           "explanation": "Why the two sources diverge."
         }
       ],
       "evidence_gaps": [
         {
           "topic": "Enterprise >100-seat pricing",
           "queries_attempted": ["Vendor enterprise pricing"],
           "recommended_manual_check": "Request a sales quote or ask a recent buyer."
         }
       ],
       "retry_requests": []
     }
     ```
