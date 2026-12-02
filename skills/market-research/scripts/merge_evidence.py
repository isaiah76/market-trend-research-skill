#!/usr/bin/env python3
"""Merge Wave 1 claim files and Wave 2 verifier verdicts into evidence.json.

Two modes:
  1. Ingest Wave 1 claims:
     python3 merge_evidence.py --ingest <work_dir> --output <checked_claims.json> \
         [--run-id <id>] [--mode deep|quick]

  2. Finalize canonical evidence.json with verifier delta:
     python3 merge_evidence.py --base <checked_claims.json> --verdicts <verdicts.json> \
         --output <evidence.json>
"""

from __future__ import annotations

import argparse
from copy import deepcopy
from datetime import date, datetime, timezone
import json
from pathlib import Path
import re
import sys
from typing import Any
from urllib.parse import urlparse


VALID_CATEGORIES = {
    "pricing",
    "feature",
    "customer_pain",
    "market_size",
    "adoption",
    "procurement",
    "funding",
}
VALID_SOURCE_TYPES = {"official", "community", "analyst", "press", "blog"}
VALID_TIERS = {1, 2, 3, "blocked"}
VALID_VERDICT_STATUSES = {"verified", "disputed", "rejected"}
VALID_CONFIDENCE = {"high", "medium", "low"}
VALID_MODES = {"deep", "quick"}
MIN_EXCERPT_CHARS = 15


def _is_iso_date(value: Any) -> bool:
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def _extract_domain(url: str) -> str:
    parsed = urlparse(url.strip())
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError(f"Invalid http/https source_url: {url!r}")
    host = (parsed.hostname or parsed.netloc.split(":")[0]).lower()
    if host.startswith("www."):
        host = host[4:]
    if not host:
        raise ValueError(f"Could not extract domain from source_url: {url!r}")
    return host


def _validate_numeric_values(raw_vals: Any, ctx: str) -> list[dict[str, Any]]:
    if raw_vals is None:
        return []
    if not isinstance(raw_vals, list):
        raise ValueError(f"{ctx}: 'numeric_values' must be a list")
    cleaned: list[dict[str, Any]] = []
    for idx, item in enumerate(raw_vals):
        if not isinstance(item, dict):
            raise ValueError(f"{ctx}: numeric_values[{idx}] must be an object")
        for key in ("label", "value", "unit"):
            if key not in item:
                raise ValueError(f"{ctx}: numeric_values[{idx}] missing '{key}'")
        if not isinstance(item["label"], str) or not item["label"].strip():
            raise ValueError(f"{ctx}: numeric_values[{idx}].label must be non-empty string")
        if isinstance(item["value"], bool) or not isinstance(item["value"], (int, float)):
            raise ValueError(f"{ctx}: numeric_values[{idx}].value must be a number")
        if not isinstance(item["unit"], str) or not item["unit"].strip():
            raise ValueError(f"{ctx}: numeric_values[{idx}].unit must be non-empty string")
        cleaned.append(
            {
                "label": item["label"].strip(),
                "value": item["value"],
                "unit": item["unit"].strip(),
            }
        )
    return cleaned


