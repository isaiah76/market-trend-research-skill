# Verification Notes (`verifier` — Wave 2 Adversarial Skeptic)

- **Audit Date:** `2026-12-01`
- **Scope Audited:** All 58 claims (`E01`–`E58`) in `work/checked_claims.json`, plus narrative syntheses `work/competitors.md` and `work/customer-voice.md`.

---

## 1. Automated Citation, Denylist & Freshness Audit Summary

An in-memory Python audit checked all 58 claims against `assets/source-denylist.json` (`2026-12-01` reference date) and live HTTP endpoints:

- **Denylist & SEO-Mill Laundering (`denylist_hit` / `laundered_source_hit`):** **0 hits.** None of the 25 blocked SEO report mills (`grandviewresearch.com`, `mordorintelligence.com`, `marketsandmarkets.com`, etc.) appeared in URLs, domains, titles, claims, or excerpts.
- **Grounding Redirects:** **0 hits** in `checked_claims.json` (all stored URLs are resolved direct links).
- **Live HTTP & Excerpt Verification:**
  - **Direct HTTP 200 & Verbatim Excerpt Match (38/58):** `E01`–`E34` and `E55`–`E58` all returned HTTP 200 with the quoted excerpt verified on the live page.
  - **HN HTTP 419 Web Block -> Verified via Official HN Firebase API (20/58):** `E35`–`E54` returned HTTP 419 when fetched via `news.ycombinator.com` in `urllib`, and were independently verified verbatim (with exact matching UTC publication dates and author handles) via the official public HN Firebase API (`hacker-news.firebaseio.com/v0/item/<id>.json`).
  - **Anti-Bot Blocks Preventing Primary Verification:** `drata.com`, `sprinto.com`, `vendr.com/marketplace/*`, and `reddit.com` all returned HTTP 403.
- **Freshness Audit (as of `2026-12-01`):**
  - **6 Stale Pricing Claims (>180 days):** `E09` (`2026-04-26`, 219d), `E10` (`2026-04-26`, 219d), `E11` (`2026-05-21`, 194d), `E14` (`2026-04-30`, 215d), `E24` (`2026-05-21`, 194d), `E27` (`2026-04-30`, 215d). All six marked **`disputed`**.
  - **3 Undated Official Claims (`published_date: null` where category requires `published_date`):** `E03` (`adoption`, marked **`disputed`**), plus `E18` and `E25` (`procurement` evergreen corporate/product model descriptions on official sites accessed `2026-12-01`, kept **`verified`** with explicit undated caveat).
- **Verdict Breakdown (58 claims):**
  - **`verified`:** **41** (`E01`, `E02`, `E04`, `E05`, `E08`, `E15`, `E17`, `E18`, `E20`, `E23`, `E25`, `E26`, `E28`, `E29`, `E31`–`E38`, `E40`–`E58`)
  - **`disputed`:** **17** (`E03`, `E06`, `E07`, `E09`–`E14`, `E16`, `E19`, `E21`, `E22`, `E24`, `E27`, `E30`, `E39`)
  - **`rejected`:** **0**

---

## 2. Origin Tracing & Competitor-Blog Bias Audit

Wave 1 relied heavily on Tier-2 `blog` pricing teardowns for quote-gated incumbents and challengers. Ownership verification via `search_web` established that **all six primary pricing-blog domains are competing GRC/security vendors or certified partners**:

