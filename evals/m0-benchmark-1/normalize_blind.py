#!/usr/bin/env python3
"""Format-normalize and shuffle the 6 Benchmark #1 reports for blind judging.

Writes anonymized Doc-1.md .. Doc-6.md into evals/m0-benchmark-1/blind/
and stores the mapping outside evals/ (until after judging finishes).
"""

from __future__ import annotations

import json
from pathlib import Path
import random
import re
import sys


EVAL_DIR = Path(__file__).resolve().parent
BLIND_DIR = EVAL_DIR / "blind"
SCRATCH_KEY_PATH = Path("/tmp/m0_blind_key.json")

RUNS = [
    ("arm1-run1", "Arm 1 (Plain Prompt)", EVAL_DIR / "arm1-run1" / "report.md"),
    ("arm1-run2", "Arm 1 (Plain Prompt)", EVAL_DIR / "arm1-run2" / "report.md"),
    ("arm2-run1", "Arm 2 (Structured Single-Agent)", EVAL_DIR / "arm2-run1" / "report.md"),
    ("arm2-run2", "Arm 2 (Structured Single-Agent)", EVAL_DIR / "arm2-run2" / "report.md"),
    ("arm3-run1", "Arm 3 (market-research Multi-Agent)", EVAL_DIR / "arm3-run1" / "report.md"),
    ("arm3-run2", "Arm 3 (market-research Multi-Agent)", EVAL_DIR / "arm3-run2" / "report.md"),
]

UNIFORM_TITLE = (
    "# Market Research Memo: Automated SOC 2 / ISO 27001 Evidence Collection "
    "for <50-Person AI Startups"
)

FORBIDDEN_LEAKS = [
    re.compile(r"\[E\d+\]"),
    re.compile(r"Confidence:\s*(?:High|Medium|Low)", re.IGNORECASE),
    re.compile(r"evidence\.json", re.IGNORECASE),
    re.compile(r"verify_report", re.IGNORECASE),
    re.compile(r"competitor-pricing", re.IGNORECASE),
    re.compile(r"voice-of-customer", re.IGNORECASE),
    re.compile(r"\barm[123]\b", re.IGNORECASE),
    re.compile(r"SKILL\.md", re.IGNORECASE),
    re.compile(r"Verifier Adversarial Audit", re.IGNORECASE),
    re.compile(r"Evidence Ledger", re.IGNORECASE),
]

MD_LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
BARE_URL_RE = re.compile(r"(?<!\()(?<!\[)(https?://[^\s\)\]>]+)")


