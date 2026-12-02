---
name: market-research
description: >
  Conduct structured, source-traceable B2B/B2C software and tech market research:
  startup idea validation, competitor and pricing teardowns, developer/customer
  switching-pain analysis, and bottom-up/top-down TAM/SAM/SOM market sizing.
  Use when the user asks to validate a product idea, compare competitors or
  pricing traps, analyze user complaints, or size a software/tech market.
  Do NOT use for stock/crypto investing, SEC/10-K financial modeling, academic
  literature reviews, or general codebase/documentation lookups.
license: MIT
compatibility: "Python >= 3.10 (stdlib only); host harness web search/fetch tools"
metadata:
  version: "0.1.0"
---

# Market Research Orchestrator

You are orchestrating a source-traceable, multi-perspective market research run. Let `<skill_dir>` be the directory containing this `SKILL.md` file (e.g., `.agents/skills/market-research`, `~/.claude/skills/market-research`, or `skills/market-research` inside this repo). Follow the waves below in order. Keep raw web evidence in files under `<run_dir>/work/` and rely on the deterministic Python scripts in `<skill_dir>/scripts/` to build `evidence.json`, compute sizing math (when applicable), and compile `report.md`.

> **Epistemic Honesty Rule:** Never claim that automated checks prove absolute ground truth. The scripts prove **source traceability, excerpt presence (when online), denylist compliance, and arithmetic consistency**. Always present gaps and unconfirmed fetches transparently.

---

## 1. Parse Invocation & Initialize Run Directory

1. **Parse user flags:**
   - **Mode:** `deep` (default) or `quick` (if user says `quick`).
   - **Checkpoint:** `interactive` (default: 1 scoping checkpoint) or `auto` (skip checkpoint if user passes `auto` or asks to run autonomously).
   - **Resume:** If the user explicitly passes `"resume <path>"`, inspect `<path>/work/` and continue from the first incomplete wave instead of creating a new folder.
2. **Choose `<run_dir>` safely (never overwrite):**
   - Base path: `./research/<YYYY-MM-DD>-<slug>/` (lowercase kebab-case topic slug, max 48 chars).
   - If that directory already exists (and user did not ask to resume it), increment `-2`, `-3`, etc. (`./research/2026-12-01-soc2-ai-startups-2/`).
   - Create `<run_dir>/work/`.

---

## 2. Wave 0 — Scoping (`brief.md`) & Checkpoint

1. Write `<run_dir>/brief.md` containing:
   - Exact research question and decision being supported
   - Mode (`deep` or `quick`), today's date (`YYYY-MM-DD`), target geographies, and scope boundaries (confirming no stock/SEC/academic/ToS-violating scope)
   - Selected Wave 1 roles (only spawn the subset needed):
     - `competitor-pricing`: competitor teardowns, pricing, startup validation
     - `voice-of-customer`: practitioner pain, switching dynamics, validation
     - `market-sizing`: TAM/SAM/SOM, adoption rates, regional/procurement blockers
   - Initial competitor/vendor list (if applicable) and key research axes
2. **Human Checkpoint (unless `auto`):**
   - Show the user a concise 5–8 line summary of `brief.md` (question, mode, selected roles, initial competitor list) and ask for quick confirmation or tweaks before fanning out.
   - If `auto` was requested, proceed directly to Wave 1.

---

## 3. Wave 1 — Research Roles (Parallel or Sequential Fallback)

1. **Detect optional MCP upgrades:** If the harness already exposes Exa/Tavily/Brave Search, Firecrawl/Jina Reader, or official Reddit/HN/GitHub MCP tools, instruct Wave 1 roles to prefer them where helpful. Never fail or ask for API keys if none exist—built-in web search/fetch is the default.
2. **Execute selected roles:**
   - **If your harness supports spawning subagents/tasks:** Launch the selected `<skill_dir>/roles/<role>.md` roles **in parallel**, passing `<run_dir>/brief.md` and mode (`deep` vs `quick`). Wait for all roles to write their outputs in `<run_dir>/work/`.
   - **Model tiering (optional):** If the host harness supports per-subagent model selection, Wave 1 extraction roles may run on a faster/cheaper mid-tier model while keeping the primary model for Wave 2 (`verifier`) and Wave 3 synthesis.
   - **Sequential fallback (no subagent spawning tool):** Execute each selected `<skill_dir>/roles/<role>.md` instruction set **one role at a time in order**, writing `work/<role>.md` and `work/claims_<role>.json` directly to disk after each pass and clearing raw page snippets before moving to the next role.
