"""Integrity checks for SKILL.md frontmatter, portable <skill_dir> paths, OSS root files, and JSON assets."""

from __future__ import annotations

import json
from pathlib import Path
import re
import struct
import unittest


REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = REPO_ROOT / "skills" / "market-research"


class TestSkillIntegrity(unittest.TestCase):
    def test_skill_frontmatter_and_referenced_paths(self) -> None:
        skill_md = SKILL_DIR / "SKILL.md"
        self.assertTrue(skill_md.is_file(), "SKILL.md missing")
        text = skill_md.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\n"), "SKILL.md missing YAML frontmatter start")
        parts = text.split("---\n", 2)
        self.assertEqual(len(parts), 3, "SKILL.md missing YAML frontmatter closing ---")
        frontmatter = parts[1]

        self.assertEqual(SKILL_DIR.name, "market-research")
        for required_key in (
            "name: market-research",
            "description:",
            "Do NOT use for stock/crypto",
            "license: MIT",
            "compatibility:",
            "version:",
        ):
            self.assertIn(required_key, frontmatter)

        expected_files = [
            SKILL_DIR / "roles" / "competitor-pricing.md",
            SKILL_DIR / "roles" / "voice-of-customer.md",
            SKILL_DIR / "roles" / "market-sizing.md",
            SKILL_DIR / "roles" / "verifier.md",
            SKILL_DIR / "assets" / "source-denylist.json",
            SKILL_DIR / "assets" / "report-template.md",
            SKILL_DIR / "assets" / "evidence-schema.json",
            SKILL_DIR / "scripts" / "merge_evidence.py",
            SKILL_DIR / "scripts" / "check_citations.py",
            SKILL_DIR / "scripts" / "sizing_math.py",
            SKILL_DIR / "scripts" / "verify_report.py",
        ]
        for path in expected_files:
            self.assertTrue(path.is_file(), f"Missing skill file: {path}")

        # Ensure SKILL.md and roles/*.md use portable <skill_dir>/... references, not hardcoded repo paths
        for md_path in [skill_md, *(SKILL_DIR / "roles").glob("*.md")]:
            md_text = md_path.read_text(encoding="utf-8")
            for rel_path in re.findall(r"<skill_dir>/([a-zA-Z0-9_./-]+\.(?:py|json|md))", md_text):
                self.assertTrue((SKILL_DIR / rel_path).is_file(), f"Broken <skill_dir> path in {md_path.name}: {rel_path}")
            self.assertNotIn(
                "skills/market-research/scripts/",
                md_text,
                f"Non-portable hardcoded script path found in {md_path.name}",
            )
            self.assertNotIn(
                "skills/market-research/assets/",
                md_text,
                f"Non-portable hardcoded asset path found in {md_path.name}",
            )

    def test_oss_root_files_exist(self) -> None:
        for rel in (
            "README.md",
            "LICENSE",
            "CONTRIBUTING.md",
            ".gitignore",
            ".env.example",
            "assets/icon.png",
            ".github/workflows/ci.yml",
            "AGENTS.md",
            "CLAUDE.md",
            "GEMINI.md",
            ".claude-plugin/plugin.json",
            ".claude-plugin/marketplace.json",
            ".antigravity-plugin/plugin.json",
        ):
            self.assertTrue((REPO_ROOT / rel).is_file(), f"Missing OSS root file: {rel}")

    def test_agent_guides_and_plugin_manifests(self) -> None:
        agents_text = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
        claude_text = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8")
        gemini_text = (REPO_ROOT / "GEMINI.md").read_text(encoding="utf-8")
        self.assertIn("skills/market-research/", agents_text)
        self.assertIn("@AGENTS.md", claude_text)
        self.assertIn("@./AGENTS.md", gemini_text)

        skill_frontmatter = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8").split("---\n", 2)[1]
        version_match = re.search(r'^\s*version:\s*"([^"]+)"', skill_frontmatter, re.MULTILINE)
        self.assertIsNotNone(version_match, "SKILL.md missing metadata.version")
        skill_version = version_match.group(1)

        claude_plugin = json.loads((REPO_ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        marketplace = json.loads((REPO_ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        agy_plugin = json.loads((REPO_ROOT / ".antigravity-plugin" / "plugin.json").read_text(encoding="utf-8"))

        expected_repo = "https://github.com/isaiah76/market-trend-research-skill"
        self.assertEqual(claude_plugin["name"], "market-research")
        self.assertEqual(claude_plugin["version"], skill_version)
        self.assertEqual(claude_plugin["license"], "MIT")
        self.assertEqual(claude_plugin["repository"], expected_repo)
        icon_rel = claude_plugin.get("icon", "")
        self.assertTrue(icon_rel.endswith(".png"))
        icon_path = (REPO_ROOT / icon_rel).resolve()
        self.assertTrue(icon_path.is_file(), f"Missing plugin icon: {icon_rel}")
        icon_bytes = icon_path.read_bytes()
        self.assertEqual(icon_bytes[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(icon_bytes[12:16], b"IHDR")
        width, height = struct.unpack(">II", icon_bytes[16:24])
        self.assertEqual(width, height)
        self.assertGreaterEqual(width, 512)
        self.assertLessEqual(width, 2048)
        self.assertLess(len(icon_bytes), 2 * 1024 * 1024)

        self.assertEqual(marketplace["name"], "market-trend-research-skill")
        self.assertEqual(len(marketplace["plugins"]), 1)
        mp_entry = marketplace["plugins"][0]
        self.assertEqual(mp_entry["name"], "market-research")
        self.assertEqual(mp_entry["version"], skill_version)
        self.assertEqual(mp_entry["source"], "./")
        self.assertEqual(mp_entry["license"], "MIT")
        self.assertEqual(mp_entry["repository"], expected_repo)

        self.assertEqual(agy_plugin["name"], "market-research")
        self.assertEqual(agy_plugin["version"], skill_version)
        self.assertEqual(agy_plugin["license"], "MIT")
        self.assertEqual(agy_plugin["repository"], expected_repo)
        self.assertTrue(agy_plugin.get("displayName"))
        self.assertTrue(agy_plugin.get("suggestedPrompts"))
        logo_rel = agy_plugin.get("logo", "")
        self.assertTrue(logo_rel)
        self.assertTrue((REPO_ROOT / logo_rel).is_file(), f"Missing Antigravity plugin logo: {logo_rel}")

    def test_assets_json_validity_and_required_keys(self) -> None:
        denylist = json.loads((SKILL_DIR / "assets" / "source-denylist.json").read_text(encoding="utf-8"))
        for key in ("blocked_domains", "blocked_firm_names", "recency_tiers", "freshness_date_fields"):
            self.assertIn(key, denylist)
        domains = denylist["blocked_domains"]
        firms = denylist["blocked_firm_names"]
        self.assertGreaterEqual(len(domains), 20)
        self.assertEqual(len(domains), len(firms))
        self.assertTrue(all(isinstance(d, str) and d.strip() for d in domains))
        self.assertTrue(all(isinstance(f, str) and f.strip() for f in firms))
        self.assertEqual(len({d.strip().lower() for d in domains}), len(domains))
        self.assertEqual(len({f.strip().lower() for f in firms}), len(firms))
        self.assertEqual(denylist["recency_tiers"]["current_max_days"], 30)
        self.assertEqual(denylist["recency_tiers"]["recent_max_days"], 90)

        schema = json.loads((SKILL_DIR / "assets" / "evidence-schema.json").read_text(encoding="utf-8"))
        self.assertIn("$defs", schema)
        defs = schema["$defs"]
        self.assertIn("evidence_ledger", defs)
        self.assertIn("accessed_date", defs["role_claims_file"]["properties"])
        self.assertIn("verified_ids", defs["verdicts_file"]["properties"])
        ledger_req = defs["ledger_claim"]["allOf"][1]["required"]
        self.assertIn("role", ledger_req)
        self.assertIn("accessed_date", ledger_req)


if __name__ == "__main__":
    unittest.main()
