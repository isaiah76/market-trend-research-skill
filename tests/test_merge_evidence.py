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

            short_excerpt = _make_claim(excerpt="Too short.")
            (work_dir / "claims_a.json").write_text(
                json.dumps({"role": "competitor-pricing", "claims": [short_excerpt]}),
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                merge_evidence.ingest_claims(work_dir, work_dir / "out.json", "r1", "deep")

    def test_auto_rejects_not_found_and_validates_conflicts_gaps_and_denylist_ratio(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            work_dir = Path(tmp) / "work"
            work_dir.mkdir(parents=True)
            c1 = _make_claim(claim="Claim 1.", source_url="https://a.example/1")
            c2 = _make_claim(claim="Claim 2.", source_url="https://a.example/2")
            (work_dir / "claims_a.json").write_text(
                json.dumps({"role": "competitor-pricing", "claims": [c1, c2]}),
                encoding="utf-8",
            )
            base_path = work_dir / "checked_claims.json"
            base = merge_evidence.ingest_claims(work_dir, base_path, "r1", "deep")
            base["claims"][0]["freshness_status"] = "current"
            base["claims"][0]["excerpt_match"] = "matched"
            base["claims"][1]["freshness_status"] = "historical"
            base["claims"][1]["excerpt_match"] = "not_found"
            base_path.write_text(json.dumps(base), encoding="utf-8")

            verdicts_path = work_dir / "verdicts.json"
            # Valid conflicts and evidence_gaps + verifier mistakenly marks not_found E02 as verified
            verdicts_path.write_text(
                json.dumps(
                    {
                        "verdicts": [
                            {"id": "E01", "verification_status": "verified", "confidence": "high", "verifier_notes": "Ok."},
                            {"id": "E02", "verification_status": "verified", "confidence": "high", "verifier_notes": "Missed."},
                        ],
                        "conflicts": [
                            {"topic": "Pricing tier", "claim_ids": ["E01", "E02"], "explanation": "Diverge."}
                        ],
                        "evidence_gaps": [
                            {"topic": "Enterprise", "queries_attempted": ["vendor enterprise"], "recommended_manual_check": "Ask sales."}
                        ],
                    }
                ),
                encoding="utf-8",
            )
            denylist_path = Path(tmp) / "denylist.json"
            denylist_path.write_text(
                json.dumps({"recency_tiers": {"recency_floor_90d_ratio": 0.75}}),
                encoding="utf-8",
            )
            out_path = Path(tmp) / "evidence.json"
            rc = merge_evidence.main(
                [
                    "--base",
                    str(base_path),
                    "--verdicts",
                    str(verdicts_path),
                    "--denylist",
                    str(denylist_path),
                    "--output",
                    str(out_path),
                ]
            )
            self.assertEqual(rc, 0)
            merged = json.loads(out_path.read_text(encoding="utf-8"))
            self.assertEqual(merged["claims"][1]["verification_status"], "rejected")
            self.assertIn("excerpt not found", merged["claims"][1]["verifier_notes"])
            self.assertEqual(merged["summary"]["verified"], 1)
            self.assertEqual(merged["summary"]["rejected"], 1)
            # 1 current / 2 dated = 0.5 < 0.75 custom floor -> recency_warning True
            self.assertTrue(merged["summary"]["recency_warning"])

            # Invalid conflicts / evidence_gaps cases
            bad_cases = [
                ("conflict < 2 IDs", {"conflicts": [{"topic": "T", "claim_ids": ["E01"], "explanation": "X"}]}),
                ("conflict unknown ID", {"conflicts": [{"topic": "T", "claim_ids": ["E01", "E99"], "explanation": "X"}]}),
                ("conflict duplicate ID", {"conflicts": [{"topic": "T", "claim_ids": ["E01", "E01"], "explanation": "X"}]}),
                ("gap non-list queries", {"evidence_gaps": [{"topic": "T", "queries_attempted": "q1", "recommended_manual_check": "M"}]}),
                ("gap non-string query", {"evidence_gaps": [{"topic": "T", "queries_attempted": [123], "recommended_manual_check": "M"}]}),
            ]
            for label, override in bad_cases:
                with self.subTest(label=label):
                    payload = {
                        "verdicts": [
                            {"id": "E01", "verification_status": "verified", "confidence": "high", "verifier_notes": "Ok."},
                            {"id": "E02", "verification_status": "rejected", "confidence": "low", "verifier_notes": "No."},
                        ],
                        "conflicts": [],
                        "evidence_gaps": [],
                    }
                    payload.update(override)
                    verdicts_path.write_text(json.dumps(payload), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        merge_evidence.merge_verdicts(base_path, verdicts_path, out_path)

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

    def test_top_level_defaults_shorthand_verified_ids_delta_retry_and_digests(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            work_dir = tdir / "work"
            work_dir.mkdir(parents=True)

            # Top-level role and accessed_date inheritance + per-claim override
            compact_claims = {
                "role": "competitor-pricing",
                "accessed_date": "2026-12-01",
                "claims": [
                    {
                        "category": "pricing",
                        "claim": "Vendor A Pro costs $15/seat/mo.",
                        "source_url": "https://a.example/pricing",
                        "source_title": "Pricing A",
                        "source_type": "official",
                        "source_tier": 1,
                        "published_date": None,
                        "excerpt": "Pro plan starts at $15 per seat monthly.",
                    },
                    {
                        "role": "voice-of-customer",
                        "category": "customer_pain",
                        "claim": "Users report legacy billing spike.",
                        "source_url": "https://news.ycombinator.com/item?id=1",
                        "source_title": "HN Thread",
                        "source_type": "community",
                        "source_tier": 1,
                        "published_date": "2026-01-10",
                        "accessed_date": "2026-11-30",
                        "excerpt": "Our annual renewal jumped 40% without notice.",
                    },
                    {
                        "category": "pricing",
                        "claim": "Enterprise tier is quote-only.",
                        "source_url": "https://b.example/pricing",
                        "source_title": "Pricing B",
                        "source_type": "official",
                        "source_tier": 1,
                        "published_date": None,
                        "excerpt": "Contact sales for custom enterprise pricing.",
                    },
                ],
            }
            (work_dir / "claims_compact.json").write_text(json.dumps(compact_claims), encoding="utf-8")
            base_path = work_dir / "checked_claims.json"
            ledger = merge_evidence.ingest_claims(work_dir, base_path, "compact-run", "deep")
            self.assertEqual(ledger["claims"][0]["role"], "competitor-pricing")
            self.assertEqual(ledger["claims"][0]["accessed_date"], "2026-12-01")
            self.assertEqual(ledger["claims"][1]["role"], "voice-of-customer")
            self.assertEqual(ledger["claims"][1]["accessed_date"], "2026-11-30")

            # Simulate check_citations output: E01 clean matched current, E02 historical matched, E03 unconfirmed
            ledger["network_check_mode"] = "online"
            ledger["claims"][0]["freshness_status"] = "current"
            ledger["claims"][0]["excerpt_match"] = "matched"
            ledger["claims"][1]["freshness_status"] = "historical"
            ledger["claims"][1]["excerpt_match"] = "matched"
            ledger["claims"][2]["freshness_status"] = "current"
            ledger["claims"][2]["excerpt_match"] = "unconfirmed"
            base_path.write_text(json.dumps(ledger), encoding="utf-8")

            # render_verifier_view omits URL on matched E01/E02, includes URL on unconfirmed E03
            vv = merge_evidence.render_verifier_view(ledger)
            self.assertIn("## Needs Review (2)", vv)
            self.assertIn("## Clean Matched (eligible for verified_ids if no caveat) (1)", vv)
            self.assertNotIn("https://a.example/pricing", vv)
            self.assertIn("https://b.example/pricing", vv)

            # Safety guard: verified_ids must reject historical (E02), unconfirmed (E03), unknown (E99), duplicate
            for bad_ids in (["E02"], ["E03"], ["E99"], ["E01", "E01"]):
                bad_v = work_dir / "bad_verdicts.json"
                bad_v.write_text(json.dumps({"verified_ids": bad_ids, "verdicts": []}), encoding="utf-8")
                with self.assertRaises(ValueError):
                    merge_evidence.merge_verdicts(base_path, bad_v, tdir / "bad_ev.json")

            # Valid shorthand + full verdicts -> evidence.json + digest
            verdicts_path = work_dir / "verdicts.json"
            verdicts_path.write_text(
                json.dumps(
                    {
                        "verified_ids": ["E01"],
                        "verdicts": [
                            {
                                "id": "E02",
                                "verification_status": "verified",
                                "confidence": "medium",
                                "verifier_notes": "Historical background only (2026-01).",
                            },
                            {
                                "id": "E03",
                                "verification_status": "disputed",
                                "confidence": "low",
                                "verifier_notes": "Bot-blocked; unconfirmed quote.",
                            },
                        ],
                        "conflicts": [
                            {"topic": "Pricing opacity", "claim_ids": ["E01", "E03"], "explanation": "One public, one gated."}
                        ],
                        "evidence_gaps": [
                            {"topic": "B enterprise", "queries_attempted": ["B enterprise price"], "recommended_manual_check": "Ask sales."}
                        ],
                    }
                ),
                encoding="utf-8",
            )
            ev_path = tdir / "evidence.json"
            digest_path = work_dir / "evidence_digest.md"
            rc = merge_evidence.main(
                [
                    "--base",
                    str(base_path),
                    "--verdicts",
                    str(verdicts_path),
                    "--digest",
                    str(digest_path),
                    "--output",
                    str(ev_path),
                ]
            )
            self.assertEqual(rc, 0)
            ev = json.loads(ev_path.read_text(encoding="utf-8"))
            self.assertEqual(ev["claims"][0]["verification_status"], "verified")
            self.assertEqual(ev["claims"][0]["confidence"], "high")
            digest = digest_path.read_text(encoding="utf-8")
            self.assertIn("[E01]", digest)
            self.assertIn("[Historical: 2026-01]", digest)
            self.assertIn("Pricing opacity", digest)

            # Retry delta merge: add E04, drop E03, update E02, keep E01 from --prior-verdicts
            compact_claims["claims"] = [
                compact_claims["claims"][0],
                compact_claims["claims"][1],
                {
                    "category": "pricing",
                    "claim": "Vendor C costs $25/seat/mo.",
                    "source_url": "https://c.example/pricing",
                    "source_title": "Pricing C",
                    "source_type": "official",
                    "source_tier": 1,
                    "published_date": None,
                    "excerpt": "Standard tier is $25 per seat monthly.",
                },
            ]
            (work_dir / "claims_compact.json").write_text(json.dumps(compact_claims), encoding="utf-8")
            retry_ledger = merge_evidence.ingest_claims(work_dir, base_path, "compact-run", "deep")
            retry_ledger["claims"][0]["freshness_status"] = "current"
            retry_ledger["claims"][0]["excerpt_match"] = "matched"
            retry_ledger["claims"][1]["freshness_status"] = "historical"
            retry_ledger["claims"][1]["excerpt_match"] = "matched"
            retry_ledger["claims"][2]["freshness_status"] = "current"
            retry_ledger["claims"][2]["excerpt_match"] = "matched"
            base_path.write_text(json.dumps(retry_ledger), encoding="utf-8")

            retry_verdicts = work_dir / "verdicts_retry.json"
            retry_verdicts.write_text(
                json.dumps(
                    {
                        "verified_ids": ["E04"],
                        "verdicts": [
                            {
                                "id": "E02",
                                "verification_status": "rejected",
                                "confidence": "high",
                                "verifier_notes": "Superseded by newer billing policy.",
                            }
                        ],
                    }
                ),
                encoding="utf-8",
            )
            rc2 = merge_evidence.main(
                [
                    "--base",
                    str(base_path),
                    "--prior-verdicts",
                    str(verdicts_path),
                    "--verdicts",
                    str(retry_verdicts),
                    "--digest",
                    str(digest_path),
                    "--output",
                    str(ev_path),
                ]
            )
            self.assertEqual(rc2, 0)
            ev2 = json.loads(ev_path.read_text(encoding="utf-8"))
            by_id = {c["id"]: c for c in ev2["claims"]}
            self.assertEqual(sorted(by_id), ["E01", "E02", "E04"])
            self.assertEqual(by_id["E01"]["verification_status"], "verified")
            self.assertEqual(by_id["E02"]["verification_status"], "rejected")
            self.assertEqual(by_id["E04"]["verification_status"], "verified")
            # Dropped conflict referencing E03 is filtered out cleanly; evidence_gaps inherited
            self.assertEqual(ev2["conflicts"], [])
            self.assertEqual(len(ev2["evidence_gaps"]), 1)
            # Rejected E02 is excluded from evidence_digest.md
            digest2 = digest_path.read_text(encoding="utf-8")
            self.assertNotIn("[E02]", digest2)
            self.assertIn("[E04]", digest2)

            # Delta merge must still fail if a new claim ID is missing from both prior and retry verdicts
            retry_missing = work_dir / "verdicts_retry_missing.json"
            retry_missing.write_text(json.dumps({"verdicts": []}), encoding="utf-8")
            with self.assertRaises(ValueError):
                merge_evidence.merge_verdicts(
                    base_path, retry_missing, ev_path, prior_verdicts_path=verdicts_path
                )


if __name__ == "__main__":
    unittest.main()