1. **`complyjet.com` (`E11`, `E12`, `E14`, `E24`, `E27`, `E30`):** Direct competing compliance startup (co-founded by Varun Jain & Upendra Varma Thogaru, StartX-backed) publishing pricing teardowns of Drata, Sprinto, Delve, Oneleet, and Comp AI. Four of these (`E11`, `E14`, `E24`, `E27`) are also **stale (>180 days)**, `E12` makes an unverified negative feature claim against 403-blocked `drata.com`, and `E30` self-reports contradictory unverified pricing bands for Comp AI. All 6 marked **`disputed`**.
2. **`secureleap.tech` (`E09`, `E10`):** Certified Drata partner & security consultancy (founded by Marcal Santos); both claims are **stale (219 days)** and marked **`disputed`**.
3. **`noru.tech` (`E06`, `E16`):** Competing AI-compliance startup (Stockholm-based, founded by Bip Thelin & Therese Ruth, a16z-backed). While its quoted Vendr medians ($20K for Vanta and Secureframe) were corroborated by `site:vendr.com` search, `vendr.com` returned HTTP 403 (leaving exact sample sizes and bounds unverified directly) and both medians materially diverge from startup entry floors (`E02`, `E15`). Both marked **`disputed`**.
4. **`underdefense.com` (`E07`):** Competing cybersecurity/compliance vendor (founded by Nazar Tymoshyk); specific Year-2 uplift percentages, headcount cliffs, and ~$17K add-on figures lack primary Vanta corroboration. Marked **`disputed`**.
5. **`orbiqhq.com` (`E13`):** Competing compliance/security vendor (founded by Emre Salmanoglu); Sprinto's $15K Vendr median was corroborated by search, but the $6K–$8K Starter range diverges from AWS Marketplace ($9.5K) and `sprinto.com` is HTTP 403-blocked. Marked **`disputed`**.
6. **`complianceofficer.ai` (`E19`):** Vendor-affiliated compliance blog (Compliance.ai / Archer); Thoropass AWS list ($14.5K) diverges sharply from Vendr median ($25,964 cited vs. $26,927 in search), and MSA renewal terms lack a primary MSA link. Marked **`disputed`**.
7. **Undisclosed Vendor Pitch in HN Community Evidence (`E39`, `E42`):** Author check via HN Firebase API showed `mlitwiniuk` (`E39`, `E42`) was pitching competing AI compliance tool **Humadroid** in `E39`. `E39` marked **`disputed`**; `E42` downgraded to `medium` confidence.
8. **Citation Precision & Numeric Discrepancy Checks:**
   - `E03`: `ycombinator.com/companies/vanta` states `16,000+` businesses, not `20,000+` as stated in Wave 1's claim text.
   - `E26`: MCP server and AI-stack connectors (Cursor, Databricks, Deepgram, Mem0, OpenRouter, n8n, Qdrant Cloud) live on `https://docs.oneleet.com`, not the cited `oneleet.com/frameworks/iso-42001` URL.
   - `E32`: Probo's `AI system registry` and ISO 42001 feature table live on `https://www.probo.com/pricing`, not the cited `probo.com/hub/probo-vs-vanta` URL.

---

## 3. Fresh Counter-Evidence Searches (Adversarial Checks)

Five targeted `search_web` queries were executed against the emerging "underserved AI-startup wedge" thesis (all grounding redirect URLs resolved via `curl -sIL` before citing):

### Counter-Check 1: Incumbent AI-Governance & Developer Workflow Counter-Moves (VantaCon Nov 2026)
- **Queries:**
  - `Vanta Drata Sprinto AI startup compliance pricing discount MCP server 2025 2026`
  - `"VantaCon 2026" OR "Vanta MCP" OR "Vanta" "AI Governance" 2026`
