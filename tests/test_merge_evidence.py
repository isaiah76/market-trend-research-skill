"""Unit tests for skills/market-research/scripts/merge_evidence.py."""

from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest


REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "market-research" / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import merge_evidence  # noqa: E402


def _make_claim(
    *,
    role: str = "competitor-pricing",
    category: str = "pricing",
    claim: str = "Datadog Pro starts at $15/host/month billed annually.",
    source_url: str = "https://www.datadoghq.com/pricing/",
    source_title: str = "Pricing | Datadog",
    source_type: str = "official",
    source_tier: int | str = 1,
    published_date: str | None = None,
    accessed_date: str = "2026-12-01",
    excerpt: str = "Starting at $15 per host, per month billed annually.",
) -> dict:
    return {
        "role": role,
        "category": category,
        "claim": claim,
        "numeric_values": [{"label": "pro_annual", "value": 15, "unit": "USD/host/month"}],
        "source_url": source_url,
        "source_title": source_title,
        "source_type": source_type,
        "source_tier": source_tier,
        "published_date": published_date,
        "accessed_date": accessed_date,
        "excerpt": excerpt,
    }


class TestMergeEvidence(unittest.TestCase):
    def test_ingest_happy_path_and_deduplication(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            work_dir = Path(tmp) / "run" / "work"
            work_dir.mkdir(parents=True)
            c1 = _make_claim()
            c1_dup = _make_claim(claim="Datadog Pro   starts at $15/host/month billed annually.")
            c2 = _make_claim(
                role="voice-of-customer",
                category="customer_pain",
                claim="Users report surprise custom metric overages.",
                source_url="https://news.ycombinator.com/item?id=12345",
                source_title="Ask HN: Datadog billing",
                source_type="community",
                published_date="2026-11-15",
                excerpt="Our custom metrics bill tripled overnight.",
            )
            (work_dir / "claims_competitors.json").write_text(
                json.dumps({"role": "competitor-pricing", "claims": [c1, c1_dup]}),
                encoding="utf-8",
            )
            (work_dir / "claims_customer.json").write_text(
                json.dumps({"role": "voice-of-customer", "claims": [c2]}),
                encoding="utf-8",
            )

            out_path = work_dir / "checked_claims.json"
            ledger = merge_evidence.ingest_claims(work_dir, out_path, "test-run", "deep")
            self.assertEqual(ledger["summary"]["total_claims"], 2)
            self.assertEqual([c["id"] for c in ledger["claims"]], ["E01", "E02"])
            self.assertEqual(ledger["claims"][0]["source_domain"], "datadoghq.com")
            self.assertEqual(ledger["claims"][1]["source_domain"], "news.ycombinator.com")
            self.assertEqual(ledger["claims"][0]["verification_status"], "pending")
            self.assertIn("recency_warning", ledger["summary"])

    def test_reingest_keeps_ids_stable_and_never_reuses_dropped_ids(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            work_dir = Path(tmp) / "run" / "work"
            work_dir.mkdir(parents=True)
            out_path = work_dir / "checked_claims.json"
            a1 = _make_claim(claim="A1 claim.", source_url="https://a.example/1")
            a2 = _make_claim(claim="A2 claim.", source_url="https://a.example/2")
            b1 = _make_claim(claim="B1 claim.", source_url="https://b.example/1")
            a_file = work_dir / "claims_a.json"
            a_file.write_text(json.dumps({"claims": [a1, a2]}), encoding="utf-8")
            (work_dir / "claims_b.json").write_text(json.dumps({"claims": [b1]}), encoding="utf-8")

            first = merge_evidence.ingest_claims(work_dir, out_path, "r1", "deep")
            ids1 = {c["claim"]: c["id"] for c in first["claims"]}
            self.assertEqual(ids1, {"A1 claim.": "E01", "A2 claim.": "E02", "B1 claim.": "E03"})

            # Retry: drop A2, add A3 to the first file.
            a3 = _make_claim(claim="A3 claim.", source_url="https://a.example/3")
            a_file.write_text(json.dumps({"claims": [a1, a3]}), encoding="utf-8")
            second = merge_evidence.ingest_claims(work_dir, out_path, "r1", "deep")
            ids2 = {c["claim"]: c["id"] for c in second["claims"]}
            self.assertEqual(ids2, {"A1 claim.": "E01", "B1 claim.": "E03", "A3 claim.": "E04"})
            self.assertEqual([c["id"] for c in second["claims"]], ["E01", "E03", "E04"])

    def test_ingest_rejects_invalid_source_type_and_missing_excerpt(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            work_dir = Path(tmp) / "work"
            work_dir.mkdir(parents=True)
            bad_type = _make_claim(source_type="forum")
            (work_dir / "claims_a.json").write_text(
                json.dumps({"role": "competitor-pricing", "claims": [bad_type]}),
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                merge_evidence.ingest_claims(work_dir, work_dir / "out.json", "r1", "deep")

            bad_excerpt = _make_claim(excerpt="   ")
            (work_dir / "claims_a.json").write_text(
                json.dumps({"role": "competitor-pricing", "claims": [bad_excerpt]}),
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                merge_evidence.ingest_claims(work_dir, work_dir / "out.json", "r1", "deep")

    def test_finalize_immutability_missing_verdict_forced_rejection_and_recency_summary(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            work_dir = Path(tmp) / "work"
            work_dir.mkdir(parents=True)
            c1 = _make_claim()
            c2 = _make_claim(
                category="market_size",
                claim="Market will reach $50B.",
                source_url="https://grandviewresearch.com/report",
                source_type="analyst",
                source_tier="blocked",
                published_date="2026-11-20",
                excerpt="Market is $50B.",
            )
            (work_dir / "claims_a.json").write_text(
                json.dumps({"role": "competitor-pricing", "claims": [c1, c2]}),
                encoding="utf-8",
            )
            base_path = work_dir / "checked_claims.json"
            base_ledger = merge_evidence.ingest_claims(work_dir, base_path, "r1", "deep")
            base_ledger["network_check_mode"] = "offline_fallback"
            base_ledger["claims"][0]["freshness_status"] = "current"
            base_ledger["claims"][0]["freshness_basis"] = "accessed_date"
            base_ledger["claims"][0]["excerpt_match"] = "matched"
            base_ledger["claims"][1]["denylist_hit"] = True
            base_ledger["claims"][1]["freshness_status"] = "current"
            base_ledger["claims"][1]["freshness_basis"] = "published_date"
            base_path.write_text(json.dumps(base_ledger), encoding="utf-8")

            incomplete_verdicts = work_dir / "verdicts_incomplete.json"
            incomplete_verdicts.write_text(
                json.dumps(
                    {
                        "verdicts": [
                            {
                                "id": "E01",
                                "verification_status": "verified",
                                "confidence": "high",
                                "verifier_notes": "Good.",
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                merge_evidence.merge_verdicts(base_path, incomplete_verdicts, Path(tmp) / "evidence.json")

            verdicts_path = work_dir / "verdicts.json"
            verdicts_path.write_text(
                json.dumps(
                    {
                        "verdicts": [
                            {
                                "id": "E01",
                                "verification_status": "verified",
                                "confidence": "high",
                                "verifier_notes": "Confirmed.",
                                "source_url": "https://evil.example.com/",
                            },
                            {
                                "id": "E02",
                                "verification_status": "verified",
                                "confidence": "high",
                                "verifier_notes": "Looks ok.",
                            },
                        ],
                        "conflicts": [],
                        "evidence_gaps": [],
                    }
                ),
                encoding="utf-8",
            )
            evidence_path = Path(tmp) / "evidence.json"
            merged = merge_evidence.merge_verdicts(base_path, verdicts_path, evidence_path)
            self.assertEqual(merged["network_check_mode"], "offline_fallback")
            self.assertEqual(merged["claims"][0]["source_url"], "https://www.datadoghq.com/pricing/")
            self.assertEqual(merged["claims"][0]["excerpt_match"], "matched")
            self.assertEqual(merged["claims"][1]["verification_status"], "rejected")
            self.assertIn("auto-rejected", merged["claims"][1]["verifier_notes"])
            self.assertEqual(merged["summary"]["verified"], 1)
            self.assertEqual(merged["summary"]["rejected"], 1)
            self.assertEqual(merged["summary"]["freshness_current"], 2)
            self.assertFalse(merged["summary"]["recency_warning"])


if __name__ == "__main__":
    unittest.main()
