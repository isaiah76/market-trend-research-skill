<div align="center">

# market-trend-research-skill

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B%20stdlib%20only-3776AB.svg)](#installation)
[![Dependencies: None](https://img.shields.io/badge/Dependencies-None-brightgreen.svg)](#installation)

</div>

Multi-agent market research skill for **Claude Code, Antigravity, Codex, and OpenCode**. Splits competitor pricing, voice-of-customer, and market sizing across specialist roles, filters SEO report mills, verifies live source excerpts, and computes deterministic TAM/SAM/SOM math.

---

## Installation

Requires **Python ≥ 3.10**.

### Claude Code Plugin

```text
/plugin marketplace add isaiah76/market-trend-research-skill
/plugin install market-research@market-trend-research-skill
```

### Antigravity Plugin

```bash
git clone https://github.com/isaiah76/market-trend-research-skill.git ~/.gemini/config/plugins/market-research
```

Or install into project scope at `.agents/plugins/market-research`, or run `agy plugin install ./market-trend-research-skill` from a local clone.

### Via Npx

```bash
npx skills add isaiah76/market-trend-research-skill --skill market-research
```

---

## Usage

Use with `/market-research`:

- **Default:**
  ```text
  /market-research Compare Datadog, Grafana Cloud, Honeycomb, Sentry, Better Stack, and SigNoz on pricing traps and switching complaints
  ```
- **Quick sanity check:**
  ```text
  /market-research quick auto: Is there an underserved B2B niche for automated SOC 2 evidence collection for <50-person AI startups?
  ```
- **Resume an interrupted run:**
  ```text
  /market-research resume ./research/2026-12-02-dev-observability-pricing
  ```

### Output Structure

Outputs are written to `./research/<YYYY-MM-DD>-<slug>/`:

| Artifact                             | Purpose                                                                                                |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------ |
| `report.md`                          | Compiled decision memo (1,500–3,000 prose words) with injected URLs, tables, and Sources Index         |
| `evidence.json`                      | Canonical claim ledger with `published_date`, `accessed_date`, `excerpt_match`, and `freshness_status` |
| `sizing_inputs.json` / `sizing.json` | Audited sizing inputs and deterministic Low/Base/High TAM/SAM/SOM model _(when sizing is in scope)_    |
| `verify_report.log`                  | Gate pass/fail report and deterministic compilation telemetry                                          |
| `brief.md`                           | Approved run scope, specialist roles, and comparison axes                                              |
| `work/`                              | Raw Wave 1 role outputs, `checked_claims.json`, `verdicts.json`, and pre-compiled `report_draft.md`    |

---

## Live Audited Examples

Both benchmark runs below executed end-to-end with zero denylisted or laundered SEO-mill citations and passed `verify_report.py`:

| Benchmark                                                                                                              | Final Report                                                                           | Ledger & Math                                                                                                                                                                                                                      | Automated Gate Telemetry                                                                                                                                                                                                             |
| ---------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **6-Way Developer Observability Pricing Teardown** _(Datadog, Grafana Cloud, Honeycomb, Sentry, Better Stack, SigNoz)_ | [report.md](./examples/02-dev-observability-pricing/report.md) _(2,093 prose words)_   | [evidence.json](./examples/02-dev-observability-pricing/evidence.json) · [verify_report.log](./examples/02-dev-observability-pricing/verify_report.log)                                                                            | **`STATUS: PASS`** · `70` cited (`61` verified, `9` disputed) · `69/70` live excerpts matched · `47` current (≤30d), `15` recent (31–90d) · `0` denylist/laundered hits                                                              |
| **US + EU Enterprise AI Coding Assistants Sizing & Entry**                                                             | [report.md](./examples/03-enterprise-ai-coding-sizing/report.md) _(2,307 prose words)_ | [evidence.json](./examples/03-enterprise-ai-coding-sizing/evidence.json) · [sizing.json](./examples/03-enterprise-ai-coding-sizing/sizing.json) · [verify_report.log](./examples/03-enterprise-ai-coding-sizing/verify_report.log) | **`STATUS: PASS`** · `79` cited (`77` verified, `2` disputed) · **`79/79` live excerpts matched** · `61` current (≤30d), `11` recent (31–90d) · Base TAM `$1.59B` / SAM `$827.4M` (`$592.8M`–`$4.32B`) · `0` denylist/laundered hits |

_Note: Automated checks verify source traceability, excerpt presence, and arithmetic consistency—always spot-check linked primary sources for high-stakes decisions._

<details>
<summary><strong>M0 Baseline Evaluation (3 Arms × 2 Runs on Benchmark #1)</strong></summary>

Before building the deterministic verification scripts, we ran a format-normalized blind evaluation (`Doc-1`–`Doc-6`) on [Benchmark #1](./evals/m0-benchmark-1/summary.md) scored by an isolated frontier judge (`1.0`–`5.0` scale):

- **Arm 1 — Plain Prompt:** `2.67` mean (`2.50–2.83`; cited denylisted SEO report mills)
- **Arm 2 — Structured Single-Agent:** `4.34` mean (`4.00–4.67`; Decision Clarity `4.25`, Skepticism `4.25`, Honesty `4.50`)
- **Arm 3 — `market-research` Multi-Agent (M0):** `4.09` mean (`4.00–4.17`; Decision Clarity `3.25`, **Skepticism `4.50`**, Honesty `4.50`)

That readout plus human live-source spot-checking drove our core M1 upgrades: **3-tier recency enforcement** (`current` ≤30d / `recent` 31–90d / `historical` >90d), **live excerpt-on-page matching** (`check_citations.py`), **technical capability-gap auditing** in `competitor-pricing.md`, and **verdict-to-body alignment + draft hygiene checks** in `verify_report.py`.

</details>

---

## Optional MCP Upgrades

If your harness already has MCP servers configured, specialist roles automatically prefer them for targeted lookups:

- **Search filtering:** Exa, Tavily, or Brave Search MCP
- **JS-heavy pricing extraction:** Firecrawl or Jina Reader MCP
- **Community signal:** Official Reddit, Hacker News, or GitHub MCP servers _(public threads only)_

## Optional Contact for Government Sources

SEC EDGAR and BLS reject automated requests unless the User-Agent names a contact. To let `check_citations.py` confirm excerpts from those sites, copy [.env.example](./.env.example) to `.env` and set `MARKET_RESEARCH_CONTACT`, or export it in your shell:

```bash
cp .env.example .env
# Edit .env:
# MARKET_RESEARCH_CONTACT="Your Name you@example.com"
```

Or via shell environment variable (takes precedence over `.env`):

```bash
export MARKET_RESEARCH_CONTACT="Your Name you@example.com"
```

Without it, claims from those sites stay `unconfirmed` (never `not_found`). The skill never fills in a contact on its own. Rate-limited responses (`429`/`503`) are retried once after `Retry-After`, capped at 10 seconds.
