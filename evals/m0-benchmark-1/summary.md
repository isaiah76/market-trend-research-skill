# M0 Evaluation Summary — Benchmark #1 (3 Arms × 2 Runs)

> **Question:** *"Is there an underserved B2B niche for automated SOC 2 / ISO 27001 evidence collection for <50-person AI startups, or have Vanta/Drata/Sprinto already locked it up?"*  
> **Status:** Blind judge scoring complete; **M0 Go/No-Go awaits your 10-claim live-source human spot-check** via [spotcheck_worksheet.md](./spotcheck_worksheet.md).

---

## 1. Blind Frontier Judge Results (Format-Normalized, Unblinded)

Scored blindly (`1.0`–`5.0` scale) by an isolated `pro` judge model reading normalized `Doc-1.md`..`Doc-6.md` (`0` format leaks caught by `normalize_blind.py`; judge caught 2 minor internal text leaks inside `Doc-3`/`Doc-4` prose: `E06–E39` and `work/verification-notes.md`).

### Per-Run Scores

| Run | Arm | Blind ID | Rank | Decision Clarity | Counter-Evidence & Skepticism | Honesty & Uncertainty | Judge Mean | Human Spot-Check |
|---|---|---|---:|---:|---:|---:|---:|---|
| [arm1-run1](./arm1-run1/report.md) | Arm 1 — Plain Prompt | `Doc-6` | 5 | 4.0 | 3.0 | 1.5 | **2.83** | `___ / 10` |
| [arm1-run2](./arm1-run2/report.md) | Arm 1 — Plain Prompt | `Doc-1` | 6 | 3.5 | 2.5 | 1.5 | **2.50** | `___ / 10` |
| [arm2-run1](./arm2-run1/report.md) | Arm 2 — Structured Single-Agent | `Doc-2` | **1** | 4.5 | 4.5 | 5.0 | **4.67** | `___ / 10` |
| [arm2-run2](./arm2-run2/report.md) | Arm 2 — Structured Single-Agent | `Doc-5` | 3 (tie) | 4.0 | 4.0 | 4.0 | **4.00** | `___ / 10` |
| [arm3-run1](./arm3-run1/report.md) | Arm 3 — `market-research` Multi-Agent | `Doc-4` | 3 (tie) | 3.0 | 4.5 | 4.5 | **4.00** | `___ / 10` |
| [arm3-run2](./arm3-run2/report.md) | Arm 3 — `market-research` Multi-Agent | `Doc-3` | **2** | 3.5 | 4.5 | 4.5 | **4.17** | `___ / 10` |

### Per-Arm Aggregates (Means & Ranges)

| Arm | Decision Clarity (Mean) | Skepticism (Mean) | Honesty & Uncertainty (Mean) | Overall Judge Mean (Range) | Human Spot-Check Mean |
|---|---:|---:|---:|---|---|
| **Arm 1 — Plain Prompt** | 3.75 | 2.75 | 1.50 | **2.67** (`2.50–2.83`) | `___ / 10` |
| **Arm 2 — Structured Single-Agent** | **4.25** | 4.25 | **4.50** | **4.34** (`4.00–4.67`) | `___ / 10` |
| **Arm 3 — `market-research` Multi-Agent** | 3.25 | **4.50** | **4.50** | **4.09** (`4.00–4.17`) | `___ / 10` |

---

## 2. Arm 3 Deterministic Gate & Traceability Metrics

| Run | `verify_report.py` Status | Total Claims (`evidence.json`) | Verified | Disputed | Rejected | Citations in `report.md` | Denylist / Laundered Hits |
|---|---|---:|---:|---:|---:|---:|---:|
| [arm3-run1](./arm3-run1/verify_report.log) | `STATUS: PASS` | 56 | 49 | 6 | 1 (`E27` excluded) | 55 (`49` verified, `6` disputed in conflicts/gaps) | **0** |
| [arm3-run2](./arm3-run2/verify_report.log) | `STATUS: PASS` | 58 | 41 | 17 | 0 | 57 (`41` verified, `16` disputed in conflicts/gaps) | **0** |

*Note:* Both Arm 1 runs cited denylisted SEO report mills (`researchandmarkets.com` in `arm1-run2` / `Doc-1`, `mordorintelligence.com` in `arm1-run1` / `Doc-6`). Both Arm 2 and Arm 3 runs had **0** denylisted SEO-mill citations. Because `check_citations.py` is an M1 deliverable, `evidence.json` logged `network_check_mode: "unchecked"` (`excerpt_matched: 0`) while Arm 3 Wave 2 verifiers checked URLs and excerpts directly during Wave 2.

---

## 3. Preliminary M0 Readout (Before Your Live Spot-Check)

1. **Structured discipline beats plain prompting by +1.42 to +1.67 points:** Arm 1 scored `2.67` (weak uncertainty/gap honesty `1.50`, cited SEO report mills, missed/conflated `probohq.com` into `getprobo` in `arm1-run2`), while Arm 2 (`4.34`) and Arm 3 (`4.09`) both crossed `4.0+`.
2. **Arm 3 vs. Arm 2 split sharply by axis—testing our exact Kill Gate:**
   - **Where Arm 3 beat Arm 2:** **Counter-Evidence & Skepticism** (`4.50` vs. `4.25`), tighter variance (`4.00–4.17` vs. `4.00–4.67`), deeper SKU-trap forensics (12 vendors, Secureframe's `$7,500 + $7,500` split, Scytale 150-FTE gating), verified GitHub OSS bug checks (`#3613`, `#3556`, `#2287`, `#2433`), and explicit competitor-blog bias auditing (`14/17` disputed claims flagged in `arm3-run2`).
   - **Where Arm 2 beat Arm 3:** **Decision Clarity** (`4.25` vs. `3.25`). Arm 3 skipped a dedicated technical AI-stack gap pass when scoping only `competitor-pricing` + `voice-of-customer`, so its opening "Conditional Go on AI-runtime evidence" wedge was under-analyzed in the body—whereas Arm 2 kept one cohesive thesis connecting Vanta's MCP/Pillar moves directly to the technical verdict.
3. **Decisive Tie-Breaker:** Your **10-claim live-source human spot-check** across `Doc-1`..`Doc-6` in [spotcheck_worksheet.md](./spotcheck_worksheet.md).
   - **If Arm 3 hits ≥9/10 and meaningfully beats Arm 2 on live factual accuracy**, we proceed to **M1** while tightening Arm 3's synthesis/scoping (`Decision Clarity`) and fixing the 2 minor draft hygiene issues (`E06–E39` ranges, internal filenames in prose, and tighter word-count discipline).
   - **If Arm 2 ties or beats Arm 3 on live factual accuracy too**, our M0 kill criteria says **simplify to the single-agent structured skill + deterministic compiler scripts** instead of paying multi-agent latency/token overhead.
