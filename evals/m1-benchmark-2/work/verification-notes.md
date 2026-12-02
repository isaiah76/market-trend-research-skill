# Verification Notes (Wave 2 `verifier`)

- Run: `2026-12-02-soc2-ai-startups`. Mode: `deep`. Audit date: 2026-12-02.
- Input: `work/checked_claims.json` (81 claims after live `check_citations.py`), three Wave 1 notes, `sizing_inputs.json`.
- Result: **60 verified, 15 disputed, 6 rejected**. `merge_evidence.py --base ... --verdicts ...` exits 0.
- Scope of the gates: these checks cover source traceability, excerpt presence and arithmetic consistency. They are not ground truth.
- Fetching was sequential. No 429/503 responses occurred, and no 403 was routed around.

## Counter-evidence searches (4)

1. **Incumbent counter-moves (startup programs).** Query: "Vanta startup program free tier discount 2026 Drata Sprinto new startup pricing".
   - `vanta.com/startups` (fetched): "Startup-specific pricing is available; request a demo". It shows no figures and offers a 5-7 day free trial.
   - A third-party tracker says the older Vanta startup program has ended. It was not cited, because it is unverified.
   - Net: incumbents keep startup pricing quote-gated. The only public startup prices are YC-only (E06).
2. **Hidden downsides / renewal traps.** Query: "Vanta Drata renewal price increase startup complaint switched compliance platform 2026".
   - Every quantified renewal-hike claim came from a competitor-authored source:
     - Drata "customer wins" pages about Vanta
     - Cyber Sierra and ComplyJet pages about Drata
     - SSOJet
   - None are usable. The only first-hand renewal evidence is still E56 (2026-03, historical), so it stays `disputed`.
3. **Lower or alternative market-size and adoption evidence.** Query: "number of SOC 2 reports issued per year estimate companies with SOC 2 attestation count".
   - No independent count of SOC 2 reports exists. Only firm-level figures are available: EY issues more than 3,000 SOC reports per year, and KPMG reported a 23% rise in SOC 2 reports in 2023.
   - Journal of Accountancy (2026-02) warns that high-volume "fast and easy" SOC 2 mills threaten credibility.
   - Net: `sam_share` (0.10/0.20/0.35) stays a pure assumption. Logged as an evidence gap.
4. **Incumbents closing the AI-native gap.** Query: "Drata OR Vanta OR Secureframe AI agent governance launch November 2026 OpenAI Anthropic Bedrock integration evidence".
   - **Material new counter-evidence:** Drata AI Governance has been in **Limited Availability since 2026-08-04** for "qualified enterprises running agents on Anthropic". The release says "The full lifecycle ships end-to-end for Anthropic today". OpenAI, Vertex AI and Bedrock are "in active development" (official drata.com release, fetched).
   - Vanta opened AI Governance **early access on 2026-07-30** (official blog, fetched).
   - Wave 1 said "runtime AI-agent evidence is not shipped" and "Drata changelog items are routine". Both statements are too strong. Drata ships agent governance for Anthropic today, but enterprise-gated. OpenAI and Bedrock evidence remain unshipped at all three incumbents.
   - No claim covers this, so it is filed as `retry_requests[1]` and as an evidence gap.

## Direct re-checks performed by the verifier

| Claim | Check | Outcome |
|---|---|---|
| E68-E71 | Downloaded `us_state_naics_detailedsizes_2022.txt` from www2.census.gov and recomputed FIRM band sums | All 12 figures match exactly. Still rejected: `not_found` against the cited HTML page |
| E78 | Re-fetched Vanta ARR post | Both sentences present, dated 2026-04-29. The excerpt stitches non-adjacent sentences |
| E80 | Re-fetched Census BTOS story | Both sentences present in different paragraphs |
| E73 | AWS Vanta listing | All prices incl. FTR $7,500 present |
| E19, E20 | Sprinto Wayback 20261104 | Text present. `unconfirmed` was a matcher artefact |
| E35 | trycomp.ai/pricing (308 to www) | FAQ text present |
| E01, E02 | vanta.com/pricing | No $ figures. Auditor network / BYO auditor confirmed |
| E21, E24, E25 | AWS Sprinto/Secureframe listings | Confirmed |
| E06, E41 | YC Vanta / Agency pages | "first-year" and the Auditsuisse disclaimer confirmed |

## Rejected claims (6)

- **E68, E69, E70, E71 (Census SUSB).** Rejected because `excerpt_match == not_found`: the cited URL is the HTML index page, while the excerpts come from the linked `.txt`.
  - The figures themselves are correct (verifier-confirmed).
  - Fix: re-cite with the direct file URL (`retry_requests[0]`).
