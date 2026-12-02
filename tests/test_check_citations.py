"""Unit tests for skills/market-research/scripts/check_citations.py (strictly offline/local)."""

from __future__ import annotations

from datetime import date
from http.server import BaseHTTPRequestHandler, HTTPServer
import io
import json
import os
from pathlib import Path
import socket
import sys
import tempfile
import threading
import unittest
from unittest import mock
import urllib.error


REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = REPO_ROOT / "skills" / "market-research"
SCRIPTS_DIR = SKILL_DIR / "scripts"
DENYLIST_PATH = SKILL_DIR / "assets" / "source-denylist.json"
sys.path.insert(0, str(SCRIPTS_DIR))

import check_citations  # noqa: E402


class _MockSiteHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/pricing":
            body = (
                "<html><head><title>Pricing</title><style>.hidden{display:none}</style></head>"
                "<body><h1>Infrastructure Monitoring Plans</h1>"
                "<p>Pro\u2014Starting at \u201c$15 per host\u201d, per month billed annually, "
                "or $18 on-demand for standard containers and cloud workloads.</p>"
                "<script>const x = 'ignored script text';</script></body></html>"
            ).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(body)
        elif self.path in {"/long", "/huge", "/shell"}:
            filler = {
                "/long": "<p>Team plan includes SSO, audit logs and unlimited dashboards for every seat.</p>" * 10,
                "/huge": "<p>filler pricing text</p>" * 25000,
                "/shell": "<p>We use cookies to improve your experience. Accept all cookies.</p>",
            }[self.path]
            tail = "<p>Enterprise adds a dedicated support engineer.</p>"
            body = f"<html><body>{filler}{tail}<script>app()</script></body></html>".encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/spa":
            body = b"<html><body><div id='root'></div><script>app()</script></body></html>"
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/blocked":
            self.send_response(403)
            self.end_headers()
            self.wfile.write(b"Forbidden")
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Not Found")

    def log_message(self, format: str, *args: object) -> None:
        return


