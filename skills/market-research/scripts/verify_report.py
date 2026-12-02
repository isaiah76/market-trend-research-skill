#!/usr/bin/env python3
"""Gate and compile work/report_draft.md into verified report.md.

Checks:
  - Required sections (Executive Verdict, Evidence Gaps)
  - Required placeholders ({{SOURCES_INDEX}}, and {{SIZING_TABLE}} if --sizing given)
  - No hand-typed [E#](url) links in draft
  - All cited [E#] IDs exist in evidence.json and are allowed in context
  - Scoped sentence-level numeric honesty: any prose sentence or table data row
    containing $, €, £, or % must include [E#], [sizing.json], or [Assumption]

On pass, deterministically injects canonical URLs, {{SIZING_TABLE}}, and {{SOURCES_INDEX}}.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys
from typing import Any


CITATION_ID_RE = re.compile(r"\[E(\d+)\]")
HAND_TYPED_LINK_RE = re.compile(r"\[E\d+\]\([^)]*\)")
RAW_ID_RANGE_RE = re.compile(r"(?<!\[)\bE\d+\s*(?:[\u2013\u2014\-]|\.\.)\s*E\d+\b")
INTERNAL_WORK_PATH_RE = re.compile(
    r"\bwork/(?:verification-notes\.md|verdicts\.json|checked_claims\.json|report_draft\.md|claims_[a-z0-9_-]+\.json)\b",
    re.IGNORECASE,
)
NUMERIC_MARKER_RE = re.compile(r"[$€£%]")
ATTRIBUTION_RE = re.compile(r"\[E\d+\]|\[sizing\.json\]|\[Assumption\]", re.IGNORECASE)
HISTORICAL_TAG_RE = re.compile(r"\[Historical:\s*\d{4}-\d{2}\]", re.IGNORECASE)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
TABLE_SEP_RE = re.compile(r"^\s*\|?(?:\s*:?-{3,}:?\s*\|)+\s*:?-{3,}:?\s*\|?\s*$")
SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9\"'\(\[\*\-\$€£])")
ABBREV_END_RE = re.compile(
    r"(?:^|[\s(\[\"'])(?:(?:[A-Za-z]\.){2,}|(?:vs|dr|mr|mrs|ms|prof|sr|jr|inc|ltd|corp|co|no|fig|est|approx|st|jan|feb|mar|apr|jun|jul|aug|sep|sept|oct|nov|dec)\.)\s*$",
    re.IGNORECASE,
)


def _strip_html_comments_for_checks(lines: list[str]) -> list[tuple[int, str]]:
    """Return (1-based line_num, line_text) replacing HTML comment interiors cleanly."""
    result: list[tuple[int, str]] = []
    in_comment = False
    for idx, raw_line in enumerate(lines, start=1):
        line = raw_line
        if in_comment:
            if "-->" in line:
                _, after = line.split("-->", 1)
                in_comment = False
                line = after
            else:
                result.append((idx, ""))
                continue
        while "<!--" in line:
            before, rest = line.split("<!--", 1)
            if "-->" in rest:
                _, after = rest.split("-->", 1)
                line = before + after
            else:
                in_comment = True
                line = before
                break
        result.append((idx, line))
    return result


def _is_gaps_heading(heading_text: str) -> bool:
    return bool(re.search(r"evidence\s+gaps|conflicting\s+claims", heading_text, re.IGNORECASE))


def _is_verdict_heading(heading_text: str) -> bool:
    return bool(re.search(r"executive\s+verdict", heading_text, re.IGNORECASE))


def _split_sentences(text: str) -> list[str]:
    stripped = text.strip()
    if not stripped:
        return []
    parts = [p.strip() for p in SENTENCE_SPLIT_RE.split(stripped) if p.strip()]
    merged: list[str] = []
    for part in parts:
        if merged and ABBREV_END_RE.search(merged[-1]):
            merged[-1] = f"{merged[-1]} {part}"
        else:
            merged.append(part)
    return merged


def _format_sources_index(cited_ids: list[str], claims_by_id: dict[str, dict[str, Any]]) -> str:
    header = [
        "| ID | Type | Tier | Published | Accessed | Freshness | Excerpt Check | Status | Source |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    rows = []
    for cid in sorted(set(cited_ids), key=lambda x: int(x[1:])):
        c = claims_by_id[cid]
        pub = c.get("published_date") or "n/a"
        acc = c.get("accessed_date") or "n/a"
        freshness = str(c.get("freshness_status", "unchecked"))
        tier = f"Tier {c.get('source_tier')}" if isinstance(c.get("source_tier"), int) else str(c.get("source_tier"))
        title = str(c.get("source_title", cid)).replace("|", "\\|")
        url = str(c.get("source_url", ""))
        excerpt_match = str(c.get("excerpt_match", "unconfirmed"))
        status = str(c.get("verification_status", "")).capitalize()
        rows.append(
            f"| {cid} | {c.get('source_type', '')} | {tier} | {pub} | {acc} | {freshness} | {excerpt_match} | {status} | [{title}]({url}) |"
        )
    return "\n".join(header + rows)


def validate_and_compile(
    draft_text: str,
    evidence: dict[str, Any],
    sizing: dict[str, Any] | None = None,
) -> tuple[bool, list[str], str, dict[str, Any]]:
    claims_list = evidence.get("claims")
    if not isinstance(claims_list, list):
        return False, ["evidence.json missing 'claims' list."], "", {}

    claims_by_id: dict[str, dict[str, Any]] = {
        str(c["id"]): c for c in claims_list if isinstance(c, dict) and "id" in c
    }

    raw_lines = draft_text.splitlines()
    clean_lines = _strip_html_comments_for_checks(raw_lines)

    errors: list[str] = []
    cited_ids: list[str] = []
    untagged_historical: set[str] = set()
    has_verdict_section = False
    has_gaps_section = False
    has_sources_placeholder = False
    has_sizing_placeholder = False

    in_fence = False
    in_sources_index = False
    current_h2 = ""
    prose_words = 0

    # Collect prose paragraph blocks for wrapped sentence checking
    paragraph_buffer: list[str] = []
    paragraph_start_line: int | None = None

    def flush_paragraph() -> None:
        nonlocal paragraph_buffer, paragraph_start_line
        if not paragraph_buffer or paragraph_start_line is None:
            paragraph_buffer = []
            paragraph_start_line = None
            return
        combined = " ".join(paragraph_buffer)
        for sentence in _split_sentences(combined):
            if NUMERIC_MARKER_RE.search(sentence) and not ATTRIBUTION_RE.search(sentence):
                snippet = sentence if len(sentence) <= 90 else sentence[:87] + "..."
                errors.append(
                    f"Line {paragraph_start_line}: Sentence with $, €, £, or % lacks [E#], [sizing.json], or [Assumption]: {snippet!r}"
                )
        paragraph_buffer = []
        paragraph_start_line = None

    for idx, (line_num, line) in enumerate(clean_lines):
        if FENCE_RE.match(line):
            flush_paragraph()
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        stripped = line.strip()

        if "{{SOURCES_INDEX}}" in line:
            has_sources_placeholder = True
            in_sources_index = True
        if "{{SIZING_TABLE}}" in line:
            has_sizing_placeholder = True

        heading_match = HEADING_RE.match(stripped)
        if heading_match:
            flush_paragraph()
            level = len(heading_match.group(1))
            heading_text = heading_match.group(2).strip()
            if level == 2:
                current_h2 = heading_text
                in_sources_index = bool(re.search(r"sources\s+index", heading_text, re.IGNORECASE))
            if _is_verdict_heading(heading_text):
                has_verdict_section = True
            if _is_gaps_heading(heading_text):
                has_gaps_section = True

        if not in_sources_index and stripped and stripped not in {"{{SOURCES_INDEX}}", "{{SIZING_TABLE}}"} and not stripped.startswith("---"):
            prose_words += len(stripped.split())

        # Check hand-typed [E#](url) links and draft hygiene leaks
        for match in HAND_TYPED_LINK_RE.finditer(line):
            errors.append(
                f"Line {line_num}: Hand-typed citation link {match.group(0)!r} is forbidden; write plain [E#] only."
            )
        for match in RAW_ID_RANGE_RE.finditer(line):
            errors.append(
                f"Line {line_num}: Unbracketed ID range {match.group(0)!r} is forbidden; cite individual [E#] tokens."
            )
        for match in INTERNAL_WORK_PATH_RE.finditer(line):
            errors.append(
                f"Line {line_num}: Internal pipeline path {match.group(0)!r} must not appear in report prose."
            )

        # Validate every [E#] on this line
        line_ids = [f"E{m.group(1)}" for m in CITATION_ID_RE.finditer(line)]
        distinct_line_ids = set(line_ids)
        in_gaps = _is_gaps_heading(current_h2)

        for cid in line_ids:
            if cid not in claims_by_id:
                errors.append(f"Line {line_num}: Unknown citation ID [{cid}] (not in evidence.json).")
                continue
            claim = claims_by_id[cid]
            if claim.get("denylist_hit") or claim.get("laundered_source_hit"):
                errors.append(
                    f"Line {line_num}: Citation [{cid}] is from a denylisted/laundered SEO-mill source."
                )
                continue
            if claim.get("excerpt_match") == "not_found":
                errors.append(
                    f"Line {line_num}: Citation [{cid}] has excerpt_match='not_found' and cannot be cited."
                )
                continue
            status = claim.get("verification_status")
            if status == "rejected":
                errors.append(f"Line {line_num}: Citation [{cid}] has verification_status='rejected'.")
                continue
            if status == "pending":
                errors.append(f"Line {line_num}: Citation [{cid}] is still 'pending' verifier adjudication.")
                continue
            has_verified_partner = any(
                other != cid and claims_by_id.get(other, {}).get("verification_status") == "verified"
                for other in distinct_line_ids
            )
            if status == "disputed" and not (in_gaps or has_verified_partner):
                errors.append(
                    f"Line {line_num}: Disputed citation [{cid}] may only appear in Evidence Gaps or paired with a verified [E#] on the same line."
                )
                continue
            if claim.get("freshness_status") == "historical" and not HISTORICAL_TAG_RE.search(line):
                untagged_historical.add(cid)
            cited_ids.append(cid)

        if heading_match:
            if NUMERIC_MARKER_RE.search(stripped) and not ATTRIBUTION_RE.search(stripped):
                snippet = stripped if len(stripped) <= 90 else stripped[:87] + "..."
                errors.append(
                    f"Line {line_num}: Heading with $, €, £, or % lacks [E#], [sizing.json], or [Assumption]: {snippet!r}"
                )
            continue

        # Numeric honesty scoping
        if not stripped:
            flush_paragraph()
            continue
        if stripped in {"{{SOURCES_INDEX}}", "{{SIZING_TABLE}}"} or stripped.startswith("---"):
            flush_paragraph()
            continue
        if stripped.startswith("**Date:**") or stripped.startswith("**Artifacts:**") or stripped.startswith("**Mode:**"):
            flush_paragraph()
            continue

        # Table rows
        if stripped.startswith("|"):
            flush_paragraph()
            is_sep = bool(TABLE_SEP_RE.match(stripped))
            is_header = idx + 1 < len(clean_lines) and bool(TABLE_SEP_RE.match(clean_lines[idx + 1][1].strip()))
            if is_sep or is_header:
                continue
            if NUMERIC_MARKER_RE.search(stripped) and not ATTRIBUTION_RE.search(stripped):
                snippet = stripped if len(stripped) <= 90 else stripped[:87] + "..."
                errors.append(
                    f"Line {line_num}: Table row with $, €, £, or % lacks [E#], [sizing.json], or [Assumption]: {snippet!r}"
                )
            continue

        # Bullet items or blockquotes start their own standalone sentence block
        if re.match(r"^(?:[-*+]\s+|\d+\.\s+|>\s+)", stripped):
            flush_paragraph()
            cleaned_item = re.sub(r"^(?:[-*+]\s+|\d+\.\s+|>\s+)+", "", stripped)
            for sentence in _split_sentences(cleaned_item):
                if NUMERIC_MARKER_RE.search(sentence) and not ATTRIBUTION_RE.search(sentence):
                    snippet = sentence if len(sentence) <= 90 else sentence[:87] + "..."
                    errors.append(
                        f"Line {line_num}: Bullet/quote sentence with $, €, £, or % lacks [E#], [sizing.json], or [Assumption]: {snippet!r}"
                    )
            continue

        # Normal prose line -> accumulate paragraph so wrapped sentences keep context
        if paragraph_start_line is None:
            paragraph_start_line = line_num
        paragraph_buffer.append(stripped)

    flush_paragraph()

    if not has_verdict_section:
        errors.append("Missing required section heading: 'Executive Verdict'.")
    if not has_gaps_section:
        errors.append("Missing required section heading: 'Evidence Gaps, Conflicting Claims & Counter-Evidence'.")
    if not has_sources_placeholder:
        errors.append("Missing required placeholder '{{SOURCES_INDEX}}'.")

    if sizing is not None:
        if not has_sizing_placeholder:
            errors.append("--sizing was provided, so draft must include '{{SIZING_TABLE}}' placeholder.")
        md_table = sizing.get("markdown_table")
        if not isinstance(md_table, str) or not md_table.strip():
            errors.append("sizing.json missing non-empty 'markdown_table' string.")

    if not cited_ids:
        errors.append("Draft contains zero valid [E#] citations.")

    if errors:
        return False, errors, "", {}

    # Deterministic compilation outside fenced code blocks
    compiled_lines: list[str] = []
    in_fence = False
    # Only gate-validated IDs get links; IDs in HTML comments stay plain text.
    linkable_ids = set(cited_ids)
    for raw_line in raw_lines:
        if FENCE_RE.match(raw_line):
            in_fence = not in_fence
            compiled_lines.append(raw_line)
            continue
        if in_fence:
            compiled_lines.append(raw_line)
            continue

        def _replace_cite(match: re.Match[str]) -> str:
            cid = f"E{match.group(1)}"
            if cid not in linkable_ids:
                return match.group(0)
            url = claims_by_id[cid]["source_url"]
            return f"[{cid}]({url})"

        updated = CITATION_ID_RE.sub(_replace_cite, raw_line)
        compiled_lines.append(updated)

    compiled_text = "\n".join(compiled_lines) + ("\n" if draft_text.endswith("\n") else "")

    if sizing is not None and has_sizing_placeholder:
        compiled_text = compiled_text.replace("{{SIZING_TABLE}}", sizing["markdown_table"].strip())

    sources_table = _format_sources_index(cited_ids, claims_by_id)
    compiled_text = compiled_text.replace("{{SOURCES_INDEX}}", sources_table)

    unique_cited = sorted(set(cited_ids), key=lambda x: int(x[1:]))
    summary = evidence.get("summary", {})
    stats = {
        "cited_count": len(unique_cited),
        "cited_verified": sum(1 for cid in unique_cited if claims_by_id[cid].get("verification_status") == "verified"),
        "cited_disputed": sum(1 for cid in unique_cited if claims_by_id[cid].get("verification_status") == "disputed"),
        "excerpt_matched": sum(1 for cid in unique_cited if claims_by_id[cid].get("excerpt_match") == "matched"),
        "excerpt_unconfirmed": sum(1 for cid in unique_cited if claims_by_id[cid].get("excerpt_match") == "unconfirmed"),
        "freshness_current": sum(1 for cid in unique_cited if claims_by_id[cid].get("freshness_status") == "current"),
        "freshness_recent": sum(1 for cid in unique_cited if claims_by_id[cid].get("freshness_status") == "recent"),
        "freshness_historical": sum(1 for cid in unique_cited if claims_by_id[cid].get("freshness_status") == "historical"),
        "freshness_undated": sum(1 for cid in unique_cited if claims_by_id[cid].get("freshness_status") == "undated"),
        "recency_warning": bool(summary.get("recency_warning", False)),
        "network_check_mode": evidence.get("network_check_mode", "unchecked"),
        "prose_words": prose_words,
        "untagged_historical_ids": sorted(untagged_historical, key=lambda x: int(x[1:])),
    }
    return True, [], compiled_text, stats


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate work/report_draft.md against evidence.json and compile final report.md."
    )
    parser.add_argument("--draft", type=Path, required=True, help="Path to work/report_draft.md")
    parser.add_argument("--evidence", type=Path, required=True, help="Path to evidence.json")
    parser.add_argument("--output", type=Path, required=True, help="Output path for compiled report.md")
    parser.add_argument("--sizing", type=Path, default=None, help="Optional sizing.json path")
    parser.add_argument("--log", type=Path, default=None, help="Optional verify_report.log path")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if not args.draft.is_file():
            raise FileNotFoundError(f"Draft report not found: {args.draft}")
        if not args.evidence.is_file():
            raise FileNotFoundError(f"Evidence ledger not found: {args.evidence}")
        draft_text = args.draft.read_text(encoding="utf-8")
        evidence = json.loads(args.evidence.read_text(encoding="utf-8"))
        sizing = None
        if args.sizing is not None:
            if not args.sizing.is_file():
                raise FileNotFoundError(f"Sizing file not found: {args.sizing}")
            sizing = json.loads(args.sizing.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError) as exc:
        msg = f"STATUS: FAIL\nERROR: {exc}\n"
        print(msg, file=sys.stderr, end="")
        if args.log is not None:
            args.log.parent.mkdir(parents=True, exist_ok=True)
            args.log.write_text(msg, encoding="utf-8")
        return 1

    ok, errors, compiled_text, stats = validate_and_compile(draft_text, evidence, sizing)

    if not ok:
        report_lines = ["STATUS: FAIL", f"Errors ({len(errors)}):"] + [f"  - {e}" for e in errors]
        output_msg = "\n".join(report_lines) + "\n"
        print(output_msg, file=sys.stderr, end="")
        if args.log is not None:
            args.log.parent.mkdir(parents=True, exist_ok=True)
            args.log.write_text(output_msg, encoding="utf-8")
        return 1

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(compiled_text, encoding="utf-8")

    summary_lines = [
        "STATUS: PASS",
        f"Compiled report: {args.output}",
        f"Prose words: {stats['prose_words']}",
        f"Unique citations: {stats['cited_count']} (verified={stats['cited_verified']}, disputed={stats['cited_disputed']})",
        f"Excerpt checks: matched={stats['excerpt_matched']}, unconfirmed={stats['excerpt_unconfirmed']} (network_mode={stats['network_check_mode']})",
        f"Recency (cited): current={stats['freshness_current']}, recent={stats['freshness_recent']}, historical={stats['freshness_historical']}, undated={stats['freshness_undated']}",
    ]
    if stats["recency_warning"]:
        summary_lines.append(
            "RECENCY WARNING: Fewer than 50% of dated ledger claims are <=90 days old or 0 claims are <=30 days old."
        )
    if stats["prose_words"] < 1500 or stats["prose_words"] > 3000:
        summary_lines.append(
            f"WORD COUNT WARNING: Prose length is {stats['prose_words']} words (target 1,500–3,000 excluding Sources Index)."
        )
    if stats["untagged_historical_ids"]:
        summary_lines.append(
            "HISTORICAL TAG WARNING: Cited historical (>90d) claims missing inline [Historical: YYYY-MM] tag: "
            + ", ".join(stats["untagged_historical_ids"])
        )
    summary_lines.append(
        "Note: Automated gate confirms claim-to-source traceability, placeholder compilation, and numeric attribution; live human spot-checks establish ground truth."
    )
    summary_msg = "\n".join(summary_lines) + "\n"
    print(summary_msg, end="")
    if args.log is not None:
        args.log.parent.mkdir(parents=True, exist_ok=True)
        args.log.write_text(summary_msg, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
