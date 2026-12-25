#!/usr/bin/env python3
"""Run combined deterministic checks + 100-point rubric checklist scaffold.

Clearly separates deterministic automated subscores from subjective editorial
review items. Never claims to predict Google rankings. Offline-only stdlib.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from content_audit import audit_content  # noqa: E402
from metadata_check import check_metadata  # noqa: E402
from readability_check import analyze_readability  # noqa: E402

MEDICAL_GUARANTEE_RE = re.compile(
    r"\b(100%\s*(?:cure|guaranteed|success rate)|guaranteed\s+(?:cure|recovery|pregnancy|results)|zero\s+side\s+effects)\b",
    re.IGNORECASE,
)


def evaluate_quality(
    text: str,
    title: Optional[str] = None,
    description: Optional[str] = None,
    slug: Optional[str] = None,
    primary_keyword: Optional[str] = None,
    secondary_keywords: Optional[List[str]] = None,
    ymyl_medical: bool = False,
) -> Dict[str, object]:
    audit = audit_content(text, primary_keyword=primary_keyword, secondary_keywords=secondary_keywords)
    readability = analyze_readability(text)
    meta = check_metadata(title=title, description=description, slug=slug, keyword=primary_keyword) if (
        title is not None or description is not None or slug is not None
    ) else None

    blocking_failures: List[str] = []
    if audit["placeholders_found"]:
        blocking_failures.append(f"Unresolved placeholder(s): {audit['placeholders_found']}")
    if meta and meta["blocking"]:
        blocking_failures.extend(meta["blocking"])
    if ymyl_medical and MEDICAL_GUARANTEE_RE.search(text):
        blocking_failures.append("Unsupported medical guarantee language detected in YMYL healthcare content.")

    # Deterministic subscores (explicitly bounded subsets of the 100-point rubric)
    # 1. Content structure: 5/5 deterministic
    struct_score = 5
    struct_score -= min(3, len(audit["heading_issues"]))
    if readability["long_paragraphs"]:
        struct_score -= min(2, len(readability["long_paragraphs"]))
    struct_score = max(0, struct_score)

    # 2. Metadata & technical recommendations: 5/5 deterministic when provided
    if meta:
        meta_score = 5
        meta_score -= min(3, len(meta["issues"]))
        meta_score -= min(2, len(meta["warnings"]))
        meta_score = max(0, meta_score)
        meta_status = "measured"
    else:
        meta_score = 0
        meta_status = "not_provided"

    # 3. Readability mechanical portion (out of 5 deterministic; 5 reserved for editorial voice)
    read_det = 5
    if readability["word_count"] == 0:
        read_det = 0
    else:
        if readability["avg_sentence_words"] > 24:
            read_det -= 1
        if readability["sentence_count"] >= 5 and readability["sentence_length_stddev"] < 3.5:
            read_det -= 1
        if len(audit["editorial_warning_patterns"]) >= 2:
            read_det -= 1
        if len(audit["editorial_warning_patterns"]) >= 5:
            read_det -= 1
        if len(audit.get("structural_ai_tells", [])) >= 3:
            read_det -= 1
        if readability["flesch_reading_ease"] < 30:
            read_det -= 1
    read_det = max(0, read_det)

    # 4. On-page SEO mechanical portion (out of 5 deterministic; 5 reserved for semantic/intent review)
    onpage_det = 5
    if audit["h1_count"] != 1:
        onpage_det -= 1
    if audit["keyword_report"]["near_me_literal_count"] >= 1:
        onpage_det -= 1
    if primary_keyword and audit["keyword_report"].get("primary", {}).get("density_pct", 0) > 2.5:
        onpage_det -= 2
    if audit["repeated_phrases"]:
        onpage_det -= 1
    onpage_det = max(0, onpage_det)

    det_possible = 20 if meta else 15
    det_earned = struct_score + meta_score + read_det + onpage_det

    manual_review_categories = [
        {"category": "Search intent satisfaction", "max_points": 15, "status": "requires_editorial_review"},
        {"category": "Factual accuracy and source credibility", "max_points": 15, "status": "requires_editorial_review"},
        {"category": "Content usefulness and completeness", "max_points": 15, "status": "requires_editorial_review"},
        {"category": "On-page SEO (semantic & entity depth)", "max_points": 5, "status": "requires_editorial_review"},
        {"category": "Natural writing and readability (voice & flow)", "max_points": 5, "status": "requires_editorial_review"},
        {"category": "Originality and unique value", "max_points": 10, "status": "requires_editorial_review"},
        {"category": "E-E-A-T considerations", "max_points": 5, "status": "requires_editorial_review"},
        {"category": "Audience and brand alignment", "max_points": 5, "status": "requires_editorial_review"},
        {"category": "Conversion relevance", "max_points": 5, "status": "requires_editorial_review"},
    ]
    if not meta:
        manual_review_categories.append(
            {"category": "Metadata and technical recommendations", "max_points": 5, "status": "not_provided"}
        )

    approved_for_editorial_pass = len(blocking_failures) == 0

    return {
        "ok": approved_for_editorial_pass,
        "target_rubric_score": 90,
        "blocking_failures": blocking_failures,
        "deterministic_scores": {
            "earned": det_earned,
            "possible": det_possible,
            "breakdown": {
                "content_structure": {"earned": struct_score, "possible": 5},
                "metadata_technical": {"earned": meta_score, "possible": 5, "status": meta_status},
                "readability_mechanical": {"earned": read_det, "possible": 5},
                "on_page_mechanical": {"earned": onpage_det, "possible": 5},
            },
        },
        "editorial_review_pending": manual_review_categories,
        "readability": readability,
        "content_audit": audit,
        "metadata_check": meta,
        "disclaimer": (
            "Internal editorial rubric only — NOT an official Google score or ranking prediction. "
            "Deterministic checks cannot substitute for human fact-checking and intent review."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run combined SEO quality report and blocking gate checks.")
    parser.add_argument("file", help="Path to draft markdown/text file.")
    parser.add_argument("--title", default=None)
    parser.add_argument("--description", default=None)
    parser.add_argument("--slug", default=None)
    parser.add_argument("--keyword", default=None)
    parser.add_argument("--secondary", action="append", default=[])
    parser.add_argument("--ymyl-medical", action="store_true", help="Enable medical guarantee blocking check.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    path = Path(args.file)
    if not path.is_file():
        print(f"ERROR: File not found: {path}", file=sys.stderr)
        return 1
    res = evaluate_quality(
        path.read_text(encoding="utf-8"),
        title=args.title,
        description=args.description,
        slug=args.slug,
        primary_keyword=args.keyword,
        secondary_keywords=args.secondary or None,
        ymyl_medical=args.ymyl_medical,
    )
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        ds = res["deterministic_scores"]
        gate = "PASS" if res["ok"] else "BLOCKED"
        print(f"[{gate}] Deterministic quality score: {ds['earned']}/{ds['possible']} (remaining {100 - ds['possible']} pts require editorial review; rubric target 90/100)")
        for b in res["blocking_failures"]:
            print(f"  BLOCKING: {b}")
        for k, v in ds["breakdown"].items():
            extra = f" [{v['status']}]" if "status" in v else ""
            print(f"  - {k}: {v['earned']}/{v['possible']}{extra}")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
