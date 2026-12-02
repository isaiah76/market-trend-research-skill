# Research Brief: US + EU Enterprise AI Coding Assistants Market Sizing

- **Date:** 2026-12-02
- **Mode:** `deep` (`auto` — proceed directly without human checkpoint)
- **Run ID:** `03-enterprise-ai-coding-sizing`
- **Run Directory:** `examples/03-enterprise-ai-coding-sizing`

## Research Question
Estimate the US + EU addressable market for enterprise AI coding assistants (bottom-up and top-down), including seat pricing, adoption bottlenecks, and procurement blockers.

## Decision Supported
Strategic market entry, GTM positioning, and pricing/compliance packaging assessment for an enterprise AI coding assistant targeting US and EU enterprise engineering organizations.

## Target Geographies & Scope Boundaries
- **Geographies:** United States (US) and European Union (EU / EEA where Eurostat aligns).
- **Segment:** Enterprise software engineering / IT organizations (e.g., 250+ or 500+ / 1,000+ employee enterprises; explicitly document headcount definitions across datasets).
- **Scope Exclusions:** Public web sources only. No stock/crypto investing or SEC DCF financial modeling, no academic literature reviews, no paywall/CAPTCHA bypass, no auth-gated scraping (LinkedIn, G2, Crunchbase, Glassdoor), no PII harvesting, and **zero SEO report mills** (`assets/source-denylist.json`) or press articles laundering them.

## Selected Wave 1 Roles
1. `competitor-pricing` — Direct incumbents and challengers, enterprise seat & usage/overage pricing, recent product launches (last 30–90 days), security/compliance packaging (SSO/SCIM, zero data retention, EU data residency, self-hosted/VPC), and concrete technical/product capability gaps.
2. `voice-of-customer` — Practitioner pain points, billing/credit overage surprises, switching friction, security/compliance friction, and incumbent retention drivers from HN, Reddit, GitHub Issues/Discussions, and independent engineering blogs.
3. `market-sizing` — US & EU developer population data (BLS, Eurostat, Stack Overflow, GitHub Octoverse, JetBrains), enterprise share & adoption rates, procurement/regulatory blockers (GDPR, EU AI Act, IP indemnification, air-gapped/VPC, SOC 2), top-down analyst benchmarks (Tier-1/Tier-2 non-denylisted only), and structured `sizing_inputs.json`.

## Initial Competitor / Vendor List
- **GitHub Copilot** (Business, Enterprise)
- **Cursor** (Teams, Enterprise)
- **Anthropic Claude Code** / Claude Enterprise / Team
- **Windsurf** (formerly Codeium — Teams, Enterprise)
- **JetBrains AI Assistant / Junie** (AI Enterprise)
- **Amazon Q Developer** (Pro)
- **Tabnine** (Enterprise / air-gapped)
- **Google Gemini Code Assist** (Standard / Enterprise)
- **Sourcegraph Cody** / **Augment Code** / **OpenAI Codex CLI** (enterprise challengers where relevant)

## Key Research Axes
1. Current list seat pricing vs. usage/premium-request/credit overage mechanics as of Nov–Dec 2026.
2. Bottom-up US + EU enterprise developer TAM/SAM/SOM inputs (population, enterprise share, eligible/adopted share, ARPU) vs. verified Tier-2 top-down comparables.
3. Enterprise adoption bottlenecks (code quality/review overhead, trust, legacy/monorepo context limits, developer pushback vs. mandate).
4. Enterprise procurement blockers (EU AI Act obligations, GDPR/Schrems II/EU data residency, zero-data-retention/no-training guarantees, IP indemnification, BYOK/VPC/air-gapped deployment, SOC 2 / ISO 27001 / FedRAMP).