def _claim_template(**overrides: object) -> dict:
    base = {
        "id": "E01",
        "role": "competitor-pricing",
        "category": "pricing",
        "claim": "Pro costs $15/host/month.",
        "numeric_values": [],
        "source_url": "https://vendor.example.com/pricing",
        "source_title": "Vendor Pricing",
        "source_domain": "vendor.example.com",
        "source_type": "official",
        "source_tier": 1,
        "published_date": None,
        "accessed_date": "2026-12-01",
        "excerpt": 'Pro - Starting at "$15 per host", per month billed annually.',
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
    base.update(overrides)
    return base


class TestCheckCitations(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.denylist = json.loads(DENYLIST_PATH.read_text(encoding="utf-8"))

    def test_denylist_laundering_and_3tier_split_dates_offline(self) -> None:
        ledger = {
            "run_id": "test",
            "mode": "deep",
            "claims": [
                _claim_template(
                    id="E01",
                    category="pricing",
                    source_type="official",
                    published_date=None,  # undated evergreen pricing page
                    accessed_date="2026-11-25",  # 6 days -> current
                ),
                _claim_template(
                    id="E02",
                    category="customer_pain",
                    source_type="community",
                    source_domain="news.ycombinator.com",
                    published_date="2026-10-15",  # 47 days -> recent
                    accessed_date="2026-12-01",
                ),
                _claim_template(
                    id="E03",
                    category="pricing",
                    source_type="blog",
                    source_domain="someblog.example.com",
                    published_date="2026-03-01",  # >90 days -> historical
                    accessed_date="2026-12-01",
                ),
                _claim_template(
                    id="E04",
                    category="market_size",
                    source_type="analyst",
                    source_domain="reports.mordorintelligence.com",  # subdomain hit
                    published_date="2026-11-20",
                    excerpt="Market is $5B.",
                ),
                _claim_template(
                    id="E05",
                    category="market_size",
                    source_type="press",
                    source_domain="technews.example.com",
                    claim="Market size estimated at $4.2B.",
                    excerpt="According to Grand View Research, the market will reach $4.2B.",
                    published_date=None,  # undated
                ),
            ],
        }

        out = check_citations.check_ledger(
            ledger,
            self.denylist,
            offline=True,
            as_of=date(2026, 12, 1),
        )
        self.assertEqual(out["network_check_mode"], "offline")
        c = {item["id"]: item for item in out["claims"]}

        self.assertEqual((c["E01"]["freshness_basis"], c["E01"]["freshness_status"]), ("accessed_date", "current"))
        self.assertEqual((c["E02"]["freshness_basis"], c["E02"]["freshness_status"]), ("published_date", "recent"))
        self.assertEqual((c["E03"]["freshness_basis"], c["E03"]["freshness_status"]), ("published_date", "historical"))
        self.assertEqual(c["E05"]["freshness_status"], "undated")

        self.assertTrue(c["E04"]["denylist_hit"])
        self.assertEqual(c["E04"]["source_tier"], "blocked")
        self.assertEqual(c["E04"]["verification_status"], "rejected")

        self.assertTrue(c["E05"]["laundered_source_hit"])
        self.assertEqual(c["E05"]["verification_status"], "rejected")

        self.assertEqual(out["summary"]["freshness_current"], 2)  # E01 + E04
        self.assertEqual(out["summary"]["freshness_recent"], 1)   # E02
        self.assertEqual(out["summary"]["freshness_historical"], 1)  # E03
        self.assertEqual(out["summary"]["freshness_undated"], 1)  # E05
        self.assertFalse(out["summary"]["recency_warning"])  # 3/4 = 75% >= 50% and current > 0

    def test_recency_warning_triggers_when_no_current_claims(self) -> None:
        ledger = {
            "run_id": "stale-test",
            "mode": "deep",
            "claims": [
                _claim_template(id="E01", accessed_date="2026-10-15"),  # 47d -> recent only
                _claim_template(
                    id="E02",
                    category="customer_pain",
                    source_type="community",
                    published_date="2025-12-01",  # historical
                    accessed_date="2026-12-01",
                ),
            ],
        }
        out = check_citations.check_ledger(ledger, self.denylist, offline=True, as_of=date(2026, 12, 1))
        self.assertTrue(out["summary"]["recency_warning"])

    def test_local_http_excerpt_matching_and_status_codes(self) -> None:
        server = HTTPServer(("127.0.0.1", 0), _MockSiteHandler)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            base = f"http://127.0.0.1:{port}"
            ledger = {
                "run_id": "http-test",
                "mode": "deep",
                "claims": [
                    _claim_template(
                        id="E01",
                        source_url=f"{base}/pricing",
                        excerpt='Pro-Starting at "$15 per host", per month billed annually',
                    ),
                    _claim_template(
                        id="E02",
                        source_url=f"{base}/long",
                        excerpt="Completely fabricated quote that is not on the page.",
                    ),
                    _claim_template(
                        id="E03",
                        source_url=f"{base}/spa",
                        excerpt="Anything",
                    ),
                    _claim_template(
                        id="E04",
                        source_url=f"{base}/blocked",
                        excerpt="Anything",
                    ),
                    _claim_template(
                        id="E05",
                        source_url=f"{base}/missing",
                        excerpt="Anything",
                    ),
                ],
            }
            out = check_citations.check_ledger(ledger, self.denylist, offline=False, as_of=date(2026, 12, 1))
            self.assertEqual(out["network_check_mode"], "online")
            c = {item["id"]: item for item in out["claims"]}
            self.assertEqual((c["E01"]["http_status"], c["E01"]["excerpt_match"]), (200, "matched"))
            self.assertEqual((c["E02"]["http_status"], c["E02"]["excerpt_match"]), (200, "not_found"))
            self.assertEqual((c["E03"]["http_status"], c["E03"]["excerpt_match"]), (200, "unconfirmed"))
            self.assertEqual((c["E04"]["http_status"], c["E04"]["excerpt_match"]), (403, "unconfirmed"))
            self.assertEqual((c["E05"]["http_status"], c["E05"]["excerpt_match"]), (404, "not_found"))
        finally:
            server.shutdown()
            server.server_close()

    def test_excerpt_ellipsis_truncation_and_thin_pages(self) -> None:
        server = HTTPServer(("127.0.0.1", 0), _MockSiteHandler)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            base = f"http://127.0.0.1:{port}"
            cases = {
                "E01": (f"{base}/long", "Team plan includes SSO ... a dedicated support engineer", "matched"),
                "E02": (f"{base}/long", "Team plan includes SSO […] unlimited dashboards", "matched"),
                "E03": (f"{base}/long", "Team plan includes SSO ... free forever", "not_found"),
                "E04": (f"{base}/long", "dedicated support engineer ... Team plan includes SSO, audit logs and unlimited dashboards for every seat. Team plan", "not_found"),
                "E05": (f"{base}/huge", "Enterprise adds a dedicated support engineer", "unconfirmed"),
                "E06": (f"{base}/shell", "Enterprise adds SAML for $99", "unconfirmed"),
                "E07": (f"{base}/shell", "Enterprise adds a dedicated support engineer", "matched"),
                "E08": (f"{base}/pricing", "Not on this short page", "unconfirmed"),
            }
            ledger = {
                "claims": [
                    _claim_template(id=cid, source_url=url, excerpt=excerpt)
                    for cid, (url, excerpt, _) in cases.items()
                ]
            }
            out = check_citations.check_ledger(ledger, self.denylist, offline=False, as_of=date(2026, 12, 1))
            got = {c["id"]: c["excerpt_match"] for c in out["claims"]}
            self.assertEqual(got, {cid: exp for cid, (_, _, exp) in cases.items()})
        finally:
            server.shutdown()
            server.server_close()

    def test_excerpt_match_ignores_whitespace_at_inline_tags(self) -> None:
        page = check_citations._extract_visible_text(
            "<p>Median buyer pays<strong>$45,000</strong>per year.</p>"
            "<p>Audit at <a href='#'>$5,800</a>. Bought together that is $14,500.</p>"
        )
        match = check_citations._excerpt_in_page
        self.assertTrue(match("Median buyer pays $45,000 per year.", page))
        self.assertTrue(match("median buyer pays$45,000per year.", page))
        self.assertTrue(match("Audit at $5,800. Bought together ... $14,500.", page))
        self.assertFalse(match("Median buyer pays $54,000 per year.", page))
        self.assertFalse(match("Bought together ... Median buyer", page))

    def test_hn_rate_limit_falls_back_to_algolia_api(self) -> None:
        thread = {
            "id": 1,
            "title": "Ask HN: SOC 2 tooling?",
            "text": None,
            "children": [
                {"id": 2, "text": "<p>We use Vanta.</p>", "children": [
                    {"id": 3, "text": "Vanta was sold as doing the heavy lifting, but really it&#x27;s a checklist.",
                     "children": []},
                ]},
                {"id": 4, "text": "Filler comment about audits and evidence collection. " * 12, "children": []},
            ],
        }

        def fake_urlopen(req, timeout):  # noqa: ANN001
            url = req.full_url
            if "news.ycombinator.com" in url:
                raise urllib.error.HTTPError(url, 503, "Service Unavailable", {}, io.BytesIO(b""))
            if url.endswith("/items/1"):
                body = json.dumps(thread).encode("utf-8")
                resp = mock.MagicMock()
                resp.__enter__.return_value = resp
                resp.status = 200
                resp.headers.get_content_type.return_value = "application/json"
                resp.headers.get_content_charset.return_value = "utf-8"
                resp.read.side_effect = lambda n: body[:n]
                return resp
            raise urllib.error.HTTPError(url, 404, "Not Found", {}, io.BytesIO(b""))

        ledger = {
            "claims": [
                _claim_template(id="E01", source_url="https://news.ycombinator.com/item?id=1",
                                excerpt="Vanta was sold as doing the heavy lifting, but really it's a checklist."),
                _claim_template(id="E02", source_url="https://news.ycombinator.com/item?id=1",
                                excerpt="Drata was cheaper for us."),
                _claim_template(id="E03", source_url="https://news.ycombinator.com/item?id=999",
                                excerpt="Anything"),
            ]
        }
        with mock.patch("check_citations.urllib.request.urlopen", side_effect=fake_urlopen), \
                mock.patch("check_citations.time.sleep"):
            out = check_citations.check_ledger(ledger, self.denylist, offline=False, as_of=date(2026, 12, 1))
        got = {c["id"]: (c["http_status"], c["excerpt_match"]) for c in out["claims"]}
        self.assertEqual(got, {"E01": (200, "matched"), "E02": (200, "not_found"), "E03": (503, "unconfirmed")})

    def test_large_plain_text_files_read_past_page_cap(self) -> None:
        row = "00,511210,02,7857,7878,11086,G,1716428,G,5300931,G,United States,Software Publishers,02: <5"
        filler = ("00,999999,01,1,1,1,G,1,G,1,G,United States,Filler Industry,01: Total\n" * 20000).encode("utf-8")

        def fake_urlopen(req, timeout):  # noqa: ANN001
            is_txt = req.full_url.endswith(".txt")
            body = filler + (row.encode("utf-8") if is_txt else f"<p>{row}</p>".encode("utf-8"))
            resp = mock.MagicMock()
            resp.__enter__.return_value = resp
            resp.status = 200
            resp.headers.get_content_type.return_value = "text/plain" if is_txt else "text/html"
            resp.headers.get_content_charset.return_value = "utf-8"
            resp.read.side_effect = lambda n: body[:n]
            return resp

        self.assertGreater(len(filler), check_citations.MAX_FETCH_BYTES)
        ledger = {"claims": [
            _claim_template(id="E01", source_url="https://www2.census.gov/x/susb.txt", excerpt=row),
            _claim_template(id="E02", source_url="https://www2.census.gov/x/susb.txt", excerpt="00,511210,02,99999"),
            _claim_template(id="E03", source_url="https://www.census.gov/x/table.html", excerpt=row),
        ]}
        with mock.patch("check_citations.urllib.request.urlopen", side_effect=fake_urlopen):
            out = check_citations.check_ledger(ledger, self.denylist, offline=False, as_of=date(2026, 12, 1))
        got = {c["id"]: c["excerpt_match"] for c in out["claims"]}
        self.assertEqual(got, {"E01": "matched", "E02": "not_found", "E03": "unconfirmed"})

    def test_binary_downloads_stay_unconfirmed(self) -> None:
        def fake_urlopen(req, timeout):  # noqa: ANN001
            xlsx = req.full_url.endswith(".xlsx")
            body = (b"PK\x03\x04" + bytes(range(256)) * 40) if xlsx else (b"<p>Plain page text about pricing.</p>" * 30)
            resp = mock.MagicMock()
            resp.__enter__.return_value = resp
            resp.status = 200
            resp.headers.get_content_type.return_value = (
                "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" if xlsx else "text/html"
            )
            resp.headers.get_content_charset.return_value = "utf-8"
            resp.read.side_effect = lambda n: body[:n]
            return resp

        ledger = {"claims": [
            _claim_template(id="E01", source_url="https://www2.census.gov/x/table.xlsx", excerpt="00,511210,02,7857"),
            _claim_template(id="E02", source_url="https://vendor.example.com/pricing", excerpt="Missing quote"),
        ]}
        with mock.patch("check_citations.urllib.request.urlopen", side_effect=fake_urlopen):
            out = check_citations.check_ledger(ledger, self.denylist, offline=False, as_of=date(2026, 12, 1))
        got = {c["id"]: (c["http_status"], c["excerpt_match"]) for c in out["claims"]}
        self.assertEqual(got, {"E01": (200, "unconfirmed"), "E02": (200, "not_found")})

    def test_rate_limit_retries_once_with_capped_retry_after(self) -> None:
        page = ("<p>Pro - Starting at \"$15 per host\", per month billed annually.</p>"
                + "<p>Plans include dashboards, alerts and integrations.</p>" * 12).encode("utf-8")
        calls: dict[str, int] = {}

        def fake_urlopen(req, timeout):  # noqa: ANN001
            url = req.full_url
            calls[url] = calls.get(url, 0) + 1
            if url.endswith("/flaky") and calls[url] == 1:
                raise urllib.error.HTTPError(url, 429, "Too Many", {"Retry-After": "3"}, io.BytesIO(b""))
            if url.endswith("/limited"):
                raise urllib.error.HTTPError(url, 429, "Too Many", {"Retry-After": "9999"}, io.BytesIO(b""))
            if url.endswith("/forbidden"):
                raise urllib.error.HTTPError(url, 403, "Forbidden", {}, io.BytesIO(b""))
            resp = mock.MagicMock()
            resp.__enter__.return_value = resp
            resp.status = 200
            resp.headers.get_content_charset.return_value = "utf-8"
            resp.read.side_effect = lambda n: page[:n]
            return resp

        ledger = {"claims": [
            _claim_template(id="E01", source_url="https://a.example/flaky"),
            _claim_template(id="E02", source_url="https://a.example/limited"),
            _claim_template(id="E03", source_url="https://a.example/forbidden"),
        ]}
        with mock.patch("check_citations.urllib.request.urlopen", side_effect=fake_urlopen), \
                mock.patch("check_citations.time.sleep") as sleep:
            out = check_citations.check_ledger(ledger, self.denylist, offline=False, as_of=date(2026, 12, 1))
        got = {c["id"]: (c["http_status"], c["excerpt_match"]) for c in out["claims"]}
        self.assertEqual(got, {"E01": (200, "matched"), "E02": (429, "unconfirmed"), "E03": (403, "unconfirmed")})
        self.assertEqual([c.args[0] for c in sleep.call_args_list], [3.0, 10.0])
        self.assertEqual(calls, {"https://a.example/flaky": 2, "https://a.example/limited": 2, "https://a.example/forbidden": 1})

    def test_dated_official_announcements_age_from_published_date(self) -> None:
        ledger = {"claims": [
            _claim_template(id="E01", category="feature", source_type="official",
                            published_date="2026-08-04", accessed_date="2026-12-01"),
            _claim_template(id="E02", category="pricing", source_type="official",
                            published_date="2026-11-20", accessed_date="2026-12-01"),
            _claim_template(id="E03", category="feature", source_type="official",
                            published_date=None, accessed_date="2026-12-01"),
            _claim_template(id="E04", category="pricing", source_type="official",
                            published_date="not-a-date", accessed_date="2026-12-01"),
        ]}
        out = check_citations.check_ledger(ledger, self.denylist, offline=True, as_of=date(2026, 12, 1))
        got = {c["id"]: (c["freshness_basis"], c["freshness_status"]) for c in out["claims"]}
        self.assertEqual(got, {
            "E01": ("published_date", "historical"),
            "E02": ("published_date", "current"),
            "E03": ("accessed_date", "current"),
            "E04": ("accessed_date", "current"),
        })

    def test_wayback_snapshots_dated_by_capture_time(self) -> None:
        snap = "https://web.archive.org/web/{}/https://vendor.example.com/pricing"
        ledger = {"claims": [
            _claim_template(id="E01", category="pricing", source_type="official",
                            source_url=snap.format("20250115083000"), accessed_date="2026-12-01"),
            _claim_template(id="E02", category="pricing", source_type="official",
                            source_url=snap.format("20261020"), accessed_date="2026-12-01"),
            _claim_template(id="E03", category="pricing", source_type="official",
                            source_url=snap.format("20261399"), accessed_date="2026-12-01"),
            _claim_template(id="E04", category="pricing", source_type="official",
                            source_url="https://vendor.example.com/pricing", accessed_date="2026-11-25"),
        ]}
        out = check_citations.check_ledger(ledger, self.denylist, offline=True, as_of=date(2026, 12, 1))
        got = {c["id"]: (c["freshness_basis"], c["freshness_status"]) for c in out["claims"]}
        self.assertEqual(got, {
            "E01": ("wayback_capture", "historical"),
            "E02": ("wayback_capture", "recent"),
            "E03": ("wayback_capture", "undated"),
            "E04": ("accessed_date", "current"),
        })

    def test_structured_json_api_responses_read_past_page_cap_while_xlsx_stays_binary(self) -> None:
        target = '"value": 420000, "geo": "EU27_2020"'
        filler = ('"pad": "x", ' * 60000).encode("utf-8")
        json_body = b"{" + filler + target.encode("utf-8") + b"}"

        def fake_urlopen(req, timeout):  # noqa: ANN001
            resp = mock.MagicMock()
            resp.__enter__.return_value = resp
            resp.status = 200
            resp.headers.get_content_charset.return_value = "utf-8"
            if req.full_url.endswith("/sdmx"):
                resp.headers.get_content_type.return_value = "application/vnd.sdmx.data+json"
                resp.read.side_effect = lambda n: json_body[:n]
            elif req.full_url.endswith("/json"):
                resp.headers.get_content_type.return_value = "application/json"
                resp.read.side_effect = lambda n: json_body[:n]
            else:
                resp.headers.get_content_type.return_value = (
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
                resp.read.side_effect = lambda n: b"PK\x03\x04"[:n]
            return resp

        self.assertGreater(len(json_body), check_citations.MAX_FETCH_BYTES)
        ledger = {"claims": [
            _claim_template(id="E01", source_url="https://sdmx.oecd.org/sdmx", excerpt=target),
            _claim_template(id="E02", source_url="https://ec.europa.eu/json", excerpt=target),
            _claim_template(id="E03", source_url="https://sdmx.oecd.org/sdmx", excerpt='"value": 999999'),
            _claim_template(id="E04", source_url="https://www2.census.gov/x/table.xlsx", excerpt=target),
        ]}
        with mock.patch("check_citations.urllib.request.urlopen", side_effect=fake_urlopen):
            out = check_citations.check_ledger(ledger, self.denylist, offline=False, as_of=date(2026, 12, 1))
        got = {c["id"]: c["excerpt_match"] for c in out["claims"]}
        self.assertEqual(got, {"E01": "matched", "E02": "matched", "E03": "not_found", "E04": "unconfirmed"})

    def test_denylist_and_laundered_pre_reject_across_all_categories(self) -> None:
        ledger = {
            "claims": [
                _claim_template(
                    id="E01",
                    category="adoption",
                    source_type="analyst",
                    source_domain="mordorintelligence.com",
                    published_date="2026-11-25",
                ),
                _claim_template(
                    id="E02",
                    category="feature",
                    source_type="press",
                    source_domain="technews.example.com",
                    excerpt="Per Grand View Research, adoption rose 40%.",
                    published_date="2026-11-25",
                ),
            ]
        }
        out = check_citations.check_ledger(ledger, self.denylist, offline=True, as_of=date(2026, 12, 1))
        self.assertEqual([c["verification_status"] for c in out["claims"]], ["rejected", "rejected"])

    def test_user_agent_declares_contact_only_when_env_set(self) -> None:
        with mock.patch("check_citations._dotenv_candidates", return_value=[]):
            with mock.patch.dict("os.environ", {}, clear=True):
                self.assertEqual(check_citations._user_agent(), check_citations.DEFAULT_USER_AGENT)
            with mock.patch.dict("os.environ", {"MARKET_RESEARCH_CONTACT": "  "}):
                self.assertEqual(check_citations._user_agent(), check_citations.DEFAULT_USER_AGENT)
            with mock.patch.dict("os.environ", {"MARKET_RESEARCH_CONTACT": "Acme research@acme.test\r\nX-Evil: 1"}):
                ua = check_citations._user_agent()
            self.assertEqual(ua, "market-research-skill/0.1 (Acme research@acme.testX-Evil: 1)")
            self.assertNotIn("\n", ua)

            seen: list[str] = []

            def fake_urlopen(req, timeout):  # noqa: ANN001
                seen.append(req.get_header("User-agent"))
                raise urllib.error.HTTPError(req.full_url, 404, "Not Found", {}, io.BytesIO(b""))

            with mock.patch.dict("os.environ", {"MARKET_RESEARCH_CONTACT": "research@acme.test"}), \
                    mock.patch("check_citations.urllib.request.urlopen", side_effect=fake_urlopen):
                check_citations._fetch_url_text("https://www.sec.gov/x", 5)
            self.assertEqual(seen, ["market-research-skill/0.1 (research@acme.test)"])

    def test_user_agent_loads_dotenv_with_env_override_and_sanitization(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            env_path = tdir / ".env"
            env_path.write_text(
                '# comment\nOTHER=1\nexport MARKET_RESEARCH_CONTACT="Dotenv User dotenv@acme.test"\n',
                encoding="utf-8",
            )
            with mock.patch("check_citations._dotenv_candidates", return_value=[env_path]):
                with mock.patch.dict("os.environ", {}, clear=True):
                    self.assertEqual(
                        check_citations._user_agent(),
                        "market-research-skill/0.1 (Dotenv User dotenv@acme.test)",
                    )
                # Explicit shell env (even empty) takes precedence over .env
                with mock.patch.dict("os.environ", {"MARKET_RESEARCH_CONTACT": "Shell shell@acme.test"}):
                    self.assertEqual(
                        check_citations._user_agent(),
                        "market-research-skill/0.1 (Shell shell@acme.test)",
                    )
                with mock.patch.dict("os.environ", {"MARKET_RESEARCH_CONTACT": ""}):
                    self.assertEqual(check_citations._user_agent(), check_citations.DEFAULT_USER_AGENT)

            # Single quotes, inline comments, and --env-file CLI flag
            custom_env = tdir / "custom.env"
            custom_env.write_text(
                "MARKET_RESEARCH_CONTACT=Plain plain@acme.test # inline note\n",
                encoding="utf-8",
            )
            with mock.patch.dict("os.environ", {}, clear=True):
                self.assertEqual(
                    check_citations._user_agent(env_file=custom_env),
                    "market-research-skill/0.1 (Plain plain@acme.test)",
                )
            # Missing explicit --env-file fails cleanly in main()
            missing_env = tdir / "missing.env"
            in_p = tdir / "in.json"
            out_p = tdir / "out.json"
            in_p.write_text(json.dumps({"claims": []}), encoding="utf-8")
            rc = check_citations.main(
                [
                    "--input",
                    str(in_p),
                    "--denylist",
                    str(DENYLIST_PATH),
                    "--output",
                    str(out_p),
                    "--env-file",
                    str(missing_env),
                ]
            )
            self.assertEqual(rc, 1)

    def test_sandbox_network_blocked_triggers_offline_fallback(self) -> None:
        ledger = {
            "run_id": "sandbox-test",
            "mode": "deep",
            "claims": [
                _claim_template(id="E01", source_url="https://example.com/a"),
                _claim_template(
                    id="E02",
                    category="market_size",
                    source_type="press",
                    source_domain="grandviewresearch.com",
                    published_date="2026-11-25",
                    source_url="https://grandviewresearch.com/x",
                ),
            ],
        }
        blocked_err = urllib.error.URLError(socket.gaierror(-3, "Temporary failure in name resolution"))
        with mock.patch("check_citations.urllib.request.urlopen", side_effect=blocked_err):
            out = check_citations.check_ledger(ledger, self.denylist, offline=False, as_of=date(2026, 12, 1))

        self.assertEqual(out["network_check_mode"], "offline_fallback")
        self.assertEqual(out["claims"][0]["excerpt_match"], "unconfirmed")
        self.assertTrue(out["claims"][1]["denylist_hit"])
        self.assertEqual(out["claims"][1]["verification_status"], "rejected")

    def test_one_dead_domain_does_not_disable_online_checks(self) -> None:
        dead = urllib.error.URLError(socket.gaierror(-2, "Name or service not known"))
        page = (
            '<p>Pro - Starting at "$15 per host", per month billed annually.</p>'
            + "<p>Plans include dashboards, alerts and integrations for every team.</p>" * 10
        ).encode("utf-8")

        class _Resp:
            status = 200
            headers = mock.Mock(get_content_charset=lambda: "utf-8")

            def read(self, n: int) -> bytes:
                return page[:n]

            def __enter__(self) -> "_Resp":
                return self

            def __exit__(self, *exc: object) -> None:
                return None

        def fake_urlopen(req, timeout):  # noqa: ANN001
            if "dead" in req.full_url:
                raise dead
            return _Resp()

        urls = ["https://dead.example/a", "https://ok.example/b"]
        ledger = {"claims": [_claim_template(id=f"E0{i}", source_url=u) for i, u in enumerate(urls, 1)]}
        with mock.patch("check_citations.urllib.request.urlopen", side_effect=fake_urlopen):
            out = check_citations.check_ledger(ledger, self.denylist, offline=False, as_of=date(2026, 12, 1))
        self.assertEqual(out["network_check_mode"], "online")
        self.assertEqual([c["excerpt_match"] for c in out["claims"]], ["unconfirmed", "matched"])

        urls = [f"https://dead{i}.example/x" for i in range(3)] + ["https://ok.example/b"]
        ledger = {"claims": [_claim_template(id=f"E0{i}", source_url=u) for i, u in enumerate(urls, 1)]}
        with mock.patch("check_citations.urllib.request.urlopen", side_effect=fake_urlopen) as m:
            out = check_citations.check_ledger(ledger, self.denylist, offline=False, as_of=date(2026, 12, 1))
        self.assertEqual(out["network_check_mode"], "offline_fallback")
        self.assertEqual(m.call_count, 3)
        self.assertEqual(out["claims"][3]["excerpt_match"], "unconfirmed")

    def test_cli_verifier_view_flag_writes_compact_view(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            in_p = tdir / "checked_claims.json"
            out_p = tdir / "checked_claims.out.json"
            vv_p = tdir / "verifier_view.md"
            in_p.write_text(
                json.dumps(
                    {
                        "run_id": "vv-test",
                        "mode": "quick",
                        "claims": [_claim_template(id="E01", source_url="https://a.example/p")],
                    }
                ),
                encoding="utf-8",
            )
            rc = check_citations.main(
                [
                    "--input",
                    str(in_p),
                    "--denylist",
                    str(DENYLIST_PATH),
                    "--output",
                    str(out_p),
                    "--verifier-view",
                    str(vv_p),
                    "--offline",
                ]
            )
            self.assertEqual(rc, 0)
            vv_text = vv_p.read_text(encoding="utf-8")
            self.assertIn("# Verifier View: vv-test", vv_text)
            self.assertIn("**E01**", vv_text)
            self.assertIn("https://a.example/p", vv_text)


if __name__ == "__main__":
    unittest.main()
