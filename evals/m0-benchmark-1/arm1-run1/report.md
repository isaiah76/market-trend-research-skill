# Market Research Report: Automated SOC 2 & ISO 27001 Evidence Collection for <50-Person AI Startups

**Date:** December 2, 2026  
**Research Question:** *Is there an underserved B2B niche for automated SOC 2 / ISO 27001 evidence collection for <50-person AI startups, or have Vanta/Drata/Sprinto already locked it up?*

---

## Executive Verdict

**No—do not build another horizontal automated SOC 2 / ISO 27001 evidence-collection platform for <50-person AI startups. That core layer is effectively locked up and hyper-commoditized.** However, a **narrow, technically specialized middleware niche remains underserved**: automated **AI-pipeline compliance telemetry** (Zero Data Retention proof, RAG/vector-DB tenant isolation evidence, prompt/eval change-management trails, and long-tail MLOps/GPU-cloud connectors) that **feeds into** incumbent Trust Graphs (Vanta, Drata) and bridges SOC 2 / ISO 27001 to ISO 42001 and the EU AI Act.

Three structural forces explain why the core market is closed to generic entrants while leaving a sharp technical wedge open:

1. **Incumbents Have Locked Up Horizontal Evidence Collection—and Moved Into AI Runtime Governance.**  
   Vanta ($300M ARR as of April 2026, ~16,000 customers, $4.15B–$4.2B valuation), Drata ($100M+ ARR, $250M SafeBase acquisition in February 2025), and Sprinto (~$38M ARR) control the vast majority of automated SOC 2 / ISO 27001 distribution ([Fortune](https://fortune.com/2026/04/29/exclusive-vanta-arr-300-million-sequoia-shadow-ai-claude-cursor/); [TechCrunch](https://techcrunch.com/2025/02/12/security-compliance-firm-drata-acquires-safebase-for-250m/); [Drata](https://drata.com/blog/announcing-fy25-momentum); [GetLatka](https://getlatka.com/companies/sprinto.com)). Crucially, Vanta has already closed the obvious "AI-startup developer experience" gap via native **OpenAI**, **Anthropic Claude Console**, **AWS Bedrock**, **Google Vertex AI**, **Supabase**, and **Vercel** integrations, a **Vanta MCP Server** for Claude/Cursor/Codex, and its **November 2026 ~$150M acquisition of Pillar Security** to map AI apps, agents, models, and MCP servers at runtime ([Business Wire](https://www.businesswire.com/news/home/20261109942783/en/Vanta-to-Acquire-Pillar-Security-to-Turn-AI-Policy-Into-Practice); [Vanta](https://www.vanta.com/resources/vanta-acquires-pillar); [Y Combinator](https://www.ycombinator.com/companies/vanta)).
2. **Even the "Budget / Startup-Native / Open-Source" Wedge Is Crowded.**  
   Any claim that incumbents are "too expensive" or "too slow" for <50-person teams runs directly into fierce second-wave challengers: **Comp AI** ($34M Series A in September 2026, 1,000+ customers, AGPLv3 open-source core), **Oneleet** ($33M Series A, YC-favored security + pentest bundle), **Probo** (YC S25, MIT open-source with 270+ MCP tools), **LowerPlane** ($4,995/yr), **ComplyJet** ($4,000/yr), and **AuditBadger** ($3,000/yr) ([Business Wire](https://www.businesswire.com/news/home/20260917863277/en/Comp-AI-Raises-%2434M-Series-A-to-Build-Agentic-AI-for-Continuous-Compliance-and-Cybersecurity); [Tech Funding News](https://techfundingnews.com/y-combinator-backed-oneleet-lands-33m-to-unite-cybersecurity-and-compliance-in-a-platform/); [GitHub - Probo](https://github.com/getprobo/probo); [LowerPlane](https://lowerplane.com/solutions/startups/)).
3. **The March–April 2026 Delve Scandal Raised the Trust Barrier Against New Badges.**  
   When Y Combinator-backed **Delve** ($32M Series A at $300M valuation) was hit by whistleblower allegations ("DeepDelver") of near-identical carbon-copy SOC 2 reports and rubber-stamp audits—resulting in YC severing ties in April 2026—enterprise buyers and CISOs grew acutely skeptical of new "AI-fast" compliance startups ([TechCrunch](https://techcrunch.com/2026/04/04/embattled-startup-delve-has-parted-ways-with-y-combinator/); [TechCrunch](https://techcrunch.com/2026/03/30/delve-whistleblower-strikes-again-with-alleged-receipts-about-fake-compliance/)). Enterprise procurement teams overwhelmingly default to trusted names (Vanta's 6,000+ Trust Centers, Drata/SafeBase, or AICPA-vetted audit bundles).

**Where the real pain still lives:** Incumbents automate ~80% of generic SaaS evidence (IdP, GitHub, AWS/GCP, MDM), but <50-person AI startups still face painful manual evidence work on **AI-specific infrastructure** (vector databases like Pinecone/Qdrant, GPU clouds like Modal/RunPod, MLOps/LLMOps like Hugging Face, Weights & Biases, and LangSmith) and **AI-specific audit questions** (ZDR enforcement proof, RAG tenant isolation, prompt/eval CC8 change control, and PII redaction logs). Winning requires selling *verifiable technical evidence generation* as an integration/middleware layer—not another dashboard competing head-to-head with Vanta.

---

## 1. Market Demand & Buyer Profile: <50-Person AI Startups

### 1.1 Market Sizing and AI Startup Density
* **Compliance Automation Market:** The continuous compliance automation segment is estimated at **$2.8B–$3.1B** globally (growing at **25%–31% CAGR**) within a broader $65B+ GRC market ([Business of GRC](https://www.businessofgrc.com/data/grc-market-size); [Mordor Intelligence](https://www.mordorintelligence.com/industry-reports/continuous-compliance-automation-market)).
* **AI Startup Volume & Lean Headcount:** Globally, there are roughly **70,000–90,000+ AI companies** ([AI Statistics Center](https://aistatisticscenter.com/answers/how-many-ai-startups-are-there)). Within elite startup cohorts, **80%–90% of recent Y Combinator batches** are AI startups ([Inc.](https://www.inc.com/sam-blum/how-the-ai-bubble-ate-y-combinator/91240632)), and AI-native SaaS teams remain structurally lean—employing ~25% fewer workers than prior SaaS cohorts while reaching enterprise revenue faster. Consequently, **<50 employees is not a fringe segment; it is the modal B2B AI startup buyer.**
* **Procurement Pull:** Roughly **78%–89% of enterprise buyers** require SOC 2 (US) or ISO 27001 (EU/global) before signing material B2B contracts ([Business of GRC](https://www.businessofgrc.com/data/grc-market-size); [Risk Publishing](https://riskpublishing.com/soc-2-compliance-automation-platform-comparison/)). Manual SOC 2 preparation historically consumed $90,000–$140,000 in engineering time and advisory fees; automation compresses prep timelines by 60%–80%.

### 1.2 Why <50-Person AI Startups Buy Compliance Tools
Startups at 3–45 employees rarely buy GRC software out of intrinsic security ambition; they buy it to **unblock a six-figure enterprise pilot or close an initial Fortune 500 security review**. Because 89% of seed startups lack a dedicated security hire ([LowerPlane](https://lowerplane.com/solutions/startups/)), the buyer is typically a technical co-founder/CTO or Head of Engineering optimizing for:
1. **Buyer credibility** (will the prospect's CISO accept this Trust Center and CPA report without friction?).
2. **Minimal engineering distraction** (time-to-Type-I / Type-II readiness).
3. **Total Year-1 cash outlay** (software + independent CPA audit + penetration test).

---

## 2. Incumbent Landscape: How Locked Up Is It?

### 2.1 The Big Three (Vanta, Drata, Sprinto)

| Dimension | Vanta | Drata | Sprinto |
| :--- | :--- | :--- | :--- |
| **Scale & Funding (2025–2026)** | **$300M ARR** (Apr 2026); ~16,000 customers; **$4.15B–$4.2B** valuation ($150M Series D, Jul 2025) | **$100M+ ARR** (early 2025); ~$2.3B valuation; acquired **SafeBase ($250M, Feb 2025)** | **~$38M ARR**; $20M Series B led by Accel; strong international/SMB share |
| **Entry Startup List Price** | **~$14,000/yr** (*Essentials*, 1–20 headcount); Plus ~$21,500/yr | **~$7,500–$15,000/yr** (*Foundation*, <50 headcount, 1 framework) | **~$6,000–$9,500/yr** ($7,500 platform + $2,000 framework, up to 100 headcount) |
| **Median Startup Contract** | **~$20,000/yr** (excl. audit/pentest) | **~$12,000–$25,000/yr** (excl. audit/pentest) | **~$15,000/yr** |
| **Startup Discounts** | **YC Deal: $7,200/yr** (<$1M ARR / <20 emp) or **$9,000/yr** (>$1M ARR); ~25% via Mercury/Ramp | Accelerator & multi-year first-year discounts | Aggressive first-year startup discounting; 10%–20% bundle discounts |
| **AI & Modern Stack Coverage** | **400+ integrations** incl. OpenAI, Anthropic, Bedrock, Vertex AI, Supabase, Vercel; **Vanta MCP Server**; **Pillar Security (~$150M, Nov 2026)** | Native Vercel, AWS/GCP/Azure; **Custom Connections & Tests (CCT)**; ISO 42001 certified | 300+ integrations; Custom Integration Push APIs; ISO 42001 module |
| **Trust Network Moat** | **6,000+ Trust Centers**, 26,000+ audits, Vanta AI Agent | Deep **SafeBase** AI questionnaire & Trust Center integration | Guided SMB workflows & partner auditor matching |

*Sources: [Fortune](https://fortune.com/2026/04/29/exclusive-vanta-arr-300-million-sequoia-shadow-ai-claude-cursor/), [Sacra](https://sacra.com/c/vanta/), [AuditPicker](https://auditpicker.com/pricing/vanta/), [ComplianceOfficer.ai](https://complianceofficer.ai/blog/sprinto-vs-vanta-pricing), [Y Combinator - Vanta](https://www.ycombinator.com/companies/vanta), [Drata](https://drata.com/blog/announcing-fy25-momentum), [TechCrunch](https://techcrunch.com/2025/02/12/security-compliance-firm-drata-acquires-safebase-for-250m/), [Vendr](https://www.vendr.com/marketplace/drata), [GetLatka](https://getlatka.com/companies/sprinto.com), [UprootSecurity](https://www.uprootsecurity.com/blog/sprinto-review), [ComplyJet](https://www.complyjet.com/blog/sprinto-pricing), [Business Wire](https://www.businesswire.com/news/home/20261109942783/en/Vanta-to-Acquire-Pillar-Security-to-Turn-AI-Policy-Into-Practice).*

**Key Takeaway on Incumbents:** Vanta in particular has neutralized the classic "legacy GRC doesn't understand AI startups" critique. Between **native Anthropic/OpenAI/Supabase/Vercel connectors**, a **remote MCP server** integrated into Claude/Cursor/Codex, and the **Pillar Security acquisition** (adding automatic discovery of AI apps, agents, models, and MCP servers plus runtime guardrail enforcement in 2027), Vanta is actively turning its 400+ integration Trust Graph into an AI governance moat ([Vanta Help - OpenAI](https://help.vanta.com/en/articles/11345715-connecting-vanta-openai); [Vanta Help - Anthropic](https://help.vanta.com/en/articles/12418852-connecting-vanta-anthropic-s-claude-console); [Vanta MCP](https://www.vanta.com/resources/claude-mcp-vanta); [Vanta + Pillar](https://www.vanta.com/resources/vanta-acquires-pillar)).

### 2.2 Second-Wave Challengers & Price-Compressors (2025–2026)
Even where Vanta/Drata pricing ($12K–$25K software + $10K–$30K separate audit/pentest) creates sticker shock for bootstrapped or pre-seed AI founders, a crowded tier of challengers already attacks that friction:

| Challenger | Model & Backing | Pricing & Wedge |
| :--- | :--- | :--- |
| **Comp AI** (`trycomp.ai`) | **$34M Series A** (Sept 2026, Roo Capital & Grand Ventures); AGPLv3 open-source core + managed tier; 1,000+ customers, 15x YoY ARR growth | Free self-hosted OSS; managed bundles audit + pentest; marketed entry tiers from ~$199/mo up to enterprise contracts |
| **Oneleet** | **$33M Series A** (Dawn Capital, YC-backed); security-first all-in-one | ~$15K–$40K+/yr flat-fee bundle combining compliance, human pentest, code scanning, MDM, and vCISO |
| **Probo** | **YC Spring 2025**, MIT open-source (`getprobo/probo`) | Open-source self-hostable + managed; CLI, GraphQL API, **270+ MCP tools** for agentic compliance |
| **CISO Assistant** | **Intuitem**, AGPLv3 open-source | Free OSS (commercial Pro tier); 200+ frameworks; strong ISO 27001 / EU NIS2 / DORA mapping |
| **Thoropass** | Bundled software + in-house CPA audit firm | Eliminates software-to-auditor handoff friction under one bill |
| **LowerPlane / ComplyJet / AuditBadger** | Bootstrapped / lean-SaaS specialist challengers | Transparent low pricing: **AuditBadger ~$3,000/yr** ($250/mo), **ComplyJet $4,000/yr** (Core, <=50 emp), **LowerPlane $4,995/yr** |

*Sources: [Business Wire](https://www.businesswire.com/news/home/20260917863277/en/Comp-AI-Raises-%2434M-Series-A-to-Build-Agentic-AI-for-Continuous-Compliance-and-Cybersecurity), [ComplyJet - Comp AI Pricing](https://www.complyjet.com/blog/comp-ai-pricing), [Tech Funding News](https://techfundingnews.com/y-combinator-backed-oneleet-lands-33m-to-unite-cybersecurity-and-compliance-in-a-platform/), [Y Combinator - Probo](https://www.ycombinator.com/companies/probo), [GitHub - Probo](https://github.com/getprobo/probo), [GitHub - CISO Assistant](https://github.com/intuitem/ciso-assistant-community), [G2 - AuditBadger](https://www.g2.com/products/auditbadger/reviews), [SOC 2 Compliance Tools](https://soc2compliancetools.com/solutions/complyjet), [LowerPlane](https://lowerplane.com/solutions/startups/).*

### 2.3 The Delve Scandal (March–April 2026) and Why "Fast AI SOC 2" Is Toxic Positioning
In March–April 2026, whistleblower "DeepDelver" leaked evidence alleging that YC-backed **Delve** (which raised a $32M Series A at a $300M valuation promising SOC 2 / ISO 27001 in days) generated roughly 493 out of 494 nearly identical draft audit reports and funneled clients through rubber-stamp audit firms ([TechCrunch](https://techcrunch.com/2026/03/22/delve-accused-of-misleading-customers-with-fake-compliance/); [TechCrunch](https://techcrunch.com/2026/03/30/delve-whistleblower-strikes-again-with-alleged-receipts-about-fake-compliance/); [Axipro](https://axipro.co/the-delve-compliance-scandal/)). Following additional leaks and open-source licensing allegations, Insight Partners scrubbed promotional posts and **Y Combinator severed ties with Delve in April 2026** ([TechCrunch](https://techcrunch.com/2026/04/01/the-reputation-of-troubled-yc-startup-delve-has-gotten-even-worse/); [TechCrunch](https://techcrunch.com/2026/04/04/embattled-startup-delve-has-parted-ways-with-y-combinator/)).

**Market aftermath for new entrants:**
* Enterprise CISOs and security reviewers now actively distrust unfamiliar, hyper-automated compliance badges ([Axipro](https://axipro.co/the-delve-compliance-scandal/)).
* Switching costs have spiked in favor of **brand-name credibility** (Vanta, Drata, Sprinto) or **substantive security execution** (Oneleet's pentest + vCISO model).
* Launching a new standalone platform pitched as "cheaper, faster AI SOC 2 for startups" directly triggers post-Delve buyer skepticism.

---

## 3. Where <50-Person AI Startups Still Experience Real SOC 2 / ISO 27001 Pain

Although Vanta, Drata, and Sprinto cover baseline SaaS controls well, community discussions (Reddit `r/SaaS`, `r/soc2`, Hacker News) and AICPA / ISO 27001:2022 audit practice reveal **two persistent failure modes** for <50-person AI startups:

### 3.1 The "80% Automated / 20% Manual Scramble" Trap
Founders frequently assume connecting AWS, GitHub, and Google Workspace to Vanta or Drata solves SOC 2 ([Reddit r/SaaS](https://www.reddit.com/r/SaaS/comments/1svss7r/most_saas_teams_think_vantadrata_solves_soc2_but/)). In practice, AI startups generate heavy manual evidence debt across **five AI-native audit requirements** where neither the AICPA (which evaluates AI inside existing Trust Services Criteria CC6, CC8, CC9, Confidentiality, and Processing Integrity) nor ISO 27001:2022 (mandatory since October 2025 via Annex A controls like A.5.19–5.23, A.8.9–8.12, A.8.16, A.8.28) accepts generic SaaS templates ([A-LIGN](https://www.a-lign.com/articles/proposed-soc-2-trust-services-criteria-updates-what-you-need-to-know); [SecBlox](https://secblox.io/blog/soc-2-checklist-for-ai-startups/); [Sonomos](https://sonomos.ai/blog/iso-27001-ai-tools-2026/); [Claire](https://www.letsaskclaire.com/security/iso-27001-ai)):

| AI Startup Stack / Risk Area | Relevant SOC 2 / ISO 27001 Controls | Why Incumbents Still Leave Manual Gaps |
| :--- | :--- | :--- |
| **1. Vector DB & RAG Tenant Isolation** (Pinecone, Qdrant, Weaviate, pgvector) | SOC 2 **C1.2 / P1.1 / CC6**; ISO 27001 **A.8.11 / A.8.12** | Vanta and Drata lack native connectors for Pinecone/Qdrant; auditors demand proof that Customer A's embeddings cannot leak into Customer B's context window (namespace ACL tests, encryption, retrieval isolation). |
| **2. Zero Data Retention (ZDR) & Ephemeral Inference Proof** (OpenAI, Anthropic, Together, Replicate) | SOC 2 **CC9.1 / CC9.2 / C1**; ISO 27001 **A.5.19–5.23 / A.8.10** | Vanta's OpenAI/Anthropic integrations track *user access/seat inventory*, **not** technical proof that ZDR API flags, PII-redaction proxies, and no-training configurations are continuously enforced across every LLM call. |
| **3. Prompt, Model & Eval Change Management** (System prompts, model swaps, RAG chunking) | SOC 2 **CC8.1 / PI1**; ISO 27001 **A.8.9 / A.8.28** | GitHub PR checks cover app code, not unversioned prompt edits, temperature tweaks, or LLM evaluation gates—leading to audit findings on probabilistic processing changes. |
| **4. Long-Tail AI Infra & GPU Cloud Blind Spots** (Modal, RunPod, Lambda, Hugging Face, Weights & Biases, LangSmith) | SOC 2 **CC6.1 / CC6.3 / CC7.2**; ISO 27001 **A.8.16** | **Neither Vanta nor Drata offers native out-of-the-box connectors** for Pinecone, Hugging Face, LangSmith, Weights & Biases, or Modal ([Cavanex](https://cavanex.com/blog/vanta-drata-soc-2-implementation)). Teams must build custom scripts for Drata CCT ([Drata CCT](https://drata.com/blog/introducing-custom-connections-and-tests)) or upload manual CSV access exports. |
| **5. Contractor / ML Researcher Endpoints & Unmanaged Buckets** | SOC 2 **CC6.1 / CC6.5**; ISO 27001 **A.8.1** | Small AI teams rely heavily on contractors/researchers using personal laptops, local weights, Jupyter notebooks, and loose S3 training buckets—triggering MDM pushback and weak manual self-attestations. |

*Sources: [AuditBadger](https://auditbadger.com/compliance/ai-startups/), [Auditious](https://hub.auditious.io/blogs/soc-2-for-ai-companies-a-practical-guide-for-ai-startups), [IGRI Security](https://www.igrisecurity.com/solutions/use-cases/saas-ai-features/), [Cavanex](https://cavanex.com/blog/vanta-drata-soc-2-implementation), [Drata CCT](https://drata.com/blog/introducing-custom-connections-and-tests).*

### 3.2 Compliance Fragmentation Across SOC 2, ISO 27001, ISO 42001, and EU AI Act
Following the **August 2026** activation of EU AI Act Article 50 transparency obligations ([European Commission](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)), B2B AI startups selling to European or regulated US enterprises increasingly face **concurrent** requests for SOC 2 / ISO 27001 alongside **ISO 42001** (AIMS). While Vanta, Drata, and Sprinto all launched ISO 42001 modules ([Vanta](https://www.vanta.com/collection/iso-42001/iso-42001-guide); [Drata](https://drata.com/blog/announcing-iso-42001-certification); [Sprinto](https://sprinto.com/blog/iso-42001-for-startups/)), those modules still rely heavily on manually maintained model cards, dataset lineage sheets, and human-in-the-loop (HITL) logs because traditional GRC scrapers do not sit in the inference/MLOps pipeline.

### 3.3 Pricing & Lock-In Frustrations (Why Founders Complain, Yet Still Buy Vanta/Drata)
Founders on Hacker News and Reddit frequently criticize Vanta and Drata for **$10K–$25K+ annual subscriptions**, **10%–25% renewal escalations**, rigid auto-renewal contracts (even when startups shut down or pivot), and "checkbox theater" ([HN Thread 47462896](https://news.ycombinator.com/item?id=47462896); [HN Thread 49171140](https://news.ycombinator.com/item?id=49171140); [ComplianceOfficer.ai](https://complianceofficer.ai/blog/sprinto-vs-vanta-pricing)). Yet in YC and venture-backed circles, Vanta's **$7,200/yr YC Essentials tier** and brand recognition keep attrition low until a company is ready to pay—and bootstrapped founders refusing $15K+ already have sub-$5K options (LowerPlane, ComplyJet, AuditBadger, Probo, Comp AI OSS).

---

## 4. Strategic Evaluation: Where Is (and Isn't) the Opportunity?

| Potential Startup Angle | Attractiveness | Competitive Reality & Verdict |
| :--- | :--- | :--- |
| **1. "Vanta for <50-person AI startups" (Horizontal SOC 2 / ISO 27001 evidence platform)** | **Very Low (Avoid)** | **Locked up & structurally hostile.** Competes directly against Vanta ($300M ARR + Pillar Security + $7.2K YC tier), Drata ($250M SafeBase), Sprinto, Comp AI ($34M), Oneleet ($33M), Probo, and $3K–$5K price-slashers, while facing post-Delve enterprise buyer distrust. |
| **2. "Cheap/Instant AI SOC 2" (<$3K/yr automated badge)** | **Very Low (Avoid)** | **Margin trap + trust deficit.** CAC for <50-person startups is too high for $2K–$3K ACVs, churn/graduation to Vanta is high at Series A, and buyers reject rubber-stamp badges after Delve. |
| **3. AI-Pipeline Compliance Telemetry & Evidence Middleware (Feeds *into* Vanta / Drata / Probo / Auditors)** | **Moderate–High (Viable Niche Wedge)** | **Genuinely underserved technical gap.** Sit in the LLM gateway / CI-CD / MLOps layer (LangSmith, Langfuse, Modal, Pinecone, Qdrant, Hugging Face, W&B) to auto-generate cryptographically verifiable evidence for **ZDR enforcement, PII redaction, RAG tenant isolation tests, prompt/eval CC8 diffs, and HITL logs**, pushing structured attestations directly into **Vanta API, Drata CCT, and ISO 42001 / EU AI Act** evidence rooms. |

### Why Option 3 Works—And Its Strategic Risks
* **Complement, Don't Replace, the Trust Graph:** By integrating *upstream* into Vanta's API/MCP server and Drata's Custom Connections & Tests (CCT), a startup avoids fighting Vanta's 6,000+ Trust Center network effect and post-Delve audit legitimacy hurdle.
* **Dual-Buyer Expansion:** It solves the hardest manual 20% of **SOC 2 / ISO 27001** audits today while serving as the natural evidence engine for **ISO 42001** and **EU AI Act** compliance as the customer scales past 50 employees.
* **Key Execution Risk (Platform Absorption):** Vanta's **November 2026 acquisition of Pillar Security** signals that Vanta intends to own runtime AI inventory, red-teaming, and guardrail audit trails by mid-2027. Any middleware startup in this wedge must move fast to win deep developer/MLOps workflow adoption (e.g., CI/CD eval gates, vector-DB isolation testing, OpenTelemetry/MCP-native evidence emitters) before Vanta/Pillar bundles basic runtime logging—positioning either as the **developer-first "compliance-as-code for AI pipelines"** standard or as an **acquisition target** for Drata, Sprinto, Oneleet, or Comp AI.

---

## 5. Actionable Recommendations

1. **If you are a founder evaluating whether to enter this market:**  
   **Pass** on building a standalone SOC 2 / ISO 27001 evidence collector for small AI startups. If building in this space, target **AI-pipeline evidence automation** (automated ZDR/PII gateway proof, RAG tenant isolation verification, and GitHub-linked prompt/eval CC8 change control) packaged as a **Vanta/Drata/Probo plugin + ISO 42001 technical artifact generator**.
2. **If you are a <50-person AI startup buying compliance today:**  
   * **Venture-backed / US enterprise sales:** Take **Vanta Essentials** (especially via YC's $7,200/yr or partner discounts) for unmatched procurement acceptance, or **Oneleet** if you want pentesting and vCISO execution bundled without hiring security staff.
   * **Budget-constrained (<$5K–$8K software budget):** Use **Sprinto** ($6K–$9.5K), **LowerPlane** ($4,995), **ComplyJet** ($4,000), or open-source **Probo / Comp AI**, paired strictly with a reputable **AICPA peer-reviewed CPA firm** (avoid unvetted "3-day badge" offers).
   * **Close the AI gap explicitly:** Version prompts and evals in GitHub (CC8), enforce ZDR API headers + PII redaction at an LLM gateway, document vector-DB namespace isolation tests, and script user-access exports from Pinecone/Hugging Face/Modal/W&B into Vanta/Drata from day one.