- **E78 (Vanta $300M ARR / 16,000 customers).** Rejected because `not_found` (stitched excerpt). The content is confirmed on the page.
  - `sizing_math.py` will refuse it as a top-down `source_ref` until it is re-cited.
- **E80 (Census BTOS AI use).** Rejected because `not_found` (cross-paragraph excerpt). The content is confirmed.

Impact: the population `source_ref` (`claims_sizing:4`, E72 Eurostat) is verified. However, the US components of all three population scenarios rest on E68-E71, so the report must not cite US firm counts until the retry re-cites them.

## Origin tracing / laundering

- No claim cites a denylisted firm or domain. `denylist_hits = 0` and `laundered_hits = 0`.
- Vendr (E16-E18) publishes its own transaction data. It is not a compliance vendor and not a report mill.
- TechCrunch (E36) is funding news, not a market-size statistic.
- No market-size claim uses a `blog` or `community` source.

## Competitor-authored flags

- **E42 (Keen launch post)** and **E43 ($799 "before Vanta" challenger launch)** are both vendors in this market characterising Drata/Vanta cost. Marked `disputed` with "Competitor-authored".
- The evidence gap points to the vendors' pricing pages and buyer data.

## Recency

- `summary.recency_warning = false` (45 current, 7 recent).
- Historical claims fall into three groups:
  - Verified only as "Historical background only": E09, E23, E33, E34, E79.
  - Verified because fresher claims corroborate the theme: E58-E61.
  - Disputed: time-sensitive pricing from archived Vendr pages (E16-E18), the undated Mercury perk (E15), the undated Probo adoption claim (E40), and historical HN sentiment without fresher corroboration (E56, E57, E62-E67).

## Conflicts logged

- Whether SOC 2 requires human review of every change (E50 vs E51, with E48/E49).
- Whether in-process status is enough to unlock deals (E65/E66 vs E55).
- Whether the Vanta Trust Center is a bundled feature or a $6k module (E02 vs E05).
- List vs transaction vs YC price (E03/E13 vs E16/E17 vs E06). This implies the sizing base ARPU of $14,000 (list) may overstate realised first-year spend.

## Retry requests (deep mode, 2 of 2 used)

1. `market-sizing`: re-cite E68-E71 with the direct Census `.txt` URL, and re-cite E78 and E80 with contiguous excerpts.
2. `competitor-pricing`: add official claims for Drata AI Governance (LA, Anthropic-only, 2026-08-04) and Vanta AI Governance early access (2026-07-30).

## Retry refresh (2026-12-02, deep-mode retry used; `retry_requests: []`)

- The ledger now has 83 claims, with `not_found` = 0. Final verdicts: **68 verified, 15 disputed, 0 rejected**. `merge_evidence.py` exits 0.
- **E68-E71 were removed.** They were re-cited as **E84-E87**, pointing to the direct SUSB `.txt` URL.
  - Their status is `unconfirmed` only because of the 512KB fetch cap.
  - The verifier checked the full downloaded file: each excerpt appears verbatim and all band sums match.
  - Verdict: verified, as "Historical background only (2022 data year)".
- **E78 (Vanta ARR)** now matches with a marked-ellipsis excerpt. Verified (medium), as historical background (2026-04); top-down comparable only.
- **E80 (BTOS)** now matches. Verified (medium) as a dated 2026-05 sensitivity input, not as current adoption.
- **E82 (Drata AI Governance, LA, 2026-08-04)** and **E83 (Vanta AI Governance early access, 2026-07-30)**: both verified (high).
- **Effect on Wave 1's AI-gap finding:** Wave 1 said incumbents do not ship runtime AI-agent evidence. That is now **false as stated**.
  - Drata ships end-to-end agent evidence for **Anthropic** agents today, but only to qualified enterprises in Limited Availability.
  - Vanta has early access, with paid GA from January (E11).
- **What survives of the gap:**
  1. OpenAI, Vertex AI and Bedrock agent evidence is still in development at Drata, and has no named integrations at Vanta.
  2. Neither vendor publishes price or <50-person eligibility.
  3. No incumbent has shipped change-management evidence for agentic SDLC (E48-E51).
- **Net:** the wedge window is narrowing and is time-limited, not open-ended. The report should frame it as "multi-provider plus small-team access, before incumbents reach GA", not as "unaddressed".
- The evidence gap formerly titled "Incumbent AI-agent governance already shipping" is now about price and small-company eligibility (E82/E83). The conflicts did not reference any removed IDs.
