# Enterprise AI Coding Assistants: Competitor Pricing & Packaging Audit (as of 2026-12-02)

> **Scope:** US + EU Enterprise AI Coding Assistants (`deep` mode, accessed `2026-12-02`). All figures verified from live primary vendor pricing pages, official docs, and Nov–Dec 2026 changelogs.

---

## Cross-Vendor Summary Matrix

| Vendor / Product | Business / Team List Price | Enterprise List Price | Usage / Overage Mechanics | EU Data Residency & On-Prem / VPC | Key Recent Shift (Sep–Dec 2026) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **GitHub Copilot** | **$19/user/mo** (Business; 1,900 AI credits pooled) | **$39/user/mo** (Enterprise, requires GHEC; 3,900 credits pooled) OR **Copilot access**: **$0** w/ GHEC / **$10/user/mo** Standalone (0 credits) | 1 AI credit = **$0.01**; completions unlimited; Code Review double-bills AI credits ($0.25–$10/PR avg) + Actions mins | **US & EU Data Residency** on GHEC (**+10% AI credits**); GHES supported in Copilot app (no cloud sessions) | **Oct 28, 2026:** Launched **Copilot access** ($0/$10 + metered); **Nov 25, 2026:** Code Review billing defaults to org starting Dec 30, 2026 |
| **Cursor (now Grok Build)** | **Teams:** **$30** (Premium) / **$100** (Super, 3.75x) / **$200** (Ultra, 12.5x) per user/mo; Free $0 seat | **Custom (Contact Sales)** (pooled usage, SCIM, audit logs, 8h/24h SLA) | Weekly pools cover 1st-party models only; **3rd-party models (Claude/Gemini) excluded** & billed at API + **$0.25/M Grok Build Token Rate** (even on BYOK) | **+10% uplift** for regional residency; **No on-premises deployment** (AWS cloud only); SOC 2 Type II, ISO 27001/42001, GDPR | **Nov 23–24, 2026:** Migrated to The X Subscription weekly pools; `cursor.com/enterprise` rebranded *"Cursor is now Grok Build"* |
| **Windsurf -> Devin Desktop** | **Teams:** **$80/mo flat** (up to 100 members, no per-seat fee) | **Custom ("Let's talk" / Contact Sales)**; legacy Windsurf Enterprise plans keep prior terms | **Teams has 0 per-member allowance**—all usage draws from shared on-demand credits at API pricing | **VPC deployment**, SCIM, RBAC, teamspace isolation on Enterprise | **Jun 2, 2026 (live Dec 2026):** `windsurf.com` redirects to `devin.ai/desktop` & `devin.ai/pricing`; Rust-based Devin Local replaces Cascade |
| **Anthropic Claude / Claude Code** | **Team (2–150 seats):** **$20/mo** ann. ($25 mo.) Std; **$100/mo** ann. ($125 mo.) Prem | **$20/seat/mo billed annually** (min 20 seats self-serve / 50 sales-assisted) + **100% API usage** | Enterprise seat includes **0 tokens**; Claude Code averages **~$13/dev/active day ($150–$250/dev/mo)** | **US-only inference (+1.1x API surcharge)**; **No EU-only inference residency**; ZDR requires separate approval & disables cloud/artifacts/Fable | **Sep–Oct 2026:** Single Enterprise seat rollout; Oct 13, 2026 billing update codifies 1.1x US-only inference surcharge |
| **JetBrains AI / Junie & Air** | **AI Pro $20** (20 credits) / **AI Ultimate $60** (70 credits) per 30 days; **Air Business $20/seat/mo** | **AI Enterprise $60/user/30-days** (quota undisclosed); **Air Enterprise On request** | 1 AI credit = **$1.00 USD**; Air Business $20/seat covers governance only (credits extra; BYOK skips credits) | GDPR-compliant, SOC 2 Type II; **Hybrid deployment & AI audit logs** in Air Enterprise marked *"Coming soon"* | **Oct 14 & Nov 6, 2026:** JetBrains Air governance GA; JetBrains states it *"cannot disclose"* AI Enterprise credit quota while rethinking model |
| **Amazon Q Developer -> Kiro** | **Q Dev Pro:** **$19/user/mo** (EOS Apr 30, 2027); **Kiro Teams/Ent:** **$20/seat/mo** (min 2) | **Kiro Credit Pooling:** **$20/seat/mo** (500 pooled credits/seat) + **$0.04/add-on credit**; GovCloud +20% | Q Dev Java upgrade overage **$0.003/LOC** (>4k LOC/mo); mid-month Q Dev cancellation still bills full month | Kiro Enterprise billed via AWS Regions (IAM Identity Center); GovCloud ~20% surcharge | **2026–2027 Sunset:** Q Developer IDE plugins reach **End of Support Apr 30, 2027**; AWS directs migration to **Kiro** |
| **Google Gemini Code Assist -> Antigravity** | **Discontinued for new buyers** (Oct 9, 2026); legacy Standard/Ent no longer sold | **Discontinued**; agentic coding moves to **Antigravity** inside **Gemini Enterprise** (Contact Sales / GCP) | Existing annual plans renew through Jan 31, 2027; monthly through Dec 31, 2027; models frozen at Gemini 3.x | VPC-SC, CMEK, IP indemnity on legacy Code Assist; Gemini Enterprise transitions to Antigravity | **Oct 9, 2026 (doc updated Dec 1, 2026):** New Gemini Code Assist sales halted; Gemini CLI deprecated in favor of Antigravity CLI |
| **Tabnine (Tricentis)** | **No public list price** (`tabnine.com/pricing` redirects to Tricentis Contact Us) | **Custom (Contact Sales)** via Tricentis | Custom enterprise contracts; self-hosted requires customer-managed GPU infra | **On-premises / VPC / air-gapped** Private Installation; **SaaS is US-only** (AWS VA / GCP IA); SOC 2, GDPR | **2026 Integration:** `tabnine.com` & `/pricing` redirect directly to `tricentis.com/contact-us` and `/products` |
| **Augment Code (Harness)** | **Standard $20/mo flat** / **Business $100/mo flat** (up to 50 seats, 0 per-seat fee) | **Custom (Contact Sales)** (unlimited users, multi-region compute) | LLM inference billed at public API list price **+ flat 40% service fee** + Cosmos compute | SOC 2 Type II, **CMEK, ISO 42001, Data Residency Options, Multi-region compute** | **2026:** Operated under Harness, Inc.; launched Cosmos compute & flat 50-seat pooled plans |
| **Sourcegraph (Cody / Deep Search)** | **No self-serve team tier** on pricing page | **Starting at $16,000/yr minimum annual contract** (Custom quote) | Contract includes pooled credits; overages via volume credit buckets or on-demand | **Single-tenant cloud or Self-hosted** deployment; MCP server works with Claude Code/Cursor/Codex | **2026:** Repositioned around Enterprise code-context & MCP platform ($16K floor) rather than low-cost IDE seats |
| **OpenAI Codex (ChatGPT)** | **ChatGPT Business:** **$20/user/mo** annual ($25 monthly, 2+ users) | **Custom (Contact Sales)** (SCIM, EKM, RBAC, Compliance API, data residency) | Real-world Codex averages **~$100–$200/dev/mo**; Fast mode **2x**, Ultrafast **3x promo / 6x standard** | Data retention & data residency controls on Enterprise; UAE residency excluded on select models | **Dec 1, 2026 Rate Card:** Migrated Business/Enterprise Codex to token-based credit rates across GPT-6.2 Astra/Sol |

