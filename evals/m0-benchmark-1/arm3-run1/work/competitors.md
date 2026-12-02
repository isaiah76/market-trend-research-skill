# Competitor Pricing, Packaging & Product Teardown (`competitor-pricing`)

- **Run Date:** `2026-12-01`
- **Target Segment:** Seed-to-Series-A B2B SaaS & AI startups (<50 employees) seeking automated SOC 2 / ISO 27001 (and emerging ISO 42001) compliance.
- **Search Budget Used:** 10 / 10 `search_web` calls (`deep` mode), supplemented by direct HTTP fetches of primary vendor pricing, docs, startup, and framework pages.

---

## Executive Comparison Matrix

| Vendor | Category | Public Pricing? | Entry List / Observed Startup Cost (1–50 FTE) | Auditor Fee Bundled? | ISO 42001 / AI Governance | Key Trap / Differentiator for <50-Person AI Startups |
|---|---|---|---|---|---|---|
| **Vanta** | Incumbent | **No** ("Get a demo") | AWS list ~$14,000 (1–20 FTE, Essentials); Vendr median $21,000/yr (<50 FTE: $12K–$28K/yr) | **No** ($10K–$50K separate) | Yes (ISO 42001, NIST AI RMF, EU AI Act, MCP+CLI, Pillar AI Governance add-on) | Questionnaire Automation gated (`Add-on` on Essentials, 25/yr on Plus); AI Inventory & Guardrails separate paid solution; 5–10% renewal escalators & tier-band jumps |
| **Drata** | Incumbent | **No** on drata.com; AWS Marketplace list | AWS list $15,000 (Foundation, 1–50 FTE) or $10,000 (SOC 2 Jumpstart + $5K partner audit); Vendr median $24,869/yr | **No** (separate; Jumpstart offers $5K eligible partner audit) | Yes (ISO 42001, Drata MCP, AI Governance), **gated out of Foundation** | **Foundation (≤50 FTE) limits 1 pre-mapped framework to SOC 2, ISO 27001, Cyber Essentials, HIPAA, GDPR — ISO 42001 requires Advanced tier or add-on**; $7,500/extra framework at 100 FTE list |
| **Sprinto** | Incumbent | **No** on sprinto.com (403 CF); AWS Marketplace list | AWS list $7,500 platform + $2,000/framework ($9,500/yr total, ≤100 FTE); Vendr median $15,000/yr | **No** (17-firm network or BYOA) | Yes (ISO 42001, AI Systems Shadow AI module, Sprinto MCP) | Cheapest multi-framework scaling ($2,000/framework vs. Drata $7,500), but `AI Systems` is an on-demand gated module and 5–10% renewal escalators apply |
| **Secureframe** | Incumbent | **Partial** (`Fundamentals Starting at $7,500/yr` on web) | Web says $7,500/yr, but AWS Marketplace shows **$7,500 Platform + $7,500 First Framework = $15,000/yr**; Vendr median $20,000/yr | **No** ($10K–$30K+ separate) | Yes (ISO 42001, Comply AI) | "$7,500/yr" headline omits required $7,500 First Framework SKU; Fundamentals caps AI questionnaires at 100/yr, Trust Center requests at 15/yr, and custom tests at 1 |
| **Thoropass** | Incumbent (Software + CPA) | **No** on thoropass.com; AWS Marketplace list | AWS list $8,700 platform + $5,800 SOC 2 audit ($14,500/yr); Vendr median $25,964/yr | **Yes** (as second subscription via in-house CPA firm) | Yes (ISO 42001 via Thoropass Certification LLC, MCP server) | Only incumbent bundling licensed in-house CPA audit; **MSA §6.3 "7% renewal cap" is voided if Thoropass gives 30 days' notice of new pricing**; dual-role independence questions |
| **Delve** | AI-Native Challenger | **No** ("Book a Demo"; `/pricing` 404) | AWS Foundation ~$12,000/yr (1–20 FTE); reported startup deals ~$6K–$15K | Separate / coordinated | Yes (ISO 42001, EU AI Act, browser screenshot agents) | **Severe 2026 trust crisis ("DeepDelver" leak)**: accused of boilerplate SOC 2 reports & Apache 2.0 code theft; **exited Y Combinator (Apr 2026)**; offering free re-audits & halted audit workflow automation |
| **Comp AI** (`trycomp.ai`) | Open-Source / AI Challenger | **No** (20-min pricing call) | Custom quote (claims all-inclusive fixed fee; $34M Series A) | **Yes** (claims audit + pentest bundled) | Yes (ISO 42001, 580+ integrations, AGPLv3 open-source device/integration agents) | Markets heavily against Vanta's "$20–80K/yr" + separate audit/pentest fees, yet withholds its own numeric rate card behind a sales call |
| **Probo** (`probo.com`) | Open-Source / AI-Native | **Yes** (Open Source = Free; Cloud/DFY = Talk to us) | **$0** self-hosted (MIT license); Probo Cloud & Done-for-you custom quoted | Optional at-cost pass-through on DFY (no margin) | Yes (ISO 42001, AI system registry, **270+ MCP tools**, `prb` CLI) | True MIT open-source self-hostable alternative (`github.com/getprobo/probo`); unlimited users; built-in NDA e-signature; zero native automated cloud connectors in OSS without OAuth setup |
| **Oneleet** | Security-First Challenger (YC) | **No** ("Get Your Pricing Details") | Custom quote; third-party founder reports ~$12K–$20K Starter, $15K–$30K SOC 2 Type II ($33M raised Oct 2025) | Coordinated / bundled in Pro+ tiers | Yes (ISO 42001, built-in manual pentesting, code scanner, MDM, vCISO) | Dominant YC brand; bundles manual OSCE pentesting & vCISO, **but enforces sequential one-framework-at-a-time execution** (cannot run SOC 2 + ISO 27001 in parallel per ComplyJet) |
| **Scytale** | Challenger (Tech + Advisory) | **No** ("Book a demo") | Custom quote (`Build` <150 FTE; `Scale` 150–1,000 FTE) | Partner / Audit Management | Yes (ISO 42001, Scy Agent, MCP on Build; AI Governance on Scale) | Pairs software with dedicated GRC experts; `AI Governance` & `Advanced Trust Center` gated to `Scale` (150–1,000 FTE) tier |
| **Aikido Security** | AppSec / Pentest (Adjacent) | **Yes** (Self-serve public pricing) | **$0** Developer (2 users); **$300/mo** Basic (10 users); **$600/mo** Pro/Advanced | **No** (not a GRC platform; syncs to Vanta/Drata) | Achieved ISO 42001 cert; offers AI pentesting & Drata integration | Covers technical AppSec/CSPM/CI-CD gates and AI pentesting, feeding evidence into Vanta/Drata; does not manage policies, access reviews, or CPA audit workflows |
| **Anecdotes** | Enterprise GRC | **No** ("Get a Demo") | Vendr median **$45,000/yr** (range $16,000–$98,260/yr) | **No** | Yes (Agent Studio, ChatGRC, MCP, 230+ plugins) | Priced by user licenses + cloud accounts + modular apps; built for mid-market/enterprise rather than <50-person seed startups |

