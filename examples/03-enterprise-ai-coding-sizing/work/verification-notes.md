# Wave 2 Adversarial Verification Audit Notes

- **Run ID:** `03-enterprise-ai-coding-sizing`
- **Audit Date:** `2026-12-02`
- **Scope:** Full audit of `E01`–`E86` in `work/checked_claims.json` plus Wave 1 notes (`competitors.md`, `customer-voice.md`, `market-data.md`) against `roles/verifier.md`, `assets/source-denylist.json`, and `assets/evidence-schema.json`.
- **Recency Floor Check:** `summary.recency_warning = false` (`65` current <=30d, `13` recent 31–90d, `3` historical >90d, `5` undated; `0` denylist hits, `0` laundered hits).

---

## 1. Fresh Counter-Evidence Searches & Origin Tracing

1. **Lower Adoption Estimates & Enterprise Shelfware / Utilization Skepticism**
   - *Query:* `"enterprise" AI coding assistant "shelfware" OR "utilization" OR "adoption" lower estimate 2026`
   - *Findings:* Counter-evidence from MIT Initiative on the Digital Economy, LinearB engineering benchmarks, and IT asset management frameworks (Kellton/Rize) highlights a sharp **"shallow adoption" and shelfware gap**. Enterprises routinely provision blanket licenses before confirming daily active usage, creating unused license waste, while LinearB benchmarks show AI-assisted PRs encounter longer review queues and lower unassisted 30-day merge rates—causing active developer utilization to plateau below headline survey adoption rates. This reinforces the ROI/adoption lag in `E73` and directly challenges optimistic top-down adoption projections (`E86`).

2. **Enterprise Volume Discounts & Custom Contract Structure**
   - *Query:* `"enterprise volume discount" "GitHub Copilot" OR "Cursor" OR "Claude Enterprise" seat pricing 2026`
   - *Findings:* Standardized self-serve volume discount tables have largely been replaced across Copilot, Cursor/Grok Build, and Claude Enterprise by hybrid **base seat + pooled/pre-committed usage credit** structures. List seat fees ($19/$39 Copilot, $20 Claude Enterprise) act as floors while actual large-enterprise negotiations center on pre-committed token blocks or AWS Marketplace consumption frameworks—leaving true large-account net effective pricing opaque without direct MSA quotes.

3. **EU AI Act Procurement Exemptions & Article 50 Reality Check**
   - *Query:* `"EU AI Act" "coding" OR "software development" exemption OR "Article 50" 2026 enterprise procurement`
   - *Findings:* There is **no blanket coding/software-development carve-out** from the EU AI Act, confirming `E77`'s compliance significance. However, a crucial counter-nuance applies: **Article 50(2) exempts source code** and standard editing/formatting assistance from synthetic-content watermarking duties, and Article 2(12)/53(2) offer partial relief for free/open-source model providers (which collapses if deployed in Annex III high-risk systems). Nonetheless, Article 50(1) human-interaction disclosure, supply-chain GPAI warranties, and extraterritorial scope still drive EU procurement due diligence.

4. **Origin Tracing of Market-Size & Scale Claims (`E76`, `E84`, `E85`, `E86`)**
   - *Queries:* `"Cursor" "4 billion" OR "$4B" "2.6 billion" "608 million" SpaceX Dealroom OR SecondTalent origin 2026` and `"GitHub Copilot" "50 million" "4.7 million" "140,000" Microsoft earnings 2026`
   - *Findings:*
     - **`E76` (SecondTalent Copilot stats):** Traced back to **Microsoft FY26 Q2 (Jan 28, 2026: 4.7M paid), Q3 (Apr 29, 2026: ~140,000 orgs), and Q4 (Jul 29, 2026: 50M total users)** earnings disclosures—legitimate primary corporate disclosures, not SEO-mill laundering. Caveat: all figures are global across all segments (50M includes Free/Student tiers).
     - **`E84` (Dealroom June 2026 Cursor ARR):** Traced to Dealroom News (Tier-2 intelligence platform) and corroborated by Forbes/AI Magazine reporting of >$4B total / ~$2.6B B2B ARR prior to SpaceX's Aug 2026 acquisition. Caveat: internal ratio discrepancy (75% of $4B = $3.0B vs ~$2.6B stated) and global pre-acquisition scope.
     - **`E85` (SecondTalent Cursor/SpaceX Q3 revenue):** Traced to SpaceX Q3 2026 financial reporting ($608M Cursor revenue from Aug 14 close to Sep 30, 2026, following $60B all-stock acquisition). Legitimate financial disclosure, not SEO-mill estimate; global all-segment scope.
     - **`E86` (GitHub/Gartner 2026 Magic Quadrant):** Vendor-hosted snippet of a paywalled Gartner report predicting >70% reliance by 2028; marked `disputed` due to historical date (`2026-05-22`), paywalled primary report, and divergence from 2026 empirical enterprise adoption/ROI lag (`E67`, `E71`, `E73`).