---

## Detailed Vendor Breakdown

### 1. GitHub Copilot
- **Packaging & List Pricing:**
  - **Copilot Business:** **$19 USD/user/month**, includes **1,900 AI credits/user/month** pooled at the billing entity level (`docs.github.com/.../seats-and-billing-cycles`).
  - **Copilot Enterprise:** **$39 USD/user/month** (requires GitHub Enterprise Cloud), includes **3,900 AI credits/user/month** pooled, priority model access (`docs.github.com/.../seats-and-billing-cycles`).
  - **Copilot access (launched Oct 28, 2026 for account-team enterprises):** **$0 incremental seat charge** for GitHub Enterprise Cloud licensed users, or **$10 USD/user/month** as Copilot Standalone — **with zero included AI credits** (all credit usage metered from first request; cannot be combined with Business/Enterprise seats in the same enterprise) (`docs.github.com/.../whats-changing-with-github-enterprise-and-copilot`).
  - **Individual/Free Tiers:** Copilot Free ($0, 2,000 completions/mo), Pro ($10/mo, $15 total credits), Pro+ ($39/mo, $70 total credits), Max ($100/mo, $200 total credits), Copilot Student (free for verified students) (`github.com/features/copilot/plans`, `docs.github.com/.../github-copilot-licenses`).