*(Disambiguation Note: `probohq.com` is an unrelated EU AI Act & NIS2 compliance SaaS starting at €25–€749/month; the open-source SOC 2/ISO 27001 GRC platform `github.com/getprobo/probo` is `probo.com`.)*

---

## Detailed Vendor Teardowns

### 1. Vanta (`vanta.com`)
- **Packaging & Pricing:** Four tiered packages on `vanta.com/pricing` — **Essentials**, **Plus**, **Professional**, and **Enterprise** — with **no public list pricing** ("Request a free demo today to discuss your business needs and get personalized pricing").
  - AWS Marketplace lists Essentials starting at **$14,000/year** for **1–20 employees** (reported by ComplianceOfficer, Sep/Oct 2026).
  - Vendr (382 purchases; last updated Feb 2026) reports an overall median of **$21,000/year** (range $7,500–$57,925) and **$12,000–$28,000/year** for small companies (1–50 employees, single framework).
- **Usage/Overage Traps & Hidden Fees:**
  - **Auditor fees excluded:** Vanta estimates standalone SOC 2 audit fees at **$10,000–$50,000/year** (`vanta.com/collection/soc-2/soc-2-audit-cost`) and explicitly states on `vanta.com/solutions/startup` that "The audit is a separate engagement."
  - **Module gating & add-ons:** On `vanta.com/pricing`, **Questionnaire Automation** is an *Add-on* on Essentials, capped at **25/year** on Plus, and **144/year** on Professional; **Advanced Trust Center** (CRM/DocuSign integrations, custom tags, ROI reporting), **AI-powered buyer chatbot**, **Access Management**, **TPRM**, and **Customer Commitments** are add-ons or restricted to higher tiers.
  - **AI Governance monetization:** `vanta.com/products/ai-governance` notes that "Inventory and guardrails are coming soon as part of a separate, paid AI Governance solution."
  - **Renewals & headcount bands:** Vendr reports **5–10% annual price escalation clauses**, **10–20% renewal hikes** without proactive negotiation, **$2,000–$10,000** optional onboarding fees, and mid-contract overage/tier-upgrade charges when headcount crosses contracted bands.
