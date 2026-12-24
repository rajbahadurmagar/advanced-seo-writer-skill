# Contributing to `advanced-seo-writer-skill`

Thank you for helping keep this SEO content writer skill accurate, evidence-based, and modular.

## Core Principles
1. **Original wording only:** Never commit raw transcripts, verbatim social media captions, downloaded video/image binaries, or copyrighted third-party material.
2. **Evidence over hype:** Classify every new SEO recommendation using the provenance taxonomy (`Officially documented`, `Evidence-supported`, `Practitioner recommendation`, `Experimental`, `Subjective writing preference`, `Outdated`, `Contradicted`, `Unverified`).
3. **Never fabricate metrics:** Do not invent ranking factors, search volumes, keyword difficulty scores, testimonials, or test results.
4. **Progressive disclosure:** Keep `skills/advanced-seo-writer/SKILL.md` concise and operational. Put deep rules, workflows, and examples in `skills/advanced-seo-writer/references/` or `assets/`.
5. **Cross-platform & stdlib-only scripts:** Python utilities must run on Python 3.8+ across Windows, Linux, and macOS using only the standard library and explicit `encoding="utf-8"`.

## Workflow for Changes
1. Add or update research entries in `research/source-inventory.jsonl` and `research/knowledge-base.jsonl` using the incremental update script (`skills/advanced-seo-writer/scripts/incremental_update.py`).
2. Update the relevant reference module(s), templates, or configs with source IDs and verification URLs.
3. Run validation and unit tests locally:
   - `python skills/advanced-seo-writer/scripts/validate_skill.py --skill-dir skills/advanced-seo-writer --repo-root .`
   - `python -m unittest discover -s tests -v`
   - `python tests/evaluation-runner.py`
4. Open a pull request describing what changed, which sources were verified, and any conflicts or deprecations resolved.
5. Bump version numbers using Semantic Versioning (`MAJOR.MINOR.PATCH`) and record updates in `CHANGELOG.md`.