- **Usage/Overage Traps & Hidden Fees:**
  - **1 AI credit = $0.01 USD** (`docs.github.com/.../models-and-pricing`). Inline completions & next edit suggestions remain unlimited and unbilled in credits.
  - **Double-billing on Copilot Code Review:** Billed in **both** AI credits ($0.25 avg Lite, $1.50 avg Balanced, $10 avg Max per review) **and** GitHub Actions minutes (`docs.github.com/.../models-and-pricing`).
  - **Default Org Billing Shift (Nov 25, 2026):** Starting **December 30, 2026**, unset Copilot Code Review billing policies automatically switch from member entitlements to direct organization billing (`github.blog/changelog/2026-11-25-...`).
  - **Data Residency Surcharge:** Enabling US or EU data residency enforcement increases AI credit consumption by **+10%** across all compliant requests (`docs.github.com/.../github-copilot-with-data-residency`).
- **Recent Launches (last 30–90 days) & Capability Gaps:**
  - *Shipped:* **Copilot access** ($0/$10 unbundled seat model, Oct 28, 2026); **GHES support in GitHub Copilot app v1.2.0+** (Nov 13, 2026); **GPT-6.2 Astra/Sol, Claude Fable 5.2, Gemini 4 Carbon/Neon/Hydrogen, MAI Code 2** (Nov 2026 changelog).
  - *Capability Gaps:* **Cloud agent sessions are unavailable for GitHub Enterprise Server (GHES)** (`github.blog/changelog/2026-11-13-...`); **Copilot access** is unavailable to self-serve enterprises (`docs.github.com/.../whats-changing...`); Code Review uses an undisclosed auto-selected model making unit cost unpredictable prior to execution.

### 2. Cursor (now Grok Build / SpaceXSI / Anysphere)
- **Packaging & List Pricing:**
  - `cursor.com/enterprise` headlines *"Cursor is now Grok Build"*; Teams and model pricing live on `docs.grok.com` (updated **Nov 23–24, 2026**).
  - **Teams (The X Subscription):** Mixed seat tiers per user/month: **Free $0**, **Premium $30**, **Super $100** (3.75x Premium), **Ultra $200** (12.5x Premium). Includes SAML/OIDC SSO, Bugbot code reviews, Cloud Agents, team marketplace. *Legacy Teams* remain on Standard $40 / Premium $120 (`docs.grok.com/.../teams/pricing`).
  - **Enterprise:** **Custom (Contact Sales)**. Adds org-wide **pooled usage**, SCIM provisioning, enterprise invoicing, MSA & DPA, audit logs, Admin BYOK disablement, and SLA (8h critical / 24h standard) (`docs.grok.com/.../teams/pricing`).
- **Usage/Overage Traps & Hidden Fees:**
  - **Third-Party Model Exclusion + $0.25/M Token Surcharge:** Weekly seat pools cover **first-party models only** (Grok 4.5–4.7, Composer 2.5). **Anthropic Claude and Google Gemini are excluded from the weekly pool**, billed from prepaid credit at API list price **plus the $0.25/million tokens "Grok Build Token Rate"** (applied to input, output, and cached tokens — **even when using BYOK**, unless cache-read < $0.10/M) (`docs.grok.com/.../teams/pricing`).
  - **Per-Seat Isolation on Teams:** Weekly pools do not pool across Teams members (only Enterprise pools usage).
  - **Regional Data Residency Uplift:** Opting in adds a **+10% uplift** on eligible model pricing (`docs.grok.com/.../models-and-pricing`).