def _validate_and_normalize_claim(raw: Any, ctx: str) -> dict[str, Any]:
    if not isinstance(raw, dict):
        raise ValueError(f"{ctx}: claim must be a JSON object")

    required = (
        "role",
        "category",
        "claim",
        "source_url",
        "source_title",
        "source_type",
        "source_tier",
        "published_date",
        "accessed_date",
        "excerpt",
    )
    for field in required:
        if field not in raw:
            raise ValueError(f"{ctx}: missing required field '{field}'")

    for str_field in ("role", "claim", "source_url", "source_title", "excerpt"):
        if not isinstance(raw[str_field], str) or not raw[str_field].strip():
            raise ValueError(f"{ctx}: '{str_field}' must be a non-empty string")
    if len(raw["excerpt"].strip()) < MIN_EXCERPT_CHARS:
        raise ValueError(
            f"{ctx}: 'excerpt' must be at least {MIN_EXCERPT_CHARS} characters, got {len(raw['excerpt'].strip())}"
        )

    category = raw["category"]
    if category not in VALID_CATEGORIES:
        raise ValueError(f"{ctx}: invalid category {category!r}")

    source_type = raw["source_type"]
    if source_type not in VALID_SOURCE_TYPES:
        raise ValueError(f"{ctx}: invalid source_type {source_type!r}")

    source_tier = raw["source_tier"]
    if isinstance(source_tier, bool) or source_tier not in VALID_TIERS:
        raise ValueError(f"{ctx}: invalid source_tier {source_tier!r}")

    published_date = raw["published_date"]
    if published_date is not None and not _is_iso_date(published_date):
        raise ValueError(f"{ctx}: published_date must be YYYY-MM-DD or null, got {published_date!r}")

    accessed_date = raw["accessed_date"]
    if not _is_iso_date(accessed_date):
        raise ValueError(f"{ctx}: accessed_date must be YYYY-MM-DD, got {accessed_date!r}")

    source_url = raw["source_url"].strip()
    source_domain = _extract_domain(source_url)
    numeric_values = _validate_numeric_values(raw.get("numeric_values", []), ctx)

    return {
        "role": raw["role"].strip(),
        "category": category,
        "claim": raw["claim"].strip(),
        "numeric_values": numeric_values,
        "source_url": source_url,
        "source_title": raw["source_title"].strip(),
        "source_domain": source_domain,
        "source_type": source_type,
        "source_tier": source_tier,
        "published_date": published_date,
        "accessed_date": accessed_date,
        "excerpt": raw["excerpt"].strip(),
        "freshness_basis": None,
        "freshness_status": "unchecked",
        "http_status": None,
        "excerpt_match": "unconfirmed",
        "denylist_hit": False,
        "laundered_source_hit": False,
        "verification_status": "pending",
        "confidence": "medium",
        "verifier_notes": "",
    }


