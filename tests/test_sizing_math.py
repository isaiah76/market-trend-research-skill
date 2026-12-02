"""Unit tests for skills/market-research/scripts/sizing_math.py."""

from __future__ import annotations

from pathlib import Path
import sys
import unittest


REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "market-research" / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import sizing_math  # noqa: E402
import verify_report  # noqa: E402


def _sample_evidence() -> dict:
    return {
        "run_id": "sizing-test",
        "mode": "deep",
        "network_check_mode": "offline",
        "claims": [
            {
                "id": "E01",
                "source_url": "https://octoverse.github.com/",
                "source_title": "Octoverse",
                "source_type": "analyst",
                "source_tier": 2,
                "published_date": "2026-10-29",
                "accessed_date": "2026-12-01",
                "freshness_status": "recent",
                "excerpt_match": "unconfirmed",
                "denylist_hit": False,
                "laundered_source_hit": False,
                "verification_status": "verified",
            },
            {
                "id": "E02",
                "source_url": "https://github.com/features/copilot/plans",
                "source_title": "Copilot Enterprise Pricing",
                "source_type": "official",
                "source_tier": 1,
                "published_date": None,
                "accessed_date": "2026-12-01",
                "freshness_status": "current",
                "excerpt_match": "matched",
                "denylist_hit": False,
                "laundered_source_hit": False,
                "verification_status": "verified",
            },
            {
                "id": "E03",
                "source_url": "https://analyst.example.com/ai-coding",
                "source_title": "Analyst Estimate",
                "source_type": "analyst",
                "source_tier": 2,
                "published_date": "2026-11-10",
                "accessed_date": "2026-12-01",
                "freshness_status": "current",
                "excerpt_match": "matched",
                "denylist_hit": False,
                "laundered_source_hit": False,
                "verification_status": "disputed",
            },
            {
                "id": "E04",
                "source_url": "https://grandviewresearch.com/ai",
                "source_title": "SEO Mill",
                "source_type": "analyst",
                "source_tier": "blocked",
                "published_date": "2026-11-01",
                "accessed_date": "2026-12-01",
                "freshness_status": "current",
                "excerpt_match": "unconfirmed",
                "denylist_hit": True,
                "laundered_source_hit": False,
                "verification_status": "rejected",
            },
        ],
    }


def _valid_inputs() -> dict:
    return {
        "currency": "USD",
        "scope": "US + EU Enterprise AI Coding Assistants",
        "bottom_up": {
            "population": {
                "label": "US + EU enterprise developers",
                "low": 4000000,
                "base": 5000000,
                "high": 6000000,
                "unit": "developers",
                "source_ref": "E01",
            },
            "sam_share": {
                "label": "Enterprise cloud-AI eligible share",
                "low": 0.4,
                "base": 0.5,
                "high": 0.6,
                "source_ref": "assumption",
            },
            "som_share_of_sam": {
                "label": "3-year obtainable share",
                "low": 0.02,
                "base": 0.05,
                "high": 0.10,
                "source_ref": "assumption",
            },
            "annual_arpu": {
                "label": "Annualized seat price",
                "low": 228,
                "base": 468,
                "high": 600,
                "unit": "USD/seat/year",
                "source_ref": "E02",
            },
        },
        "top_down_comparables": [
            {
                "label": "Analyst Global AI Coding",
                "value_usd": 4500000000,
                "year": 2026,
                "source_ref": "E03",
                "scope_notes": "Global estimate",
            }
        ],
    }


class TestSizingMath(unittest.TestCase):
    def test_exact_math_and_verify_report_integration(self) -> None:
        evidence = _sample_evidence()
        sizing = sizing_math.compute_sizing(_valid_inputs(), evidence)

        base = sizing["scenarios"]["base"]
        self.assertEqual(base["tam"], 5_000_000 * 468)
        self.assertEqual(base["sam"], 5_000_000 * 468 * 0.5)
        self.assertEqual(base["som"], 5_000_000 * 468 * 0.5 * 0.05)
        self.assertEqual(base["som_pct_of_tam"], 2.5)
        self.assertEqual(sizing["top_down_comparisons"][0]["ratio_to_base_tam"], round(4_500_000_000 / 2_340_000_000, 2))
        self.assertEqual(sizing["evidence_refs_used"], ["E01", "E02", "E03"])

        draft = (
            "# Market Research Memo: AI Coding\n\n"
            "## 1. Executive Verdict\n"
            "> **Decision Call:** Conditional Go backed by [E01] and [E02].\n\n"
            "## 5. Market Sizing & Economics *(Confidence: Medium)*\n"
            "{{SIZING_TABLE}}\n\n"
            "Top-down estimates vary [E03], [E01].\n\n"
            "## 6. Evidence Gaps, Conflicting Claims & Counter-Evidence\n"
            "- Conflicting top-down scope [E03].\n\n"
            "## 7. Sources Index\n"
            "{{SOURCES_INDEX}}\n"
        )
        ok, errors, compiled, _ = verify_report.validate_and_compile(draft, evidence, sizing)
        self.assertTrue(ok, msg=f"Unexpected errors: {errors}")
        self.assertIn("$2.34B", compiled)
        self.assertIn("$1.17B", compiled)
        self.assertIn("$58.5M", compiled)

    def test_rejects_bad_refs_and_invalid_bounds(self) -> None:
        evidence = _sample_evidence()

        bad_ref = _valid_inputs()
        bad_ref["bottom_up"]["population"]["source_ref"] = "E99"
        with self.assertRaises(ValueError):
            sizing_math.compute_sizing(bad_ref, evidence)

        denylisted = _valid_inputs()
        denylisted["bottom_up"]["population"]["source_ref"] = "E04"
        with self.assertRaises(ValueError):
            sizing_math.compute_sizing(denylisted, evidence)

        disputed_in_bottom_up = _valid_inputs()
        disputed_in_bottom_up["bottom_up"]["population"]["source_ref"] = "E03"
        with self.assertRaises(ValueError):
            sizing_math.compute_sizing(disputed_in_bottom_up, evidence)

        bad_bounds = _valid_inputs()
        bad_bounds["bottom_up"]["population"]["low"] = 7_000_000
        with self.assertRaises(ValueError):
            sizing_math.compute_sizing(bad_bounds, evidence)

        bad_share = _valid_inputs()
        bad_share["bottom_up"]["sam_share"]["high"] = 1.2
        with self.assertRaises(ValueError):
            sizing_math.compute_sizing(bad_share, evidence)

    def test_source_ref_list_cites_every_component(self) -> None:
        evidence = _sample_evidence()
        multi = _valid_inputs()
        multi["bottom_up"]["population"]["source_ref"] = ["E01", "E02"]
        sizing = sizing_math.compute_sizing(multi, evidence)
        self.assertEqual(sizing["inputs"]["population"]["source_ref"], ["E01", "E02"])
        self.assertEqual(sizing["evidence_refs_used"], ["E01", "E02", "E03"])

        for label, refs in [
            ("disputed member", ["E01", "E03"]),
            ("rejected member", ["E01", "E04"]),
            ("unknown member", ["E01", "E99"]),
            ("empty list", []),
            ("assumption in list", ["E01", "assumption"]),
            ("duplicate", ["E01", "E01"]),
        ]:
            with self.subTest(label=label):
                bad = _valid_inputs()
                bad["bottom_up"]["population"]["source_ref"] = refs
                with self.assertRaises(ValueError):
                    sizing_math.compute_sizing(bad, evidence)


if __name__ == "__main__":
    unittest.main()