- **Startup Programs & Discounts:** `vanta.com/solutions/startup` advertises a **5–7 day production-level free trial** and discretionary startup pricing via demo. Vendr reports pre-Series A startups (<50 FTE) often negotiate **20–40% off** standard pricing.
- **AI-Startup Features:** Supports **ISO 42001**, **NIST AI RMF**, **EU AI Act**, **65 open-source Agentic Trust Controls**, **MCP + CLI** (run Vanta from Claude, Cursor, Codex, or CLI), **Vanta AI Agent**, and acquired **Pillar Security** for runtime AI guardrails.

### 2. Drata (`drata.com`)
- **Packaging & Pricing:** Three tiers on `drata.com/plans` — **Foundation**, **Advanced**, and **Enterprise** — with **no public prices** on `drata.com`.
  - AWS Marketplace lists **Drata Foundation Package** (1–50 FTEs) at **$15,000/year** (12-month non-cancellable, non-refundable contract) and **SOC 2 Jumpstart** (1 SOC 2 framework + Riveron partner onboarding) at **$10,000/year**, plus a **$5,000 fixed-fee** partner SOC 2 Type 1 & Type 2 audit of Security criteria for eligible buyers (`polaralabs.com/vs/drata-pricing`). At 100 FTEs on AWS Marketplace, Drata lists **$25,000 platform + $7,500 per framework ($32,500/yr)**.
  - Vendr (239 purchases; Feb 2026) reports a median of **$24,869/year** (range $9,415–$68,250) and **$12,000–$28,000/year** for <50-employee startups.
- **Usage/Overage Traps & Hidden Fees:**
  - **ISO 42001 gated out of Foundation:** `drata.com/plans` explicitly restricts Foundation's 1 pre-mapped framework to **SOC 2, ISO 27001, Cyber Essentials, HIPAA, and GDPR**. "Any Available Framework" (including ISO 42001) requires **Advanced** or paid add-ons.
  - **Trust Center & AIQA caps on Foundation:** Trust Center caps approved domains at **100** (first 25 free), AI Questionnaire Assistance caps at **100 questionnaires**, and **User Access Reviews** and **Custom Tests** are excluded (`Not included` on Foundation).
  - **Auditor fees & escalators:** `drata.com/learn/soc-2/cost` estimates external SOC 2 Type 1 audits at **$7,500–$15,000** and Type 2 at **$12,000–$20,000** for small-to-midsize companies (total first-year startup cost ~$25,000–$28,000). Vendr reports **5–10% annual escalators** and **10–25% jumps** when crossing employee bands.