- **Recent Launches & Capability Gaps:**
  - *Shipped:* Unified The X Subscription weekly pool architecture (Oct/Nov 2026); Grok Build Router (Cost/Balance/Intelligence); ISO 42001 & AIUC-1 certifications (`cursor.com/enterprise`).
  - *Capability Gaps:* **No on-premises or customer-VPC deployment** (*"While we don't offer on-premises deployment today"*, AWS cloud only per `cursor.com/enterprise`). Third-party frontier coding models (Claude Opus/Sonnet/Fable, Gemini 4) face double friction: zero included pool allowance + $0.25/M surcharge even on BYOK.

### 3. Windsurf -> Devin Desktop (Cognition)
- **Packaging & List Pricing:**
  - Rebranded **Windsurf -> Devin Desktop** on **June 2, 2026** (`devin.ai/blog/windsurf-is-now-devin-desktop`); `windsurf.com` and `windsurf.com/pricing` redirect to `devin.ai/desktop` and `devin.ai/pricing`. Legacy Windsurf Enterprise contracts retain existing pricing (`devin.ai/desktop`).
  - **Teams:** **Flat $80/month** for up to **100 members** (no per-seat fee!), SAML/OIDC SSO, 3 usage limit tiers, multiplayer sessions (`devin.ai/pricing`).
  - **Enterprise:** **Custom ("Let's talk" / Contact Sales)**; adds SCIM, RBAC, centralized multi-org management, **VPC deployment**, dedicated account team (`devin.ai/pricing`).
  - **Individual:** Free ($0), Pro ($20/mo), Max ($200/mo).
- **Usage/Overage Traps & Hidden Fees:**
  - **Zero Included Per-Member Allowance on Teams:** Unlike Pro/Max, `devin.ai/pricing` explicitly notes *"Teams has no per-member allowance: every member's usage draws from the team's shared on-demand credits"* at API pricing — making $80/mo purely a platform floor before actual LLM/Devin consumption.
- **Recent Launches & Capability Gaps:**
  - *Shipped:* Devin Desktop (ACP multi-agent command center), Rust-based **Devin Local** agent replacing Cascade (30% more token-efficient), Devin Fusion lead+sidekick routing (`devin.ai/desktop`).
  - *Capability Gaps:* No transparent public Enterprise seat/compute rate card; EU data residency region specifics are not documented on `devin.ai/pricing`.

### 4. Anthropic Claude / Claude Code
- **Packaging & List Pricing:**
  - **Claude Team (2–150 seats, includes Claude Code):** **Standard $20/member/mo** annual ($25 monthly, 1.25x Pro limits); **Premium $100/member/mo** annual ($125 monthly, 6.25x Pro limits). Includes SSO/JIT, connectors, monthly API credits (`support.claude.com/.../9266767`).
  - **Claude Enterprise:** **US$20 + tax per seat/month billed annually** (**minimum 20 seats** self-serve online, **50 seats** sales-assisted). Includes SSO, SCIM, audit logs, Compliance API, Analytics API, CMEK, HIPAA BAA (`claude.com/pricing/enterprise`, `support.claude.com/.../9797531`).
  - **Individual:** Free ($0, no Claude Code), Pro ($17/mo annual, $20 monthly), Max ($100/mo, 5x + $100 API credits), Ultra ($200/mo, 10x + $200 API credits) (`claude.com/pricing`).
