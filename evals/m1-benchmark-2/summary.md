# M1 Live Benchmark #2: SOC 2 / ISO 27001 for <50-Person AI Startups

> **Question:** Same as [Benchmark #1](../m0-benchmark-1/summary.md): *"Is there an underserved B2B niche for automated SOC 2 / ISO 27001 evidence collection for <50-person AI startups, or have Vanta/Drata/Sprinto already locked it up?"*
> **Run date:** 2026-12-02 · **Mode:** `deep`, `auto` · **Roles:** `competitor-pricing`, `voice-of-customer`, `market-sizing` (added versus Benchmark #1), `verifier`, plus one targeted retry loop.
> **Purpose:** One live end-to-end run to test the source-quality changes: the Hacker News API fallback, the competitor-authored pricing rule, the YC, cloud-marketplace, Wayback, SEC Form D and official-statistics sources, rate-limit handling, and stable claim IDs on re-ingest.

This folder is a snapshot of the run exactly as produced, using the scripts as they were at the time. Fixes made after the run (see the end of this file) were not applied to these artifacts.

---

## 1. Outcome

- **Gate:** `verify_report.py` returned `STATUS: PASS` on the first compile ([verify_report.log](./verify_report.log)). 77 unique citations (62 verified, 15 disputed, with disputed citations confined to Section 6 or paired with a verified ID). The draft body is about 2,800 words.
- **Decision call in [report.md](./report.md):** Conditional Go on a narrow wedge: auditor-ready change-management evidence for AI-agent-written and AI-reviewed code, at a transparent all-in price. It is not a general "cheaper Vanta" play.
- **Sizing ([sizing.json](./sizing.json)):** base TAM $1.03B, SAM $205.3M, SOM $6.2M. Both share inputs are assumptions.

## 2. Comparison with Benchmark #1 multi-agent runs

| Metric | This run | arm3-run1 | arm3-run2 |
|---|---:|---:|---:|
| Claims in `evidence.json` | 83 | 56 | 58 |
| Verified / disputed / rejected | 68 / 15 / 0 | 49 / 6 / 1 | 41 / 17 / 0 |
| `blog` sources | 1 | 2 | 15 (complyjet.com ×7) |
| Vendor-published AWS Marketplace listings | 14 | 0 | 0 |
| Wayback snapshots | 7 | 0 | 0 |
| ycombinator.com pages (excluding Hacker News) | 6 | 1 | 2 |
| Official statistics (Census, Eurostat) | 6 | 0 | 0 |
| Hacker News | 26 | 22 | 20 |
| Live excerpt check | 75 matched / 8 unconfirmed / 0 not found | not run at the time | not run at the time |
| Passes the current gate | Yes | No | No |

The Benchmark #1 rows are counts from their committed `evidence.json` files. Neither those runs nor this one has had a human spot-check of live sources, and this run was not blind-judged.

## 3. What the new rules did

- **Competitor-authored pricing:** every vendor price came from a listing the vendor itself published on AWS Marketplace, so no competitor blog was needed for pricing. The verifier flagged two challenger launch posts (E42, E43) as competitor-authored and marked them disputed.
- **Wayback:** snapshots replaced pages that blocked automated fetches (Sprinto, Vendr). Each snapshot was dated by its capture time, so archived Vendr data from mid-2026 was correctly marked `historical`.
- **Hacker News:** all 26 threads were read through the keyless Algolia API, and all 26 excerpts matched.
- **Rate limits:** no `429` or `503` responses occurred. Reddit returned `403` and was recorded as a gap, not routed around.
- **SEC Form D:** found nothing usable. EDGAR search returned only investor-vehicle (SPV) filings, not the startups' own.
- **Verifier counter-evidence:** the verifier found that Drata already ships AI-agent governance for Anthropic (Limited Availability) and that Vanta has early access. This overturned Wave 1's "no incumbent ships runtime agent evidence" finding and led to the retry.
- **Targeted retry and stable IDs:** the retry re-cited 6 sizing claims and added 2 incumbent AI-governance claims. On re-ingest, 77 claims kept their IDs, the 4 re-cited Census rows received new IDs (E84 to E87), and the removed IDs (E68 to E71) were not reused. [work/checked_claims.pre_retry.json](./work/checked_claims.pre_retry.json) is the ledger before the retry, kept for comparison. The orchestrator made the retry edits, and the verifier re-judged them.

## 4. Problems found, and follow-up fixes (not applied to this snapshot)

| Problem in this run | Effect here | Fix |
|---|---|---|
| The sizing prompt told agents to cite the Census table page for rows copied from a download | 4 Census claims came back `not_found` and had to be re-cited in the retry | `fix: treat binary downloads as unconfirmed` and `docs: cite Census data files directly in sizing prompt` |
| `sizing_math.py` allowed one `source_ref` per input | The population (US + EU counts) cites only E72, not E84 to E87 | `feat: allow multiple source refs per sizing input`; re-running with `["E72", "E84", "E85", "E86", "E87"]` gives identical numbers and records all five |
| Dated official announcements were dated by `accessed_date` | E26, E82 and E83 (vendor launches from July and August 2026) show as `current`; the fixed script marks them `historical`, and the report cites them without a `[Historical]` tag | `fix: date official announcements by published date` |
| Very large text files are cut off at 512KB | The 7MB Census file stays `unconfirmed`; the verifier checked it by hand | `fix: read plain-text data files past the page cap`; a live re-check now matches all four Census rows (E84 to E87) |
| Rule gap: the agent reached EDGAR through the harness fetch tool after a direct `403` | No User-Agent was spoofed and nothing was cited | `docs: allow one built-in fetch retry after a 403`; this is now explicitly allowed once, with no header changes |

## 5. Cost

The four subagents (3 Wave 1 roles and the verifier, including its retry refresh) used roughly 660k tokens. The orchestrator's synthesis is not included.
