"""Unit tests for skills/market-research/scripts/verify_report.py."""

from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest


REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "market-research" / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import verify_report  # noqa: E402


def _make_valid_draft(body_extra: str = "", sizing: bool = False) -> str:
    sizing_block = "{{SIZING_TABLE}}\n" if sizing else ""
    return (
        "# Market Research Memo: Test Topic\n\n"
        "**Date:** 2026-12-01 | **Mode:** `deep` | **Overall Confidence:** High\n"
        "**Artifacts:** [evidence.json](./evidence.json) · [verification log](./verify_report.log)\n\n"
        "## 1. Executive Verdict\n"
        "> **Decision Call:** Conditional Go for <50-person AI startups.\n\n"
        "- **Strongest Supporting Evidence:** Entry tier starts at $15.50/host/mo [E01].\n\n"
        "## 2. Scope & Methodology\n"
        "- Evaluated 6 vendors in 2026 across official pricing pages.\n\n"
        "## 3. Competitive & Pricing Landscape *(Confidence: High — checked live)*\n"
        "Vendors show 6 pricing tiers [E01].\n"
        f"{body_extra}\n"
        f"{sizing_block}"
        "## 6. Evidence Gaps, Conflicting Claims & Counter-Evidence\n"
        "- Enterprise quotes remain gated behind sales calls.\n\n"
        "## 7. Sources Index\n"
        "{{SOURCES_INDEX}}\n"
    )