- **Key Counter-Evidence Found:**
  - At **VantaCon 2026 (Nov 12, 2026)**, Vanta launched **AI Governance by Vanta** built on its *Trust Graph*, explicitly targeting AI agent security: automated shadow-AI/agent discovery, vulnerability/behavior testing, guardrail enforcement, AI Impact Assessments (AIIA/FRIA), and **inventorying third-party MCP servers** for over-permissions ([Vanta AI Governance Overview](https://help.vanta.com/en/articles/18419413-ai-governance-product-overview), HTTP 200; [BusinessWire Nov 12, 2026](https://www.businesswire.com/news/home/20261112982613/en/Vanta-Expands-Trust-Platform-to-Govern-AI-Quantify-Risk-and-Scale-GRC-Expertise), HTTP 403 to curl).
  - Vanta also expanded its **remote MCP server + Claude Plugin** in 2026 ([New in Vanta April 2026](https://www.vanta.com/resources/new-in-vanta-april-2026), HTTP 200), allowing engineers in Claude Code and Cursor to inspect failing controls and open IaC remediation PRs directly from the editor—directly encroaching on the developer-native / AI-stack wedge.
  - *Skeptical Counterweight:* Live inspection of Vanta's Help Center overview (`help.vanta.com/en/articles/18419413`) shows current documented workflows still center on use-case registration and AIIA/FRIA questionnaires, and newly announced Trust Graph AI discovery features appear tied to higher plans or add-ons rather than Essentials.

### Counter-Check 2: Delve Postmortem & Challenger Downsides (Probo, Oneleet, ComplyJet)
- **Queries:**
  - `Delve compliance leak postmortem response 2026 OR Comp AI Probo Oneleet issues criticism`
  - `"Probo" compliance OR "Oneleet" OR "ComplyJet" downsides criticism "Vanta" comparison 2026`
- **Key Counter-Evidence Found:**
  - **Delve Scandal Corroboration:** Mainstream tech press confirmed the March 2026 "DeepDelver" whistleblower exposé and December 2025 leaked client-report spreadsheet, reporting that Delve called the claims misleading on its blog, paused demos, and saw investor/customer pullback ([TechCrunch 2026-03-22](https://techcrunch.com/2026/03/22/delve-accused-of-misleading-customers-with-fake-compliance/), HTTP 200; [Inc.](https://www.inc.com/ben-sherry/the-delve-scandal-a-y-combinator-darling-just-got-hit-with-a-bombshell-fraud-accusation/91320652), HTTP 403). This directly invalidates treating Delve's `delve.co` claims (`E21`, `E22`) at face value.
  - **Challenger Tradeoffs Against Incumbents:** Independent comparison reviews highlight significant challenger gaps vs. Vanta:
    - **Oneleet:** Much smaller native integration catalog (~20 core integrations vs. Vanta's 375+) and narrower framework support (lacking FedRAMP/niche frameworks) ([ComplianceRated Vanta vs Oneleet](https://compliancerated.com/comparisons/vanta-vs-oneleet/), HTTP 200).
    - **Probo & ComplyJet:** Smaller brand recognition with enterprise procurement teams ("Who did your SOC 2?"), potential scaling bottlenecks in Probo's human compliance-officer model, and lighter enterprise customization in budget tools.

### Counter-Check 3: Incumbent Market Lock-In & Enterprise Buyer Pushback
- **Query:** `"just use Vanta" OR "just buy Vanta" OR "Vanta vs" startup SOC 2 lock-in enterprise buyers reject`
- **Key Counter-Evidence Found:**
  - Enterprise Vendor Risk Management (VRM) teams increasingly scrutinize narrow audit scopes, generic policies, and post-Delve audit quality, and still send custom 200-question security reviews regardless of which automation tool a startup uses—meaning neither Vanta nor a cheaper challenger eliminates manual security due diligence.
  - At the same time, direct `site:vendr.com` search corroborated Wave 1's reported median annual contract values across all five incumbents (**Vanta $20K–$21K**, **Drata $24.9K–$25K**, **Secureframe $20K**, **Sprinto $15K**, **Thoropass $26.9K**), confirming that real-world incumbent TCO routinely exceeds advertised startup entry tiers once teams grow or add frameworks.

### Counter-Check 4: Competitor Blog Ownership Check
- **Query:** `noru.tech OR complyjet.com OR underdefense.com OR secureleap.tech OR complianceofficer.ai OR orbiqhq.com who owns compliance vendor`
- **Result:** Confirmed commercial vendor/partner conflicts of interest across all six Tier-2 pricing blogs (detailed in Section 2).

---

## 4. Unresolved Gaps & Decision Caveats

1. **Blocked Primary Vendor & Procurement Sites:** `drata.com`, `sprinto.com`, `vendr.com`, and `reddit.com` all returned HTTP 403. Non-promotional pricing tiers for Drata and Sprinto and exact Vendr sample distributions remain unverified from primary HTML.
2. **Opaque Challenger Quotes & Year-2 Renewal Schedules:** Oneleet, Delve, and Comp AI Cloud do not publish non-promotional list prices or Year-2 renewal caps; competitor-blog estimates (`E24`, `E27`, `E30`) are stale or conflicting.
3. **Zero Verified 2026 ISO 42001 / AI-Runtime Audit Case Studies:** While nearly every vendor markets ISO 42001 and several ship MCP servers, no verified `<50`-person practitioner reports exist in the public corpus proving automated evidence collection for LLM runtime guardrails, vector DB tenant isolation, or prompt/PII logging works cleanly without custom engineering scripts.
