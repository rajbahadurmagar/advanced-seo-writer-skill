#!/usr/bin/env python3
"""Audit content structure, headings, repeated phrases, warning patterns, keywords, and links.

Offline-only, Python 3.8+ standard library. Cross-platform UTF-8 safe.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, List, Optional

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
WORD_RE = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")

DEFAULT_WARNING_PHRASES = [
    "in today's fast-paced world",
    "in the ever-evolving landscape",
    "unlock the power of",
    "dive into",
    "delve into",
    "game-changer",
    "revolutionize",
    "revolutionise",
    "seamlessly",
    "it is important to note",
    "in conclusion",
    "comprehensive solution",
    "cutting-edge technology",
    "tap into",
    "harness the power",
    "navigate the complexities",
    "at the end of the day",
    "look no further",
    "ever-changing landscape",
    "testament to",
]

PLACEHOLDER_PATTERNS = [
    re.compile(r"\[INSERT[^\]]*\]", re.IGNORECASE),
    re.compile(r"\[TBD\]", re.IGNORECASE),
    re.compile(r"\[TODO\]", re.IGNORECASE),
    re.compile(r"\[YOUR [^\]]+\]", re.IGNORECASE),
    re.compile(r"\[CLIENT NAME\]", re.IGNORECASE),
    re.compile(r"\[COMPANY NAME\]", re.IGNORECASE),
    re.compile(r"lorem ipsum", re.IGNORECASE),
    re.compile(r"\{\{[^}]+\}\}"),
]

STRUCTURAL_AI_TELL_PATTERNS = [
    (
        "contrast_reveal",
        re.compile(
            r"\b(?:it(?:'s| is)\s+not\s+[^.,!?\n]{1,60},\s*it(?:'s| is)\s+[^.,!?\n]{1,60}"
            r"|not\s+just\s+[^.,!?\n]{1,50},\s*but\s+[^.,!?\n]{1,50}"
            r"|not\s+because\s+[^.!?\n]{1,50}\.\s*because\s+[^.!?\n]{1,50})",
            re.IGNORECASE,
        ),
    ),
    (
        "negation_list",
        re.compile(r"\bno\s+[^.,!?\n]{1,28},\s*no\s+[^.,!?\n]{1,28},\s*(?:and\s+)?no\s+[^.,!?\n]{1,28}", re.IGNORECASE),
    ),
    (
        "self_answered_question",
        re.compile(r"\bthe\s+(?:result|catch|best\s+part|secret|reality|twist|payoff)\s*\?", re.IGNORECASE),
    ),
    (
        "colon_reveal",
        re.compile(r"\bthe\s+(?:result|catch|best\s+part|secret|reality|takeaway|bottom\s+line)\s*:", re.IGNORECASE),
    ),
]


def audit_content(
    text: str,
    primary_keyword: Optional[str] = None,
    secondary_keywords: Optional[List[str]] = None,
    base_dir: Optional[Path] = None,
) -> Dict[str, object]:
    text_no_fm = re.sub(r"^---\s*\n.*?\n---\s*\n", "", text, flags=re.DOTALL)
    text_no_code = re.sub(r"```.*?```", "", text_no_fm, flags=re.DOTALL)
    lines = text_no_code.splitlines()

    headings: List[Dict[str, object]] = []
    heading_issues: List[str] = []
    seen_headings = Counter()
    prev_level = 0
    h1_count = 0

    for lineno, line in enumerate(lines, 1):
        m = HEADING_RE.match(line)
        if not m:
            continue
        level = len(m.group(1))
        htext = m.group(2).strip()
        headings.append({"line": lineno, "level": level, "text": htext})
        seen_headings[htext.lower()] += 1
        if level == 1:
            h1_count += 1
        if prev_level > 0 and level > prev_level + 1:
            heading_issues.append(f"Skipped heading level at line {lineno}: H{prev_level} -> H{level} ('{htext}').")
        prev_level = level

    if h1_count > 1:
        heading_issues.append(f"Multiple H1 headings found ({h1_count}). Prefer a single clear H1.")
    elif h1_count == 0 and headings:
        heading_issues.append("No H1 heading found.")

    duplicate_headings = [h for h, c in seen_headings.items() if c > 1]
    for dh in duplicate_headings:
        heading_issues.append(f"Duplicate heading detected: '{dh}'.")

    # Repeated 4-grams
    prose_lower = text_no_code.lower()
    words = [w.lower() for w in WORD_RE.findall(prose_lower)]
    word_count = len(words)
    ngrams = Counter(" ".join(words[i:i + 4]) for i in range(max(0, len(words) - 3)))
    repeated_phrases = [
        {"phrase": p, "count": c}
        for p, c in ngrams.most_common(15)
        if c >= 4
    ]

    # Context-sensitive editorial warning patterns
    warning_hits: List[Dict[str, object]] = []
    for phrase in DEFAULT_WARNING_PHRASES:
        cnt = len(re.findall(re.escape(phrase), prose_lower))
        if cnt:
            warning_hits.append({"phrase": phrase, "count": cnt})

    # Structural AI-tell sentence shapes
    structural_ai_tells: List[Dict[str, str]] = []
    for pat_id, regex in STRUCTURAL_AI_TELL_PATTERNS:
        for m in regex.finditer(text_no_code):
            structural_ai_tells.append({"pattern": pat_id, "match": m.group(0).strip()})
    for h in headings:
        if "—" in str(h["text"]):
            structural_ai_tells.append({"pattern": "heading_em_dash", "match": str(h["text"])})

    # Em dash frequency
    em_dashes = text_no_code.count("—")
    em_dash_rate = (em_dashes / max(1, word_count)) * 300.0 if word_count else 0.0

    # Placeholders
    placeholders: List[str] = []
    for pat in PLACEHOLDER_PATTERNS:
        placeholders.extend(pat.findall(text_no_code))

    # Keyword report
    keyword_report: Dict[str, object] = {}
    near_me_count = len(re.findall(r"\bnear me\b", prose_lower))
    keyword_report["near_me_literal_count"] = near_me_count
    if primary_keyword:
        pk_count = len(re.findall(r"\b" + re.escape(primary_keyword.lower()) + r"\b", prose_lower))
        pk_words = max(1, len(WORD_RE.findall(primary_keyword)))
        density = (pk_count * pk_words / max(1, word_count)) * 100.0 if word_count else 0.0
        keyword_report["primary"] = {
            "keyword": primary_keyword,
            "count": pk_count,
            "density_pct": round(density, 2),
        }
    if secondary_keywords:
        sec = []
        for sk in secondary_keywords:
            sc = len(re.findall(r"\b" + re.escape(sk.lower()) + r"\b", prose_lower))
            sec.append({"keyword": sk, "count": sc})
        keyword_report["secondary"] = sec

    # Links audit
    internal_links = []
    external_links = []
    broken_local_links = []
    for m in MD_LINK_RE.finditer(text_no_code):
        anchor, target = m.group(1).strip(), m.group(2).strip()
        if target.startswith(("http://", "https://")):
            external_links.append({"anchor": anchor, "url": target})
        elif target.startswith("#") or target.startswith("mailto:"):
            continue
        else:
            internal_links.append({"anchor": anchor, "target": target})
            if base_dir is not None:
                clean_target = target.split("#", 1)[0]
                if clean_target and not (base_dir / clean_target).resolve().exists():
                    broken_local_links.append(target)

    warnings: List[str] = []
    if em_dash_rate > 3.0 and em_dashes >= 3:
        warnings.append(f"High em-dash usage ({em_dashes} total, {em_dash_rate:.1f} per 300 words).")
    if near_me_count >= 1:
        warnings.append(
            f"Literal 'near me' appears {near_me_count} time(s). Prefer specific city/region/service-area terms."
        )
    if primary_keyword and keyword_report["primary"]["density_pct"] > 2.5:
        warnings.append(
            f"Primary keyword density is {keyword_report['primary']['density_pct']}% (>2.5% heuristic). Review for naturalness."
        )
    if len(warning_hits) >= 2:
        warnings.append(
            f"{len(warning_hits)} generic editorial warning pattern(s) detected; review whether each is contextually warranted."
        )
    if len(structural_ai_tells) >= 2:
        warnings.append(
            f"{len(structural_ai_tells)} structural AI-tell pattern(s) detected; rewrite from concrete facts."
        )

    return {
        "ok": len(placeholders) == 0 and len(broken_local_links) == 0,
        "word_count": word_count,
        "headings": headings,
        "h1_count": h1_count,
        "heading_issues": heading_issues,
        "duplicate_headings": duplicate_headings,
        "repeated_phrases": repeated_phrases,
        "editorial_warning_patterns": warning_hits,
        "structural_ai_tells": structural_ai_tells,
        "em_dash_count": em_dashes,
        "placeholders_found": placeholders,
        "keyword_report": keyword_report,
        "links": {
            "internal_count": len(internal_links),
            "external_count": len(external_links),
            "broken_local_links": broken_local_links,
        },
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit markdown content structure, keywords, phrases, and links.")
    parser.add_argument("file", help="Path to markdown or text file.")
    parser.add_argument("--keyword", default=None, help="Primary keyword.")
    parser.add_argument("--secondary", action="append", default=[], help="Secondary keyword (repeatable).")
    parser.add_argument("--check-local-links", action="store_true", help="Verify relative local markdown links exist.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args()

    path = Path(args.file)
    if not path.is_file():
        print(f"ERROR: File not found: {path}", file=sys.stderr)
        return 1
    res = audit_content(
        path.read_text(encoding="utf-8"),
        primary_keyword=args.keyword,
        secondary_keywords=args.secondary or None,
        base_dir=path.parent if args.check_local_links else None,
    )
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(f"[{'PASS' if res['ok'] else 'FAIL'}] Content audit: {res['word_count']} words, {len(res['headings'])} headings (H1={res['h1_count']})")
        if res["placeholders_found"]:
            print(f"  BLOCKING placeholders: {res['placeholders_found']}")
        for hi in res["heading_issues"]:
            print(f"  HEADING: {hi}")
        for wp in res["editorial_warning_patterns"]:
            print(f"  STYLE:   '{wp['phrase']}' x{wp['count']}")
        for st in res["structural_ai_tells"]:
            print(f"  TELL:    [{st['pattern']}] {st['match']}")
        for w in res["warnings"]:
            print(f"  WARN:    {w}")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
