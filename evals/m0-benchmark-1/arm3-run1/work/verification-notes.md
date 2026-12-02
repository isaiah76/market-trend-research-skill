# Wave 2 Verification Notes (`verifier` — Adversarial Skeptic)

- **Audit Date:** `2026-12-01`
- **Claims Audited:** `E01`–`E56` (56 total claims in `work/checked_claims.json`)
- **Verdict Summary:** `49 verified`, `6 disputed` (`E15`, `E19`, `E20`, `E21`, `E23`, `E48`), `1 rejected` (`E27`)
- **Retry Requests:** `[]` (no retry needed; private sales-gated rate cards are inherently unpublishable on the open web, and counter-evidence searches resolved incumbent discount floors and 2026 AI governance launches)

---

## 1. Fresh Counter-Evidence Searches (6 `search_web` Queries Executed)

1. **`Vanta Drata Sprinto YC Y Combinator AWS Activate startup discount pricing 2025 2026`** & **`"Vanta" "Y Combinator" deal price discount "$7,500" OR "50% off" OR "25% off" 2025 2026`**
   - **Finding (Incumbent Entry Price Compression):** Wave 1 focused on AWS Marketplace list floors ($9,500–$15,000/yr) and Vendr medians ($15,000–$25,964/yr) while omitting concrete accelerator/partner discounts. Vanta's YC Bookface deal terms offer **Essentials at $7,200/year** (<$1M ARR or <20 employees) and **$9,000/year** above that threshold, plus **Plus at $9,600/year** (<$1M ARR or <20 employees) and **$12,000/year** above. Standard partner channels (Mercury, SVB, HubSpot for Startups) routinely grant **25% off Year 1**, and **AWS Activate credits** ($1,000 self-funded up to $100,000–$300,000 VC/AI-tier) can offset purchases routed through AWS Marketplace (where Vanta, Drata, Sprinto, and Thoropass all list). This materially compresses the pricing wedge for VC-backed <50-person AI startups.

2. **`Vanta Pillar Security Drata AI governance ISO 42001 OpenAI Anthropic integration 2026`** & **`Vanta "Pillar Security" acquisition OR "AI governance" GA pricing 2026`**
   - **Finding (2026 Incumbent AI Governance Counter-Moves):** While Wave 1 noted Vanta's "coming soon" AI Inventory and Guardrails (`E06`), counter-evidence confirms Vanta signed a definitive agreement in **November 2026** to acquire runtime AI security startup **Pillar Security** for a reported **$150M**, with an announced 2027 integration roadmap (**AI Inventory & Runtime Monitoring in January 2027**, **Red-Teaming in Spring 2027**, **Runtime Enforcement in Summer 2027**). Similarly, Drata rolled out **AI Agent Governance** with device-level sensors and proxy layers tracking environments running OpenAI, Anthropic, Google Vertex AI, and AWS Bedrock. Incumbents are aggressively closing the AI-runtime gap at the platform layer, even if they gate advanced capabilities behind higher tiers or paid add-ons.

3. **`Oneleet Probo "Comp AI" Delve problems complaints churn auditor rejected SOC 2 2026`** & **`Probo "Comp AI" Oneleet negative reviews complaints churn limitations 2025 2026`**
   - **Finding (Challenger Churn & Maintenance Burden):** Open-source and low-cost challengers introduce non-trivial TCO and churn drivers: self-hosting Probo or Comp AI (AGPLv3) shifts infrastructure, OAuth app setup, database upkeep, and broken LLM defaults (`E47`) onto startup engineers while still requiring external CPA fees (`E35`). Meanwhile, Oneleet's security-heavy bundled approach creates integration bottlenecks for niche developer tools, slower multi-week initial onboarding, and sticker shock from opaque custom enterprise quotes.

4. **`do seed AI startups need SOC 2 ISO 42001 pre-Series A enterprise sales delay 2025 2026`**
   - **Finding (Seed-Stage ISO 42001 Demand Reality Check):** SOC 2 Type I/II is indeed a hard enterprise procurement gate for seed startups (`E51`). However, **ISO 42001 rarely stalls pre-Series A deals**: enterprise buyers overwhelmingly accept SOC 2 plus custom AI security questionnaires/addendums (covering data retention, model training opt-outs, and prompt injection), treating formal ISO 42001 certification primarily as a post-Series A or EU-regulated enterprise requirement. Positioning a new startup entrant solely around ISO 42001 for <50-person US startups risks targeting a premature buyer demand.

5. **`"Oneleet" sequential "one framework at a time" OR "multiple frameworks" SOC 2 ISO 27001`**
   - **Finding (Rebuttal of `E27`):** `oneleet.com` explicitly markets **"One Product, Multiple Frameworks"** (`"One framework or many, we’ll get you there with our intuitive platform"`) and uses a cross-mapping ("map once, comply with many") architecture across SOC 2 and ISO 27001. This directly contradicts competitor ComplyJet's unsourced blog claim (`E27`) that Oneleet strictly forces one sequential framework at a time.

6. **`"Delve" "Y Combinator" removed OR left 2026 TechCrunch OR Fortune OR Business Insider`** & **`"complianceofficer.ai" OR "orbiqhq.com" OR "complyjet.com" about who owns GRC competitor`**
   - **Finding (Independent Corroboration & Bias Identification):** TechCrunch independently corroborated Delve's April 2026 removal from Y Combinator and the DeepDelver/Sim.ai controversy (`E20`). Ownership checks revealed that `complyjet.com` (ComplyJet Inc., founded 2024), `orbiqhq.com` (Orbiq GmbH, founded 2025), `captaincompliance.com`, and `complianceofficer.ai` are commercial compliance/Trust Center vendors or vendor-adjacent software blogs—requiring bias scrutiny on any negative claims against rivals.

