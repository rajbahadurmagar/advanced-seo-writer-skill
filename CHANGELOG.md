# Changelog

All notable changes to `advanced-seo-writer-skill` follow [Semantic Versioning](https://semver.org/).

## [1.2.0] - 2026-12-25

### Added
- **GitHub Packages (npm) publication support:** Added root `package.json` scoped as `@rajbahadurmagar/advanced-seo-writer-skill` targeting `https://npm.pkg.github.com`.
- **Cross-platform Node.js CLI installer (`bin/cli.js`):** Zero-dependency `advanced-seo-writer` CLI supporting `install`, `uninstall`, `path`, `--target`, `--project-dir`, and `--dry-run` across Windows, macOS, and Linux.
- **Automated publishing workflow (`.github/workflows/publish-package.yml`):** Validates skill structure, runs unit tests, smoke-tests the CLI, and publishes to GitHub Packages on version tags (`v*`), published releases, or manual dispatch using `GITHUB_TOKEN` (`packages: write`).

## [1.1.0] - 2026-12-25

### Added
- **Input-Mode Diagnosis (`A / B / C`) & Voice Preservation** in `SKILL.md`, `references/human-first-writing.md`, and `references/content-writing.md` (fresh build vs voice-preserving edit vs minimal point edit with leave-it-alone check).
- **Structural AI-Tell Detection** in `references/human-first-writing.md`, `config/writing-rules.yaml`, `scripts/content_audit.py`, and `scripts/quality_check.py`: detects formulaic contrast reveals, 3+ negation lists, self-answered label questions, colon reveals, and em dashes in headings.
- **3-Question Line Gate & Declined-Claim Unlock Protocol** in `references/copywriting.md` (concrete mental picture, falsifiability, competitor swap test; explicit unlock evidence + 4 sneak-back failure modes).
- **Seven Sweeps Editing Loop** (Clarity, Voice & Tone, So What?, Prove It, Specificity, Emotional Resonance, Zero Risk) plus optional multi-perspective review in `references/quality-control.md`.
- **Strategic Planning Upgrades** in `references/content-strategy.md` and `references/social-media-writing.md`: one-sentence Information-Gain Gate, weighted topic prioritization rubric (40/30/20/10), 60/30/10 calendar split, and Create Once / Distribute Twice ORB funnel routing.
- Added `tests/fixtures/ai-tells-draft.md`, 2 new unit tests (`18/18` total), and 3 evaluation cases (`EVAL-056`–`EVAL-058`, `58` total).

*Attribution note: These 6 editorial and strategic concepts were independently re-expressed in original prose after comparative review against MIT-licensed patterns in `coreyhaines31/marketingskills` (`copywriting`, `copy-editing`, and `content-strategy`).*

## [1.0.0] - 2026-12-24

### Added
- Research database in `research/` synthesizing 58 Instagram Reels (`IG-VID-001`–`IG-VID-058`), 3 carousels (`IG-CAR-001`–`IG-CAR-003`, 19 slides), 5 single-image posts (`IG-IMG-001`–`IG-IMG-005`), public YouTube/Threads bio links, and independent verification against Google Search Central, Bing Webmaster Guidelines, and Schema.org.
- Honest coverage reporting documenting auth-walled LinkedIn profiles (`LI-PROF-001`, `LI-PROF-002`), 5 login-gated Instagram Story Highlights, and ~8 older non-video Instagram posts.
- Production-ready Agent Skill `skills/advanced-seo-writer/SKILL.md` following the open [Agent Skills specification](https://agentskills.io/).
- 24 modular reference files covering SEO fundamentals, keyword research, search intent, SERP analysis, content research/strategy/briefs/writing, human-first writing, headlines, storytelling, copywriting, on-page SEO, E-E-A-T, GEO/AEO, topical authority, internal linking, metadata, auditing, refreshes, social media writing, conversion optimization, fact-checking, and quality control.
- 26 reusable content templates, 8 specialized industry profiles (including YMYL Healthcare & Hospitals, Market Research, Tech/IT, Finance/Fintech, Pharma/Chemicals/Manufacturing/AEC, E-Commerce, Local Business, and Education/Real Estate/B2B), brand voice & English variant guides (`en-IN`, `en-GB`, `en-US`), before/after writing examples, and 5 operational checklists.
- 4 YAML configuration files under `config/`.
- 6 offline, Python 3.8+ stdlib-only scripts (`validate_skill.py`, `metadata_check.py`, `readability_check.py`, `content_audit.py`, `quality_check.py`, `incremental_update.py`).
- Cross-platform installers and uninstallers (`installers/install.ps1`, `uninstall.ps1`, `install.sh`, `uninstall.sh`).
- Unit test suite (`tests/test_skill.py`, `tests/test_metadata.py`, `tests/test_quality.py`), realistic fixtures, 55 evaluation cases (`tests/evaluation-cases.json`), evaluation runner, and GitHub Actions workflows (`.github/workflows/validate.yml`, `tests.yml`).
- Governance docs (`AGENTS.md`, `CONTRIBUTING.md`, `SECURITY.md`, `LICENSE`).
