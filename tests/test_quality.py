import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "advanced-seo-writer" / "scripts"
FIXTURES = REPO_ROOT / "tests" / "fixtures"
sys.path.insert(0, str(SCRIPTS_DIR))

from content_audit import audit_content  # noqa: E402
from quality_check import evaluate_quality  # noqa: E402
from readability_check import analyze_readability  # noqa: E402


class TestQualityAndAudit(unittest.TestCase):
    def test_valid_blog_passes_gates(self):
        text = (FIXTURES / "valid-seo-blog.md").read_text(encoding="utf-8")
        res = evaluate_quality(
            text,
            title="How to Fix Crawled – Not Indexed Pages | SEO Guide",
            description="Pages stuck in Crawled – currently not indexed? Diagnose thin content, missing information gain, and intent mismatch with this practical content checklist.",
            slug="fix-crawled-not-indexed",
            primary_keyword="Crawled",
        )
        self.assertTrue(res["ok"])
        self.assertEqual(res["blocking_failures"], [])
        self.assertGreaterEqual(res["deterministic_scores"]["earned"], 16)

    def test_bad_stuffed_draft_flagged(self):
        text = (FIXTURES / "bad-keyword-stuffed.md").read_text(encoding="utf-8")
        audit = audit_content(text, primary_keyword="dentist near me")
        self.assertFalse(audit["ok"])
        self.assertTrue(len(audit["placeholders_found"]) >= 2)
        self.assertTrue(len(audit["duplicate_headings"]) >= 1)
        self.assertTrue(any("Skipped heading" in i for i in audit["heading_issues"]))
        self.assertGreaterEqual(audit["keyword_report"]["near_me_literal_count"], 2)
        self.assertGreaterEqual(len(audit["editorial_warning_patterns"]), 5)

    def test_medical_guarantee_blocks_ymyl(self):
        unsafe = (FIXTURES / "unsafe-medical-draft.md").read_text(encoding="utf-8")
        res_unsafe = evaluate_quality(unsafe, ymyl_medical=True)
        self.assertFalse(res_unsafe["ok"])
        self.assertTrue(any("medical guarantee" in b.lower() for b in res_unsafe["blocking_failures"]))

        safe = (FIXTURES / "safe-medical-draft.md").read_text(encoding="utf-8")
        res_safe = evaluate_quality(safe, ymyl_medical=True)
        self.assertTrue(res_safe["ok"])

    def test_readability_metrics_populated(self):
        text = (FIXTURES / "valid-seo-blog.md").read_text(encoding="utf-8")
        r = analyze_readability(text)
        self.assertGreater(r["word_count"], 100)
        self.assertGreater(r["sentence_count"], 5)
        self.assertGreater(r["flesch_reading_ease"], 25)
        self.assertGreater(r["sentence_length_stddev"], 0)

    def test_structural_ai_tells_detected(self):
        ai_text = (FIXTURES / "ai-tells-draft.md").read_text(encoding="utf-8")
        audit = audit_content(ai_text)
        found = {item["pattern"] for item in audit["structural_ai_tells"]}
        self.assertIn("contrast_reveal", found)
        self.assertIn("negation_list", found)
        self.assertIn("self_answered_question", found)
        self.assertIn("colon_reveal", found)
        self.assertIn("heading_em_dash", found)

        q = evaluate_quality(ai_text)
        self.assertLessEqual(q["deterministic_scores"]["breakdown"]["readability_mechanical"]["earned"], 4)

    def test_valid_blog_has_no_structural_ai_tells(self):
        text = (FIXTURES / "valid-seo-blog.md").read_text(encoding="utf-8")
        audit = audit_content(text)
        self.assertEqual(audit["structural_ai_tells"], [])


if __name__ == "__main__":
    unittest.main()
