#!/usr/bin/env python3
"""Incremental research inventory diff tool (Section 18 maintenance workflow).

Compares a candidate JSONL file of newly discovered/updated sources against
research/source-inventory.jsonl to identify new, changed, duplicate, removed,
or stale items without modifying the inventory automatically. Offline-only stdlib.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List


def load_jsonl(path: Path) -> List[Dict[str, object]]:
    items: List[Dict[str, object]] = []
    if not path.is_file():
        return items
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            items.append(json.loads(line))
    return items


def norm_url(url: str) -> str:
    return url.strip().rstrip("/").lower()


def diff_inventories(existing_path: Path, candidate_path: Path, stale_days: int = 180) -> Dict[str, object]:
    existing = load_jsonl(existing_path)
    candidates = load_jsonl(candidate_path)

    existing_by_url = {norm_url(str(r.get("original_url", ""))): r for r in existing if r.get("original_url")}
    existing_by_id = {str(r.get("source_id", "")): r for r in existing if r.get("source_id")}
    seen_candidate_urls = set()

    new_sources = []
    changed_sources = []
    duplicate_candidates = []
    candidate_urls = set()

    for c in candidates:
        curl = norm_url(str(c.get("original_url", "")))
        cid = str(c.get("source_id", ""))
        if not curl:
            continue
        candidate_urls.add(curl)
        if curl in seen_candidate_urls:
            duplicate_candidates.append(c.get("original_url"))
            continue
        seen_candidate_urls.add(curl)

        match = existing_by_url.get(curl) or existing_by_id.get(cid)
        if match is None:
            new_sources.append({"source_id": cid, "url": c.get("original_url"), "title": c.get("topic", "")})
        else:
            diffs = []
            for key in ("accessibility_status", "analysis_status", "verification_status", "concept_summary"):
                if key in c and c.get(key) != match.get(key):
                    diffs.append(key)
            if diffs:
                changed_sources.append({"source_id": match.get("source_id"), "url": c.get("original_url"), "changed_fields": diffs})

    removed_or_unseen = [
        {"source_id": r.get("source_id"), "url": r.get("original_url")}
        for u, r in existing_by_url.items()
        if u not in candidate_urls
    ]

    stale_sources = []
    now = datetime.now(timezone.utc).date()
    for r in existing:
        lr = str(r.get("last_reviewed_date", "")).strip()
        try:
            dt = datetime.strptime(lr[:10], "%Y-%m-%d").date()
            age = (now - dt).days
            if age >= stale_days:
                stale_sources.append({"source_id": r.get("source_id"), "last_reviewed_date": lr, "age_days": age})
        except ValueError:
            stale_sources.append({"source_id": r.get("source_id"), "last_reviewed_date": lr, "age_days": None})

    return {
        "existing_count": len(existing),
        "candidate_count": len(candidates),
        "new_sources": new_sources,
        "changed_sources": changed_sources,
        "duplicate_candidates": duplicate_candidates,
        "unseen_in_candidate": removed_or_unseen,
        "stale_sources": stale_sources,
    }


def render_markdown(report: Dict[str, object]) -> str:
    lines = [
        "# Incremental Research Update Report",
        "",
        f"- Existing sources: **{report['existing_count']}**",
        f"- Candidate sources scanned: **{report['candidate_count']}**",
        f"- New sources discovered: **{len(report['new_sources'])}**",
        f"- Changed sources: **{len(report['changed_sources'])}**",
        f"- Duplicate URLs in candidate batch: **{len(report['duplicate_candidates'])}**",
        f"- Existing sources unseen in candidate snapshot: **{len(report['unseen_in_candidate'])}**",
        f"- Stale reviews flagged: **{len(report['stale_sources'])}**",
        "",
    ]
    if report["new_sources"]:
        lines.append("## New Sources")
        for s in report["new_sources"]:
            lines.append(f"- `{s['source_id']}`: {s['url']} ({s['title']})")
        lines.append("")
    if report["changed_sources"]:
        lines.append("## Changed Sources")
        for s in report["changed_sources"]:
            lines.append(f"- `{s['source_id']}`: {s['url']} — changed: {', '.join(s['changed_fields'])}")
        lines.append("")
    if report["stale_sources"]:
        lines.append("## Stale Reviews")
        for s in report["stale_sources"]:
            lines.append(f"- `{s['source_id']}` (last reviewed: {s['last_reviewed_date']})")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Diff candidate source JSONL against research/source-inventory.jsonl.")
    parser.add_argument("--existing", default="research/source-inventory.jsonl")
    parser.add_argument("--candidate", required=True)
    parser.add_argument("--stale-days", type=int, default=180)
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    args = parser.parse_args()

    existing_p = Path(args.existing)
    cand_p = Path(args.candidate)
    if not cand_p.is_file():
        print(f"ERROR: Candidate file not found: {cand_p}", file=sys.stderr)
        return 1
    report = diff_inventories(existing_p, cand_p, stale_days=args.stale_days)
    if args.format == "json":
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(render_markdown(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