def _load_recency_floor_ratio(denylist_path: Path | None = None) -> float:
    if denylist_path is not None:
        if not denylist_path.is_file():
            raise FileNotFoundError(f"Denylist file not found: {denylist_path}")
        target = denylist_path
    else:
        default_path = Path(__file__).resolve().parent.parent / "assets" / "source-denylist.json"
        if not default_path.is_file():
            return 0.5
        target = default_path
    data = json.loads(target.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{target}: expected JSON object")
    tiers = data.get("recency_tiers", {})
    if not isinstance(tiers, dict):
        raise ValueError(f"{target}: 'recency_tiers' must be an object")
    return float(tiers.get("recency_floor_90d_ratio", 0.5))


def compute_summary(claims: list[dict[str, Any]], recency_floor_ratio: float = 0.5) -> dict[str, Any]:
    fresh_current = sum(1 for c in claims if c.get("freshness_status") == "current")
    fresh_recent = sum(1 for c in claims if c.get("freshness_status") == "recent")
    fresh_historical = sum(1 for c in claims if c.get("freshness_status") == "historical")
    fresh_undated = sum(1 for c in claims if c.get("freshness_status") == "undated")
    dated_count = fresh_current + fresh_recent + fresh_historical
    recency_warning = (fresh_current == 0) or (
        dated_count > 0 and ((fresh_current + fresh_recent) / dated_count) < recency_floor_ratio
    )
    return {
        "total_claims": len(claims),
        "verified": sum(1 for c in claims if c.get("verification_status") == "verified"),
        "disputed": sum(1 for c in claims if c.get("verification_status") == "disputed"),
        "rejected": sum(1 for c in claims if c.get("verification_status") == "rejected"),
        "excerpt_matched": sum(1 for c in claims if c.get("excerpt_match") == "matched"),
        "excerpt_unconfirmed": sum(1 for c in claims if c.get("excerpt_match") == "unconfirmed"),
        "excerpt_not_found": sum(1 for c in claims if c.get("excerpt_match") == "not_found"),
        "freshness_current": fresh_current,
        "freshness_recent": fresh_recent,
        "freshness_historical": fresh_historical,
        "freshness_undated": fresh_undated,
        "denylist_hits": sum(1 for c in claims if c.get("denylist_hit")),
        "laundered_hits": sum(1 for c in claims if c.get("laundered_source_hit")),
        "recency_warning": recency_warning,
    }


def _dedupe_key(claim: dict[str, Any]) -> tuple[str, str]:
    return (re.sub(r"\s+", " ", str(claim.get("claim", "")).strip().lower()), str(claim.get("source_url", "")).strip())


def _prior_ids(output_path: Path) -> dict[tuple[str, str], str]:
    """Map dedupe key -> ID from an earlier ledger at output_path, so a retry re-ingest keeps IDs stable."""
    if not output_path.is_file():
        return {}
    prior = json.loads(output_path.read_text(encoding="utf-8"))
    if not isinstance(prior, dict) or not isinstance(prior.get("claims"), list):
        return {}
    ids: dict[tuple[str, str], str] = {}
    for claim in prior["claims"]:
        cid = claim.get("id") if isinstance(claim, dict) else None
        if isinstance(cid, str) and re.fullmatch(r"E\d+", cid):
            ids.setdefault(_dedupe_key(claim), cid)
    return ids


def ingest_claims(
    work_dir: Path,
    output_path: Path,
    run_id: str | None,
    mode: str,
    *,
    recency_floor_ratio: float | None = None,
) -> dict[str, Any]:
    if mode not in VALID_MODES:
        raise ValueError(f"Invalid mode {mode!r}; expected one of {sorted(VALID_MODES)}")
    if not work_dir.is_dir():
        raise FileNotFoundError(f"Work directory does not exist: {work_dir}")

    claim_files = sorted(work_dir.glob("claims_*.json"))
    if not claim_files:
        raise FileNotFoundError(f"No claims_*.json files found in {work_dir}")

    deduped: list[dict[str, Any]] = []
    seen_keys: set[tuple[str, str]] = set()

    for file_path in claim_files:
        payload = json.loads(file_path.read_text(encoding="utf-8"))
        if not isinstance(payload, dict) or not isinstance(payload.get("claims"), list):
            raise ValueError(f"{file_path}: expected JSON object with a 'claims' list")
        file_role = payload.get("role")
        file_accessed = payload.get("accessed_date")
        for idx, raw_claim in enumerate(payload["claims"]):
            ctx = f"{file_path.name}[{idx}]"
            if isinstance(raw_claim, dict):
                raw_claim = dict(raw_claim)
                if "role" not in raw_claim and isinstance(file_role, str):
                    raw_claim["role"] = file_role
                if "accessed_date" not in raw_claim and isinstance(file_accessed, str):
                    raw_claim["accessed_date"] = file_accessed
            normalized = _validate_and_normalize_claim(raw_claim, ctx)
            dedupe_key = _dedupe_key(normalized)
            if dedupe_key in seen_keys:
                continue
            seen_keys.add(dedupe_key)
            deduped.append(normalized)

    if not deduped:
        raise ValueError(f"Zero claims loaded from {work_dir}")

    prior_ids = _prior_ids(output_path)
    # New claims never reuse an ID from the prior ledger, even one whose claim was dropped.
    next_num = max((int(cid[1:]) for cid in prior_ids.values()), default=0) + 1
    width = 3 if not prior_ids and len(deduped) >= 100 else 2
    for claim in deduped:
        cid = prior_ids.get(_dedupe_key(claim))
        if cid is None:
            cid = f"E{next_num:0{width}d}"
            next_num += 1
        claim["id"] = cid
    deduped.sort(key=lambda c: int(c["id"][1:]))

    floor_ratio = _load_recency_floor_ratio() if recency_floor_ratio is None else float(recency_floor_ratio)
    resolved_run_id = run_id or work_dir.parent.name or "run"
    ledger = {
        "run_id": resolved_run_id,
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "mode": mode,
        "network_check_mode": "unchecked",
        "summary": compute_summary(deduped, recency_floor_ratio=floor_ratio),
        "claims": deduped,
        "conflicts": [],
        "evidence_gaps": [],
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(ledger, indent=2) + "\n", encoding="utf-8")
    return ledger


def _validate_list_items(items: Any, name: str, required_keys: tuple[str, ...]) -> list[dict[str, Any]]:
    if items is None:
        return []
    if not isinstance(items, list):
        raise ValueError(f"verdicts.json: '{name}' must be a list")
    for idx, entry in enumerate(items):
        if not isinstance(entry, dict):
            raise ValueError(f"verdicts.json: {name}[{idx}] must be an object")
        for key in required_keys:
            if key not in entry:
                raise ValueError(f"verdicts.json: {name}[{idx}] missing '{key}'")
    return items


def _validate_conflicts(items: Any, claims_by_id: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    validated = _validate_list_items(items, "conflicts", ("topic", "claim_ids", "explanation"))
    for idx, entry in enumerate(validated):
        for key in ("topic", "explanation"):
            if not isinstance(entry[key], str) or not entry[key].strip():
                raise ValueError(f"verdicts.json: conflicts[{idx}].{key} must be a non-empty string")
        claim_ids = entry["claim_ids"]
        if not isinstance(claim_ids, list) or len(claim_ids) < 2:
            raise ValueError(f"verdicts.json: conflicts[{idx}].claim_ids must be a list of >= 2 claim IDs")
        seen: set[str] = set()
        for cid in claim_ids:
            if not isinstance(cid, str) or cid not in claims_by_id:
                raise ValueError(f"verdicts.json: conflicts[{idx}].claim_ids contains unknown claim ID {cid!r}")
            if cid in seen:
                raise ValueError(f"verdicts.json: conflicts[{idx}].claim_ids contains duplicate ID {cid!r}")
            seen.add(cid)
    return validated


def _validate_evidence_gaps(items: Any) -> list[dict[str, Any]]:
    validated = _validate_list_items(
        items, "evidence_gaps", ("topic", "queries_attempted", "recommended_manual_check")
    )
    for idx, entry in enumerate(validated):
        for key in ("topic", "recommended_manual_check"):
            if not isinstance(entry[key], str) or not entry[key].strip():
                raise ValueError(f"verdicts.json: evidence_gaps[{idx}].{key} must be a non-empty string")
        queries = entry["queries_attempted"]
        if not isinstance(queries, list) or any(not isinstance(q, str) for q in queries):
            raise ValueError(f"verdicts.json: evidence_gaps[{idx}].queries_attempted must be a list of strings")
    return validated


def _extract_verdicts_map(
    payload: Any,
    claims_by_id: dict[str, dict[str, Any]],
    *,
    label: str,
    allow_missing_ids: bool = False,
) -> dict[str, dict[str, Any]]:
    if not isinstance(payload, dict):
        raise ValueError(f"{label}: expected JSON object")

    has_verdicts = "verdicts" in payload
    has_verified_ids = "verified_ids" in payload

    if allow_missing_ids and not has_verdicts and not has_verified_ids and isinstance(payload.get("claims"), list):
        extracted: dict[str, dict[str, Any]] = {}
        for claim in payload["claims"]:
            if not isinstance(claim, dict):
                continue
            cid = claim.get("id")
            status = claim.get("verification_status")
            if cid in claims_by_id and status in VALID_VERDICT_STATUSES:
                conf = claim.get("confidence") if claim.get("confidence") in VALID_CONFIDENCE else "medium"
                notes = claim.get("verifier_notes") if isinstance(claim.get("verifier_notes"), str) else ""
                extracted[cid] = {
                    "id": cid,
                    "verification_status": status,
                    "confidence": conf,
                    "verifier_notes": notes,
                }
        return extracted

    if not has_verdicts and not has_verified_ids:
        raise ValueError(f"{label}: expected object with 'verdicts' or 'verified_ids'")

    raw_verdicts = payload.get("verdicts", [])
    if not isinstance(raw_verdicts, list):
        raise ValueError(f"{label}: 'verdicts' must be a list")

    raw_verified_ids = payload.get("verified_ids", [])
    if raw_verified_ids is None:
        raw_verified_ids = []
    if not isinstance(raw_verified_ids, list):
        raise ValueError(f"{label}: 'verified_ids' must be a list")

    verdicts_by_id: dict[str, dict[str, Any]] = {}
    for idx, verdict in enumerate(raw_verdicts):
        if not isinstance(verdict, dict):
            raise ValueError(f"verdicts[{idx}] must be an object")
        for key in ("id", "verification_status", "confidence", "verifier_notes"):
            if key not in verdict:
                raise ValueError(f"verdicts[{idx}] missing '{key}'")
        cid = verdict["id"]
        if cid not in claims_by_id:
            if allow_missing_ids:
                continue
            raise ValueError(f"verdicts[{idx}] references unknown claim ID {cid!r}")
        if cid in verdicts_by_id:
            raise ValueError(f"verdicts[{idx}] duplicate verdict for ID {cid!r}")
        status = verdict["verification_status"]
        if status not in VALID_VERDICT_STATUSES:
            raise ValueError(f"verdicts[{idx}] ({cid}): invalid verification_status {status!r}")
        confidence = verdict["confidence"]
        if confidence not in VALID_CONFIDENCE:
            raise ValueError(f"verdicts[{idx}] ({cid}): invalid confidence {confidence!r}")
        if not isinstance(verdict["verifier_notes"], str):
            raise ValueError(f"verdicts[{idx}] ({cid}): verifier_notes must be a string")
        verdicts_by_id[cid] = verdict

    for idx, cid in enumerate(raw_verified_ids):
        if not isinstance(cid, str):
            raise ValueError(f"verified_ids[{idx}] must be a string")
        if cid not in claims_by_id:
            if allow_missing_ids:
                continue
            raise ValueError(f"verified_ids[{idx}] references unknown claim ID {cid!r}")
        if cid in verdicts_by_id:
            raise ValueError(f"verified_ids[{idx}] duplicate ID {cid!r} (already in verdicts/verified_ids)")
        claim = claims_by_id[cid]
        if (
            claim.get("denylist_hit")
            or claim.get("laundered_source_hit")
            or claim.get("excerpt_match") != "matched"
            or claim.get("freshness_status") not in {"current", "recent"}
        ):
            raise ValueError(
                f"verified_ids[{idx}] ({cid}) is not clean matched current/recent; "
                "adjudicate it explicitly in 'verdicts' with verifier_notes"
            )
        verdicts_by_id[cid] = {
            "id": cid,
            "verification_status": "verified",
            "confidence": "high",
            "verifier_notes": "",
        }

    return verdicts_by_id


def render_verifier_view(ledger: dict[str, Any]) -> str:
    claims = ledger.get("claims", [])
    s = ledger.get("summary") or compute_summary(claims)
    lines = [
        f"# Verifier View: {ledger.get('run_id', 'run')}",
        (
            f"Mode: {ledger.get('mode', 'deep')} | Network: {ledger.get('network_check_mode', 'unchecked')} | "
            f"Claims: {s.get('total_claims', len(claims))} | Excerpt(matched={s.get('excerpt_matched', 0)}, "
            f"unconfirmed={s.get('excerpt_unconfirmed', 0)}, not_found={s.get('excerpt_not_found', 0)}) | "
            f"Freshness(current={s.get('freshness_current', 0)}, recent={s.get('freshness_recent', 0)}, "
            f"historical={s.get('freshness_historical', 0)}, undated={s.get('freshness_undated', 0)}) | "
            f"Denylist={s.get('denylist_hits', 0)}, Laundered={s.get('laundered_hits', 0)}, "
            f"RecencyWarning={s.get('recency_warning', False)}"
        ),
        "",
    ]

    needs_review: list[dict[str, Any]] = []
    clean_matched: list[dict[str, Any]] = []
    for c in claims:
        if (
            c.get("denylist_hit")
            or c.get("laundered_source_hit")
            or c.get("excerpt_match") != "matched"
            or c.get("freshness_status") not in {"current", "recent"}
            or c.get("source_type") in {"press", "blog", "analyst"}
        ):
            needs_review.append(c)
        else:
            clean_matched.append(c)

    def _append_group(title: str, group: list[dict[str, Any]]) -> None:
        lines.append(f"## {title} ({len(group)})")
        if not group:
            lines.append("- None")
            lines.append("")
            return
        for c in group:
            tier = c.get("source_tier")
            tier_lbl = f"T{tier}" if isinstance(tier, int) else str(tier)
            flags = ""
            if c.get("denylist_hit"):
                flags += " | DENYLIST"
            if c.get("laundered_source_hit"):
                flags += " | LAUNDERED"
            pub = c.get("published_date") or "null"
            http = c.get("http_status") if c.get("http_status") is not None else "null"
            lines.append(
                f"- **{c.get('id')}** | {c.get('role')} | {c.get('category')} | "
                f"{c.get('source_type')}/{tier_lbl} | {c.get('source_domain')} | "
                f"pub={pub} | fresh={c.get('freshness_status')} | http={http} | "
                f"match={c.get('excerpt_match')}{flags}"
            )
            if c.get("excerpt_match") != "matched":
                lines.append(f"  URL: {c.get('source_url', '')}")
            lines.append(f"  Claim: {c.get('claim', '')}")
            lines.append(f"  Excerpt: {c.get('excerpt', '')}")
        lines.append("")

    _append_group("Needs Review", needs_review)
    _append_group("Clean Matched (eligible for verified_ids if no caveat)", clean_matched)
    return "\n".join(lines).rstrip() + "\n"


def render_evidence_digest(ledger: dict[str, Any]) -> str:
    claims = ledger.get("claims", [])
    s = ledger.get("summary") or compute_summary(claims)
    blocked = sum(1 for c in claims if c.get("denylist_hit") or c.get("laundered_source_hit"))
    lines = [
        f"# Evidence Digest: {ledger.get('run_id', 'run')}",
        (
            f"- **Traceability Summary:** {s.get('verified', 0)} verified · {s.get('disputed', 0)} disputed · "
            f"{s.get('rejected', 0)} rejected ({blocked} blocked/laundered SEO mills; excerpt check: "
            f"{s.get('excerpt_matched', 0)} matched / {s.get('excerpt_unconfirmed', 0)} unconfirmed; "
            f"network check: {ledger.get('network_check_mode', 'unchecked')})"
        ),
        "",
        "## Citable Claims (Verified & Disputed)",
    ]

    citable_count = 0
    for c in claims:
        status = c.get("verification_status")
        if (
            status not in {"verified", "disputed"}
            or c.get("denylist_hit")
            or c.get("laundered_source_hit")
            or c.get("excerpt_match") == "not_found"
        ):
            continue
        citable_count += 1
        tier = c.get("source_tier")
        tier_lbl = f"T{tier}" if isinstance(tier, int) else str(tier)
        freshness = str(c.get("freshness_status", "unchecked"))
        hist_tag = ""
        if freshness == "historical":
            pub_ym = str(c.get("published_date") or "unknown")[:7]
            hist_tag = f" [Historical: {pub_ym}]"
        notes = str(c.get("verifier_notes", "")).strip()
        note_suffix = f" — Note: {notes}" if notes else ""
        lines.append(
            f"- [{c.get('id')}] ({status}/{c.get('confidence', 'medium')}, {c.get('category')}, "
            f"{c.get('source_type')}/{tier_lbl}, {freshness}{hist_tag}) {c.get('claim', '')}{note_suffix}"
        )
    if citable_count == 0:
        lines.append("- None")

    lines.extend(["", "## Conflicts"])
    conflicts = ledger.get("conflicts", [])
    if not conflicts:
        lines.append("- None")
    else:
        for cf in conflicts:
            ids = ", ".join(cf.get("claim_ids", []))
            lines.append(f"- **{cf.get('topic', '')}** ({ids}): {cf.get('explanation', '')}")

    lines.extend(["", "## Evidence Gaps"])
    gaps = ledger.get("evidence_gaps", [])
    if not gaps:
        lines.append("- None")
    else:
        for gap in gaps:
            queries = "; ".join(gap.get("queries_attempted", []))
            lines.append(
                f"- **{gap.get('topic', '')}** | queries: {queries or 'none'} | manual check: {gap.get('recommended_manual_check', '')}"
            )

    return "\n".join(lines).rstrip() + "\n"


def merge_verdicts(
    base_path: Path,
    verdicts_path: Path,
    output_path: Path,
    *,
    recency_floor_ratio: float | None = None,
    prior_verdicts_path: Path | None = None,
) -> dict[str, Any]:
    if not base_path.is_file():
        raise FileNotFoundError(f"Base claims file not found: {base_path}")
    if not verdicts_path.is_file():
        raise FileNotFoundError(f"Verdicts file not found: {verdicts_path}")
    if prior_verdicts_path is not None and not prior_verdicts_path.is_file():
        raise FileNotFoundError(f"Prior verdicts file not found: {prior_verdicts_path}")

    base_ledger = json.loads(base_path.read_text(encoding="utf-8"))
    verdicts_payload = json.loads(verdicts_path.read_text(encoding="utf-8"))

    if not isinstance(base_ledger, dict) or not isinstance(base_ledger.get("claims"), list):
        raise ValueError(f"{base_path}: expected ledger object with 'claims' list")

    base_claims = deepcopy(base_ledger["claims"])
    claims_by_id: dict[str, dict[str, Any]] = {}
    for claim in base_claims:
        cid = claim.get("id")
        if not isinstance(cid, str) or not re.fullmatch(r"E\d+", cid):
            raise ValueError(f"{base_path}: claim missing valid ID: {cid!r}")
        if cid in claims_by_id:
            raise ValueError(f"{base_path}: duplicate claim ID {cid}")
        claims_by_id[cid] = claim

    verdicts_by_id: dict[str, dict[str, Any]] = {}
    prior_payload: dict[str, Any] | None = None
    if prior_verdicts_path is not None:
        raw_prior = json.loads(prior_verdicts_path.read_text(encoding="utf-8"))
        verdicts_by_id = _extract_verdicts_map(
            raw_prior, claims_by_id, label=str(prior_verdicts_path), allow_missing_ids=True
        )
        prior_payload = raw_prior

    new_verdicts = _extract_verdicts_map(
        verdicts_payload, claims_by_id, label=str(verdicts_path), allow_missing_ids=False
    )
    verdicts_by_id.update(new_verdicts)

    missing_ids = sorted(set(claims_by_id) - set(verdicts_by_id))
    if missing_ids:
        raise ValueError(f"Missing verdicts for claim IDs: {', '.join(missing_ids)}")

    for cid, claim in claims_by_id.items():
        verdict = verdicts_by_id[cid]
        notes = verdict["verifier_notes"].strip()
        status = verdict["verification_status"]
        if claim.get("denylist_hit") or claim.get("laundered_source_hit"):
            status = "rejected"
            tag = "[auto-rejected: denylist/laundered source]"
            if tag not in notes:
                notes = f"{notes} {tag}".strip()
        elif claim.get("excerpt_match") == "not_found":
            status = "rejected"
            tag = "[auto-rejected: excerpt not found on source page]"
            if tag not in notes:
                notes = f"{notes} {tag}".strip()
        claim["verification_status"] = status
        claim["confidence"] = verdict["confidence"]
        claim["verifier_notes"] = notes

    if "conflicts" in verdicts_payload:
        raw_conflicts = verdicts_payload["conflicts"]
    elif prior_payload is not None and isinstance(prior_payload.get("conflicts"), list):
        raw_conflicts = [
            cf
            for cf in prior_payload["conflicts"]
            if isinstance(cf, dict)
            and isinstance(cf.get("claim_ids"), list)
            and all(isinstance(cid, str) and cid in claims_by_id for cid in cf["claim_ids"])
        ]
    else:
        raw_conflicts = []
    conflicts = _validate_conflicts(raw_conflicts, claims_by_id)

    if "evidence_gaps" in verdicts_payload:
        raw_gaps = verdicts_payload["evidence_gaps"]
    elif prior_payload is not None:
        raw_gaps = prior_payload.get("evidence_gaps", [])
    else:
        raw_gaps = []
    evidence_gaps = _validate_evidence_gaps(raw_gaps)

    floor_ratio = _load_recency_floor_ratio() if recency_floor_ratio is None else float(recency_floor_ratio)
    merged = {
        "run_id": base_ledger.get("run_id", output_path.parent.name or "run"),
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "mode": base_ledger.get("mode", "deep"),
        "network_check_mode": base_ledger.get("network_check_mode", "unchecked"),
        "summary": compute_summary(base_claims, recency_floor_ratio=floor_ratio),
        "claims": base_claims,
        "conflicts": conflicts,
        "evidence_gaps": evidence_gaps,
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(merged, indent=2) + "\n", encoding="utf-8")
    return merged


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Ingest Wave 1 claims or merge Wave 2 verdicts into canonical evidence.json."
    )
    parser.add_argument("--ingest", type=Path, help="Work directory containing claims_*.json")
    parser.add_argument("--run-id", type=str, default=None, help="Run ID override for --ingest")
    parser.add_argument("--mode", type=str, default="deep", choices=sorted(VALID_MODES))
    parser.add_argument("--base", type=Path, help="Base checked_claims.json for verdict merge")
    parser.add_argument("--verdicts", type=Path, help="Wave 2 work/verdicts.json file")
    parser.add_argument(
        "--prior-verdicts",
        type=Path,
        default=None,
        help="Optional prior verdicts.json or evidence.json to inherit unchanged verdicts on retry",
    )
    parser.add_argument(
        "--denylist",
        type=Path,
        default=None,
        help="Optional source-denylist.json path for recency_floor_90d_ratio",
    )
    parser.add_argument(
        "--verifier-view",
        type=Path,
        default=None,
        help="Optional output path for compact Wave 2 verifier_view.md",
    )
    parser.add_argument(
        "--digest",
        type=Path,
        default=None,
        help="Optional output path for compact Wave 3 evidence_digest.md (on --base/--verdicts merge)",
    )
    parser.add_argument("--output", type=Path, required=True, help="Output JSON path")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    has_ingest = args.ingest is not None
    has_merge = args.base is not None or args.verdicts is not None

    if has_ingest and has_merge:
        parser.error("Use either --ingest OR (--base and --verdicts), not both.")
    if not has_ingest and not (args.base is not None and args.verdicts is not None):
        parser.error("Must provide either --ingest <work_dir> or both --base and --verdicts.")

    try:
        floor_ratio = _load_recency_floor_ratio(args.denylist)
        if has_ingest:
            ledger = ingest_claims(
                args.ingest, args.output, args.run_id, args.mode, recency_floor_ratio=floor_ratio
            )
            if args.verifier_view is not None:
                args.verifier_view.parent.mkdir(parents=True, exist_ok=True)
                args.verifier_view.write_text(render_verifier_view(ledger), encoding="utf-8")
            print(
                f"Ingested {ledger['summary']['total_claims']} unique claims -> {args.output}"
            )
        else:
            ledger = merge_verdicts(
                args.base,
                args.verdicts,
                args.output,
                recency_floor_ratio=floor_ratio,
                prior_verdicts_path=args.prior_verdicts,
            )
            if args.digest is not None:
                args.digest.parent.mkdir(parents=True, exist_ok=True)
                args.digest.write_text(render_evidence_digest(ledger), encoding="utf-8")
            s = ledger["summary"]
            print(
                f"Merged evidence ledger -> {args.output} "
                f"(total={s['total_claims']}, verified={s['verified']}, "
                f"disputed={s['disputed']}, rejected={s['rejected']})"
            )
    except (FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