5. **Labor Census Disaggregation & Broken-Link / Not-Found Audits (`E29`, `E30`, `E41`, `E56`, `E62`, `E63`)**
   - *Queries:* `"viberank.app" "how-much-does-claude-code-cost" OR "1,612" "1,358" ccusage`, `site:docs.tabnine.com OR "Tabnine" "North Virginia" "Council Bluffs" OR "Private Installation" security 2026`, and `Eurostat "ICT specialists" "software developers" share 35% OR 40% OR 45% OR BLS "15-1252" enterprise share 2026`
   - *Findings:*
     - `E29` & `E30` (`docs.tabnine.com/main/welcome/readme/...`) returned **HTTP 404** and `excerpt_match: "not_found"`—strictly **rejected**, even though fresh search confirmed Tabnine's Kubernetes Private Installation and US AWS/GCP/Heroku datacenters exist on updated `tabnine.com` docs.
     - `E41` (`viberank.app`, HTTP 200 `excerpt_match: "not_found"`)—strictly **rejected**. Fresh search confirmed Viberank's right-skewed `ccusage` distribution (p10 $185/mo to p99 $49,083/mo, median ~$1,612/mo), which also carries heavy self-selection bias toward CLI power users.
     - `E56` (HN `#50702138`, HTTP 200 `excerpt_match: "not_found"`)—strictly **rejected** because comment `50707286` was not present in the fetched HTML.
     - `E62`/`E63`: BLS confirms ~1.7M–1.9M US Software Developers (SOC 15-1252) concentrated in Software Publishers (~25–26%) and Computer Systems Design (~21–22%); Eurostat confirms 10.45M EU ICT specialists (5.0% of EU employment), with ~78% of large EU enterprises employing internal ICT specialists (exact ISCO-08 251 developer subset requires Eurostat microdata).

---

## 2. Summary of Verdicts (`E01`–`E86`)

- **Total Claims Audited:** `86`
- **Verified:** `80` (`E01`–`E28`, `E31`–`E40`, `E42`–`E55`, `E57`–`E78`, `E80`–`E85`) — includes `E63` and `E84` verified with `"Historical background only (YYYY-MM)"` (and `E13` noting June 2026 rebrand corroborated by live Dec 2026 redirect).
- **Disputed:** `2`
  - `E79`: Undated official GitHub model-hosting doc citing a time-bound Claude Fable 5.x ZDR exemption *"through the end of 2026"* without a dated changelog confirming Dec 2026 EFS status.
  - `E86`: Historical (`2026-05-22`) vendor-hosted Gartner >70% 2028 forecast snippet with paywalled underlying report, conflicting with 2026 empirical large-enterprise adoption/ROI lag (`E67`, `E71`, `E73`) and enterprise shelfware counter-evidence.
- **Rejected:** `4`
  - `E29`: Dead link (`HTTP 404`) + `excerpt_match: "not_found"`.
  - `E30`: Dead link (`HTTP 404`) + `excerpt_match: "not_found"` + `undated`.
  - `E41`: `excerpt_match: "not_found"` on HTTP 200 page (plus heavy `ccusage` power-user selection bias).
  - `E56`: `excerpt_match: "not_found"` on HTTP 200 HN thread page.
- **Retry Requests:** `[]` (not required; core pricing, adoption, regulatory, and sizing inputs remain well-supported without the 4 rejected claims).