class TestVerifyReport(unittest.TestCase):
    def _sample_evidence(self, *, recency_warning: bool = False) -> dict:
        return {
            "run_id": "test",
            "generated_at": "2026-12-01T00:00:00Z",
            "mode": "deep",
            "network_check_mode": "online",
            "summary": {"recency_warning": recency_warning},
            "claims": [
                {
                    "id": "E01",
                    "source_url": "https://www.datadoghq.com/pricing/",
                    "source_title": "Pricing | Datadog",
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
                    "id": "E02",
                    "source_url": "https://example.com/disputed-a",
                    "source_title": "Estimate A",
                    "source_type": "analyst",
                    "source_tier": 2,
                    "published_date": "2026-10-01",
                    "accessed_date": "2026-12-01",
                    "freshness_status": "recent",
                    "excerpt_match": "unconfirmed",
                    "denylist_hit": False,
                    "laundered_source_hit": False,
                    "verification_status": "disputed",
                },
                {
                    "id": "E03",
                    "source_url": "https://example.com/disputed-b",
                    "source_title": "Estimate B",
                    "source_type": "analyst",
                    "source_tier": 2,
                    "published_date": "2026-11-15",
                    "accessed_date": "2026-12-01",
                    "freshness_status": "current",
                    "excerpt_match": "matched",
                    "denylist_hit": False,
                    "laundered_source_hit": False,
                    "verification_status": "verified",
                },
                {
                    "id": "E04",
                    "source_url": "https://example.com/rejected",
                    "source_title": "Rejected Blog",
                    "source_type": "blog",
                    "source_tier": 3,
                    "published_date": "2026-01-01",
                    "accessed_date": "2026-12-01",
                    "freshness_status": "historical",
                    "excerpt_match": "matched",
                    "denylist_hit": False,
                    "laundered_source_hit": False,
                    "verification_status": "rejected",
                },
                {
                    "id": "E05",
                    "source_url": "https://grandviewresearch.com/x",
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
                {
                    "id": "E06",
                    "source_url": "https://techpress.example.com/laundered",
                    "source_title": "Press Laundering",
                    "source_type": "press",
                    "source_tier": 2,
                    "published_date": "2026-11-01",
                    "accessed_date": "2026-12-01",
                    "freshness_status": "current",
                    "excerpt_match": "matched",
                    "denylist_hit": False,
                    "laundered_source_hit": True,
                    "verification_status": "verified",
                },
                {
                    "id": "E07",
                    "source_url": "https://vendor.example.com/missing-quote",
                    "source_title": "Bad Excerpt",
                    "source_type": "official",
                    "source_tier": 1,
                    "published_date": None,
                    "accessed_date": "2026-12-01",
                    "freshness_status": "current",
                    "excerpt_match": "not_found",
                    "denylist_hit": False,
                    "laundered_source_hit": False,
                    "verification_status": "verified",
                },
            ],
        }

    def test_happy_path_compilation_recency_column_and_log_warning(self) -> None:
        evidence = self._sample_evidence(recency_warning=True)
        sizing = {
            "markdown_table": "| Scenario | TAM | Attribution |\n|---|---|---|\n| Base | $2.4B | [sizing.json] |"
        }
        body_extra = (
            "In 2026, 6 vendors compete across 3 tiers. "
            "Assumed adoption is 12% [Assumption].\n"
            "Estimates span $4B to $9B across [E02] and [E03].\n\n"
            "| Vendor | Entry Price |\n|---|---|\n| Datadog | $15.50/host [E01] |\n"
        )
        draft = _make_valid_draft(body_extra=body_extra, sizing=True)

        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            draft_p = tdir / "draft.md"
            ev_p = tdir / "evidence.json"
            sz_p = tdir / "sizing.json"
            out_p = tdir / "report.md"
            log_p = tdir / "verify_report.log"
            draft_p.write_text(draft, encoding="utf-8")
            ev_p.write_text(json.dumps(evidence), encoding="utf-8")
            sz_p.write_text(json.dumps(sizing), encoding="utf-8")

            rc = verify_report.main(
                ["--draft", str(draft_p), "--evidence", str(ev_p), "--sizing", str(sz_p), "--output", str(out_p), "--log", str(log_p)]
            )
            self.assertEqual(rc, 0)
            compiled = out_p.read_text(encoding="utf-8")
            log_text = log_p.read_text(encoding="utf-8")
            self.assertIn("[E01](https://www.datadoghq.com/pricing/)", compiled)
            self.assertIn("| Base | $2.4B | [sizing.json] |", compiled)
            self.assertIn(
                "| E01 | official | Tier 1 | n/a | 2026-12-01 | current | matched | Verified | [Pricing \\| Datadog](https://www.datadoghq.com/pricing/) |",
                compiled,
            )
            self.assertIn("RECENCY WARNING:", log_text)

    def test_disputed_allowed_in_gaps_section_but_rejected_standalone_in_main_body(self) -> None:
        evidence = self._sample_evidence()
        bad_draft = _make_valid_draft(body_extra="Single disputed source says $5B [E02].\n")
        ok, errors, _, _ = verify_report.validate_and_compile(bad_draft, evidence)
        self.assertFalse(ok)
        self.assertTrue(any("Disputed citation [E02]" in e for e in errors))

        good_draft = _make_valid_draft().replace(
            "- Enterprise quotes remain gated behind sales calls.",
            "- Analyst estimate [E02] conflicts with recent sizing.",
        )
        ok2, errors2, _, _ = verify_report.validate_and_compile(good_draft, evidence)
        self.assertTrue(ok2, msg=f"Unexpected errors: {errors2}")

    def test_disputed_needs_verified_partner_on_same_line(self) -> None:
        evidence = self._sample_evidence()
        evidence["claims"][2]["verification_status"] = "disputed"  # E03
        bad = _make_valid_draft(body_extra="Estimates span $4B to $9B [E02] [E03].\n")
        ok, errors, _, _ = verify_report.validate_and_compile(bad, evidence)
        self.assertFalse(ok)
        self.assertTrue(any("Disputed citation [E02]" in e for e in errors), msg=str(errors))

        good = _make_valid_draft(body_extra="Estimates span $4B to $9B [E02] [E01].\n")
        ok2, errors2, _, _ = verify_report.validate_and_compile(good, evidence)
        self.assertTrue(ok2, msg=f"Unexpected errors: {errors2}")

    def test_citations_in_headings_are_validated_and_comments_stay_unlinked(self) -> None:
        evidence = self._sample_evidence()
        bad = _make_valid_draft().replace("## 2. Scope & Methodology", "## 2. Scope & Methodology [E05]")
        ok, errors, _, _ = verify_report.validate_and_compile(bad, evidence)
        self.assertFalse(ok)
        self.assertTrue(any("Citation [E05]" in e for e in errors), msg=str(errors))

        unknown = _make_valid_draft().replace("## 2. Scope & Methodology", "## 2. Scope & Methodology [E99]")
        ok, errors, _, _ = verify_report.validate_and_compile(unknown, evidence)
        self.assertFalse(ok)
        self.assertTrue(any("Unknown citation ID [E99]" in e for e in errors), msg=str(errors))

        good = _make_valid_draft("<!-- todo: drop [E99] and [E05] -->\n").replace(
            "## 2. Scope & Methodology", "## 2. Scope & Methodology [E01]"
        )
        ok, errors, compiled, _ = verify_report.validate_and_compile(good, evidence)
        self.assertTrue(ok, msg=f"Unexpected errors: {errors}")
        self.assertIn("## 2. Scope & Methodology [E01](https://www.datadoghq.com/pricing/)", compiled)
        self.assertIn("<!-- todo: drop [E99] and [E05] -->", compiled)

    def test_heading_numbers_need_attribution(self) -> None:
        evidence = self._sample_evidence()
        bad = _make_valid_draft("### Churn hits 90% after year one\n")
        ok, errors, _, _ = verify_report.validate_and_compile(bad, evidence)
        self.assertFalse(ok)
        self.assertTrue(any("Heading with $, €, £, or %" in e for e in errors), msg=str(errors))

        good = _make_valid_draft("### Entry tier at $15.50/host [E01]\n")
        ok2, errors2, _, _ = verify_report.validate_and_compile(good, evidence)
        self.assertTrue(ok2, msg=f"Unexpected errors: {errors2}")

    def test_abbreviations_gbp_table_headers_word_count_and_historical_warning(self) -> None:
        evidence = self._sample_evidence()
        evidence["claims"].append(
            {
                "id": "E08",
                "source_url": "https://example.com/old-report",
                "source_title": "Old Report",
                "source_type": "official",
                "source_tier": 1,
                "published_date": "2026-01-15",
                "accessed_date": "2026-12-01",
                "freshness_status": "historical",
                "excerpt_match": "matched",
                "denylist_hit": False,
                "laundered_source_hit": False,
                "verification_status": "verified",
            }
        )

        # Abbreviations should not split mid-sentence, and table headers with % should pass
        good_body = (
            "Pricing starts at $50 (e.g. $50/seat) [E01]. "
            "U.S. Software spend reached $1.2B [E01]. "
            "UK tier costs £49/month [E01].\n\n"
            "| Vendor | YoY Growth % |\n|---|---|\n| Acme | 15% [E01] |\n\n"
            "Legacy baseline [E08].\n"
        )
        ok, errors, _, stats = verify_report.validate_and_compile(_make_valid_draft(good_body), evidence)
        self.assertTrue(ok, msg=f"Unexpected errors: {errors}")
        self.assertEqual(stats["untagged_historical_ids"], ["E08"])
        self.assertLess(stats["prose_words"], 1500)

        # Tagged historical citation clears untagged warning
        tagged_body = "Legacy baseline [Historical: 2026-01] [E08].\n"
        ok2, errors2, _, stats2 = verify_report.validate_and_compile(_make_valid_draft(tagged_body), evidence)
        self.assertTrue(ok2, msg=f"Unexpected errors: {errors2}")
        self.assertEqual(stats2["untagged_historical_ids"], [])

        # Uncited £ must still fail, and second uncited sentence after abbreviation still fails
        for bad_line in (
            "UK tier costs £49/month without citation.\n",
            "U.S. Software spend grew [E01]. Churn hit 18% without citation.\n",
        ):
            ok_bad, errs_bad, _, _ = verify_report.validate_and_compile(_make_valid_draft(bad_line), evidence)
            self.assertFalse(ok_bad)
            self.assertTrue(any("$, €, £, or %" in e for e in errs_bad), msg=str(errs_bad))

        # Check verify_report.log includes Prose words, WORD COUNT WARNING, and HISTORICAL TAG WARNING
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            draft_p = tdir / "draft.md"
            ev_p = tdir / "evidence.json"
            out_p = tdir / "report.md"
            log_p = tdir / "verify_report.log"
            draft_p.write_text(_make_valid_draft(good_body), encoding="utf-8")
            ev_p.write_text(json.dumps(evidence), encoding="utf-8")
            rc = verify_report.main(
                ["--draft", str(draft_p), "--evidence", str(ev_p), "--output", str(out_p), "--log", str(log_p)]
            )
            self.assertEqual(rc, 0)
            log_text = log_p.read_text(encoding="utf-8")
            self.assertIn("Prose words:", log_text)
            self.assertIn("WORD COUNT WARNING:", log_text)
            self.assertIn("HISTORICAL TAG WARNING:", log_text)
            self.assertIn("E08", log_text)

    def test_failure_modes_and_draft_hygiene(self) -> None:
        evidence = self._sample_evidence()
        cases = [
            ("Unknown citation [E99]", _make_valid_draft("See [E99].\n"), "Unknown citation ID [E99]"),
            (
                "Hand-typed URL",
                _make_valid_draft("Price is $15 [E01](https://www.datadoghq.com/pricing/).\n"),
                "Hand-typed citation link",
            ),
            (
                "Unbracketed ID range",
                _make_valid_draft("Confirmed across E01–E03 in testing.\n"),
                "Unbracketed ID range",
            ),
            (
                "Internal work path leak",
                _make_valid_draft("Details logged in work/verification-notes.md for review.\n"),
                "Internal pipeline path",
            ),
            ("Rejected claim", _make_valid_draft("Claim [E04].\n"), "verification_status='rejected'"),
            ("Denylisted claim", _make_valid_draft("Claim [E05].\n"), "denylisted/laundered"),
            ("Laundered claim", _make_valid_draft("Claim [E06].\n"), "denylisted/laundered"),
            ("Excerpt not_found", _make_valid_draft("Claim [E07].\n"), "excerpt_match='not_found'"),
            (
                "Uncited currency sentence",
                _make_valid_draft("The seat costs $49 per month.\n"),
                "lacks [E#], [sizing.json], or [Assumption]",
            ),
            (
                "Uncited percent sentence after cited sentence",
                _make_valid_draft("Datadog is $15/mo [E01]. Churn rose 18% last year.\n"),
                "Churn rose 18% last year.",
            ),
            (
                "Uncited table row",
                _make_valid_draft("| Vendor | Price |\n|---|---|\n| Acme | €29/mo |\n"),
                "Table row with $, €, £, or % lacks",
            ),
            (
                "Missing {{SOURCES_INDEX}}",
                _make_valid_draft().replace("{{SOURCES_INDEX}}", "None"),
                "Missing required placeholder '{{SOURCES_INDEX}}'",
            ),
            (
                "Missing Evidence Gaps section",
                _make_valid_draft().replace(
                    "## 6. Evidence Gaps, Conflicting Claims & Counter-Evidence",
                    "## 6. Notes",
                ),
                "Missing required section heading: 'Evidence Gaps",
            ),
        ]
        for label, draft, expected_substr in cases:
            with self.subTest(label=label):
                ok, errors, _, _ = verify_report.validate_and_compile(draft, evidence)
                self.assertFalse(ok, msg=f"Expected failure for {label}")
                self.assertTrue(
                    any(expected_substr in err for err in errors),
                    msg=f"Expected {expected_substr!r} in {errors}",
                )


if __name__ == "__main__":
    unittest.main()
