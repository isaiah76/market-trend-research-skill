# Competitor & Pricing Teardown: SOC 2 / ISO 27001 automation for <50-person AI startups

- Role: `competitor-pricing` (Wave 1), mode `deep`
- Accessed: 2026-12-02
- Claims file: `work/claims_competitors.json` (41 claims). All 41 excerpts were checked locally against the fetched page text with the same matcher `check_citations.py` uses.
- Web searches used: 8 of 10. Fetches ran sequentially, one host at a time.

## Headline pricing floors (12-month, smallest headcount band, platform only unless stated)

| Vendor | Public floor | Source type | Audit included? |
|---|---|---|---|
| Vanta | $14,000 Essentials, 1-20 employees (AWS Marketplace); YC-only first year $7,200 (<$1M ARR or <20 headcount) or $9,000 | Vendor AWS listing; YC company page | No. Auditor network or bring your own auditor |
| Drata | $15,000 Foundation, 1-50 FTE (AWS); $10,000 "SOC 2 Jumpstart" with Riveron onboarding (AWS) | Vendor AWS listings | No. Audit fee not listed |
| Sprinto | $7,500 Starter Platform (≤100 employees) + $2,000 first framework (AWS) | Vendor AWS listing | No. Network auditor access |
| Secureframe | "Starting at $7,500/year" (site); AWS requires $7,500 platform + $7,500 first framework = $15,000 | Official site + vendor AWS listing | No. Audit partner network |
| Thoropass | $8,700 platform incl. first framework + $5,800 SOC 2 audit subscription (AWS) | Vendor AWS listing | Yes. Thoropass is a licensed audit firm; audit sold as a separate subscription |
| Oneleet | Quote only | Official pricing page | Audit support + in-house pentest bundled (YC page) |
| Delve | No pricing page (`/pricing` 404) | n/a | n/a |
| Comp AI | Quote only (Cloud); Community Edition free, AGPLv3 self-host | Official pricing page; GitHub | Optional audit/pentest in quote |
| Probo | Open source free (MIT, self-host); Cloud / Done-for-you are quote only | Official pricing page | Done-for-you books and manages the audit |

Buyer data (Vendr, archived snapshots): Vanta median buyer pays $20,000 (372 purchases, 2026-08-12 capture). A 1-50 employee company pays $12k-$25k for one framework. Drata median is $24,869 (225 purchases, 2026-07-04 capture); under 50 employees pays $12k-$25k, excluding auditor fees. SOC 2 audit fees run $8k-$25k+ and ISO 27001 audits $15k-$40k+, outside the platform fee.

**Implication:** a <50-person AI startup's realistic year-1 TCO is a platform fee of about $7.5k-$15k list (lower with YC or partner discounts), plus a separate audit of about $8k-$25k, plus a pentest where needed. Only Thoropass (and Probo's Done-for-you tier) publicly prices audit and platform together.

---

