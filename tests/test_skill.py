import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "advanced-seo-writer" / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from validate_skill import parse_frontmatter, validate_skill_dir, validate_repo_research  # noqa: E402
from incremental_update import diff_inventories  # noqa: E402
import json  # noqa: E402
import tempfile  # noqa: E402


class TestSkillStructure(unittest.TestCase):
    def test_frontmatter_parser_valid(self):
        sample = "---\nname: sample-skill\ndescription: >-\n  Handles SEO\n  tasks.\n---\n# Body\n"
        fm, body, errors = parse_frontmatter(sample)
        self.assertEqual(errors, [])
        self.assertEqual(fm["name"], "sample-skill")
        self.assertEqual(fm["description"], "Handles SEO tasks.")
        self.assertIn("# Body", body)

    def test_frontmatter_missing_delimiter(self):
        _, _, errors = parse_frontmatter("# No frontmatter here")
        self.assertTrue(len(errors) > 0)

    def test_malformed_skill_dir_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad-skill"
            bad.mkdir()
            (bad / "SKILL.md").write_text("---\nname: INVALID_NAME!!\ndescription: \n---\n", encoding="utf-8")
            res = validate_skill_dir(bad)
            self.assertFalse(res["ok"])
            self.assertTrue(any("lowercase" in e for e in res["errors"]))

    def test_live_skill_valid(self):
        skill_dir = REPO_ROOT / "skills" / "advanced-seo-writer"
        if not (skill_dir / "SKILL.md").is_file():
            self.skipTest("SKILL.md not yet created")
        res = validate_skill_dir(skill_dir)
        self.assertTrue(res["ok"], f"Skill validation errors: {res['errors']}")
        self.assertGreaterEqual(res["reference_count"], 24)

    def test_live_research_db_valid(self):
        inv = REPO_ROOT / "research" / "source-inventory.jsonl"
        if not inv.is_file():
            self.skipTest("Research inventory not yet created")
        res = validate_repo_research(REPO_ROOT)
        self.assertTrue(res["ok"], f"Research validation errors: {res['errors']}")

    def test_incremental_diff_detects_new_and_changed(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            ex = t / "existing.jsonl"
            cand = t / "cand.jsonl"
            ex.write_text(json.dumps({
                "source_id": "S1",
                "original_url": "https://example.com/a/",
                "analysis_status": "Pending",
                "last_reviewed_date": "2026-12-24",
            }) + "\n", encoding="utf-8")
            cand.write_text(
                json.dumps({
                    "source_id": "S1",
                    "original_url": "https://example.com/a",
                    "analysis_status": "Verified",
                }) + "\n" +
                json.dumps({
                    "source_id": "S2",
                    "original_url": "https://example.com/b",
                    "topic": "New Post",
                }) + "\n" +
                json.dumps({
                    "source_id": "S3",
                    "original_url": "https://example.com/b/",
                    "topic": "Dup Post",
                }) + "\n",
                encoding="utf-8",
            )
            rep = diff_inventories(ex, cand, stale_days=180)
            self.assertEqual(len(rep["new_sources"]), 1)
            self.assertEqual(len(rep["changed_sources"]), 1)
            self.assertEqual(len(rep["duplicate_candidates"]), 1)


if __name__ == "__main__":
    unittest.main()