3. **Hard compliance reminders:** Public web only. No paywall/CAPTCHA bypass, no auth-gated scraping (LinkedIn, G2, Crunchbase, Glassdoor), no PII harvesting.
4. **Rate limits and blocks:** Fetch sequentially, never in tight parallel loops against one host. On `429` or `503`, wait at least the `Retry-After` time (or ~5 seconds if none) and retry **once**. If it still fails, or on a `403` bot block, do not route around it (no proxies, spoofed User-Agents, custom headers, or mirror scrapers). One exception: if a shell request (e.g., `curl` or a script) is blocked, you may fetch the same URL **once** with the harness's own built-in web fetch tool. That is the skill's default tool and identifies itself honestly, so it is not routing around the block. If the built-in tool is also blocked, stop retrying that URL. Instead use an allowed alternate (the page's Wayback Machine snapshot, the site's official public API, or another primary source), or record the URL under **Unresolved Gaps** for manual checking. Known limits: SEC EDGAR allows at most 10 requests/second. The Census Data API (`api.census.gov`) now requires an API key, so do not use it; use `census.gov` table and release pages instead.

---

## 4. Pre-Verifier Scripts

Run the deterministic ingestion and citation checks before Wave 2:

```bash
python3 "<skill_dir>/scripts/merge_evidence.py" \
  --ingest "<run_dir>/work" \
  --run-id "<run_id>" \
  --mode "<deep|quick>" \
  --output "<run_dir>/work/checked_claims.json"
```

If `<skill_dir>/scripts/check_citations.py` exists, run it immediately after:

```bash
python3 "<skill_dir>/scripts/check_citations.py" \
  --input "<run_dir>/work/checked_claims.json" \
  --denylist "<skill_dir>/assets/source-denylist.json" \
  --output "<run_dir>/work/checked_claims.json" \
  --verifier-view "<run_dir>/work/verifier_view.md"
```
*(If outbound shell networking is blocked by the harness sandbox, `check_citations.py` falls back automatically to `--offline` mode and logs `network_check_mode: "offline_fallback"`.)*
*(SEC EDGAR and BLS pages return `403` unless the user has set `MARKET_RESEARCH_CONTACT` in the shell environment or a `.env` file (a name and email for the User-Agent); those claims then stay `unconfirmed`. Never set this variable, write `.env`, or invent a contact yourself.)*

---

## 5. Wave 2 — Adversarial Verifier & Canonical Ledger Merge

1. **Run `<skill_dir>/roles/verifier.md`** (as an isolated subagent if supported, or as an explicit adversarial pass reading only files on disk in sequential fallback):
   - Reads `<run_dir>/brief.md`, `<run_dir>/work/verifier_view.md`, and Wave 1 gap notes (`<run_dir>/work/*.md`). (Does not need raw `work/checked_claims.json`, `evidence-schema.json`, or `source-denylist.json`.)
   - Runs **≥ 3 fresh counter-evidence web searches** and traces press-quoted stats back to their origin—without re-fetching URLs already marked `excerpt_match: matched`.
   - Writes **only** `<run_dir>/work/verdicts.json` and `<run_dir>/work/verification-notes.md` (≤ 50 lines). (Verifier MUST NOT write `evidence.json`.)
