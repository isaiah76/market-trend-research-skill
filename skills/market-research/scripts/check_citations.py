#!/usr/bin/env python3
"""Check citations for domain denylist, citation laundering, 3-tier split-date freshness,
and HTTP + normalized excerpt presence (with automatic --offline sandbox fallback).

Usage:
  python3 check_citations.py --input work/checked_claims.json \
      --denylist assets/source-denylist.json --output work/checked_claims.json \
      [--offline] [--as-of YYYY-MM-DD] [--timeout 8]
"""

from __future__ import annotations

import argparse
from datetime import date, datetime, timezone
import errno
import html
from html.parser import HTMLParser
import http.client
import json
import os
from pathlib import Path
import re
import socket
import sys
import time
from typing import Any, Callable
import urllib.error
import urllib.request

try:
    from .merge_evidence import compute_summary, render_verifier_view
except ImportError:  # executed directly or via scripts/ on sys.path
    from merge_evidence import compute_summary, render_verifier_view


SKIP_TAGS = {"script", "style", "noscript", "svg", "template"}
BLOCK_TAGS = {
    "p",
    "div",
    "li",
    "tr",
    "td",
    "th",
    "h1",
    "h2",
    "h3",
    "h4",
    "h5",
    "h6",
    "br",
    "section",
    "article",
    "blockquote",
    "dd",
    "dt",
}
MAX_FETCH_BYTES = 512 * 1024
# HN rate-limits thread pages (503); its public Algolia API serves the whole thread in one keyless request.
HN_ITEM_RE = re.compile(r"^https?://news\.ycombinator\.com/item\?(?:[^#]*&)?id=(\d+)")
HN_API_URL = "https://hn.algolia.com/api/v1/items/{}"
HN_API_MAX_BYTES = 8 * 1024 * 1024
# An archived page is only as fresh as its capture time, whatever its source_type says.
WAYBACK_RE = re.compile(r"^https?://web\.archive\.org/web/(\d{4})(\d{2})(\d{2})\d*")
# Spreadsheets, archives and PDFs can't be read as text with the stdlib, so their excerpts stay unconfirmed.
BINARY_TYPE_PREFIXES = (
    "application/vnd.", "application/zip", "application/pdf", "application/octet-stream",
    "application/x-", "image/", "audio/", "video/", "font/",
)
# Data files (e.g. the 7MB Census SUSB .txt) and structured JSON/XML API responses need no HTML parsing,
# so they get a larger cap than pages.
PLAIN_TEXT_TYPES = {
    "text/plain",
    "text/csv",
    "text/tab-separated-values",
    "text/xml",
    "application/json",
    "application/xml",
}
TEXT_FILE_MAX_BYTES = 32 * 1024 * 1024
DEFAULT_USER_AGENT = "Mozilla/5.0 (compatible; market-research-skill/0.1; +https://github.com/)"
# SEC EDGAR and BLS return 403 unless the User-Agent declares a contact; the user opts in via this env var.
CONTACT_ENV = "MARKET_RESEARCH_CONTACT"
# 429/503 get one retry after Retry-After (capped so a long cooldown can't stall the run).
RATE_LIMIT_CODES = {429, 503}
RETRY_AFTER_DEFAULT_SECS = 2
RETRY_AFTER_MAX_SECS = 10
# One dead host also raises DNS/refused errors, so only a streak means the sandbox blocks the network.
BLOCKED_STREAK_FOR_OFFLINE = 3
# shortcut: length heuristic for JS-rendered shells, upgrade if real pages under 500 chars get unconfirmed
MIN_READABLE_TEXT_CHARS = 500
ELLIPSIS_RE = re.compile(r"\s*[\[(]?\s*(?:\.\.\.|\u2026)\s*[\])]?\s*")
NETWORK_BLOCKED_ERRNOS = {
    errno.ENETUNREACH,
    errno.EHOSTUNREACH,
    errno.EACCES,
    errno.EPERM,
    errno.ECONNREFUSED,
}
NETWORK_BLOCKED_HINTS = (
    "network is unreachable",
    "temporary failure in name resolution",
    "name or service not known",
    "nodename nor servname",
    "operation not permitted",
    "permission denied",
)


