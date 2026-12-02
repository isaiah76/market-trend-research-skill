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
        if not isinstance(item["unit"], str) or not isinstance(item["unit"], str) or not item["unit"].strip():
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


def _compute_summary(claims: list[dict[str, Any]], recency_floor_ratio: float = 0.5) -> dict[str, Any]:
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


def ingest_claims(work_dir: Path, output_path: Path, run_id: str | None, mode: str) -> dict[str, Any]:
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
        for idx, raw_claim in enumerate(payload["claims"]):
            ctx = f"{file_path.name}[{idx}]"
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

    resolved_run_id = run_id or work_dir.parent.name or "run"
    ledger = {
        "run_id": resolved_run_id,
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "mode": mode,
        "network_check_mode": "unchecked",
        "summary": _compute_summary(deduped),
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


def merge_verdicts(base_path: Path, verdicts_path: Path, output_path: Path) -> dict[str, Any]:
    if not base_path.is_file():
        raise FileNotFoundError(f"Base claims file not found: {base_path}")
    if not verdicts_path.is_file():
        raise FileNotFoundError(f"Verdicts file not found: {verdicts_path}")

    base_ledger = json.loads(base_path.read_text(encoding="utf-8"))
    verdicts_payload = json.loads(verdicts_path.read_text(encoding="utf-8"))

    if not isinstance(base_ledger, dict) or not isinstance(base_ledger.get("claims"), list):
        raise ValueError(f"{base_path}: expected ledger object with 'claims' list")
    if not isinstance(verdicts_payload, dict) or not isinstance(verdicts_payload.get("verdicts"), list):
        raise ValueError(f"{verdicts_path}: expected object with 'verdicts' list")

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
    for idx, verdict in enumerate(verdicts_payload["verdicts"]):
        if not isinstance(verdict, dict):
            raise ValueError(f"verdicts[{idx}] must be an object")
        for key in ("id", "verification_status", "confidence", "verifier_notes"):
            if key not in verdict:
                raise ValueError(f"verdicts[{idx}] missing '{key}'")
        cid = verdict["id"]
        if cid not in claims_by_id:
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
        claim["verification_status"] = status
        claim["confidence"] = verdict["confidence"]
        claim["verifier_notes"] = notes

    conflicts = _validate_list_items(
        verdicts_payload.get("conflicts", []),
        "conflicts",
        ("topic", "claim_ids", "explanation"),
    )
    evidence_gaps = _validate_list_items(
        verdicts_payload.get("evidence_gaps", []),
        "evidence_gaps",
        ("topic", "queries_attempted", "recommended_manual_check"),
    )

    merged = {
        "run_id": base_ledger.get("run_id", output_path.parent.name or "run"),
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "mode": base_ledger.get("mode", "deep"),
        "network_check_mode": base_ledger.get("network_check_mode", "unchecked"),
        "summary": _compute_summary(base_claims),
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
        if has_ingest:
            ledger = ingest_claims(args.ingest, args.output, args.run_id, args.mode)
            print(
                f"Ingested {ledger['summary']['total_claims']} unique claims -> {args.output}"
            )
        else:
            ledger = merge_verdicts(args.base, args.verdicts, args.output)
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