- **Usage/Overage Traps & Hidden Fees:**
  - **Enterprise Seat Includes Zero Tokens:** Unlike Team, Enterprise's $20/seat/mo covers platform access only; **100% of Claude Code, Chat, and Cowork tokens bill separately at standard API rates** (`support.claude.com/.../11526368`, Oct 13, 2026).
  - **Real-World Coding Spend ($150–$250/dev/mo):** `code.claude.com/docs/en/costs` discloses enterprise Claude Code usage averages **~$13/developer/active day** and **$150–$250/developer/month** (meaning total Enterprise cost is typically **$170–$270/dev/month** including the $20 seat!).
  - **US-Only Inference Surcharge (+1.1x):** Enabling US-only inference bills at **1.1x standard API rates** for Claude Opus 4.6, Sonnet 4.6, and later (`support.claude.com/.../11526368`).
  - **Payment & Seat Lock-in:** Self-serve Enterprise seats cannot be removed mid-term; sales-assisted invoices >= $50,000 require bank transfer (ACH/wire, no credit card).
- **Recent Launches & Capability Gaps:**
  - *Shipped:* Single all-inclusive Enterprise seat (retiring legacy Chat vs. Chat+Claude Code split at renewal, Sep–Oct 2026); `/usage` attribution & OpenTelemetry export (`code.claude.com/docs/en/costs`).
  - *Capability Gaps:* **No EU-only inference residency option** on Claude Enterprise (only US-only inference is offered directly; EU buyers must use AWS Bedrock / GCP Vertex / Microsoft Foundry, losing Anthropic Analytics API & ZDR-managed Enterprise features); **ZDR is NOT included** in standard Enterprise, requires separate approval, and **disables cloud sessions, artifacts, remote control, and Claude Fable 5.x models** (`code.claude.com/docs/en/zero-data-retention`).

### 5. JetBrains AI / Junie & JetBrains Air
- **Packaging & List Pricing:**
  - **JetBrains AI Service (Oct 14, 2026 docs):** Organizational plans: **AI Free** ($0, 3 credits/30-days), **AI Pro** ($20/30-days, 20 credits), **AI Ultimate** ($60/30-days, 70 credits), **AI Enterprise** (**$60 USD**, *"On par with AI Ultimate quota, or higher"*). **1 AI credit = $1.00 USD** (`jetbrains.com/help/ai-assistant/licensing-and-subscriptions.html`).
  - **JetBrains Air Governance Layer (Nov 6, 2026 docs):** **Basic** (Free), **Business** (**$20/seat/month** — governance, centrally managed BYOK, MCP servers, AI policies, Analytics API), **Enterprise** (**On request** — Hybrid deployments, AI audit logs, Workspaces, Identity provisioning, Priority support marked *"Coming soon"*) (`jetbrains.com/help/air/plans-and-pricing.html`).
- **Usage/Overage Traps & Hidden Fees:**
  - **Stacked Seat + Credit Fees:** On JetBrains Air Business ($20/seat/mo), the seat fee **does not include AI usage**; AI credits are billed separately at $1/credit unless the org routes through centrally managed **BYOK** (which bypasses AI credit consumption) (`jetbrains.com/help/air/plans-and-pricing.html`).
  - **Undisclosed Enterprise Credit Quota (Official Gap):** JetBrains explicitly states: *"Currently, we cannot disclose the exact number of AI credits for the AI Enterprise license tier, as we are still rethinking the AI quota model"*, and top-up credit purchases for AI Enterprise are deferred (`jetbrains.com/help/ai-assistant/licensing-and-subscriptions.html`).
- **Recent Launches & Capability Gaps:**
  - *Shipped:* JetBrains Central shared credit pools; JetBrains Air GA (Nov 6, 2026) with ACP-compatible agents (including GitHub Copilot in JetBrains Air as of Nov 3, 2026).
  - *Capability Gaps:* **Air Enterprise governance features (Hybrid deployments, AI audit logs, Identity provisioning) are still marked *"Coming soon"*** (`jetbrains.com/help/air/plans-and-pricing.html`); no standalone VS Code/non-JetBrains IDE strategy; JetBrains AI service withdrawn from China (Jul 13, 2026).