class _VisibleTextExtractor(HTMLParser):
    """Extract visible text from HTML while ignoring script/style/noscript tags."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._skip_depth = 0
        self._chunks: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        lower = tag.lower()
        if lower in SKIP_TAGS:
            self._skip_depth += 1
        elif lower in BLOCK_TAGS and self._skip_depth == 0:
            self._chunks.append(" ")

    def handle_endtag(self, tag: str) -> None:
        lower = tag.lower()
        if lower in SKIP_TAGS:
            if self._skip_depth > 0:
                self._skip_depth -= 1
        elif lower in BLOCK_TAGS and self._skip_depth == 0:
            self._chunks.append(" ")

    def handle_data(self, data: str) -> None:
        if self._skip_depth == 0 and data:
            self._chunks.append(data)

    def get_text(self) -> str:
        return " ".join(self._chunks)


def _normalize_text(text: str) -> str:
    unescaped = html.unescape(text)
    cleaned = (
        unescaped.replace("\u2018", "'")
        .replace("\u2019", "'")
        .replace("\u201a", "'")
        .replace("\u201b", "'")
        .replace("\u201c", '"')
        .replace("\u201d", '"')
        .replace("\u201e", '"')
        .replace("\u201f", '"')
        .replace("\u2013", "-")
        .replace("\u2014", "-")
        .replace("\u2212", "-")
        .replace("\xa0", " ")
        .lower()
    )
    return re.sub(r"\s+", " ", cleaned).strip()


def _extract_visible_text(raw_html: str) -> str:
    parser = _VisibleTextExtractor()
    parser.feed(raw_html)
    parser.close()
    return _normalize_text(parser.get_text())


def _hn_thread_text(raw_json: str) -> str:
    """Flatten an Algolia HN item tree (title + HTML text of every comment) into normalized visible text."""
    try:
        root = json.loads(raw_json)
    except ValueError:
        return ""
    parts: list[str] = []
    stack = [root]
    while stack:
        node = stack.pop()
        if not isinstance(node, dict):
            continue
        parts.extend(f"<p>{node[k]}</p>" for k in ("title", "text") if isinstance(node.get(k), str))
        children = node.get("children")
        if isinstance(children, list):
            stack.extend(children)
    return _extract_visible_text("".join(parts))


def _is_blocked_domain(domain: str, blocked_domains: list[str]) -> bool:
    d = domain.lower().strip(".")
    for b in blocked_domains:
        b_clean = b.lower().strip(".")
        if d == b_clean or d.endswith("." + b_clean):
            return True
    return False


def _excerpt_in_page(excerpt: str, page_text: str) -> bool:
    """True if every ellipsis-separated fragment of the normalized excerpt appears in order.

    Whitespace is ignored: text extraction adds spaces at inline tags (`$5,800</a>.` -> `$5,800 .`)
    and copied excerpts drop them (`pays<b>$45,000</b>per` -> `pays$45,000per`).
    """
    page_text = re.sub(r"\s+", "", page_text)
    fragments = [
        f for f in (re.sub(r"\s+", "", p) for p in ELLIPSIS_RE.split(_normalize_text(excerpt))) if f
    ]
    pos = 0
    for frag in fragments:
        found = page_text.find(frag, pos)
        if found < 0:
            return False
        pos = found + len(frag)
    return bool(fragments)


def _matches_laundered_firm(text: str, firm_patterns: list[re.Pattern[str]]) -> bool:
    norm = _normalize_text(text)
    return any(pat.search(norm) for pat in firm_patterns)


def _is_iso_date(value: Any) -> bool:
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value.strip()):
        return False
    try:
        date.fromisoformat(value.strip())
    except ValueError:
        return False
    return True


def _evaluate_freshness(
    claim: dict[str, Any],
    as_of: date,
    date_fields: dict[str, dict[str, str]],
    current_max_days: int,
    recent_max_days: int,
) -> tuple[str, str]:
    wayback = WAYBACK_RE.match(str(claim.get("source_url", "")))
    if wayback:
        try:
            captured = date(*(int(g) for g in wayback.groups()))
        except ValueError:
            return "wayback_capture", "undated"
        return "wayback_capture", _freshness_tier((as_of - captured).days, current_max_days, recent_max_days)

    category = str(claim.get("category", ""))
    source_type = str(claim.get("source_type", ""))
    mapping = date_fields.get(category, {"official": "published_date", "other": "published_date"})
    basis_field = mapping["official"] if source_type == "official" else mapping["other"]
    # accessed_date suits undated evergreen pages (live pricing, docs); a dated announcement ages from its date.
    if basis_field == "accessed_date" and _is_iso_date(claim.get("published_date")):
        basis_field = "published_date"
    raw_date = claim.get(basis_field)
    if not isinstance(raw_date, str) or not raw_date.strip():
        return basis_field, "undated"
    try:
        parsed = date.fromisoformat(raw_date.strip())
    except ValueError:
        return basis_field, "undated"
    return basis_field, _freshness_tier((as_of - parsed).days, current_max_days, recent_max_days)


def _freshness_tier(age_days: int, current_max_days: int, recent_max_days: int) -> str:
    age_days = max(0, age_days)
    if age_days <= current_max_days:
        return "current"
    if age_days <= recent_max_days:
        return "recent"
    return "historical"


def _is_network_blocked(exc: BaseException) -> bool:
    reason: Any = exc.reason if isinstance(exc, urllib.error.URLError) else exc
    if isinstance(reason, (socket.gaierror, PermissionError, ConnectionRefusedError)):
        return True
    if isinstance(reason, OSError):
        if getattr(reason, "errno", None) in NETWORK_BLOCKED_ERRNOS:
            return True
    msg = str(reason).lower()
    return any(hint in msg for hint in NETWORK_BLOCKED_HINTS)


def _dotenv_candidates() -> list[Path]:
    script_path = Path(__file__).resolve()
    candidates = [Path.cwd() / ".env", script_path.parent.parent / ".env"]
    if len(script_path.parents) > 3:
        candidates.append(script_path.parents[3] / ".env")
    seen: set[Path] = set()
    unique: list[Path] = []
    for path in candidates:
        resolved = path.resolve()
        if resolved not in seen:
            seen.add(resolved)
            unique.append(path)
    return unique


def _parse_dotenv_contact(path: Path) -> str | None:
    if not path.is_file():
        return None
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export ") :].strip()
        if "=" not in line:
            continue
        key, val = line.split("=", 1)
        if key.strip() != CONTACT_ENV:
            continue
        val = val.strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in {'"', "'"}:
            val = val[1:-1]
        elif " #" in val:
            val = val.split(" #", 1)[0].rstrip()
        val = val.strip()
        return val or None
    return None


def _user_agent(env_file: Path | None = None) -> str:
    raw: str | None
    if CONTACT_ENV in os.environ:
        raw = os.environ[CONTACT_ENV]
    elif env_file is not None:
        raw = _parse_dotenv_contact(env_file)
    else:
        raw = None
        for candidate in _dotenv_candidates():
            raw = _parse_dotenv_contact(candidate)
            if raw:
                break
    contact = re.sub(r"[\x00-\x1f\x7f]", "", raw or "").strip()
    return f"market-research-skill/0.1 ({contact})" if contact else DEFAULT_USER_AGENT


def _is_plain_text_type(content_type: str) -> bool:
    return content_type in PLAIN_TEXT_TYPES or content_type.endswith(("+json", "+xml"))


def _retry_after_secs(err: urllib.error.HTTPError) -> float:
    raw = (err.headers or {}).get("Retry-After", "")
    try:
        secs = float(str(raw).strip())
    except ValueError:  # missing or HTTP-date form
        secs = RETRY_AFTER_DEFAULT_SECS
    return min(max(secs, 1.0), RETRY_AFTER_MAX_SECS)


def _fetch_url_text(
    url: str,
    timeout: int,
    *,
    max_bytes: int = MAX_FETCH_BYTES,
    extract: Callable[[str], str] = _extract_visible_text,
    user_agent: str | None = None,
) -> tuple[int | None, str | None, bool, bool]:
    """Fetch URL and return (http_status, normalized_visible_text_or_None, network_blocked, truncated)."""
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": user_agent if user_agent is not None else _user_agent(),
            "Accept": "text/html,application/xhtml+xml,text/plain;q=0.9,*/*;q=0.8",
        },
        method="GET",
    )
    for attempt in range(2):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                status = getattr(resp, "status", 200)
                content_type = str(resp.headers.get_content_type()).lower()
                plain = _is_plain_text_type(content_type)
                if not plain and content_type.startswith(BINARY_TYPE_PREFIXES):
                    return int(status), None, False, False
                use_plain_path = plain and extract is _extract_visible_text
                limit = max(max_bytes, TEXT_FILE_MAX_BYTES) if use_plain_path else max_bytes
                raw_bytes = resp.read(limit)
                charset = resp.headers.get_content_charset() or "utf-8"
                decoded = raw_bytes.decode(charset, errors="replace")
                text = _normalize_text(decoded) if use_plain_path else extract(decoded)
                return int(status), text, False, len(raw_bytes) >= limit
        except urllib.error.HTTPError as err:
            code = int(err.code)
            wait = _retry_after_secs(err)
            err.close()
            if code in RATE_LIMIT_CODES and attempt == 0:
                time.sleep(wait)
                continue
            return code, None, False, False
        except urllib.error.URLError as err:
            return None, None, _is_network_blocked(err), False
        except (OSError, TimeoutError, http.client.HTTPException) as err:
            return None, None, _is_network_blocked(err), False
    raise AssertionError("unreachable")


def check_ledger(
    ledger: dict[str, Any],
    denylist: dict[str, Any],
    *,
    offline: bool = False,
    as_of: date | None = None,
    timeout: int = 8,
    env_file: Path | None = None,
) -> dict[str, Any]:
    claims = ledger.get("claims")
    if not isinstance(claims, list):
        raise ValueError("Input JSON missing 'claims' list.")

    as_of_date = as_of or datetime.now(timezone.utc).date()
    blocked_domains = [str(d) for d in denylist.get("blocked_domains", [])]
    blocked_firms = [str(f) for f in denylist.get("blocked_firm_names", [])]
    firm_patterns = [
        re.compile(r"(?<!\w)" + re.escape(_normalize_text(name)) + r"(?!\w)")
        for name in blocked_firms
        if name.strip()
    ]

    tiers_cfg = denylist.get("recency_tiers", {})
    current_max = int(tiers_cfg.get("current_max_days", 30))
    recent_max = int(tiers_cfg.get("recent_max_days", 90))
    floor_ratio = float(tiers_cfg.get("recency_floor_90d_ratio", 0.5))
    date_fields = denylist.get("freshness_date_fields", {})

    network_mode = "offline" if offline else "online"
    resolved_ua = _user_agent(env_file=env_file) if network_mode == "online" else DEFAULT_USER_AGENT
    url_cache: dict[str, tuple[int | None, str | None, bool]] = {}
    blocked_streak = 0
    got_response = False

    for claim in claims:
        domain = str(claim.get("source_domain", ""))

        # 1. Domain denylist check
        denylist_hit = _is_blocked_domain(domain, blocked_domains)
        claim["denylist_hit"] = denylist_hit
        if denylist_hit:
            claim["source_tier"] = "blocked"
            claim["verification_status"] = "rejected"

        # 2. Citation-laundering check on claim + excerpt
        combined_text = f"{claim.get('claim', '')} {claim.get('excerpt', '')}"
        laundered_hit = _matches_laundered_firm(combined_text, firm_patterns)
        claim["laundered_source_hit"] = laundered_hit
        if laundered_hit:
            claim["verification_status"] = "rejected"

        # 3. Split-date 3-tier freshness check
        basis_field, freshness_status = _evaluate_freshness(
            claim, as_of_date, date_fields, current_max, recent_max
        )
        claim["freshness_basis"] = basis_field
        claim["freshness_status"] = freshness_status

        # 4. HTTP + normalized excerpt-match check
        if network_mode in {"offline", "offline_fallback"}:
            claim["http_status"] = None
            claim["excerpt_match"] = "unconfirmed"
            continue

        url = str(claim.get("source_url", ""))
        if url not in url_cache:
            http_status, page_text, net_blocked, truncated = _fetch_url_text(
                url, timeout=timeout, user_agent=resolved_ua
            )
            hn_item = HN_ITEM_RE.match(url)
            page_ok = http_status is not None and 200 <= http_status < 300 and bool(page_text)
            if hn_item and not net_blocked and not page_ok:
                api = _fetch_url_text(
                    HN_API_URL.format(hn_item.group(1)),
                    timeout=timeout,
                    max_bytes=HN_API_MAX_BYTES,
                    extract=_hn_thread_text,
                    user_agent=resolved_ua,
                )
                # Keep the page result unless the API answered; an API 404 must not become not_found.
                if api[0] is not None and 200 <= api[0] < 300:
                    http_status, page_text, net_blocked, truncated = api
            blocked_streak = blocked_streak + 1 if net_blocked else 0
            got_response = got_response or http_status is not None
            if blocked_streak >= BLOCKED_STREAK_FOR_OFFLINE:
                network_mode = "offline_fallback"
            url_cache[url] = (http_status, page_text, truncated)

        http_status, page_text, truncated = url_cache[url]
        claim["http_status"] = http_status

        if http_status in {404, 410}:
            claim["excerpt_match"] = "not_found"
        elif http_status is None or http_status < 200 or http_status >= 300 or page_text is None:
            claim["excerpt_match"] = "unconfirmed"
        elif _excerpt_in_page(str(claim.get("excerpt", "")), page_text):
            claim["excerpt_match"] = "matched"
        elif truncated or len(page_text) < MIN_READABLE_TEXT_CHARS:
            # Too little or cut-off page text to prove absence (JS shells, >MAX_FETCH_BYTES pages).
            claim["excerpt_match"] = "unconfirmed"
        else:
            claim["excerpt_match"] = "not_found"

    if network_mode == "online" and blocked_streak and not got_response:
        network_mode = "offline_fallback"

    updated = dict(ledger)
    updated["network_check_mode"] = network_mode
    updated["summary"] = compute_summary(claims, recency_floor_ratio=floor_ratio)
    return updated


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run denylist, citation-laundering, 3-tier freshness, and HTTP excerpt checks."
    )
    parser.add_argument("--input", type=Path, required=True, help="Input checked_claims.json")
    parser.add_argument("--denylist", type=Path, required=True, help="Path to source-denylist.json")
    parser.add_argument("--output", type=Path, required=True, help="Output checked_claims.json")
    parser.add_argument("--offline", action="store_true", help="Skip outbound HTTP requests")
    parser.add_argument(
        "--as-of",
        type=str,
        default=None,
        help="Reference ISO date YYYY-MM-DD for freshness checks (default: today UTC)",
    )
    parser.add_argument("--timeout", type=int, default=8, help="HTTP timeout in seconds (default: 8)")
    parser.add_argument(
        "--env-file",
        type=Path,
        default=None,
        help="Optional .env file for MARKET_RESEARCH_CONTACT when not set in environment",
    )
    parser.add_argument(
        "--verifier-view",
        type=Path,
        default=None,
        help="Optional output path for compact Wave 2 verifier_view.md",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if not args.input.is_file():
            raise FileNotFoundError(f"Input file not found: {args.input}")
        if not args.denylist.is_file():
            raise FileNotFoundError(f"Denylist file not found: {args.denylist}")
        if args.env_file is not None and not args.env_file.is_file():
            raise FileNotFoundError(f"Env file not found: {args.env_file}")
        as_of_date = date.fromisoformat(args.as_of) if args.as_of else None
        ledger = json.loads(args.input.read_text(encoding="utf-8"))
        denylist = json.loads(args.denylist.read_text(encoding="utf-8"))
        updated = check_ledger(
            ledger,
            denylist,
            offline=args.offline,
            as_of=as_of_date,
            timeout=args.timeout,
            env_file=args.env_file,
        )
    except (FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(updated, indent=2) + "\n", encoding="utf-8")
    if args.verifier_view is not None:
        args.verifier_view.parent.mkdir(parents=True, exist_ok=True)
        args.verifier_view.write_text(render_verifier_view(updated), encoding="utf-8")

    s = updated["summary"]
    print(
        f"Checked {s['total_claims']} claims (network_mode={updated['network_check_mode']}): "
        f"matched={s['excerpt_matched']}, unconfirmed={s['excerpt_unconfirmed']}, not_found={s['excerpt_not_found']} | "
        f"freshness(current={s['freshness_current']}, recent={s['freshness_recent']}, "
        f"historical={s['freshness_historical']}, undated={s['freshness_undated']}) | "
        f"denylist={s['denylist_hits']}, laundered={s['laundered_hits']}, recency_warning={s['recency_warning']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