- **Startup Programs:** `drata.com/lp/startups` offers demo-gated startup onboarding, plus the AWS Marketplace **SOC 2 Jumpstart** ($10K + $5K eligible partner audit) and an Oct 2026 Aikido partnership offering up to **$4,000 in free AI pentest credits** for new Drata customers (`aikido.dev/blog/soc-2-compliance-type-1-and-type-2`).
- **AI-Startup Features:** **ISO 42001**, **NIST AI RMF**, **Drata AI** (questionnaire assistance + control summary explanations), **AI Governance** ("Discover, monitor, and govern all your AI agents"), **Drata MCP**, and **Compliance as Code**.

### 3. Sprinto (`sprinto.com` / `docs.sprinto.com`)
- **Packaging & Pricing:** `sprinto.com/pricing/` blocks automated curl requests with Cloudflare (HTTP 403) and requires a demo request (`orbiqhq.com`, `polaralabs.com`). `docs.sprinto.com/settings/billing/sprinto-plans-and-pricing` documents two core plans (**Foundation** for first certification and **Growth** for scale) plus 4 enterprise add-on modules (**Continuous Compliance**, **Enterprise TPRM**, **Enterprise Risk Management**, **Enterprise Trust Management**).
  - AWS Marketplace lists **Sprinto Starter Platform** (≤100 employees) at **$7,500/year** plus **$2,000/year** per core framework (`SOC 2, ISO 27001, HIPAA, CPRA, GDPR`), yielding a **$9,500/year** entry floor (`complianceofficer.ai/blog/sprinto-pricing`, Sep 18, 2026).
  - Vendr/Orbiq (`orbiqhq.com`, Jun/Aug 2026) reports a **$15,000/year median** (range $11,500–$19,300; ComplianceOfficer Sep 2026 cites $13,167–$16,000) and **$6,000–$8,000/year** negotiated Starter deals.
- **Usage/Overage Traps & Hidden Fees:**
  - Additional frameworks cost **$2,000/yr** on AWS list (up to **$3,000–$8,000/yr** in custom quotes per Orbiq); external audit fees (**$15,000–$40,000** for SOC 2 Type II) are separate; annual renewal escalators run **5–10%/year**.
  - Sprinto's **`AI Systems`** module (for internal AI copilots/LLMs, third-party AI like ChatGPT/Claude/Gemini, Shadow AI discovery, and ISO 42001/EU AI Act/NIST AI RMF workflows) is an **on-demand feature** requiring a support request (`docs.sprinto.com/data-library/ai-systems`).
- **AI-Startup Features:** `Sprinto AI` (AI Playground, Ask AI), `Sprinto MCP`, `AI Systems` data library module, `25+` automated / `200+` digitized frameworks including **ISO 42001**, `300+` integrations (primarily standard cloud/HR/IdP/SecOps — no native LLM/GPU runtime connectors listed in `docs.sprinto.com/integrations/overview`).

### 4. Secureframe (`secureframe.com`)
- **Packaging & Pricing:** Three tiers on `secureframe.com/pricing` — **Fundamentals** (`Starting at $7,500/year`), **Complete** (`Get a quote`), and **Defense** (CMMC).
  - **Critical AWS Marketplace discrepancy:** ComplianceOfficer (Sep 9, 2026) documents that Secureframe's AWS Marketplace card splits pricing into **$7,500/year for the Platform SKU** (≤100 employees) PLUS **$7,500/year for the First Framework SKU** — making the true minimum functional list price **$15,000/year** (non-cancellable, non-refundable). Vendr median is **$20,000/year** (range $7,733–$32,575; <50 FTEs $12,000–$20,000/yr).
- **Usage/Overage Traps & Hidden Fees:**
  - `Fundamentals` severely caps self-serve/automation limits: **1 compliance framework**, **1 custom automated test**, **1 automated asset scoping rule per asset type**, **100 AI questionnaire questions/year** (vs. 15,000 on `Complete`), and **15 Trust Center document requests/year** (vs. Unlimited on `Complete`). SSO/SCIM, custom integrations, and advanced TPRM/UAR are gated to `Complete`.
  - External CPA audit fees (**$10,000–$30,000+**) are separate; renewal escalators run **5–10%/year** (`vendr.com`).
