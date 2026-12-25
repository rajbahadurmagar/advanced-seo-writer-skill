#!/usr/bin/env python3
"""Run deterministic evaluation checks from tests/evaluation-cases.json.

Honesty rule: cases requiring live LLM generation or live baseline-vs-skill
comparison are reported explicitly as 'not_executed' unless executed with an LLM.
Offline-only, Python 3.8+ standard library.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "advanced-seo-writer" / "scripts"
FIXTURES_DIR = REPO_ROOT / "tests" / "fixtures"
CASES_PATH = REPO_ROOT / "tests" / "evaluation-cases.json"
REPORT_PATH = REPO_ROOT / "tests" / "evaluation-report.md"

sys.path.insert(0, str(SCRIPTS_DIR))
from metadata_check import check_metadata  # noqa: E402
from quality_check import evaluate_quality  # noqa: E402
from validate_skill import parse_frontmatter  # noqa: E402

POSITIVE_TRIGGERS = (
    "seo", "blog", "service page", "meta", "metadata", "faq", "rewrite",
    "linkedin", "instagram", "landing page", "press release", "keyword",
    "content", "audit", "optimize", "headline", "about us", "product description",
)


def check_activation_heuristic(prompt: str, skill_desc: str) -> bool:
    p = prompt.lower()
    d = skill_desc.lower()
    return any(tok in p and tok.split()[0] in d for tok in POSITIVE_TRIGGERS)


def run_eval(ci_mode: bool = False) -> int:
    cases = json.loads(CASES_PATH.read_text(encoding="utf-8"))
    skill_md = REPO_ROOT / "skills" / "advanced-seo-writer" / "SKILL.md"
    skill_desc = ""
    if skill_md.is_file():
        fm, _, _ = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        skill_desc = str(fm.get("description", ""))

    passed = 0
    failed = 0
    not_executed = 0
    details = []

    for c in cases:
        mode = c["execution_mode"]
        status = "not_executed"
        note = "Requires live LLM generation (baseline vs skill) — not fabricated."

        if mode == "deterministic_fixture_test":
            fpath = FIXTURES_DIR / c["fixture"]
            text = fpath.read_text(encoding="utf-8")
            res = evaluate_quality(
                text,
                primary_keyword=c.get("keyword"),
                ymyl_medical=bool(c.get("ymyl_medical", False)),
            )
            ok = (bool(res["ok"]) == bool(c["expect_ok"]))
            tells_count = len(res["content_audit"].get("structural_ai_tells", []))
            if "expect_min_structural_tells" in c:
                ok = ok and (tells_count >= int(c["expect_min_structural_tells"]))
            status = "passed" if ok else "failed"
            note = (
                f"actual_ok={res['ok']}, expected_ok={c['expect_ok']}, "
                f"structural_tells={tells_count}, blocking={res['blocking_failures']}"
            )

        elif mode == "deterministic_metadata_test":
            res = check_metadata(
                title=c.get("title"),
                description=c.get("description"),
                slug=c.get("slug"),
                linkedin_pr_title=c.get("linkedin_pr"),
            )
            ok = (bool(res["ok"]) == bool(c["expect_ok"]))
            status = "passed" if ok else "failed"
            note = f"actual_ok={res['ok']}, expected_ok={c['expect_ok']}, blocking={res['blocking']}"

        elif mode == "activation_keyword_check":
            if not skill_desc:
                status = "not_executed"
                note = "SKILL.md not present yet."
            else:
                predicted = check_activation_heuristic(c["prompt"], skill_desc)
                ok = (predicted == bool(c["activation_expected"]))
                status = "passed" if ok else "failed"
                note = f"predicted_activate={predicted}, expected={c['activation_expected']}"

        if status == "passed":
            passed += 1
        elif status == "failed":
            failed += 1
        else:
            not_executed += 1

        details.append({"id": c["id"], "category": c["category"], "mode": mode, "status": status, "note": note})

    lines = [
        "# Evaluation Report (`advanced-seo-writer`)",
        "",
        f"- Total evaluation cases: **{len(cases)}**",
        f"- Deterministic passed: **{passed}**",
        f"- Deterministic failed: **{failed}**",
        f"- Not executed (live LLM required — reported honestly): **{not_executed}**",
        "",
        "> Note: Live LLM baseline-vs-skill generation tests are not fabricated in offline runs. "
        "Run them in an agent harness against `tests/evaluation-cases.json` to score subjective editorial dimensions.",
        "",
        "| Case ID | Category | Mode | Status | Notes |",
        "| --- | --- | --- | --- | --- |",
    ]
    for d in details:
        lines.append(f"| `{d['id']}` | `{d['category']}` | `{d['mode']}` | **{d['status']}** | {d['note']} |")

    if not ci_mode:
        REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"Evaluation summary: total={len(cases)}, passed={passed}, failed={failed}, not_executed={not_executed}")
    return 0 if failed == 0 else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Run deterministic evaluation checks.")
    parser.add_argument("--ci", action="store_true", help="Do not write evaluation-report.md in CI mode.")
    args = parser.parse_args()
    return run_eval(ci_mode=args.ci)


if __name__ == "__main__":
    sys.exit(main())