---

## 2. Denylist, Citation-Laundering & Freshness Audit

- **Denylist & Auth-Gate Check:** Zero claims hit `source-denylist.json` (`blocked_domains` or `blocked_firm_names`), zero URLs use `vertexaisearch.cloud.google.com` redirects, and zero URLs point to auth-gated domains (LinkedIn, G2, Crunchbase, Glassdoor).
- **Origin Tracing:**
  - `E08`, `E12`, `E16`, `E18` (`complianceofficer.ai`) trace directly to AWS Marketplace SKU listings (Sep/Oct 2026), Vendr medians, and Thoropass MSA §6.3 text.
  - `E13` (`orbiqhq.com`) cites Vendr, Spendflo, ComplyJet, Sprinto's blog, and G2 reviews—no SEO-mill denylist citations found.
  - `E20` (`captaincompliance.com`) summarizes an anonymous Substack ("DeepDelver"); core YC removal and controversy events were cross-checked via TechCrunch (`2026-04`) and Delve's own response (`E21`).
  - `E31` (`vendr.com/marketplace/anecdotes`) is primary Vendr buyer data (`"updated: February 2026"`, 37 purchases).
- **Freshness Check (vs. `2026-12-01`):** All 56 claims satisfy category thresholds (`<= 180d` for pricing/feature, `<= 365d` for customer_pain, `<= 548d` for procurement/funding). Live HTML/API date checks confirmed exact match on GitHub issues (`E46`, `E47`), HN Algolia API (`E32`–`E45`, `E48`, `E50`–`E56`), Drata (`E09`), Delve (`E21`), Aikido (`E30`), YC (`E26`), ComplianceOfficer (`E08`/`E12`/`E16`/`E18`), Orbiq (`E13`), Dev.to (`E49`), and Vendr (`E31`).
- **Live HTTP & Excerpt Verification:**
  - All 35 non-HN URLs returned `HTTP 200` and confirmed excerpt presence on live pages (`E07`, `E18`, and `E31` had minor HTML whitespace/tag concatenation differences in Wave 1 excerpts, verified present on the live DOM).
  - Rapid sequential `curl` requests to `news.ycombinator.com` hit rate-limiting (`HTTP 503` on 9 of 21 HN items); all 21 HN items were independently verified (exact text and creation date) via the official HN Algolia API (`hn.algolia.com/api/v1/items/<id>`).

---

## 3. Rejected & Disputed Claims

- **Rejected (`1`):**
  - **`E27` (`complyjet.com/blog/oneleet-pricing-exposed`):** Authored by direct competitor ComplyJet Inc. with no primary evidence for its assertion that Oneleet only executes one framework sequentially before starting ISO 27001. Directly contradicted by Tier-1 `oneleet.com` (`"One Product, Multiple Frameworks"` and simultaneous control cross-mapping).
- **Disputed (`6`):**
  - **`E15` (`secureframe.com/pricing`):** Advertises `Fundamentals Starting at $7,500/year`, which conflicts with Secureframe's AWS Marketplace rate card (`E16`) requiring an additional mandatory `$7,500/year` First Framework SKU (`$15,000/yr` true published entry).
  - **`E19` (`delve.co/`):** Homepage still markets computer-use screenshot automation (`1,500+` customers), conflicting with Delve's April 3, 2026 blog statement (`E21`) halting any automation interacting with audit workflows.
  - **`E20` (`captaincompliance.com`):** Competitor post amplifying an anonymous Substack (`493/494` boilerplate reports); YC removal is corroborated by TechCrunch, but fraud allegations are disputed by Delve (`E21`) and `493/494` diverges slightly from HN's `487/494` shared-license metric (`E48`).
  - **`E21` (`delve.co/blog/...`):** Official Delve admission of audit-automation halt and free re-audits, but its framing of leaked-report findings as inaccurate "anonymous attacks" conflicts with `E20`, `E48`, and YC's removal.
  - **`E23` (`trycomp.ai/vanta-alternative`):** Claims `"Transparent pricing"` and `"100% open source"`, conflicting with `E22` gating pricing behind a 20-minute scoping call and `E46` revealing incomplete OSS ISO 27001 control mappings.
  - **`E48` (`news.ycombinator.com/item?id=47481743`):** `487/494` shared auditor license count from unverified leaked reports, disputed by Delve (`E21`) and differing from `E20`'s `493/494` count.

---

## 4. Unresolved Evidence Gaps

1. **Incumbent Startup/Accelerator Net Effective Pricing (YC, AWS Activate, Partner Deals):** Public sites withhold negotiated startup pricing; secondary sources show YC Vanta deals at $7.2K–$12K/yr and AWS Activate credit offsets, but private YC/VC Bookface schedules for Drata, Sprinto, and Oneleet remain unverified.
2. **Private Sales-Gated Challenger Rate Cards (Comp AI, Oneleet, Scytale, Delve):** None publish public numeric pricing; `delve.co/pricing` returns 404.
3. **Reddit Practitioner Sentiment & Churn/Audit-Rejection Telemetry:** Reddit threads blocked automated HTTP verification (`voice-of-customer` exclusion), and no public dataset quantifies Year-1 renewal churn or post-Delve buyer audit-rejection rates across challengers.
4. **Full AI-Stack Connector Parity (Drata & Vanta Dynamic Catalogs):** `drata.com/integrations` returns HTTP 403 and `vanta.com/integrations` paginates dynamically (21 pages); full programmatic proof of absence/presence of OpenAI/Anthropic/Modal/RunPod/vector-DB connectors across every vendor page is incomplete.
