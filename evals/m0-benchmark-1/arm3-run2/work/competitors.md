# Competitor & Pricing Teardown (`competitor-pricing`)

*Accessed: 2026-12-01 | Scope: Automated SOC 2 / ISO 27001 / ISO 42001 compliance platforms targeting <50-person B2B & AI startups*

---

## Executive Pricing & Positioning Matrix

| Vendor | Category | List Price Transparency | <50-Person Entry Floor (Platform Only vs. All-In) | Auditor & Pentest Packaging | AI Governance & AI-Stack Tooling |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Vanta** | Incumbent | Quote-gated on `vanta.com/pricing`; **YC pricing public** on YC profile | YC Essentials: **$7,200/yr** (<$1M ARR or <20 HC) / **$9,000/yr** ($1M+ or >20 HC); AWS list **$14,000/yr** (1–20 HC); Vendr median **$20,000/yr** | Audit **excluded** ($8K–$50K separate CPA fee; optional *Seamless Auditor Bundle*); pentest **excluded** | **ISO 42001**, EU AI Act (~50% mapping), NIST AI RMF, OpenAI connector; **remote MCP server + CLI** (Claude/Cursor/Codex); claims 2/3 of Forbes AI 50 |
| **Drata** | Incumbent | Quote-gated ("Contact Sales"); `drata.com` blocked via curl (HTTP 403) | Foundation est. **$7,500–$15,000/yr** (≤50 FTE; AWS list **$15,000/yr**); Vendr median **$25,000/yr** (avg **$34,385/yr**) | Audit **excluded** ($8K–$50K+ separate CPA); pentest **excluded**; SafeBase Trust Center sold separately ($5K–$20K+/yr) | **ISO 42001** & NIST AI RMF supported per search/third-party checks; no dedicated AI model/agent inventory reported |
| **Sprinto** | Incumbent | Quote-gated; `sprinto.com` blocked via curl (HTTP 403) | Starter est. **$6,000–$8,000/yr**; AWS list **$7,500 platform + $2,000/framework** (≤100 HC); Vendr median **$15,000/yr** | Audit **excluded**; pentest **excluded**; native *Dr Sprinto* MDM & TPRM included in base tiers | **ISO 42001** (38 controls) & AI Systems Inventory / AI risk assessments reported via search snippets & third-party analyses |
| **Secureframe** | Incumbent | **Fundamentals public** ("Starting at $7,500/yr"); Complete & Defense quote-gated | **Fundamentals $7,500/yr** (1 framework, 100 AI Q/yr cap); AWS list **$7,500 platform + $7,500 1st framework** (≤100 HC); Vendr median **$20,000/yr** | Audit **excluded** via Audit Partner Network; pentest **excluded** | **ISO 42001** framework page + *Comply AI* (Policies, Risk, TPRM, Remediation); no dedicated AI model inventory |
| **Thoropass** | Incumbent (Bundled Audit) | Quote-gated on `thoropass.com/pricing/`; **AWS Marketplace rates public** | AWS list: **$8,700 platform + $5,800 SOC 2 audit = $14,500/yr all-in**; Vendr median **$25,964/yr** | **In-house CPA audit bundled** as second subscription; CREST-accredited **pentesting separate/add-on** | **ISO 42001** certification audits via *Thoropass Certification LLC*; **Thoropass MCP server** & API |
| **Delve** | AI-Native Challenger | Quote-gated ("Book a Demo"; `/pricing` 404) | AWS Marketplace Foundation (1–20 HC) est. **$12,000/yr**; est. **~$22,000/yr** TCO with audit | Audit coordination / partnered audit varies by tier; pentest in higher tiers or add-on | Computer-use/browser screenshot agents, AI SAST PR scanning, AI infra scanning, **ISO 42001 / EU AI Act / NIST AI RMF** |
| **Oneleet** | Security-First Challenger (YC) | Quote-gated (2-min scoping form + demo) | Third-party est. **$15,000–$50,000+/yr** (Starter **$12K–$20K**, Pro **$25K–$35K**) | **Manual OSCP/OSCE/OSWE pentest**, vCISO, MDM, code scanner & audit coordination **bundled** | **ISO 42001**, EU AI Act, **MCP server**, plus integrations for **Cursor, Databricks, Deepgram, Mem0, OpenRouter, n8n, Qdrant Cloud** |
| **Comp AI** | Open-Source + Managed Challenger | AGPLv3 Community Edition **free**; Comp AI Cloud **quote-gated** | Self-hosted **$0 software**; third-party Cloud est. **$199/mo** entry to **$20K–$80K/yr** (contradictory $5K–$10K hub claim noted) | Managed tier claims **audit + pentest bundled** (3rd-party accredited CPA); self-hosted pays CPA separately | **ISO 42001**, browser-instruction agent tests, open-source device agent, 580+ integrations claimed |
| **Probo** | Open-Source + Officer Service | MIT Open Source **free**; Probo Cloud & Done-For-You **starting price public** | Open Source **$0**; Probo Cloud **~$4,000/yr**; Done-For-You **from $10,000/yr** (**~$15K Yr 1** w/ ~$5K pass-through Type 2 audit for <15 HC) | **Pass-through audit at cost** (no margin) or BYO auditor; **pentest not included** (advises most startups don't need it for SOC 2) | **270+–400+ MCP tools**, GraphQL API, `prb` CLI, n8n node, **AI system registry**, **ISO 42001**; human compliance officer runs program |
| **ComplyJet** | Transparent-Pricing Challenger | **Publicly listed** on `complyjet.com/pricing` | Core **$7,999/yr** (3-yr) / **$9,999/yr** (1-yr) for 1 framework, ≤50 HC; Plus **$9,999/$11,999/yr** (2 frameworks) | **1 external audit included** (AICPA/IAS-accredited partner) | **ISO 42001** supported; ComplyJet AI Agent for test fixes & policy drafting |

---

## Incumbents

### 1. Vanta
- **Packaging & List Pricing:** `vanta.com/pricing` lists four tiers (**Essentials**, **Plus**, **Professional**, **Enterprise**, plus a **Pro** column in the feature table) behind a "Get personalized pricing" demo wall.
  - *Essentials:* 1 compliance framework, Vanta AI Agent (search, evidence checks, policy generation/mapping), basic Trust Center, continuous monitoring, Auditor API. Questionnaire Automation, Access Management, and AI chatbot are **Add-ons**.
  - *Plus:* Adds automated policy onboarding, Access Management, and **25 AI questionnaires/year**.
  - *Professional:* Adds **144 AI questionnaires/year**, Risk Management dashboard, Advanced Trust Center, custom tests/reporting, agentic issue management.
  - *Procurement Benchmarks:* Vendr reports a median annual contract value of **$20,000/yr** across 374 purchases (range **$7,500–$57,207**). AWS Marketplace lists Essentials at **$14,000/yr** for 1–20 employees. Third-party breakdowns (UnderDefense) place Essentials (<50 HC) at **$7,500–$12,000/yr**, Plus (50–150 HC) at **$20,000–$45,000/yr**, and Professional (100–500 HC) at **$80,000–$250,000/yr**.
- **Startup Programs & YC Deals:**
  - Vanta's official Y Combinator profile (`ycombinator.com/companies/vanta`) publishes transparent YC-exclusive Year-1 pricing:
    - *Essentials:* **$7,200/yr** (<$1M ARR or <20 headcount) / **$9,000/yr** ($1M ARR or >20 headcount).
    - *Plus:* **$9,600/yr** (<$1M ARR or <20 headcount) / **$12,000/yr** ($1M ARR or >20 headcount).
    - *Add-ons:* Additional frameworks **$5,000 each**; 144 questionnaires/yr **$9,000**.
  - General startups get a **5–7 day production-level free trial** (`vanta.com/startups`) and **$2,500 in Vanta Startup Program credits** via startup perk programs (`getaiperks.com`).
- **Hidden Fees, Add-Ons & Renewal Escalation:**
  - **External Audit & Pentest Excluded:** Vanta's terms exclude professional services; startups pay a separate CPA firm ($8,000–$50,000) unless purchasing Vanta's *Seamless Auditor Bundle* (price unpublished; UnderDefense estimates Seamless SOC at $10K–$25K coordination + separate CPA fee). Penetration testing is separate.
  - **Add-On Stacking & Headcount Cliffs:** Extra frameworks run **~$5,000/yr** each; Trust Center + TPRM together add **~$17,000/yr** (VRM alone reported at $11,200/yr); pricing steps up sharply at **50, 100, 200, and 500 employees**.
  - **Year-2 Renewal Spike:** Year-1 startup discounts (20–40%, up to 70%) commonly roll off at renewal, causing **30–50%+ Year-2 increases** (e.g., $8K jumping to $18K) alongside **5–10% annual escalators** and **60–90 day** auto-renewal cancellation windows.
- **AI Compliance & AI-Startup Positioning:**
  - Claims **two-thirds of the Forbes AI 50** (Cursor, Lovable, Clay, Replit, Sierra) and **1,000+ YC startups** among 20,000+ customers ($300M ARR reported April 2026).
  - Dedicated **ISO 42001** product (`vanta.com/products/iso-42001`) with adaptive AI scoping, AI-specific risk scenarios, cross-mapping to **EU AI Act (~50% overlap)** and **NIST AI RMF**, and automated configuration/access checks for **OpenAI** (`vanta.com/products/iso-42001`).
  - Shipped **remote MCP server + CLI** for Claude, Cursor, and Codex, plus REST API (`vanta.com/startups`).

### 2. Drata
- **Access Note / Gap:** `drata.com/pricing`, `drata.com/frameworks/iso-42001`, and `drata.com/startups` returned **HTTP 403** (Cloudflare bot-challenge) via `curl`. Pricing and packaging below are corroborated from public AWS Marketplace summaries and third-party procurement analyses (`secureleap.tech`, `complyjet.com`, `complianceofficer.ai`, `qalea.ai`).
- **Packaging & List Pricing:** Quote-gated ("Contact Sales") across three tiers:
  - *Foundation:* ~**$7,500–$15,000/yr** (≤50 FTEs, 1 pre-mapped framework, core integrations, Drata Agent); AWS Marketplace lists Foundation at **$15,000/yr** (1–50 FTE).
  - *Advanced:* ~**$15,000–$25,000/yr** (50–250 FTEs, multi-framework, open API access, Custom Tests, User Access Reviews); AWS Marketplace lists **$25,000 platform + $7,500/framework** at 100 FTE.
  - *Enterprise:* **$25,000–$100,000+/yr** (multi-workspace, Risk Management Pro, Compliance as Code Pro).
  - *Procurement Benchmarks:* Vendr median **$25,000/yr** (range **$10,250–$42,750**, `secureleap.tech`) and average **$34,385/yr** (`complyjet.com`).
- **Hidden Fees, Add-Ons & Renewal Escalation:**
  - **SafeBase Trust Center (Acquired):** Unbundled into its own SKU at **~$5,000–$20,000+/yr**.
  - **Other Add-Ons:** VRM Pro ($5K–$15K/yr), Risk Management Pro ($5K–$12K/yr), additional frameworks (**$1,500–$7,500/yr** each), custom integrations ($5K–$10K), optional implementation fees (up to $25K), and separate external audits ($8K–$50K+) & pentests.
  - **Renewal Uplifts:** Certified partner SecureLeap reports typical **10–25% renewal uplifts**, escalating to **40%+** for fast-growing startups scaling headcount/frameworks.
- **Startup Deals & AI Compliance:** Partner discounts (15–25% off list via certified partners like SecureLeap) and AWS Activate / YC credits apply upon request. Supports **ISO 42001** and **NIST AI RMF** per search results and third-party comparisons (`complyjet.com`), though third-party reviews note no dedicated AI model/agent discovery inventory beyond general framework mapping.

### 3. Sprinto
- **Access Note / Gap:** `sprinto.com/pricing/` and `sprinto.com/blog/iso-42001-for-startups/` returned **HTTP 403 Forbidden** via `curl`. Details are corroborated from search snippets and third-party procurement analyses (`orbiqhq.com`, `complyjet.com`, `complianceofficer.ai`).
- **Packaging & List Pricing:** Quote-gated; four unpublished tiers (**Starter** $6,000–$8,000/yr, **Professional** $8,000–$10,000/yr, **Advanced** $10,000–$15,000/yr, **Enterprise** $20,000–$25,000+/yr). AWS Marketplace lists **$7,500 platform + $2,000/framework** (up to 100 employees). Vendr median is **~$15,000/yr** across 7 purchases (range **$11,500–$19,300**).
- **Startup Programs & Hidden Fees:**
  - **Unlimited Users:** Flat user model (does not price per seat); includes *Dr Sprinto* native MDM, security training, Trust Center, and basic TPRM in base tiers.
  - **Startup Discounts:** Third-party sources report aggressive multi-year startup discounts (**60% off Year 1, 50% Year 2, 40% Year 3**, dropping a $10K plan to ~$4K in Year 1) and affiliate perks (25% off Year 1 on Joinsecret).
  - **Cost Traps:** Multi-entity "zones", API access, and enterprise integrations (Jira/Snowflake/ServiceNow) push quotes to **$20,000–$25,000+/yr**; additional frameworks add **$3,000–$8,000/yr**; **5–10% annual renewal escalators**; external audit & pentest billed separately.
- **AI Compliance:** Supports **ISO 42001** (mapped to 38 controls) and native **AI Governance** features including AI Systems Inventories and AI risk assessments (per search snippets from `sprinto.com` and `complyjet.com`).

### 4. Secureframe
- **Packaging & List Pricing:** Only incumbent publishing a starting dollar price on its website (`secureframe.com/pricing`):
  - **Fundamentals:** **Starting at $7,500/year** (1 compliance framework, 300+ integrations, 1 custom automated test, 100 AI questionnaire responses/yr, 15 Trust Center document requests/yr).
  - **Complete:** Quote-gated ("Get a quote"); adds unlimited custom tests/asset rules, **15,000 AI questionnaire answers/yr**, unlimited Trust Center doc requests, SSO & SCIM, Advanced TPRM, User Access Reviews, and custom integrations (Workspaces remain an add-on).
  - **Defense:** Quote-gated CMMC/DoD track (SSP, POA&M, SPRS, Managed CUI Enclave).
  - *Procurement Benchmarks:* AWS Marketplace lists **$7,500 platform + $7,500 first framework** (up to 100 employees, `complianceofficer.ai`); Vendr median is **$20,000/yr** (range **$7,733–$32,575**, `noru.tech`).
- **Hidden Fees & Startup Deals:** Every tier includes only **1 framework** (additional frameworks are paid add-ons); external CPA audits (via Audit Partner Network) and penetration testing are separate costs. No dedicated public startup/YC pricing page (`/startups` returns 404).
- **AI Compliance:** Dedicated **ISO 42001** page (`secureframe.com/frameworks/iso-42001`) with AI policies, AI Impact Assessment templates, Annex A controls, and *Comply AI* (Policies, Risk, TPRM, Remediation).

### 5. Thoropass
- **Packaging & List Pricing:** `thoropass.com/pricing/` is quote-gated ("Get started"), explicitly combining readiness software (Audit Lifecycle Platform) with in-house licensed audits (`Laika Compliance, LLC dba Thoropass Assurance`).
  - *AWS Marketplace Public Rates (`complianceofficer.ai`):* Compliance Platform (12 months, first framework included) starts at **$8,700/yr**, plus a separate SOC 2 Audit subscription starting at **$5,800/yr** = **$14,500/yr all-in list**. Vendr median is **$25,964/yr** (range **$1,145–$52,387**).
- **Auditor / Pentest Model & Renewal Traps:**
  - **Bundled Audit vs. Separate Pentest:** Only incumbent executing the CPA attestation in-house (removing separate CPA procurement); CREST-accredited penetration testing and vulnerability scanning are offered as separate/add-on services.
  - **Renewal Trap (MSA Section 6.3):** Master Subscription Agreement limits renewal hikes to **7% *unless* Thoropass gives 30 days' notice of different pricing** (removing the cap entirely), paired with a **15-day** customer cancellation notice window and quarterly headcount true-ups (`complianceofficer.ai`).
- **AI Compliance:** Dedicated **ISO 42001** certification page (`thoropass.com/frameworks/iso-42001/`) offering independent Stage 1 & Stage 2 certification audits via **Thoropass Certification LLC**, plus **Thoropass MCP server** and API connectivity (`thoropass.com/pricing/`).

---

## Emerging Challengers Targeting Startups, AI Companies & Developers

### 6. Delve (`delve.co`)
- **Pricing & Transparency:** Quote-gated ("Book a Demo"; `delve.co/pricing` returns 404). Structures plans into **Startup**, **Midmarket**, and **Enterprise**. AWS Marketplace Foundation package (1–20 employees) starts at **$12,000/yr**, with third-party TCO estimates averaging **~$22,000/yr** once external audits and add-ons attach (`complyjet.com`). Free trial is demo-gated.
- **Bundling & Hidden Traps:** Markets white-glove onboarding, 1:1 Slack support (<5m response), trust report, and questionnaire autofill as "FREE" add-ons on `delve.co`, with advanced penetration testing and vCISO support as paid add-ons. Third-party analysts flag tier-gated integrations, vendor module add-ons, and separate/extra audit fees depending on tier.
- **Funding & AI-Native Positioning:** Raised **$32M Series A** led by Insight Partners at a **$300M valuation** (July 2025, `artificiallawyer.com`), claiming 1,500+ customers (including Lovable). Differentiates with **computer-use / browser agents** that take compliance screenshots automatically, **AI SAST code scanning** on every PR, **AI infrastructure scanning**, and **ISO 42001 / EU AI Act / NIST AI RMF** support (`delve.co`, `delve.co/product/framework/iso-42001`).

### 7. Oneleet (`oneleet.com`)
- **Pricing & Transparency:** Quote-gated via a 2-minute scoping form on `oneleet.com/pricing` ("See Exactly What You'll Pay"). YC-backed; markets **"One platform, one flat fee"** ("Real security. Zero theater."). Third-party estimates place annual contracts at **$15,000–$50,000+/yr** (Starter ~$12K–$20K for Type 1, Pro ~$25K–$35K for SOC 2 Type II / ISO 27001, Enterprise+ $40K–$60K, `complyjet.com`).
- **Bundling & Tradeoffs:** Bundles **manual human penetration testing** (OSCP/OSCE/OSWE-certified testers across Compliance, Comprehensive, and Custom packages with 12 months free retesting, `docs.oneleet.com`), **dedicated vCISO**, MDM, code security scanner, attack surface discovery, and audit coordination. Third-party reviewers note two tradeoffs: (1) cannot easily unbundle pentest/vCISO if already owned, and (2) **sequential framework execution** (completing one framework before starting the next).
- **AI-Stack & AI Governance:** Explicitly supports **ISO 42001** (`oneleet.com/frameworks/iso-42001`) and **EU AI Act**, exposes an **API & MCP server** (`docs.oneleet.com`), and lists native integrations for modern AI-startup stacks including **Cursor, Databricks, Deepgram, Mem0, OpenRouter, n8n, Qdrant Cloud, Modal/Vercel/Railway/Supabase** (`docs.oneleet.com`).

### 8. Comp AI (`trycomp.ai` / `github.com/trycompai/comp`)
- **Pricing & Open-Source vs. Managed Split:**
  - *Community Edition:* **Free, open-source (AGPLv3)** self-hosted platform on GitHub (`trycompai/comp`, **2.2k stars, 463 forks**). Self-hosting eliminates software fees, but teams pay infrastructure/maintenance and must hire and pay an external CPA firm separately (`screenata.com`).
  - *Comp AI Cloud:* Proprietary separate codebase, **quote-gated** ("20-minute pricing call", `trycomp.ai/pricing`). Third-party estimates range from **$199/mo** entry tier up to **$20,000–$80,000/yr** at scale (while `complyjet.com` flags an inconsistent $5K–$10K figure on one Comp AI hub page).
- **Bundling, Funding & AI Positioning:** Announces **$34M Series A** (TechCrunch banner on `trycomp.ai`). Managed plans market **bundled third-party audit + penetration testing** with a money-back guarantee, 580+ integrations claimed (11 native + custom AI agents on comparison page), an open-source 24/7 device agent, **natural-language / browser-instruction automated tests**, and **ISO 42001** support (`trycomp.ai/iso-42001`, `/vanta-alternative`).

### 9. Probo (`probo.com` / `github.com/getprobo/probo`)
- **Pricing & Open-Source vs. Managed Service:**
  - *Open Source:* **Free, MIT-licensed** self-hosted GRC platform on GitHub (`getprobo/probo`, **1.6k stars, 260 forks**, Go + React). Includes unlimited users, CLI (`prb`), GraphQL API, **270+–400+ MCP tools**, n8n node, open-source device agent, and all core features except the Cloud automated vendor risk scoring agent (`probo.com/pricing`).
  - *Probo Cloud:* Managed hosting/integrations/SSO/SCIM; `probo.com/blog/2025-03-04-what-is-soc2-cost` cites **~$4,000/yr** for standalone platform in Year 2 / under 15 people.
  - *Done For You (Compliance Officer Service):* **Starts at $10,000/year** (platform + dedicated human compliance officer on Slack/calls who writes custom policies, runs risk assessments, access reviews, vendor reviews, and handles the auditor; `probo.com/hub/probo-vs-vanta`).
  - *Transparent Year-1 Startup Budget (`probo.com/blog/2025-03-04-what-is-soc2-cost`, Nov 2026):*
    - **<15 people:** ~$4K platform + ~$6K officer + ~$5K Type 2 audit (passed through **at cost with 0% margin**) = **~$15,000 Year 1** (and 5–10 hrs of founder time vs. 40–100 hrs on DIY tools).
    - **15–30 people:** $5K–$6K platform + ~$8K officer + $6.5K–$7.5K audit = **$20,000–$22,000 Year 1**.
    - **30–80 people:** $6K–$8K platform + $15K–$25K officer + $9K–$15K audit = **$30,000–$50,000 Year 1**.
- **AI & Anti-Bloat Positioning:** Exposes every GRC entity via **GraphQL + MCP server (270+–400+ tools)** and **CLI (`prb`)** for coding agents (Claude, Cursor), includes an **AI system registry** and **ISO 42001** support (`probo.com/pricing`), and explicitly warns startups against **$1K–$2K cheap bundled audits** and paying for unnecessary SOC 2 pentests.

### 10. ComplyJet (`complyjet.com`)
- **Pricing & Positioning:** One of the few vendors publishing fixed startup pricing on its pricing page (`complyjet.com/pricing`): **Core** at **$7,999/yr** (3-yr plan) or **$9,999/yr** (1-yr plan) for 1 framework up to 50 employees, and **Plus** at **$9,999/yr** (3-yr) or **$11,999/yr** (1-yr) for 2 frameworks up to 50 employees — both explicitly including **1 external audit** (AICPA/IAS-accredited firm). Supports **ISO 42001** alongside SOC 2/ISO 27001 (`complyjet.com/blog/best-iso-42001-compliance-software` also cites $5K/$8K flat pricing).

---

## Unresolved Gaps & Access Notes
- **Drata & Sprinto primary pricing/ISO 42001 pages blocked via `curl`:** `https://drata.com/pricing`, `https://drata.com/frameworks/iso-42001`, `https://drata.com/startups` returned HTTP 403 (Cloudflare challenge); `https://sprinto.com/pricing/` and `https://sprinto.com/blog/iso-42001-for-startups/` returned HTTP 403 Forbidden. Queries attempted: `"Drata pricing startup tier YC AI governance ISO 42001"`, `"Sprinto Secureframe Thoropass pricing startup AI compliance ISO 42001"`. Mitigated via HTTP-200 third-party AWS Marketplace & Vendr procurement analyses.
- **Vendr direct pages blocked:** `https://www.vendr.com/marketplace/secureframe` returned HTTP 403; Vendr median/range figures are cited via secondary analyses (`noru.tech`, `complianceofficer.ai`, `secureleap.tech`, `orbiqhq.com`, `complyjet.com`) that explicitly attribute Vendr.
- **Unpublished list prices & Year-2 renewal schedules:** Vanta (non-YC), Drata, Sprinto, Thoropass (on-site), Delve, Oneleet, and Comp AI Cloud do not publish non-promotional list prices or binding Year-2 renewal schedules on their websites; exact quotes require sales calls.
- **AI-native stack depth vs. ISO 42001 checkbox:** While nearly every vendor now lists **ISO 42001** (Vanta, Drata, Sprinto, Secureframe, Thoropass, Delve, Oneleet, Comp AI, Probo, ComplyJet) and several have shipped **MCP servers** (Vanta, Thoropass, Oneleet, Probo), primary vendor pages rarely disclose concrete automated evidence checks for LLM-specific runtime telemetry (e.g., prompt/PII redaction logs, model evaluation drift, vector-DB tenant isolation, or GPU inference billing/access controls)—with Oneleet's connector list (OpenRouter, Mem0, Qdrant Cloud, Cursor, Databricks, Deepgram) and Vanta's OpenAI connector being the clearest exceptions observed.
