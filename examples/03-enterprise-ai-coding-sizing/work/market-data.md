# US + EU Enterprise AI Coding Assistants: Market Data & Sizing Inputs

- **Role:** `market-sizing` (Wave 1)
- **Date:** 2026-12-02
- **Scope:** US + EU Enterprise Software Engineering Organizations (250+ / 500+ employees)
- **Source Policy:** Tier-1 official government/regulatory/vendor disclosures and Tier-2 developer surveys & named market trackers only. **Zero SEO market-research mills** (`source-denylist.json`) and **zero citation laundering**.
- **Note on Sizing Totals:** Per workflow rules, final Low/Base/High TAM, SAM, and SOM figures are **not** computed manually here; structured inputs are emitted in [`sizing_inputs.json`](../sizing_inputs.json) for deterministic calculation by `scripts/sizing_math.py`.

---

## 1. Primary Developer Population Datasets (US + EU)

### 1.1 Official Labor Force Benchmarks vs. Platform Account Counts

| Geography | Source & Date | Scope Definition | Reported Headcount | Role in Bottom-Up Population |
|---|---|---|---|---|
| **United States** | U.S. DOL O*NET OnLine / BLS ([15-1252.00](https://www.onetonline.org/link/summary/15-1252.00), updated `2026-10-06`) | Employed Software Developers (SOC 15-1252; 2025 BLS data) | **1,717,800** employees (median wage $135,980/yr; 95,300 annual openings 2025–2035) | Core US employed software developer baseline (excludes QA testers, web devs, and IT support). |
| **European Union** | Eurostat ([ddn-20260527-2](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20260527-2), published `2026-05-27`) | All employed ICT specialists across EU-27 (2025 data) | **10,450,000** specialists (5.0% of total EU employment; +2.6% YoY) | Broad ICT umbrella (includes IT support, infra, security, managers, and developers). Software developers/analysts represent ~35%–45% of ICT specialists (~3.66M–4.70M). |
| **Platform Accounts (US / EU)** | GitHub Octoverse 2026 ([blog](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/), `2026-10-28`) | Total developer accounts on GitHub (Sept. 2026) | Global: **225M+**; US: **38.3M**; Germany: **6.30M**; France: **4.75M** (UK non-EU: 6.47M) | Upper-bound ecosystem activity indicator; **not** used as paid enterprise seat TAM because accounts include students, hobbyists, and duplicate/dormant profiles. |

### 1.2 Enterprise Headcount Filtering (`2,600,000` Low / `3,400,000` Base / `4,500,000` High)
- Combining strict US Software Developers (1.72M, up to ~2.4M if adding QA/web/adjacent coding roles) with estimated EU software developers inside the 10.45M ICT specialist pool (~3.66M–4.70M) yields **~5.38M–7.10M total professional software developers** in the US and EU.
- Applying an enterprise organization filter (250+ employees per Eurostat's large-enterprise definition, or 500+ US enterprise benchmarks, typically accounting for ~48%–64% of employed software engineers across corporate IT, financial services, software publishers, and systems integrators) yields the bottom-up `population` bounds in `sizing_inputs.json`:
  - **Low:** `2,600,000` enterprise developers
  - **Base:** `3,400,000` enterprise developers
  - **High:** `4,500,000` enterprise developers

---

## 2. Adoption Rates & Enterprise Bottlenecks (2025–2026)

### 2.1 Individual Developer Usage vs. Enterprise Standardization
- **Stack Overflow Developer Survey 2026** (`2026-12-01`, `n=17,464`):
  - **83.0%** use at least one AI tool at work; **65.9%** use AI coding assistants or coding agents (with **73.0%** using them daily), and **26.2%** use AI agents/automated workflows.
  - Past-year coding agent/assistant share among users (`n=12,255`): **Claude Code (65.5%)**, **GitHub Copilot (58.7%)**, **OpenAI Codex (29.5%)**, **Cursor (25.5%)**.
  - **Organizational Standardization (`n=12,637`):** **51.4%** of organizations have standardized on one (**18.6%**) or a few (**32.8%**) approved AI tools/models, while **29.8%** remain decentralized/experimenting and **4.3%** build internal tools.
  - **Governance Gap (`n=13,167`):** Only **24.0%** report their organization provides approved AI tools and guidance, while **29.7%** say AI use is optional and individual-led.
  - **Trust Bottleneck (`n=14,304`):** **48.0%** trust AI output only when they can easily verify it; only **6.6%** trust it for important work decisions.
- **JetBrains State of Developer Ecosystem 2026** (`2026-11-10`, `n=28,945`):
  - Over half of employed developers use AI agents in **>60%** of work tasks.
  - **Enterprise Lag & ROI Paradox:** Only **37%** of developers at large organizations report >80% colleague AI adoption (vs. **54%** at small organizations), and only **34%** of tech managers at large organizations are satisfied with AI spending ROI (vs. **>50%** at small organizations).
- **Eurostat Enterprise AI Survey** (`isoc_eb_ai`, Statistics Explained `2026-11-04`, 2025 reference year):
  - **55.03%** of **large EU enterprises (250+ employees)** used AI technologies in 2025, vs. **30.36%** of medium (50–249) and **17.0%** of small (10–49).
  - **62.52%** of EU Information & Communication sector enterprises used AI in 2025.
  - **31.68%** of large EU enterprises specifically deployed AI technologies generating written/spoken language or programming codes.
- **GitHub Octoverse 2026 & Copilot Scale** (`2026-10-28` / SecondTalent `2026-11-18`):
  - **>40%** of GitHub pull requests in September 2026 started with an AI agent's first draft (up from 17% in March 2026); **55%** of Copilot MAUs use agentic features.
  - GitHub Copilot reached **50M total users** (July 2026), **>4.7M paid subscribers** (Jan 2026, +75% YoY), and **nearly 140,000 paying organizations** (Apr 2026).

### 2.2 SAM Share Grounding (`0.32` Low / `0.52` Base / `0.68` High)
- **Low (`32%`):** Anchored on Eurostat's **31.68%** large EU enterprise adoption of language/code-generation AI and Stack Overflow's **24.0%** formal approved-tools-and-guidance rate.
- **Base (`52%`):** Anchored on Stack Overflow 2026's **51.4%** organizational standardization on approved AI tools and Eurostat's **55.03%** large EU enterprise AI adoption.
- **High (`68%`):** Anchored on EU ICT sector adoption (**62.52%**) and Gartner's 2026 Magic Quadrant projection that **>70%** of enterprise software engineers will rely on AI coding agents by 2028.

---

## 3. Enterprise Procurement & Regulatory Blockers (US + EU)

1. **EU AI Act Active Enforcement (Aug–Dec 2026):**
   - Per the European Commission AI Act Service Desk timeline (`2026-12-01`), GPAI model obligations took effect **2 August 2025**, and the majority of AI Act rules—including **Article 50 transparency obligations** and national/EU-level enforcement—entered into force on **2 August 2026**, with a **2 December 2026** transitional deadline under Article 50(2). Enterprise procurement teams in the EU now require vendor transparency documentation, GPAI compliance attestations, and auditability.
2. **Data Privacy, Security & Cloud Storage Friction:**
   - **JetBrains 2026:** **50%** of developers cite **data privacy and security** as their company's biggest concern blocking autonomous AI coding agents; larger enterprises face steeper governance and integration hurdles than smaller firms.
   - **Stack Overflow 2026:** **13.0%** of developers intentionally avoid AI due to privacy/security concerns, and **14.2%** reject retained AI memory altogether (only **14.7%** want centralized organizational memory control vs. **53.6%** wanting personal-only control).
   - **Vendor Cloud Agent Storage Caveat:** Grok Build (formerly Cursor) documentation notes that while Privacy Mode enforces ZDR for LLM requests, **Cloud Agents require storing encrypted repository copies** in isolated VMs—creating a hard security opt-out for strict zero-storage enterprises.
   - **Frontier Model ZDR Exemptions:** GitHub Copilot maintains ZDR with OpenAI, but GitHub's model hosting docs warn that newer Anthropic **Claude Fable 5.x** models retain prompts/outputs by default for safety classifiers unless an enterprise obtains a time-bound ZDR exemption (through end of 2026) or Enterprise Frontier Safeguards (EFS). Anthropic's Privacy Center (`2026-10-15`) confirms ZDR for Claude Code for Enterprise is **subject to Anthropic approval** and excludes legal/misuse exceptions.
3. **EU Data Residency Infrastructure Surcharge:**
   - GitHub Enterprise Cloud Copilot with Data Residency supports **US** and **EU** regional inference/telemetry isolation, but imposes a **10% increase on AI credits consumption** to cover regional compliance infrastructure costs.

---

## 4. Pricing & Top-Down Benchmarks (Methodology Comparison)

### 4.1 Pricing & ARPU Shift (`$228` Low / `$468` Base / `$960` High)
- **GitHub Copilot Organizational Pricing** (`docs.github.com`, accessed `2026-12-02`):
  - **Copilot Business:** **$19 USD/seat/month** (`$228/yr`), including 1,900 AI credits/month.
  - **Copilot Enterprise:** **$39 USD/seat/month** (`$468/yr`), including 3,900 AI credits/month and priority premium model access.
  - **Copilot Access:** `$0` for GitHub Enterprise Cloud license holders (`$10/user/mo` standalone) with pure metered AI credit billing.
  - Because GitHub replaced legacy premium requests with token-based **AI credits** in June 2026 (at $0.01/credit) and charges **+10% credits** for US/EU Data Residency, enterprise blended ARPU for heavy agentic teams easily scales above list seat rates toward **$80+/seat/month ($960/year)**.

### 4.2 Top-Down Comparables & Methodology Differences
| Comparable | Value (USD) | Scope & Date | Methodology & Caveats |
|---|---|---|---|
| **Cursor (Anysphere) Enterprise B2B ARR** | **$2,600,000,000** | Global enterprise (~75% of >$4B total ARR), June 2026 ([Dealroom](https://dealroom.co/news/134107-cursor-tops-4b-annualized-revenue-june-2026/)) | Single-vendor global B2B run-rate; includes non-US/non-EU enterprise customers and SMBs/mid-market teams. |
| **Cursor (Anysphere) Total Global ARR** | **$4,000,000,000+** | Global all-segment annualized revenue, June 2026 ([Dealroom](https://dealroom.co/news/134107-cursor-tops-4b-annualized-revenue-june-2026/)) | Corroborated by SpaceX Q3 2026 filing booking **$608M** Cursor revenue in ~47 days (Aug 14–Sep 30, 2026, per [SecondTalent](https://www.secondtalent.com/resources/cursor-statistics/)). Global & includes individual prosumers. |
| **Gartner 2026 Magic Quadrant** | **>70% engineer reliance by 2028** | Global enterprise software engineers ([GitHub/Gartner](https://github.com/resources/whitepapers/gartner-magic-quadrant-and-critical-capabilities-for-ai-code-assistants), `2026-05-22`) | Penetration benchmark only; Gartner's full dollar market sizing report is behind a 403/paywall and excluded from unverified numerical claims. |

**Why Top-Down Global Vendor Revenues Diverge from US+EU Enterprise Bottom-Up Seat Sizing:**
1. **Geographic Scope:** Global ARR (Cursor >$4B, plus unbundled Copilot and Claude Code enterprise spend) includes APAC, UK, Canada, and LatAm alongside US + EU.
2. **Seat vs. Token/Credit Expansion:** Pure list seat math ($228–$468/yr) understates actual enterprise spend where autonomous coding agents drive substantial token/credit overages ($80–$200+/user/mo in heavy deployments).
3. **Methodology Discipline:** Denylisted SEO market-research mills (which frequently fabricate multi-decade CAGR curves from opaque inputs) were completely excluded.

---

## 5. `claims_sizing.json` Key Mapping for `sizing_inputs.json`

| `sizing_inputs.json` `source_ref` | Claim Index (`claims_sizing.json`) | Source & Excerpt Anchor |
|---|---|---|
| `claims_sizing:population_us_devs` | Claim #1 (`E#` TBD) | O*NET / BLS 15-1252.00 — 1,717,800 US Software Developers |
| `claims_sizing:adoption_so26_standardized` | Claim #9 (`E#` TBD) | Stack Overflow 2026 — 51.4% orgs standardized on approved AI tools |
| `claims_sizing:pricing_copilot_enterprise` | Claim #22 (`E#` TBD) | GitHub Docs — Copilot Business ($19/mo) & Enterprise ($39/mo) |
| `claims_sizing:topdown_cursor_enterprise_arr` | Claim #23 (`E#` TBD) | Dealroom (June 2026) — Cursor >$4B total / ~$2.6B enterprise ARR |
