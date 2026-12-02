#!/usr/bin/env python3
"""Compute deterministic Low/Base/High TAM/SAM/SOM market sizing from audited inputs.

Usage:
  python3 sizing_math.py --input sizing_inputs.json --evidence evidence.json --output sizing.json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Any


CURRENCY_SYMBOLS = {"USD": "$", "EUR": "€"}
REQUIRED_PARAMS = ("population", "sam_share", "som_share_of_sam", "annual_arpu")


def _format_money(amount: float, symbol: str) -> str:
    if amount >= 1_000_000_000:
        return f"{symbol}{amount / 1_000_000_000:.2f}B"
    if amount >= 1_000_000:
        return f"{symbol}{amount / 1_000_000:.1f}M"
    if amount >= 1_000:
        return f"{symbol}{amount / 1_000:.1f}K"
    return f"{symbol}{amount:,.0f}"


def _format_count(value: float) -> str:
    if value >= 1_000_000:
        return f"{value / 1_000_000:.2f}M"
    if value >= 1_000:
        return f"{value:,.0f}"
    return f"{value:g}"


def _validate_param(
    name: str,
    param: Any,
    claims_by_id: dict[str, dict[str, Any]],
    *,
    is_share: bool,
) -> dict[str, Any]:
    if not isinstance(param, dict):
        raise ValueError(f"bottom_up.{name} must be an object")
    for key in ("label", "low", "base", "high", "source_ref"):
        if key not in param:
            raise ValueError(f"bottom_up.{name} missing required key '{key}'")

    vals: dict[str, float] = {}
    for bound in ("low", "base", "high"):
        v = param[bound]
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            raise ValueError(f"bottom_up.{name}.{bound} must be a number")
        vals[bound] = float(v)

    if not (vals["low"] <= vals["base"] <= vals["high"]):
        raise ValueError(
            f"bottom_up.{name} requires low <= base <= high, got {vals['low']}, {vals['base']}, {vals['high']}"
        )

    if is_share:
        if vals["low"] <= 0 or vals["high"] > 1:
            raise ValueError(f"bottom_up.{name} share must be in (0, 1], got {vals['low']}..{vals['high']}")
    else:
        if vals["low"] <= 0:
            raise ValueError(f"bottom_up.{name} values must be > 0, got low={vals['low']}")

    raw_ref = param["source_ref"]
    # A list cites every claim an input was built from (e.g. US + EU firm counts summed).
    if isinstance(raw_ref, list):
        refs = [str(r).strip() for r in raw_ref]
        if not refs or any(r.lower() == "assumption" for r in refs):
            raise ValueError(f"bottom_up.{name}.source_ref list must hold one or more claim IDs, not 'assumption'")
        if len(set(refs)) != len(refs):
            raise ValueError(f"bottom_up.{name}.source_ref list has duplicate IDs")
        source_ref: str | list[str] = refs
    else:
        source_ref = str(raw_ref).strip()
        refs = [] if source_ref.lower() == "assumption" else [source_ref]
    for ref in refs:
        if ref not in claims_by_id:
            raise ValueError(f"bottom_up.{name}.source_ref {ref!r} not found in evidence.json")
        claim = claims_by_id[ref]
        if claim.get("denylist_hit") or claim.get("laundered_source_hit"):
            raise ValueError(f"bottom_up.{name}.source_ref {ref} is denylisted/laundered")
        if claim.get("excerpt_match") == "not_found":
            raise ValueError(f"bottom_up.{name}.source_ref {ref} has excerpt_match='not_found'")
        if claim.get("verification_status") != "verified":
            raise ValueError(
                f"bottom_up.{name}.source_ref {ref} must be 'verified', got {claim.get('verification_status')!r}"
            )

    return {
        "label": str(param["label"]).strip(),
        "low": vals["low"],
        "base": vals["base"],
        "high": vals["high"],
        "unit": str(param.get("unit", "share" if is_share else "")).strip(),
        "source_ref": source_ref if refs else "assumption",
        "rationale": str(param.get("rationale", "")).strip(),
    }


def compute_sizing(inputs: dict[str, Any], evidence: dict[str, Any]) -> dict[str, Any]:
    currency = str(inputs.get("currency", "USD")).upper()
    if currency not in CURRENCY_SYMBOLS:
        raise ValueError(f"Unsupported currency {currency!r}; expected USD or EUR")
    symbol = CURRENCY_SYMBOLS[currency]

    scope = str(inputs.get("scope", "")).strip()
    if not scope:
        raise ValueError("sizing_inputs.json missing non-empty 'scope'")

    bottom_up_raw = inputs.get("bottom_up")
    if not isinstance(bottom_up_raw, dict):
        raise ValueError("sizing_inputs.json missing 'bottom_up' object")

    claims_list = evidence.get("claims")
    if not isinstance(claims_list, list):
        raise ValueError("evidence.json missing 'claims' list")
    claims_by_id = {str(c["id"]): c for c in claims_list if isinstance(c, dict) and "id" in c}

    params: dict[str, dict[str, Any]] = {}
    assumptions_used: list[dict[str, Any]] = []
    evidence_refs_used: list[str] = []

    for name in REQUIRED_PARAMS:
        if name not in bottom_up_raw:
            raise ValueError(f"bottom_up missing required parameter '{name}'")
        is_share = name in {"sam_share", "som_share_of_sam"}
        validated = _validate_param(name, bottom_up_raw[name], claims_by_id, is_share=is_share)
        params[name] = validated
        if validated["source_ref"] == "assumption":
            assumptions_used.append({"parameter": name, **validated})
        else:
            ref = validated["source_ref"]
            evidence_refs_used.extend(ref if isinstance(ref, list) else [ref])

    scenarios: dict[str, dict[str, float]] = {}
    for tier in ("low", "base", "high"):
        pop = params["population"][tier]
        arpu = params["annual_arpu"][tier]
        sam_share = params["sam_share"][tier]
        som_share = params["som_share_of_sam"][tier]

        tam = round(pop * arpu, 2)
        sam = round(tam * sam_share, 2)
        som = round(sam * som_share, 2)
        som_pct_tam = round((som / tam) * 100, 2) if tam > 0 else 0.0
        scenarios[tier] = {
            "population": pop,
            "annual_arpu": arpu,
            "sam_share": sam_share,
            "som_share_of_sam": som_share,
            "tam": tam,
            "sam": sam,
            "som": som,
            "som_pct_of_tam": som_pct_tam,
        }

    base_tam = scenarios["base"]["tam"]
    base_sam = scenarios["base"]["sam"]

    top_down_raw = inputs.get("top_down_comparables", [])
    if not isinstance(top_down_raw, list):
        raise ValueError("top_down_comparables must be a list if provided")

    top_down_comparisons: list[dict[str, Any]] = []
    for idx, comp in enumerate(top_down_raw):
        if not isinstance(comp, dict):
            raise ValueError(f"top_down_comparables[{idx}] must be an object")
        ref = str(comp.get("source_ref", "")).strip()
        if ref not in claims_by_id:
            raise ValueError(f"top_down_comparables[{idx}].source_ref {ref!r} not found in evidence.json")
        claim = claims_by_id[ref]
        if claim.get("denylist_hit") or claim.get("laundered_source_hit"):
            raise ValueError(f"top_down_comparables[{idx}].source_ref {ref} is denylisted/laundered")
        if claim.get("excerpt_match") == "not_found":
            raise ValueError(f"top_down_comparables[{idx}].source_ref {ref} has excerpt_match='not_found'")
        if claim.get("verification_status") not in {"verified", "disputed"}:
            raise ValueError(
                f"top_down_comparables[{idx}].source_ref {ref} has disallowed status {claim.get('verification_status')!r}"
            )
        val = comp.get("value", comp.get("value_usd", comp.get("value_eur")))
        if isinstance(val, bool) or not isinstance(val, (int, float)) or float(val) <= 0:
            raise ValueError(f"top_down_comparables[{idx}] requires positive numeric value")
        val_f = float(val)
        evidence_refs_used.append(ref)
        top_down_comparisons.append(
            {
                "label": str(comp.get("label", ref)).strip(),
                "value": val_f,
                "year": comp.get("year"),
                "source_ref": ref,
                "scope_notes": str(comp.get("scope_notes", "")).strip(),
                "ratio_to_base_tam": round(val_f / base_tam, 2) if base_tam > 0 else None,
                "ratio_to_base_sam": round(val_f / base_sam, 2) if base_sam > 0 else None,
            }
        )

    table_lines = [
        f"| Scenario | Population | Annual ARPU | SAM Share | SOM Share (of SAM) | TAM | SAM | SOM | SOM % of TAM | Attribution |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for tier in ("low", "base", "high"):
        sc = scenarios[tier]
        table_lines.append(
            f"| {tier.capitalize()} | {_format_count(sc['population'])} | {_format_money(sc['annual_arpu'], symbol)} | "
            f"{sc['sam_share'] * 100:.1f}% | {sc['som_share_of_sam'] * 100:.1f}% | "
            f"{_format_money(sc['tam'], symbol)} | {_format_money(sc['sam'], symbol)} | "
            f"{_format_money(sc['som'], symbol)} | {sc['som_pct_of_tam']:.2f}% | [sizing.json] |"
        )

    return {
        "scope": scope,
        "currency": currency,
        "inputs": params,
        "scenarios": scenarios,
        "assumptions_used": assumptions_used,
        "evidence_refs_used": sorted(set(evidence_refs_used), key=lambda x: int(x[1:])),
        "top_down_comparisons": top_down_comparisons,
        "markdown_table": "\n".join(table_lines),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Compute deterministic TAM/SAM/SOM market sizing from sizing_inputs.json and evidence.json."
    )
    parser.add_argument("--input", type=Path, required=True, help="Path to sizing_inputs.json")
    parser.add_argument("--evidence", type=Path, required=True, help="Path to evidence.json")
    parser.add_argument("--output", type=Path, required=True, help="Output sizing.json path")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if not args.input.is_file():
            raise FileNotFoundError(f"Sizing inputs file not found: {args.input}")
        if not args.evidence.is_file():
            raise FileNotFoundError(f"Evidence file not found: {args.evidence}")
        inputs = json.loads(args.input.read_text(encoding="utf-8"))
        evidence = json.loads(args.evidence.read_text(encoding="utf-8"))
        result = compute_sizing(inputs, evidence)
    except (FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    sym = CURRENCY_SYMBOLS[result["currency"]]
    base = result["scenarios"]["base"]
    print(
        f"Computed sizing -> {args.output} (Base TAM={_format_money(base['tam'], sym)}, "
        f"SAM={_format_money(base['sam'], sym)}, SOM={_format_money(base['som'], sym)})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