## Vanta
- **Packaging & list pricing:** Four tiers: Essentials, Plus, Professional (marked "Most popular") and Enterprise. The site shows no dollar prices ("get personalized pricing"). Vanta's own AWS Marketplace listing (12-month, 1-20 employees) prices Essentials at $14,000, Plus at $21,500 and Professional at $23,000. Modules cost extra: Trust Center $6,000, Trust Center Advanced $10,000, Questionnaire Automation (144/yr) $10,000, Questionnaire Automation Advanced (288/yr) $16,000, Customer Trust Management bundle $22,250, TPRM (up to 50 vendors) $13,600 and AWS FTR module $7,500. The listing says larger headcounts move into higher price bands.
- **Usage traps & hidden fees:** Audit not included. Pricing steps up by employee band. Extra frameworks cost $5,000 each, per the YC page. Questionnaire volume is capped (25/yr on Plus, 144/yr on Professional). Vendr reports one-time implementation fees of $2k-$10k on some quotes and multi-year terms with 10-25% discounts (archived, not cited as a claim).
- **Startup programs:** YC-only first-year pricing: Essentials $7,200 (<$1M ARR or <20 headcount) or $9,000, and Plus $9,600 or $12,000. In Feb 2025 (archived) the YC offer was a flat 25% discount. It is now a fixed first-year price list, and the YC page says "first-year" explicitly, so renewal reverts to standard pricing.
- **Recent launches (last 30-90 days):** On 2026-11-12, a "Vanta Delivers" batch of posts covered the Vanta Agent, autonomous vendor assessments and risk quantification. Vanta also announced a definitive agreement to acquire Pillar Security (runtime AI security). AI Governance will be a **separately paid** offering starting in January: AI inventory in January, guardrails and red teaming in 2027. It is mapped to ISO 42001 and NIST AI RMF.
- **Capability gaps (AI stack):** The OpenAI integration covers account/access monitoring only (active-employee accounts, deprovisioning, access reviews). The Anthropic integration page (`vanta.com/integrations/anthropic`) is an empty stub with placeholder "Lorem ipsum" text. No integration pages exist for Pinecone, AWS Bedrock or Hugging Face (`/integrations/<name>` returned 404). Runtime AI-agent evidence (what an agent accessed or did) is not shipped today and is on a 2027 roadmap.

## Drata
- **Packaging & list pricing:** The site shows Foundation / Advanced / Enterprise across Compliance and Assurance tracks with no dollar prices (read via the harness WebFetch tool; plain `curl` got 403). The AWS Marketplace listings are both sold by Drata: Foundation Package for 1-50 FTE at $15,000 per 12 months, and "SOC 2 Jumpstart" at $10,000 for one year (one SOC 2 framework, onboarding by partner Riveron).
- **Hidden fees:** Vendr says its ranges "exclude third-party auditor fees". The Foundation package is scoped to 1-50 FTE, so crossing 50 FTE forces a re-quote.
- **Startup programs:** Mercury Perks offers 30% off the first Drata contract, "Not valid for renewals". A search snippet said a third-party tracker lists Drata's own startup program as discontinued. That is unverified and was not cited.
- **Recent launches:** The changelog (drata.com/updates) shows routine Nov 14-20, 2026 items: vendor-owner emails, links to evidence from Audit Hub requests, and Atlassian access-review fixes. Drata MCP was first released as invite-only early access on 2025-07-04 (historical). Its pricing page links AI Governance ("Discover, monitor, and govern all your AI agents") and lists ISO 42001 as a framework.

## Sprinto
- **Packaging & list pricing:** The live page returned 403, so this uses the Wayback capture from 2026-11-04. The Foundation tier is "For startups on their first certification" with "Contact sales"; Growth is also quote-only. The AWS listing sold by Sprinto GRC has a Starter Platform at $7,500 per 12 months (≤100 employees), plus a required first framework at $2,000 (SOC 2, ISO 27001, HIPAA, CPRA or GDPR). A second listing (Sprinto Technology Private Limited, "IN") showed a confusing table (Starter ≤25 employees $8,500; Professional ≤200 employees $4,500) and was **not** cited.
- **AI capability:** The Foundation tier lists AI Governance (AI systems inventory, AI system reviews, AI risk assessments) and ISO 42001.
- **Startup program:** The archived nav links "Sprinto for Startups" and "AI Compliance Kit for Startups". No public discount terms were found.

## Secureframe
- **Packaging & list pricing:** The site lists Fundamentals "Starting at $7,500/year"; Complete and Defense are quote-only. On AWS, the Platform SKU (≤100 employees) costs $7,500 and the First Framework SKU another $7,500, so a single framework costs $15,000 per 12 months. The site's $7,500 "starting" figure is the platform SKU alone.
- **Pricing history:** In the 2025-01-23 Wayback capture, Fundamentals had no public price ("Get a quote"). The public $7,500 floor appeared later.
- **Startup discounts:** The AWS listing says "Customers with less than 10 employees are eligible for additional discounts."
- **Recent launches:** A hosted MCP server launched 2026-08-05 for all users (Claude Desktop, Claude Code, Cursor). The other recent push is CMMC/defense, which is not relevant to AI startups.
- **AI-stack gap:** `secureframe.com/integrations/{openai,anthropic,pinecone}` all returned 404.