def normalize_report(raw_text: str) -> str:
    # Remove HTML comments
    text = re.sub(r"<!--.*?-->", "", raw_text, flags=re.DOTALL)
    lines = text.splitlines()

    # Drop top metadata lines before first H2 and drop Scope & Methodology / trailing Sources/References sections
    filtered: list[str] = []
    seen_first_h2 = False
    skip_section = False
    first_h1_replaced = False

    for line in lines:
        stripped = line.strip()

        if not first_h1_replaced and stripped.startswith("# "):
            filtered.append(UNIFORM_TITLE)
            first_h1_replaced = True
            continue

        heading_match = re.match(r"^(#{2,6})\s+(.*)$", stripped)
        if heading_match:
            hashes = heading_match.group(1)
            heading_body = heading_match.group(2).strip()
            # Strip leading numbering like "1. " or "3.1 "
            heading_body = re.sub(r"^\d+(?:\.\d+)*\.?\s*", "", heading_body)
            # Strip confidence annotations in headings
            heading_body = re.sub(r"\s*\*?\(Confidence:[^)]*\)\*?", "", heading_body, flags=re.IGNORECASE).strip()
            # Strip telltale phrases
            heading_body = re.sub(r"\s*\(Verifier Adversarial Audit\)", "", heading_body, flags=re.IGNORECASE)
            heading_body = re.sub(r"\bEvidence Ledger\b", "Evidence Base", heading_body, flags=re.IGNORECASE)

            if len(hashes) == 2:
                seen_first_h2 = True
                if re.match(
                    r"^(?:Scope\s*&\s*Methodology|Sources\s*Index|Verified\s*Sources\s*Index|References|Sources)$",
                    heading_body,
                    re.IGNORECASE,
                ):
                    skip_section = True
                    continue
                skip_section = False

            if skip_section:
                continue

            filtered.append(f"{hashes} {heading_body}")
            continue

        if skip_section:
            continue

        if not seen_first_h2:
            if (
                not stripped
                or stripped == "---"
                or stripped.startswith("**Date:**")
                or stripped.startswith("**Mode:**")
                or stripped.startswith("**Artifacts:**")
                or stripped.startswith("**Overall Confidence:**")
                or stripped.startswith("**Research Question:**")
            ):
                continue

        # Normalize verdict line prefix and strip artifact/tag tells
        line = re.sub(r"^>\s*\*\*Decision Call:\*\*", "**Verdict:**", line)
        line = re.sub(r"\[Assumption\]", "(assumption)", line, flags=re.IGNORECASE)
        line = re.sub(r"\[sizing\.json\]", "(sizing model)", line, flags=re.IGNORECASE)
        filtered.append(line)

    body = "\n".join(filtered)
    body = re.sub(r"\n{3,}", "\n\n", body).strip()

    # Convert all links and bare URLs into sequential [1], [2], ... footnotes
    url_to_num: dict[str, int] = {}
    ordered_urls: list[str] = []

    def get_num(url: str) -> int:
        clean_url = url.rstrip(".,;:")
        if clean_url not in url_to_num:
            url_to_num[clean_url] = len(ordered_urls) + 1
            ordered_urls.append(clean_url)
        return url_to_num[clean_url]

    def replace_md_link(match: re.Match[str]) -> str:
        label = match.group(1).strip()
        url = match.group(2).strip()
        num = get_num(url)
        if re.fullmatch(r"E\d+|\d+", label):
            return f"[{num}]"
        return f"{label} [{num}]"

    body = MD_LINK_RE.sub(replace_md_link, body)

    def replace_bare_url(match: re.Match[str]) -> str:
        url = match.group(1)
        trailing = ""
        while url and url[-1] in ".,;:":
            trailing = url[-1] + trailing
            url = url[:-1]
        num = get_num(url)
        return f"[{num}]{trailing}"

    body = BARE_URL_RE.sub(replace_bare_url, body)

    # Collapse spaces before footnotes like "foo  [1]" -> "foo [1]" and strip trailing whitespace
    body = "\n".join(l.rstrip() for l in body.splitlines())

    refs_lines = ["", "## References", ""]
    for idx, url in enumerate(ordered_urls, start=1):
        refs_lines.append(f"- [{idx}] {url}")

    return body + "\n" + "\n".join(refs_lines) + "\n"


def check_leaks(doc_name: str, text: str) -> list[str]:
    hits: list[str] = []
    for pat in FORBIDDEN_LEAKS:
        m = pat.search(text)
        if m:
            hits.append(f"{doc_name}: matched forbidden pattern {pat.pattern!r} -> {m.group(0)!r}")
    return hits


def main() -> int:
    for run_id, _, path in RUNS:
        if not path.is_file():
            print(f"ERROR: Missing report for {run_id}: {path}", file=sys.stderr)
            return 1

    BLIND_DIR.mkdir(parents=True, exist_ok=True)
    for old in BLIND_DIR.glob("Doc-*.md"):
        old.unlink()

    shuffled = list(RUNS)
    random.SystemRandom().shuffle(shuffled)

    key_mapping: dict[str, dict[str, str]] = {}
    all_leaks: list[str] = []

    for idx, (run_id, arm_label, path) in enumerate(shuffled, start=1):
        doc_id = f"Doc-{idx}"
        raw = path.read_text(encoding="utf-8")
        normalized = normalize_report(raw)
        all_leaks.extend(check_leaks(doc_id, normalized))
        out_path = BLIND_DIR / f"{doc_id}.md"
        out_path.write_text(normalized, encoding="utf-8")
        key_mapping[doc_id] = {
            "run_id": run_id,
            "arm": arm_label,
            "source_path": str(path.relative_to(EVAL_DIR.parent.parent)),
            "word_count_raw": str(len(raw.split())),
            "word_count_normalized": str(len(normalized.split())),
        }

    if all_leaks:
        print("LEAK CHECK FAILED:", file=sys.stderr)
        for item in all_leaks:
            print(f"  - {item}", file=sys.stderr)
        return 1

    SCRATCH_KEY_PATH.parent.mkdir(parents=True, exist_ok=True)
    SCRATCH_KEY_PATH.write_text(json.dumps(key_mapping, indent=2) + "\n", encoding="utf-8")
    print(f"Normalized and blinded {len(shuffled)} reports -> {BLIND_DIR} (0 leaks detected)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