### 6. Amazon Q Developer -> Kiro (AWS)
- **Packaging & List Pricing:**
  - **Amazon Q Developer Pro:** **$19/user/month** (4,000 LOC/user/mo pooled Java upgrade quota, **$0.003/LOC** overage; no proration on mid-month cancellation) (`aws.amazon.com/q/developer/pricing/`).
  - **Kiro (AWS's Agentic IDE/CLI Successor):** Individual: Free ($0, 50 credits), Pro ($20, 1,000 credits), Pro+ ($40, 2,000 credits), Pro Max ($100, 5,000 credits), Power ($200, 10,000 credits). **Teams & Enterprise Credit Pooling:** **$20/seat/month** (min 2 seats, 500 included credits/seat/mo pooled) + **$0.04 per add-on credit** (no overages; 12-month expiry on add-on packs) (`kiro.dev/pricing/`).
- **Usage/Overage Traps & Hidden Fees:**
  - **AWS GovCloud Surcharge:** Kiro in AWS GovCloud (US) is **~20% higher** than commercial pricing with no Free tier (`kiro.dev/pricing/`).
  - **Legacy Migration Trap:** **Amazon Q Developer IDE plugins reach End of Support on April 30, 2027** (`docs.aws.amazon.com/.../q-developer-ide-end-of-support.html`), forcing enterprise engineering teams to re-procure/migrate onto Kiro's credit-pooling model (500 credits/seat at $20/mo vs. Q Developer Pro's flat $19/mo).
- **Recent Launches & Capability Gaps:**
  - *Shipped:* Kiro Credit Pooling for Teams/Enterprise; multi-model Auto routing across GPT-5.6, Claude 5.5, Grok 4.7, and open-weight models (`kiro.dev/pricing/`).
  - *Capability Gaps:* Q Developer IDE deprecation disrupts existing AWS-standardized enterprises; third-party automation harnesses routing outside Kiro's native interfaces are explicitly prohibited.

### 7. Google Gemini Code Assist -> Antigravity / Gemini Enterprise
- **Packaging & List Pricing:**
  - **Legacy Gemini Code Assist Standard & Enterprise:** **Halted for new purchases starting October 9, 2026** (`docs.cloud.google.com/gemini/docs/codeassist/sunset`, updated Dec 1, 2026). New **Gemini Enterprise Standard & Plus** subscriptions also no longer bundle Gemini Code Assist.
  - **Wind-Down Schedule:** Existing annual contracts may auto-renew only until **January 31, 2027** (no new licenses added after that date); monthly plans until **December 31, 2027**; legacy Gemini Enterprise entitlements expire **March 31, 2027**; models are capped at the **Gemini 3.x** family (`docs.cloud.google.com/gemini/docs/codeassist/sunset`).
  - **Successor:** Agentic coding moves to **Antigravity** included in **Gemini Enterprise editions** (`docs.cloud.google.com/gemini/docs/codeassist/sunset`).
- **Capability Gaps & Pricing Opacity:**
  - Official Google Cloud Gemini pricing pages (`cloud.google.com/products/gemini/pricing`) are JS-rendered without static list prices for Antigravity/Gemini Enterprise coding tiers in machine-readable HTML, and Google explicitly warns **Gemini CLI is not optimized for the latest Gemini models**, requiring migration to Antigravity CLI (`docs.cloud.google.com/gemini/docs/codeassist/overview`).

### 8. Tabnine (Tricentis)
- **Packaging & List Pricing:**
  - **No Public List Price (Official Gap):** Following integration into **Tricentis**, both `tabnine.com` and `tabnine.com/pricing/` HTTP-redirect directly to `tricentis.com/products` and `tricentis.com/contact-us` (**Contact Sales only**).
- **Compliance & Deployment Differentiator:**
  - **Air-Gapped / On-Prem / VPC:** Tabnine Enterprise supports **Private Installation** (on-premises or customer VPC) with proprietary models trained exclusively on permissively licensed open-source code (`docs.tabnine.com/.../enterprise-private-installation`).
  - **EU Residency Trap on SaaS:** While Tabnine SaaS claims GDPR and SOC 2 compliance with zero code storage (ephemeral processing), **its SaaS datacenters are exclusively in the US** (AWS North Virginia & GCP Council Bluffs, Iowa) (`docs.tabnine.com/.../security`) — forcing EU enterprises with strict data-residency mandates onto Private Installation (and customer-funded GPU hardware).

