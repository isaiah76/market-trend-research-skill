<!--
AUTHORING RULES FOR work/report_draft.md:
1. NEVER hand-type URLs in citations. Write plain IDs like [E01] or [E04], [E07].
   scripts/verify_report.py injects canonical URLs from evidence.json automatically.
2. Every prose sentence or table data row containing $, €, or % MUST carry [E#], [sizing.json], or [Assumption].
3. Keep {{SOURCES_INDEX}} (and {{SIZING_TABLE}} if sizing.json exists) intact so verify_report.py compiles them.
4. Target 1,500–3,000 words. Main body may ONLY cite claims with verification_status == "verified"
   (or "disputed" strictly inside Section 6 or when paired on the same line with >=2 distinct [E#] IDs).
-->

# Market Research Memo: <Topic Title>

**Date:** YYYY-MM-DD | **Mode:** `deep` / `quick` | **Overall Confidence:** High / Medium / Low  
**Artifacts:** [evidence.json](./evidence.json) · [sizing.json](./sizing.json) · [verification log](./verify_report.log)

## 1. Executive Verdict
> **Decision Call:** <Go / Conditional Go / No-Go / Key Positioning Recommendation in 1–2 direct sentences>

- **Strongest Supporting Evidence:** ... [E01]
- **Biggest Risk / Counter-Evidence:** ... [E08]
- **Biggest Unknown to Validate Next:** ... (see Section 6)

## 2. Scope & Methodology
- **Research Question:** ...
- **Roles Run:** `competitor-pricing`, `voice-of-customer`, `market-sizing`, `verifier`
- **Traceability Summary:** X verified · Y disputed · Z rejected (N blocked/laundered SEO mills; excerpt check: M matched / U unconfirmed; network check: online / offline_fallback / unchecked)

## 3. Competitive & Pricing Landscape *(Confidence: High/Medium/Low — one-line justification)*
*(Structured comparison table + pricing traps + positioning analysis — every cell cited `[E#]` or marked `Insufficient Evidence`)*

## 4. Voice of Customer & Switching Dynamics *(Confidence: High/Medium/Low — one-line justification)*
*(Synthesized practitioner pain points, billing surprises, migration blockers from Reddit/HN/GitHub/forums `[E#]`)*

## 5. Market Sizing & Economics *(Confidence: High/Medium/Low — omit section if sizing was not in scope)*
{{SIZING_TABLE}}

*(Explicit assumptions list `[Assumption]`, top-down comparison range `[E#]`, and methodology reconciliation)*

## 6. Evidence Gaps, Conflicting Claims & Counter-Evidence
*(Mandatory section — never omitted)*
- **Conflicting Sources:** Side-by-side ranges with methodology explanations (`[E#]` vs. `[E#]`).
- **Counter-Evidence / Bear Case:** Strongest reasons the thesis could be wrong.
- **Insufficient Evidence & Recommended Manual Checks:** Specific unanswered questions, queries attempted, and fastest primary action (e.g., 15-min sales call or customer interview).

## 7. Sources Index
{{SOURCES_INDEX}}