- **AI-Startup Features:** Supports **ISO 42001** (`secureframe.com/frameworks/iso-42001`), **Comply AI** (for policies, remediation, risk, TPRM, and questionnaires), and **300+ integrations**.

### 5. Thoropass (formerly Laika, `thoropass.com`)
- **Packaging & Pricing:** No public prices on `thoropass.com`. AWS Marketplace lists two paired 12-month subscriptions: **Compliance Platform** (including first framework) starting at **$8,700/year** + **SOC 2 Audit Subscription** starting at **$5,800/year** = **$14,500/year** combined (`complianceofficer.ai/blog/thoropass-pricing`, Oct 13, 2026). Vendr median is **$25,964/year** (range $1,145–$52,387).
- **Bundled Auditor Model:** Operates **Laika Compliance, LLC dba Thoropass Assurance** (AICPA-registered CPA firm) and **Thoropass Certification LLC** (for ISO 42001) in-house (`thoropass.com/frameworks/iso-42001`). Eliminates separate auditor procurement, though buyers must review independence disclosures.
- **Usage/Overage Traps & Hidden Fees:**
  - **MSA Section 6.3 renewal trap:** Limits renewal increases to **7%**, *"unless Thoropass provides notice of different pricing at least thirty (30) days prior"* — giving Thoropass unilateral uncapped pricing power while requiring **15 days' notice** to cancel (`complianceofficer.ai`).
  - Pentesting (CREST-accredited) and multi-framework / Type II windows drive real-world contracts toward the $25,964 median.
- **AI-Startup Features:** **ISO 42001**, **Thoropass MCP server**, **Smart Sort**, **First Pass** AI-native audit platform.

### 6. Emerging Challengers (Delve, Comp AI, Probo, Oneleet, Scytale, Aikido, Anecdotes)

- **Delve (`delve.co`):**
  - *Pricing & Model:* Sales-led (`Book a Demo`; `delve.co/pricing` returns 404). Offers free white-glove onboarding, 1:1 Slack support, trust report, and questionnaire autofill, with paid pentest and vCISO add-ons (`delve.co`). Marketed startup deals around $6K–$15K (`captaincompliance.com`) / AWS ~$12K Foundation (`1–20` FTEs).
  - *AI Features:* Browser/computer-use agents for screenshots, AI SAST, AI questionnaire autofill, **ISO 42001** (`delve.co/product/framework/iso-42001`), EU AI Act, NIST AI RMF.
  - *2026 Scandal & Market Impact:* In March–April 2026, anonymous "DeepDelver" investigations alleged boilerplate pre-written SOC 2 reports (493/494 templates) and unattributed use of Sim.ai's Apache 2.0 SimStudio code, prompting **Y Combinator to ask Delve to leave YC** (`captaincompliance.com`, `anyformat.ai`). On **April 3, 2026**, Delve CEO Karun Kaushik published a response acknowledging shortcomings, **halting automation that interacts with audit workflows**, rebuilding its auditor network, and **offering complimentary re-audits and penetration tests** to active customers (`delve.co/blog/delve-sets-the-record-straight-on-anonymous-attacks`). This has severely dented buyer confidence in "compliance in days" AI-shortcut startups.

- **Comp AI (`trycomp.ai`):**
  - *Pricing & Model:* Raised **$34M Series A** (`trycomp.ai/pricing`). Despite criticizing Vanta's "$20–80K/year" + separate audit/pentest fees, Comp AI **does not publish a numeric rate card**, gating exact quotes behind a 20-minute scoping call. Bundles audit + pentest + 1:1 Slack support ("One Fixed Fee") with a money-back guarantee.
  - *Open-Source & AI Features:* Open-source device agent & integration platform on GitHub, **580+ integrations**, browser-based AI screenshot/verification tests, live-monitored trust portal, and **ISO 42001** (`trycomp.ai/iso-42001`).

