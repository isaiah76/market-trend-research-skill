# Repository Guide (`market-trend-research-skill`)

This file is the single source of truth for contributors and coding agents working in `market-trend-research-skill`. Both [`CLAUDE.md`](./CLAUDE.md) and [`GEMINI.md`](./GEMINI.md) point here.

`market-trend-research-skill` packages the zero-config [`market-research`](./skills/market-research/SKILL.md) Agent Skill (`SKILL.md` + portable specialist role prompts + Python 3.10+ stdlib verification scripts) for **Claude Code, Antigravity, Codex, and OpenCode**, plus native Claude Code and Antigravity plugin manifests.

---

## Repository Layout

- [`skills/market-research/`](./skills/market-research/SKILL.md) — Core skill entrypoint (`SKILL.md`), specialist role prompts (`roles/`), schemas/templates/denylist (`assets/`), and deterministic compiler/gate scripts (`scripts/`).
- [`.claude-plugin/`](./.claude-plugin/plugin.json) — Claude Code plugin (`plugin.json`) and marketplace (`marketplace.json`) manifests.
- [`.antigravity-plugin/`](./.antigravity-plugin/plugin.json) — Antigravity plugin manifest (`plugin.json`).
- [`tests/`](./tests/test_skill_integrity.py) — Offline `unittest` suite covering scripts, JSON assets, skill portability, guides, and plugin manifests.
- [`examples/`](./examples/02-dev-observability-pricing/report.md) — End-to-end audited benchmark outputs (`02-dev-observability-pricing/`, `03-enterprise-ai-coding-sizing/`).
- [`evals/`](./evals/m0-benchmark-1/summary.md) — M0 baseline blind evaluation artifacts (`m0-benchmark-1/`) and the M1 live run (`m1-benchmark-2/`).
- [`.github/workflows/ci.yml`](./.github/workflows/ci.yml) — GitHub Actions CI running `unittest` across Python `3.10` and `3.12`.

---

## Non-Negotiable Invariants

1. **Python 3.10+ stdlib only:** Never add third-party Python packages, `requirements.txt`, `pyproject.toml` runtime dependencies, or `pip install` steps to scripts or CI.
2. **Zero required API keys & zero ToS violations:** Built-in harness web search/fetch tools are the default; optional MCP servers are upgrades only. Never add paywall bypasses, CAPTCHA solving, authenticated scraping (LinkedIn, G2, Crunchbase, Glassdoor), or PII harvesting.
3. **Portable `<skill_dir>` paths:** [`skills/market-research/SKILL.md`](./skills/market-research/SKILL.md) and `skills/market-research/roles/*.md` must reference scripts and assets via `<skill_dir>/...` (never hardcoded `skills/market-research/...` paths).
4. **Deterministic script ownership:**
   - LLMs never hand-edit canonical `evidence.json` — only `merge_evidence.py` produces/updates it.
   - LLMs never hand-compute TAM/SAM/SOM tables — `sizing_math.py` computes `sizing.json` from `sizing_inputs.json`.
   - LLMs never hand-type URLs or sizing tables in `work/report_draft.md` — `verify_report.py` injects `[E#](url)`, `{{SIZING_TABLE}}`, and `{{SOURCES_INDEX}}`.
5. **3-tier recency & anti-laundering:** Any new entry added to [`skills/market-research/assets/source-denylist.json`](./skills/market-research/assets/source-denylist.json) must include **both** the domain in `blocked_domains` and the firm name(s) in `blocked_firm_names`. Keep recency tiers aligned at `current` (≤30 days), `recent` (31–90 days), and `historical` (>90 days).
6. **Honest trust framing:** Always describe automated gates accurately as **source traceability, excerpt presence, and arithmetic consistency** — never omniscient ground truth.
7. **Version & hygiene discipline:** Keep `version` synchronized across [`skills/market-research/SKILL.md`](./skills/market-research/SKILL.md), [`.claude-plugin/plugin.json`](./.claude-plugin/plugin.json), [`.claude-plugin/marketplace.json`](./.claude-plugin/marketplace.json), and [`.antigravity-plugin/plugin.json`](./.antigravity-plugin/plugin.json). Never commit local machine paths (machine-specific absolute home directory paths). Do not run token-heavy live benchmarks unless explicitly requested.

---

## Verification Commands

Run these checks before committing changes:

```bash
# Offline unit & integrity tests (also validates .claude-plugin/ and .antigravity-plugin/ manifests)
python3 -m unittest discover -s tests -v

# Antigravity plugin validation (must pass with 0 errors and detect skills 1)
agy plugin validate .
```

When modifying `merge_evidence.py`, `check_citations.py`, `sizing_math.py`, or `verify_report.py`, add both passing and intentionally failing offline fixtures under `tests/`.