## Thoropass
- **Packaging & pricing:** `thoropass.com/pricing/` redirects to the homepage, whose FAQ says pricing is a tailored quote that reflects both software and audit. Its AWS listing (sold by Thoropass) shows a platform subscription including the first framework from $8,700 and a SOC 2 audit subscription from $5,800, both per 12 months.
- **Differentiator:** Thoropass is a licensed audit firm that delivers the audit itself. It advertises evidence linking via "API or MCP server" and lists ISO 42001.

## Oneleet (YC S22, team size 75)
- Quote-only pricing page ("Get a custom quote tailored to your needs"). Its framework picker includes ISO 42001 and EU AI Act.
- Bundles automation, in-house penetration testing, audit support and continuous monitoring. Its YC launch post attacks incumbents for "unpredictable pricing that keeps changing" (vendor framing, not cited as evidence).
- Funding: the YC page links TechCrunch "Oneleet raises $33M" (Oct 2, 2025, historical; not fetched or cited).

## Delve
- Markets "AI agents" for evidence collection and lists ISO 42001. No pricing page (`delve.co/pricing` 404).
- **Credibility event:** In March 2026 an anonymous Substack made allegations against Delve. On 2026-03-24 Delve posted that it "does not fake evidence", and offered customers a no-cost re-audit by an independent AICPA-accredited auditor, a free pentest, and auditor engagement letters. Its blog also shows "Response to Misleading Claims" (2026-03-20) and "Delve sets the record straight on anonymous attacks" (2026-04-03).
- The YC company page `ycombinator.com/companies/delve` returned **404** on 2026-12-02, even though search still indexes it. We did not infer why.

## Comp AI
- Quote-only Cloud pricing, scoped by frameworks, headcount, timeline, and whether audit or pentest is included. Community Edition on GitHub (`trycompai/comp`, about 2.2k stars, last push 2026-12-01) is free, AGPLv3 and self-hostable. The repo tagline is "Vanta & Drata Alternative".
- Funding: $34M Series A led by Roo Capital and Grand Ventures (TechCrunch, 2026-09-17), $37.5M raised in total. It also offers AI-powered pentesting. Its stated wedge is continuous monitoring of AI agents' permissions and accountability after the audit.

## Probo (YC Spring 2025, team size 6)
- Open source, MIT, self-host for free, with API, webhooks, CLI and MCP. Probo Cloud (managed, adds a trust center) and "Done for you" (a dedicated compliance officer who runs the program and books and manages the audit) are quote-only.
- ISO 42001 is included on every tier. Its YC launch claims 39 companies in its first 2 months. GitHub `getprobo/probo` has about 1.6k stars, last push 2026-12-02.

## Agency (YC W22, team size 50)
- AI plus forward-deployed engineers who run the compliance program **on top of** Vanta/Drata. It owns a separate licensed CPA firm, Auditsuisse, which does not audit Agency Comply customers. Its AWS listing (sold by Agency) shows ambiguous SKUs ($600 GRC platform subscription, $600 containers, $8,500 GRC platform subscription), which were not cited. Agency also publishes "Vanta pricing" and "Drata pricing" SEO pages. Those are competitor-authored and were **not** used.

---