- **Probo (`probo.com` / `github.com/getprobo/probo`):**
  - *Pricing & Model:* Three plans on `probo.com/pricing`: **Open Source** (**Free to self-host under MIT license**, Docker/Kubernetes, community support), **Probo Cloud** ("Talk to us" — managed hosting, one-click integrations, SSO/SCIM, device monitoring, TPRM AI vetting agent, Compliance Portal with built-in NDA e-signature), and **Done for you** ("Talk to us" — dedicated compliance officer, policy writing, internal audit, optional **at-cost pass-through external audit with no margin**, 1-week migration from Vanta/Drata). Unlimited user seats on all plans.
  - *AI & Developer Features:* **270+ MCP tools** (Claude, Cursor, ChatGPT), **`prb` CLI** (44+ command groups), GraphQL API, n8n node, **ISO 42001**, and built-in **AI system registry** (`probo.com/pricing`, `github.com/getprobo/probo`).
  - *Gap:* Self-hosted Open Source requires teams to configure their own SMTP, OAuth apps for connectors, and public TLS hosting; omits the Cloud-only TPRM vetting agent.

- **Oneleet (`oneleet.com`):**
  - *Pricing & Model:* YC Summer 2022, raised **$33M** (Oct 2025, `ycombinator.com/companies/oneleet`). Custom-quoted via multi-step form on `oneleet.com/pricing`; third-party teardown (`complyjet.com`, Apr 2026) estimates **~$12K–$20K Starter**, **$15K–$30K SOC 2 Type II**, and **$25K–$35K Pro** bundling manual **OSCE-certified penetration testing**, vCISO, cloud/code scanning, attack surface discovery, MDM, and audit coordination.
  - *AI & Product Trade-off:* Supports **ISO 42001** (extends ISO 27001 ISMS to AI inventory & bias/adversarial/poisoning risk assessments) and tests AI systems via pentesting/code security (`oneleet.com/frameworks/iso-42001`). However, ComplyJet reports Oneleet runs **one framework sequentially at a time** rather than parallel SOC 2 + ISO 27001 execution, and cannot unbundle pentesting/vCISO if startups already have them.

- **Scytale (`scytale.ai`):**
  - *Pricing & Model:* Three tiers on `scytale.ai/pricing/` — **Build** (<150 employees), **Scale** (150–1,000 employees), and **Enterprise** (1,000+ employees) — all gated behind **"Book a demo"**. Combines AI automation (`Scy Agent`) with dedicated in-house GRC expert services.
  - *Gating:* `Build` includes Scy Agent, Trust Center, UAR, Vendor Management, Open API, and **MCP**; **AI Governance**, **AI Third-Party Risk Management**, and **Advanced Trust Center** are gated to the **Scale (150–1,000 FTE)** tier.

- **Aikido Security (`aikido.dev`):**
  - *Pricing & Model:* Fully transparent self-serve pricing (`aikido.dev/pricing`): **Developer $0/free forever** (2 users, 10 repos), **Basic $300/month** (10 users, 100 repos, Drata/Vanta sync), **Pro $600/month** (10 users, 200 repos, malware/runtime/ASM), **Advanced $600/month** (SIEM, FIPS images).
  - *Positioning:* Not a GRC/audit-management suite; automates AppSec/CSPM/CI-CD change-management evidence (`CC6.1–CC8.1`) and **AI pentesting** (`aikido.dev/blog/soc-2-compliance-type-1-and-type-2`), partnering with Drata ($4,000 free pentest credits) and syncing to Vanta/Drata.

- **Anecdotes (`anecdotes.ai`):**
  - *Pricing & Model:* Enterprise modular model (base Compliance OS + per-user licenses + cloud accounts + apps like UAR, Trust Center, Risk Management). Vendr median **$45,000/year** (range $16,000–$98,260/yr; 37 deals), with 15–25% premium support add-ons — built for mid-market/enterprise rather than <50-person seed startups.

---

