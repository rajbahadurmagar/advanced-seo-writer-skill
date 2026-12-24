#!/usr/bin/env python3
"""Check SEO title, meta description, URL slug, and market research PR title format.

Note: Character ranges (title 50-60, meta 140-160) are practical advisory guidelines,
NOT official Google ranking requirements. Offline-only, Python 3.8+ stdlib.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from typing import Dict, List, Optional

LINKEDIN_PR_RE = re.compile(
    r"^(?P<market>.+?)\s+Forecast to Reach USD\s+(?P<value>[\d.,]+(?:\s*(?:Billion|Million|Trillion|Bn|Mn|Tn))?)\s+by\s+(?P<year>20\d{2})$"
)
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PLACEHOLDER_RE = re.compile(r"(\[INSERT[^\]]*\]|\[TBD\]|\[TODO\]|\[YOUR [^\]]+\]|lorem ipsum|\{\{[^}]+\}\})", re.IGNORECASE)


def check_metadata(
    title: Optional[str] = None,
    description: Optional[str] = None,
    slug: Optional[str] = None,
    keyword: Optional[str] = None,
    linkedin_pr_title: Optional[str] = None,
    title_range: tuple = (50, 60),
    desc_range: tuple = (140, 160),
) -> Dict[str, object]:
    issues: List[str] = []
    warnings: List[str] = []
    blocking: List[str] = []
    checks: Dict[str, object] = {}

    if title is not None:
        t = title.strip()
        tlen = len(t)
        checks["title"] = {"text": t, "length": tlen, "advisory_range": list(title_range)}
        if tlen == 0:
            blocking.append("SEO title is empty.")
        if PLACEHOLDER_RE.search(t):
            blocking.append("SEO title contains unresolved placeholder text.")
        if tlen < title_range[0] or tlen > title_range[1]:
            warnings.append(
                f"SEO title length is {tlen} chars (advisory guideline: {title_range[0]}-{title_range[1]} chars)."
            )
        if keyword and keyword.lower() not in t.lower():
            warnings.append(f"Primary keyword '{keyword}' does not appear verbatim in SEO title.")
        if t.isupper() and tlen > 10:
            issues.append("SEO title is ALL CAPS.")

    if description is not None:
        d = description.strip()
        dlen = len(d)
        checks["description"] = {"text": d, "length": dlen, "advisory_range": list(desc_range)}
        if dlen == 0:
            blocking.append("Meta description is empty.")
        if PLACEHOLDER_RE.search(d):
            blocking.append("Meta description contains unresolved placeholder text.")
        if dlen < desc_range[0] or dlen > desc_range[1]:
            warnings.append(
                f"Meta description length is {dlen} chars (advisory guideline: {desc_range[0]}-{desc_range[1]} chars)."
            )
        if keyword and keyword.lower() not in d.lower():
            warnings.append(f"Primary keyword '{keyword}' does not appear verbatim in meta description.")

    if slug is not None:
        s = slug.strip().strip("/")
        checks["slug"] = {"text": s, "length": len(s)}
        if not s:
            issues.append("URL slug is empty.")
        elif not SLUG_RE.match(s):
            issues.append(f"URL slug '{s}' should use lowercase ASCII letters, digits, and single hyphens.")
        elif len(s) > 75:
            warnings.append(f"URL slug is {len(s)} chars; consider keeping it concise.")

    if linkedin_pr_title is not None:
        pr = linkedin_pr_title.strip()
        m = LINKEDIN_PR_RE.match(pr)
        checks["linkedin_pr_title"] = {"text": pr, "matches_format": bool(m)}
        if not m:
            blocking.append(
                "Market research LinkedIn PR title must strictly match: "
                "'[Market Name] Forecast to Reach USD [Market Value] by [Forecast Year]' "
                "with no extra drivers or suffixes."
            )
        else:
            checks["linkedin_pr_title"]["parsed"] = m.groupdict()

    ok = len(blocking) == 0 and len(issues) == 0
    return {
        "ok": ok,
        "blocking": blocking,
        "issues": issues,
        "warnings": warnings,
        "checks": checks,
        "note": "Character limits are practical display guidelines, not official Google ranking factors.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate SEO metadata lengths, slug, and PR title format.")
    parser.add_argument("--title", default=None, help="SEO title text.")
    parser.add_argument("--description", default=None, help="Meta description text.")
    parser.add_argument("--slug", default=None, help="URL slug.")
    parser.add_argument("--keyword", default=None, help="Optional primary keyword to verify presence.")
    parser.add_argument("--linkedin-pr", default=None, help="Validate market research LinkedIn PR title format.")
    parser.add_argument("--json", action="store_true", help="Output JSON.")
    args = parser.parse_args()

    res = check_metadata(
        title=args.title,
        description=args.description,
        slug=args.slug,
        keyword=args.keyword,
        linkedin_pr_title=args.linkedin_pr,
    )
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(f"[{'PASS' if res['ok'] else 'FAIL'}] Metadata check")
        for k, v in res["checks"].items():
            if "length" in v:
                print(f"  {k}: {v['length']} chars")
            elif "matches_format" in v:
                print(f"  {k}: matches_format={v['matches_format']}")
        for b in res["blocking"]:
            print(f"  BLOCKING: {b}")
        for i in res["issues"]:
            print(f"  ISSUE:    {i}")
        for w in res["warnings"]:
            print(f"  WARN:     {w}")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
