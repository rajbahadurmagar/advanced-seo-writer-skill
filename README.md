# Advanced SEO Content Writer Skill (`advanced-seo-writer-skill`)

A modular, research-backed, human-first **Agent Skill** for SEO content writing, optimization, auditing, and conversion copywriting — built on the open [Agent Skills specification](https://agentskills.io/).

> **Attribution & Non-Endorsement Notice:** Educational concepts were studied and independently synthesized in original prose from publicly accessible and user-provided sources, including Rimmi Jain (`@rj_angrywriter`), cross-checked against official documentation (Google Search Central, Bing Webmaster Guidelines, Schema.org). No raw transcripts, full captions, or video binaries are stored in this repository. Rimmi Jain did not author, approve, sponsor, or endorse this project.

## Highlights
- **Progressive Disclosure Architecture:** Concise `SKILL.md` routing to 24 deep reference modules, 26 reusable templates, 8 extensible industry profiles, brand voice/variant guides (`en-IN`, `en-GB`, `en-US`), checklists, and original before/after examples.
- **Evidence-Based SEO:** Separates officially documented search requirements (e.g., Google Search Central May 2026 global deprecation of FAQ rich results, AI Overviews indexing prerequisites, scaled content abuse spam policy) from practitioner recommendations and experimental GEO/AEO hypotheses.
- **Human-First, Non-Fabrication Guardrails:** Hard blocking gates reject factual errors, altered supplied metrics, fabricated sources/credentials/experience, unsupported medical guarantees, and unresolved placeholders.
- **Offline Automation Scripts (Python 3.8+ stdlib only):** Zero network transmission; cross-platform across Windows, Linux, and macOS (including structural AI-tell sentence-shape checks).
- **Multi-Agent Installers:** Supports Antigravity, Claude Code, OpenAI Codex, Cursor, GitHub Copilot, and universal `.agents/skills/` installations with timestamped backups and automatic validation.

## Repository Layout
```text
advanced-seo-writer-skill/
├── README.md, AGENTS.md, CHANGELOG.md, LICENSE, CONTRIBUTING.md, SECURITY.md
├── skills/advanced-seo-writer/
│   ├── SKILL.md
│   ├── references/        # 24 modular SEO & writing guides
│   ├── assets/            # 26 templates, 8 industry profiles, voice, examples, checklists
│   └── scripts/           # 6 offline Python validation & audit scripts
├── research/              # Source inventory, knowledge base, analyses, coverage report
├── config/                # Default settings, writing rules, industry registry, rubric weights
├── tests/                 # Fixtures, unittest suite, 58 eval cases, eval runner
├── installers/            # install/uninstall scripts for PowerShell & Bash
└── .github/workflows/     # Automated validation & cross-OS test workflows
```

## Installation

### Windows (PowerShell)
```powershell
# Auto-detect and install across all compatible installed agents
powershell -ExecutionPolicy Bypass -File installers/install.ps1

# Install for a specific agent or workspace
powershell -ExecutionPolicy Bypass -File installers/install.ps1 -Target claude
powershell -ExecutionPolicy Bypass -File installers/install.ps1 -ProjectDir "C:\path\to\project"

# Clean uninstall (with timestamped backup)
powershell -ExecutionPolicy Bypass -File installers/uninstall.ps1 -Target all
```

### Linux / macOS (Bash)
```bash
chmod +x installers/install.sh installers/uninstall.sh
./installers/install.sh --target all
./installers/install.sh --project-dir /path/to/project
./installers/uninstall.sh --target all
```

### Supported Skill Directories
| Agent | Global Skill Directory | Project Directory |
| --- | --- | --- |
| Antigravity | `~/.gemini/config/skills/` & `~/.gemini/antigravity/skills/` | `.agents/skills/` |
| Universal / Codex / Copilot / Cursor | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| OpenAI Codex | `~/.codex/skills/` | `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |
| GitHub Copilot | `~/.copilot/skills/` | `.github/skills/` |

## Scripts & Validation
```bash
# Validate skill structure, frontmatter, links, and research DB provenance
python skills/advanced-seo-writer/scripts/validate_skill.py --skill-dir skills/advanced-seo-writer --repo-root .

# Check SEO title, meta description, slug, or strict market research LinkedIn PR format
python skills/advanced-seo-writer/scripts/metadata_check.py --title "..." --description "..." --slug "..."
python skills/advanced-seo-writer/scripts/metadata_check.py --linkedin-pr "Industrial Heat Pumps Market Forecast to Reach USD 14.8 Billion by 2031"

# Audit draft headings, clichés, structural AI-tells, repeated phrases, keywords, placeholders, and links
python skills/advanced-seo-writer/scripts/content_audit.py draft.md --keyword "target keyword"

# Estimate readability and sentence-length variation
python skills/advanced-seo-writer/scripts/readability_check.py draft.md

# Combined deterministic score + blocking gate check + pending editorial rubric
python skills/advanced-seo-writer/scripts/quality_check.py draft.md --ymyl-medical

# Incremental research diff for maintenance updates
python skills/advanced-seo-writer/scripts/incremental_update.py --existing research/source-inventory.jsonl --candidate new_sources.jsonl
```

## Running Tests & Evaluations
```bash
python -m unittest discover -s tests -v
python tests/evaluation-runner.py
```

## Research Coverage Transparency
See [research/coverage-report.md](research/coverage-report.md) and [research/inaccessible-sources.md](research/inaccessible-sources.md) for exact counts and transparent disclosures regarding auth-walled LinkedIn profiles, login-gated Instagram Story Highlights, and older non-video Instagram posts beyond the logged-out grid limit.

## License
Original code, configuration, templates, and documentation are licensed under the [MIT License](LICENSE). Third-party educational concepts remain the intellectual property of their respective creators and platforms.