2. **Targeted retry (`deep` mode only, max 1 loop):**
   - If `work/verdicts.json` contains non-empty `retry_requests` and no retry has run yet, execute a focused re-search for those missing items, append/update `work/claims_*.json`, re-run Step 4, and have the verifier write a delta `<run_dir>/work/verdicts_retry.json` covering only new or changed claim IDs (unchanged IDs inherit prior verdicts via `--prior-verdicts`).
3. **Merge canonical `evidence.json` and compact `work/evidence_digest.md`:**

```bash
python3 "<skill_dir>/scripts/merge_evidence.py" \
  --base "<run_dir>/work/checked_claims.json" \
  --verdicts "<run_dir>/work/verdicts.json" \
  --digest "<run_dir>/work/evidence_digest.md" \
  --output "<run_dir>/evidence.json"
# On retry, pass: --prior-verdicts "<run_dir>/work/verdicts.json" --verdicts "<run_dir>/work/verdicts_retry.json"
```

4. **Deterministic Sizing Math (if `sizing_inputs.json` and `<skill_dir>/scripts/sizing_math.py` exist):**

```bash
python3 "<skill_dir>/scripts/sizing_math.py" \
  --input "<run_dir>/sizing_inputs.json" \
  --evidence "<run_dir>/evidence.json" \
  --output "<run_dir>/sizing.json"
```

---

## 6. Wave 3 — Draft Synthesis & Hard Compilation Gate

1. Read `<run_dir>/work/evidence_digest.md` (single compact read instead of raw `evidence.json`), optional `<run_dir>/sizing.json`, and `<skill_dir>/assets/report-template.md`.
2. Write `<run_dir>/work/report_draft.md` (target **1,500–3,000 words excluding the Sources Index**) obeying these strict rules:
   - **Verdict-to-Body Alignment:** Never recommend a Conditional-Go niche or wedge in Section 1 unless the report body includes a dedicated technical/capability gap analysis supporting it AND tests it directly against the Bear Case in Section 6.
   - **Draft Hygiene:** Use **plain bracket IDs only** (`[E01]`, `[E04], [E07]`). **NEVER hand-type URLs in `[E#]` citations**, never write unbracketed raw ID ranges (`E06–E39`), and never mention internal pipeline filenames (`work/verification-notes.md`, `verdicts.json`, `checked_claims.json`, `claims_*.json`) in report prose.
   - **Recency Attribution:** When citing any `historical` (>90-day) claim for structural background, tag it inline as `[Historical: YYYY-MM] [E#]`.
   - Include `{{SOURCES_INDEX}}` under `## 7. Sources Index` (and `{{SIZING_TABLE}}` under `## 5. Market Sizing & Economics` if `sizing.json` exists).
   - Every prose sentence or table data row containing **`$`, `€`, or `%`** must include `[E#]`, `[sizing.json]`, or `[Assumption]`.
   - Only cite claims with `verification_status == "verified"` in the main body (`"disputed"` is allowed only inside Section 6 or on a line that also cites a `"verified"` `[E#]`). Never cite `"rejected"`, `denylist_hit`, `laundered_source_hit`, or `excerpt_match == "not_found"` claims.
3. **Compile & gate final `report.md`:**

```bash
python3 "<skill_dir>/scripts/verify_report.py" \
  --draft "<run_dir>/work/report_draft.md" \
  --evidence "<run_dir>/evidence.json" \
  --output "<run_dir>/report.md" \
  --log "<run_dir>/verify_report.log"
# Add --sizing "<run_dir>/sizing.json" whenever sizing.json exists
```

4. If `verify_report.py` exits non-zero, fix every reported violation in `work/report_draft.md` and re-run (up to 2 repair attempts).

---

## 7. Final Handoff to User

Return:
- Path to `<run_dir>/report.md`, `<run_dir>/evidence.json`, `<run_dir>/verify_report.log` (and `sizing.json` if generated)
- The 3-line Executive Verdict summary
- Honest traceability note: state how many claims trace to captured sources (`verified`, `disputed`, `rejected`), how many excerpts matched vs. stayed `unconfirmed`, and highlight the top `evidence_gaps` needing manual verification.
