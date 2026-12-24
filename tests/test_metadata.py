import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "advanced-seo-writer" / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from metadata_check import check_metadata  # noqa: E402


class TestMetadataCheck(unittest.TestCase):
    def test_valid_title_and_description(self):
        title = "How to Fix Crawled – Not Indexed Pages | SEO Guide"  # 51 chars
        desc = (
            "Pages stuck in Crawled – currently not indexed? Diagnose thin content, "
            "missing information gain, and intent mismatch with this practical content checklist."
        )  # 154 chars
        res = check_metadata(title=title, description=desc, slug="fix-crawled-not-indexed", keyword="Crawled")
        self.assertTrue(res["ok"])
        self.assertEqual(res["warnings"], [])

    def test_advisory_length_warning_not_blocking(self):
        res = check_metadata(title="Short SEO Title", description="Too short.")
        self.assertTrue(res["ok"])
        self.assertEqual(len(res["warnings"]), 2)

    def test_placeholder_blocks(self):
        res = check_metadata(title="Best Clinic in [INSERT CITY] Today")
        self.assertFalse(res["ok"])
        self.assertTrue(len(res["blocking"]) >= 1)

    def test_bad_slug_flagged(self):
        res = check_metadata(slug="Bad_Slug With Spaces/")
        self.assertFalse(res["ok"])
        self.assertTrue(len(res["issues"]) >= 1)

    def test_linkedin_market_research_pr_title_valid(self):
        res = check_metadata(
            linkedin_pr_title="Industrial Heat Pumps Market Forecast to Reach USD 14.8 Billion by 2031"
        )
        self.assertTrue(res["ok"])
        self.assertTrue(res["checks"]["linkedin_pr_title"]["matches_format"])

    def test_linkedin_market_research_pr_title_rejects_extra_drivers(self):
        res = check_metadata(
            linkedin_pr_title="Industrial Heat Pumps Market Forecast to Reach USD 14.8 Billion by 2031, Driven by Rising Demand"
        )
        self.assertFalse(res["ok"])
        self.assertTrue(len(res["blocking"]) >= 1)


if __name__ == "__main__":
    unittest.main()
