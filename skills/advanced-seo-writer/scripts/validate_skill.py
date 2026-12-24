#!/usr/bin/env python3
"""Validate Agent Skill structure, SKILL.md frontmatter, links, and research DB.

Offline-only, Python 3.8+ standard library. Cross-platform (Windows/Linux/macOS).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

NAME_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]*[a-z0-9])?$")
MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")

REQUIRED_INVENTORY_FIELDS = [
    "source_id", "platform", "original_url", "publication_date", "content_format",
    "topic", "subtopic", "accessibility_status", "analysis_status", "concept_summary",
    "actionable_recommendations", "examples_and_observations", "timestamps_or_slides",
    "verification_status", "confidence_level", "related_skill_modules",
    "conflicting_or_outdated_notes", "last_reviewed_date",
]

VALID_ANALYSIS_STATUSES = {
    "Discovered", "Pending", "Analysed", "Verified",
    "Duplicate", "Inaccessible", "Requires manual review", "Outdated",
}

VALID_VERIFICATION_CLASSES = {
    "Officially documented", "Evidence-supported", "Practitioner recommendation",
    "Experimental", "Subjective writing preference", "Outdated", "Contradicted", "Unverified",
}


def parse_frontmatter(text: str) -> Tuple[Dict[str, object], str, List[str]]:
    errors: List[str] = []
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return {}, text, ["SKILL.md must begin with YAML frontmatter delimiter '---'."]
    lines = text.splitlines()
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return {}, text, ["SKILL.md YAML frontmatter closing '---' delimiter not found."]

    fm_lines = lines[1:end_idx]
    body = "\n".join(lines[end_idx + 1:])
    data: Dict[str, object] = {}
    i = 0
    while i < len(fm_lines):
        raw = fm_lines[i]
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        if ":" not in raw:
            errors.append(f"Invalid frontmatter line {i + 2}: {raw}")
            i += 1
            continue
        key, val = raw.split(":", 1)
        key = key.strip()
        val = val.strip()
        if val in (">-", ">", "|", "|-"):
            block: List[str] = []
            i += 1
            while i < len(fm_lines) and (fm_lines[i].startswith("  ") or fm_lines[i].startswith("\t") or not fm_lines[i].strip()):
                block.append(fm_lines[i].strip())
                i += 1
            joiner = "\n" if val.startswith("|") else " "
            data[key] = joiner.join(b for b in block if b).strip()
            continue
        if val == "":
            nested: Dict[str, str] = {}
            i += 1
            while i < len(fm_lines) and (fm_lines[i].startswith("  ") or fm_lines[i].startswith("\t")):
                sub = fm_lines[i].strip()
                if ":" in sub:
                    sk, sv = sub.split(":", 1)
                    nested[sk.strip()] = sv.strip().strip('"').strip("'")
                i += 1
            data[key] = nested
            continue
        data[key] = val.strip('"').strip("'")
        i += 1
    return data, body, errors


def check_relative_links(md_path: Path, skill_root: Path) -> List[str]:
    errors: List[str] = []
    text = md_path.read_text(encoding="utf-8")
    # Remove fenced code blocks before scanning links
    text_no_code = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    for m in MD_LINK_RE.finditer(text_no_code):
        target = m.group(1).strip()
        if not target or target.startswith(("#", "http://", "https://", "mailto:", "file://")):
            continue
        target_path = target.split("#", 1)[0].strip()
        if not target_path:
            continue
        resolved = (md_path.parent / target_path).resolve()
        if not resolved.exists():
            # Also try relative to skill root for docs noting root paths
            alt = (skill_root / target_path).resolve()
            if not alt.exists():
                errors.append(f"Broken link in {md_path.name}: '{target}'")
    return errors


def validate_skill_dir(skill_dir: Path) -> Dict[str, object]:
    errors: List[str] = []
    warnings: List[str] = []

    if not skill_dir.is_dir():
        return {"ok": False, "errors": [f"Skill directory not found: {skill_dir}"], "warnings": []}

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return {"ok": False, "errors": [f"Missing required SKILL.md in {skill_dir}"], "warnings": []}

    text = skill_md.read_text(encoding="utf-8")
    fm, body, fm_errors = parse_frontmatter(text)
    errors.extend(fm_errors)

    name = str(fm.get("name", "")).strip()
    desc = str(fm.get("description", "")).strip()

    if not name:
        errors.append("Frontmatter missing required field: name")
    else:
        if len(name) > 64:
            errors.append(f"Frontmatter 'name' exceeds 64 chars ({len(name)}).")
        if not NAME_RE.match(name) or "--" in name:
            errors.append(f"Frontmatter 'name' must be lowercase alphanumeric with single hyphens: '{name}'.")
        if skill_dir.name != name:
            warnings.append(f"Directory name '{skill_dir.name}' differs from frontmatter name '{name}'.")

    if not desc:
        errors.append("Frontmatter missing required field: description")
    elif len(desc) > 1024:
        errors.append(f"Frontmatter 'description' exceeds 1024 chars ({len(desc)}).")

    if "compatibility" in fm and len(str(fm["compatibility"])) > 500:
        errors.append("Frontmatter 'compatibility' exceeds 500 chars.")

    body_lines = len(body.splitlines())
    if body_lines > 500:
        warnings.append(f"SKILL.md body is {body_lines} lines (>500). Consider moving detail into references/.")

    # Check empty files across skill_dir
    file_count = 0
    broken_links: List[str] = []
    for p in sorted(skill_dir.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts:
            file_count += 1
            if p.stat().st_size == 0:
                errors.append(f"Empty file detected: {p.relative_to(skill_dir)}")
            if p.suffix.lower() == ".md":
                broken_links.extend(check_relative_links(p, skill_dir))
    errors.extend(broken_links)

    refs_dir = skill_dir / "references"
    ref_count = len(list(refs_dir.glob("*.md"))) if refs_dir.is_dir() else 0
    if ref_count == 0:
        warnings.append("No reference markdown files found in references/.")

    return {
        "ok": len(errors) == 0,
        "skill_name": name,
        "skill_dir": str(skill_dir),
        "file_count": file_count,
        "reference_count": ref_count,
        "skill_md_body_lines": body_lines,
        "description_length": len(desc),
        "errors": errors,
        "warnings": warnings,
    }


def validate_repo_research(repo_root: Path) -> Dict[str, object]:
    errors: List[str] = []
    warnings: List[str] = []
    inv_path = repo_root / "research" / "source-inventory.jsonl"
    kb_path = repo_root / "research" / "knowledge-base.jsonl"

    inv_ids = set()
    inv_count = 0
    status_counts: Dict[str, int] = {}
    if not inv_path.is_file():
        errors.append(f"Missing research/source-inventory.jsonl at {inv_path}")
    else:
        for lineno, line in enumerate(inv_path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"source-inventory.jsonl line {lineno}: invalid JSON ({exc})")
                continue
            inv_count += 1
            sid = rec.get("source_id", "")
            if not sid:
                errors.append(f"source-inventory.jsonl line {lineno}: missing source_id")
            elif sid in inv_ids:
                errors.append(f"source-inventory.jsonl line {lineno}: duplicate source_id '{sid}'")
            inv_ids.add(sid)
            missing = [f for f in REQUIRED_INVENTORY_FIELDS if f not in rec]
            if missing:
                errors.append(f"source-inventory.jsonl '{sid}': missing fields {missing}")
            st = rec.get("analysis_status", "")
            if st not in VALID_ANALYSIS_STATUSES:
                errors.append(f"source-inventory.jsonl '{sid}': invalid analysis_status '{st}'")
            status_counts[st] = status_counts.get(st, 0) + 1

    kb_count = 0
    kb_ids = set()
    class_counts: Dict[str, int] = {}
    if not kb_path.is_file():
        errors.append(f"Missing research/knowledge-base.jsonl at {kb_path}")
    else:
        for lineno, line in enumerate(kb_path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"knowledge-base.jsonl line {lineno}: invalid JSON ({exc})")
                continue
            kb_count += 1
            pid = rec.get("principle_id", "")
            if not pid:
                errors.append(f"knowledge-base.jsonl line {lineno}: missing principle_id")
            elif pid in kb_ids:
                errors.append(f"knowledge-base.jsonl line {lineno}: duplicate principle_id '{pid}'")
            kb_ids.add(pid)
            vc = rec.get("verification_class", "")
            if vc not in VALID_VERIFICATION_CLASSES:
                errors.append(f"knowledge-base.jsonl '{pid}': invalid verification_class '{vc}'")
            class_counts[vc] = class_counts.get(vc, 0) + 1
            for ref_sid in rec.get("source_ids", []):
                if ref_sid not in inv_ids:
                    warnings.append(f"knowledge-base.jsonl '{pid}': references unknown source_id '{ref_sid}'")

    return {
        "ok": len(errors) == 0,
        "inventory_count": inv_count,
        "inventory_statuses": status_counts,
        "knowledge_base_count": kb_count,
        "verification_classes": class_counts,
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate advanced-seo-writer Agent Skill package.")
    parser.add_argument("--skill-dir", default="skills/advanced-seo-writer", help="Path to skill directory.")
    parser.add_argument("--repo-root", default=None, help="Optional repo root to validate research JSONL DBs.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args()

    result = {"skill": validate_skill_dir(Path(args.skill_dir).resolve())}
    overall_ok = bool(result["skill"]["ok"])

    if args.repo_root:
        repo_res = validate_repo_research(Path(args.repo_root).resolve())
        result["research"] = repo_res
        overall_ok = overall_ok and bool(repo_res["ok"])

    result["ok"] = overall_ok

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        sk = result["skill"]
        status = "PASS" if sk["ok"] else "FAIL"
        print(f"[{status}] Skill validation: {sk.get('skill_name', '?')} ({sk.get('file_count', 0)} files, {sk.get('reference_count', 0)} references)")
        for e in sk.get("errors", []):
            print(f"  ERROR: {e}")
        for w in sk.get("warnings", []):
            print(f"  WARN:  {w}")
        if "research" in result:
            rs = result["research"]
            rstatus = "PASS" if rs["ok"] else "FAIL"
            print(f"[{rstatus}] Research DB validation: {rs['inventory_count']} sources, {rs['knowledge_base_count']} principles")
            for e in rs.get("errors", []):
                print(f"  ERROR: {e}")
            for w in rs.get("warnings", []):
                print(f"  WARN:  {w}")
    return 0 if overall_ok else 1


if __name__ == "__main__":
    sys.exit(main())