## Cross-vendor capability audit (AI-native stack)
- **Shipped by incumbents (last 90 days):** Secureframe hosted MCP server (Aug 2026). Vanta Agent and autonomous vendor assessments (Nov 2026). Drata changelog items are routine. Every incumbent and most challengers now *list* ISO 42001.
- **Still unaddressed or roadmap-only:**
  1. Evidence from LLM providers beyond seat/access management. Vanta's OpenAI integration is access-only, its Anthropic page is a stub, and Secureframe has no OpenAI or Anthropic integration page.
  2. No vendor integration pages were found for vector DBs or inference platforms (Pinecone, Bedrock, Hugging Face) at Vanta or Secureframe.
  3. Runtime AI-agent evidence (what an agent accessed or did, guardrail violations). Vanta says guardrails and red teaming arrive in 2027 as a paid add-on. Comp AI positions this as its wedge but publishes no shipped feature detail.
  4. Transparent all-in (platform + audit) pricing for <50-person teams exists only at Thoropass (AWS) and in Probo's quote-only Done-for-you tier.
- **Lock-in levers:** YC-exclusive first-year pricing (Vanta), partner-bank discounts (Mercury/Drata, first contract only), AWS Marketplace purchasing (counts toward AWS spend commitments), and trust-center modules sold as add-ons.

## Unresolved Gaps
- **SEC Form D (funding):** Direct `curl` to `https://www.sec.gov/cgi-bin/browse-edgar?company=<name>&type=D` returned **403** for Oneleet, Comp AI, Delve and Probo. No User-Agent was spoofed. The harness WebFetch tool reached EDGAR: company search "oneleet" returned "No matching companies". EDGAR full-text search for Form D found only SPV filings: "Network VC Syndicate Fund LLC Series Oneleet" (CIK 0002026758, 2024-07-05) and "Roo Capital Comp AI Holdings, LLC" (CIK 0002146427, 2026-08-25). Neither is the issuer's own filing, so neither was cited. "Delve Technologies" returned 0 hits. The search query `site:sec.gov "Form D" Oneleet OR "Comp AI" OR Delve compliance OR Probo OR Vanta OR Drata` found no issuer filings. Manual check: EDGAR company search under each startup's legal entity name.
- **Drata official pricing page:** `curl` got **403**, the harness WebFetch read it, and it has no prices. No claim was cited from it.
- **Sprinto live pricing page:** **403** to both `curl` and WebFetch (truncated). The Wayback capture 20261104143427 was used instead.
- **Vendr marketplace (Vanta, Drata):** live pages returned **403**. Wayback captures 20260812211109 and 20260704163548 were used.
- **Delve pricing and YC page:** `delve.co/pricing` 404, `ycombinator.com/companies/delve` 404. No public Delve list price was found.
- **Comp AI YC page:** `ycombinator.com/companies/comp-ai` 404 (slug may differ).
- **Contact Sales, no public list price found:** Vanta (site), Drata (site), Sprinto (site), Thoropass (site), Oneleet, Comp AI Cloud, Probo Cloud/Done-for-you, Delve. AWS listings fill this gap for Vanta, Drata, Sprinto, Secureframe and Thoropass only.
- **Year-2 renewal escalation:** No primary source quantifies renewal uplift. The only evidence is that discounts are first-year/first-contract only (Vanta YC page, Mercury/Drata). The search snippets of competitor-authored pages ("2-3x renewal quotes") were not fetched or cited. Manual check: practitioner posts (voice-of-customer role).
- **No 429/503 responses** were encountered, so no retries were needed.
- Searches run (8): "Vanta Drata pricing startups SOC 2 December 2026"; `site:aws.amazon.com/marketplace/pp Vanta OR Drata OR Secureframe OR Sprinto compliance`; `site:ycombinator.com/companies SOC 2 ISO 27001 compliance automation`; "Vanta OR Drata OR Secureframe launches November 2026 AI agent MCP compliance"; `site:sec.gov "Form D" ...`; `site:aws.amazon.com/marketplace Sprinto OR Thoropass OR Oneleet OR Secureframe 12-month contract`; `site:ycombinator.com/launches SOC 2 compliance AI agents evidence 2026`; "Drata startup program discount official site drata.com startups SOC 2 price".
