# Contributing to `market-research`

Thank you for helping improve `market-research`! Keep contributions faithful to the skill's core constraints: **zero external dependencies, portable across harnesses, and strictly verifiable**.

## Core Rules

1. **Python 3.10+ Stdlib Only:**
   All scripts in `skills/market-research/scripts/` must run using only the Python standard library—never add `requirements.txt`, `pyproject.toml` runtime dependencies, or `pip install` steps.
2. **Test Every Change Offline:**
   Run the full test suite before opening a PR:
   ```bash
   python3 -m unittest discover -s tests -v
   ```
   Tests must stay completely offline/self-contained (use `--offline`, local `127.0.0.1` mock HTTP servers, or `unittest.mock`).
3. **Add Fixtures for Script Changes:**
   If you modify `merge_evidence.py`, `check_citations.py`, `sizing_math.py`, or `verify_report.py`, add both a passing case and an intentionally broken case (e.g., bad URL, laundered SEO mill, uncited `$`/`€`/`%` sentence, or bad math) in `tests/`.
4. **Updating the SEO-Mill Denylist:**
   When proposing additions to `skills/market-research/assets/source-denylist.json`, add **both** the domain in `blocked_domains` and the firm's name(s) in `blocked_firm_names` so citation laundering via secondary press articles is caught too.
5. **No Per-Harness Adapters or ToS Violations:**
   Keep `skills/market-research/` portable via `SKILL.md` and `roles/*.md`. Never add paywall bypasses, CAPTCHA solvers, authenticated scraping instructions, or PII-harvesting workflows.