### 9. Enterprise Challengers (Augment Code, Sourcegraph, OpenAI Codex)
- **Augment Code (Harness):**
  - **Pricing:** Flat team tiers with zero per-seat fees up to 50 seats: **Standard $20/mo**, **Business $100/mo** (includes matching dollar usage pools); **Enterprise Custom** (unlimited users, multi-region compute).
  - **Overage Trap:** LLM inference is billed at public API list price **plus a flat 40% service fee** (+ Cosmos compute time) (`augmentcode.com/pricing`).
  - **Enterprise Compliance:** SOC 2 Type II, **CMEK, ISO 42001, SIEM integration, Data Residency Options, Multi-region compute**.
- **Sourcegraph (Cody / Deep Search / MCP):**
  - **Pricing:** **Minimum $16,000/year annual contract** (Custom Enterprise quote, scales with team size). No self-serve/free tier listed (`sourcegraph.com/pricing`).
  - **Positioning:** Single-tenant cloud or **Self-hosted**; sells org-wide codebase graph & **MCP server** feeding Claude Code, Cursor, and Codex rather than competing solely as an IDE editor.
- **OpenAI Codex (ChatGPT Business / Enterprise):**
  - **Pricing:** **ChatGPT Business $20/user/mo** billed annually ($25 monthly, 2+ users); **Enterprise Contact Sales** (SCIM, EKM, RBAC, Compliance API, data retention & data residency controls) (`learn.chatgpt.com/docs/pricing`).
  - **Usage Trap:** On Dec 1, 2026 rate card, OpenAI estimates **Codex averages ~$100–$200/developer/month**; Fast mode bills **2x** and Ultrafast bills **3x promotional / 6x standard** (`help.openai.com/en/articles/11481834-...`).

---

## Unresolved Gaps (Explicit Official Non-Disclosures)

1. **Custom / Contact-Sales Enterprise Pricing (No Public List Price):**
   - **Cursor / Grok Build Enterprise** (`docs.grok.com/build/agents-window/account/teams/pricing`) — Custom quote only.
   - **Devin / Windsurf Enterprise** (`devin.ai/pricing`) — `"Let's talk"` / Contact Sales only.
   - **Tabnine (Tricentis) All Tiers** (`tabnine.com/pricing/` -> `tricentis.com/contact-us`) — Public pricing pages removed entirely; Contact Sales only.
   - **OpenAI ChatGPT Enterprise (Codex)** (`learn.chatgpt.com/docs/pricing`) — Contact Sales only (Business list price $20–$25/mo is public).
   - **Augment Code Enterprise** (`augmentcode.com/pricing`) & **Sourcegraph Enterprise above $16K floor** (`sourcegraph.com/pricing`) — Custom quote only.
   - **JetBrains Air Enterprise** (`jetbrains.com/help/air/plans-and-pricing.html`) — `"On request"`.
2. **JetBrains AI Enterprise Exact Credit Quota:**
   - Official documentation (`jetbrains.com/help/ai-assistant/licensing-and-subscriptions.html`, Oct 14, 2026) explicitly states: *"Currently, we cannot disclose the exact number of AI credits for the AI Enterprise license tier, as we are still rethinking the AI quota model."*
3. **Google Gemini Enterprise / Antigravity Public Seat Rate Card:**
   - `docs.cloud.google.com/gemini/docs/codeassist/sunset` confirms Gemini Code Assist Standard/Enterprise sales halted Oct 9, 2026 in favor of Antigravity in Gemini Enterprise; `cloud.google.com/products/gemini/pricing` returned JS-only shell (46 chars static visible text) via non-JS HTTP fetch (`HTTP 200`), preventing machine-verifiable extraction of Antigravity Enterprise seat rates without JS rendering.
4. **Amazon Q Developer Pro May 15, 2026 New-Signup Closure Date:**
   - `aws.amazon.com/blogs/devops/amazon-q-developer-end-of-support-announcement/` returned HTTP 200 with JS-rendered shell (110 chars static visible text); the April 30, 2027 End-of-Support date and Kiro migration path were verified in static HTML via `docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html`.