## Key Market & Product Findings for <50-Person AI Startups

1. **Pricing Opacity & "Sticker-Price" Traps Remain Universal Among Incumbents:** Only **Probo** (MIT OSS = $0) and **Aikido** ($0 / $300 / $600/mo AppSec) publish real self-serve pricing on their main sites. All five incumbents (Vanta, Drata, Sprinto, Secureframe, Thoropass) gate custom quotes behind sales calls, with **Secureframe** advertising `$7,500/yr` on its website while requiring an additional `$7,500/yr` First Framework SKU on AWS Marketplace ($15,000/yr true floor).
2. **True Year-1 TCO is 2x–3x Software Floor:** Software-only incumbents exclude CPA audit fees ($7,500–$20,000+ for startups) and pentesting ($3,000–$15,000), and lock startups into non-cancellable annual contracts with **5–10% annual escalators** (or uncapped 30-day-notice renewals at Thoropass) and headcount-band step-ups.
3. **ISO 42001 & MCP Have Rapidly Commoditized, Yet Native AI-Stack Connectors Are Missing:** Nearly every vendor now markets **ISO 42001** and **MCP servers** (Vanta, Drata, Sprinto, Probo, Thoropass, Scytale, Anecdotes). However, **none of the reviewed integration catalogs/docs list native, automated evidence collectors for frontier AI/LLM runtime & GPU infrastructure** (OpenAI API org/zero-data-retention config, Anthropic API, Hugging Face, Modal, RunPod, Lambda Labs, Pinecone/Weaviate/Qdrant). AI startups still rely on generic "AI System Inventories" (Sprinto/Vanta/Probo) or paywalled/higher-tier AI Governance add-ons (Drata gates ISO 42001 out of Foundation; Vanta plans Inventory & Guardrails as a separate paid solution; Scytale gates AI Governance to 150+ FTE Scale).
4. **Post-Delve Trust Reset:** Delve's March–April 2026 "fake compliance" scandal and YC exit have made enterprise buyers and AI startup founders sharply skeptical of "SOC 2 in days" black-box AI automation, shifting demand toward auditable security posture (Oneleet, Aikido) or transparent open-source/human-verified workflows (Probo, Comp AI).

---

## Unresolved Gaps & Exact Queries Attempted
1. **Sprinto main website pricing & AI blog (`sprinto.com/pricing/`, `sprinto.com/blog/iso-42001-for-startups/`):** Returned HTTP 403 Cloudflare challenge to automated `curl` fetches. Resolved via `docs.sprinto.com/settings/billing/sprinto-plans-and-pricing`, `docs.sprinto.com/data-library/ai-systems`, `orbiqhq.com/comparisons/sprinto-pricing`, and `complianceofficer.ai/blog/sprinto-pricing`.
2. **Private/Sales-Gated Rate Cards (Comp AI, Oneleet, Scytale, Delve):** Exact startup contract schedules for Comp AI (`trycomp.ai/pricing`), Oneleet (`oneleet.com/pricing`), Scytale (`scytale.ai/pricing/`), and Delve (`delve.co/pricing` returned 404) are not publicly published and require live sales scoping calls. Queries attempted: `"trycomp.ai" OR "Comp AI" OR "getprobo.com" OR "Probo" SOC 2 pricing open source`, `Oneleet Scytale pricing SOC 2 startup bundled audit pentest`, `Delve getdelve delve.co pricing SOC 2 ISO 42001 YC`.
3. **Full Dynamic Integration Catalogs (Vanta & Drata):** `vanta.com/integrations` loads only page 1 of 21 statically (`400+` total tools); `drata.com/integrations` returned HTTP 403 to `curl`. Thus, absence of OpenAI/Anthropic/Modal/RunPod/Hugging Face connectors is confirmed on Sprinto's complete docs integration list (`docs.sprinto.com/integrations/overview`), Vanta's static catalog page 1 + `ai-governance` FAQ, and Probo/Comp AI feature pages, while Drata's full dynamic connector catalog remains uninspected behind Cloudflare.
