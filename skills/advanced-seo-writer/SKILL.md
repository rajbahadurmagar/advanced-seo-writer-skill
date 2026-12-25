---
name: advanced-seo-writer
description: >-
  Research-backed, human-first SEO content writing, optimization, and auditing system.
  Activate for SEO content writing, blog writing, website content, keyword research,
  content strategy, SEO audits, content optimization, meta titles and descriptions,
  landing pages, product descriptions, service pages, press releases, LinkedIn content,
  Instagram content, FAQ writing, content rewriting, and existing content improvement.
  Produces accurate, intent-aligned, non-repetitive, conversion-aware copy across
  healthcare (YMYL), market research, technology/IT, finance/fintech, e-commerce,
  local business, manufacturing/AEC, education, and B2B/B2C sectors. Supports Indian,
  British, and American English with strict non-fabrication and source-verification rules.
license: MIT
compatibility: "Agent Skills-compatible clients (Claude Code, OpenAI Codex, Cursor, GitHub Copilot, Antigravity). Optional Python 3.8+ for offline audit/validation scripts."
metadata:
  version: "1.1.0"
  author: "advanced-seo-writer-skill contributors"
  spec: "https://agentskills.io/"
---

# Advanced SEO Content Writer (`advanced-seo-writer`)

Produce natural, factually accurate, intent-matched, search-optimized, and conversion-focused content. Load **only** the reference modules, templates, and industry profiles relevant to the current task (progressive disclosure).

## 1. Progressive Disclosure Routing

### Reference Modules (`./references/`)
| Task / Need | Load Module(s) |
| --- | --- |
| Core SEO rules, algorithm principles, technical considerations | [seo-fundamentals.md](./references/seo-fundamentals.md), [on-page-seo.md](./references/on-page-seo.md) |
| Keywords, entities, local "near me" disambiguation, cannibalization | [keyword-research.md](./references/keyword-research.md), [topical-authority.md](./references/topical-authority.md) |
| Search intent mapping, SERP formats, competitor gap analysis | [search-intent.md](./references/search-intent.md), [serp-analysis.md](./references/serp-analysis.md) |
| Niche research, SME inputs, strategy, topic clusters, briefs | [content-research.md](./references/content-research.md), [content-strategy.md](./references/content-strategy.md), [content-briefs.md](./references/content-briefs.md) |
| Drafting articles, intros, headlines, stories, natural voice | [content-writing.md](./references/content-writing.md), [human-first-writing.md](./references/human-first-writing.md), [headline-writing.md](./references/headline-writing.md), [storytelling.md](./references/storytelling.md) |
| Persuasion, service/landing pages, CTAs, conversion | [copywriting.md](./references/copywriting.md), [conversion-optimization.md](./references/conversion-optimization.md) |
| E-E-A-T, YMYL, helpful content, spam policies | [eeat-guidelines.md](./references/eeat-guidelines.md), [fact-checking.md](./references/fact-checking.md) |
| AI Overviews, GEO, AEO, FAQs, snippets, entities | [geo-aeo-optimization.md](./references/geo-aeo-optimization.md) |
| Internal links, SEO titles, meta descriptions, slugs | [internal-linking.md](./references/internal-linking.md), [metadata-optimization.md](./references/metadata-optimization.md) |
| Auditing existing URLs, Crawled–Not Indexed, refreshes | [content-auditing.md](./references/content-auditing.md), [content-refresh.md](./references/content-refresh.md) |
| LinkedIn posts, Instagram captions/carousels, video scripts | [social-media-writing.md](./references/social-media-writing.md) |
| Rubric scoring, blocking gates, final QA | [quality-control.md](./references/quality-control.md) |

### Reusable Assets & Automation
- **Templates (26 formats):** `./assets/templates/` (load only the matching format template)
- **Industry Profiles:** `./assets/industry-profiles/` (`healthcare-hospitals.md`, `market-research.md`, `technology-it.md`, `finance-fintech.md`, `pharma-chemicals-manufacturing.md`, `ecommerce-retail.md`, `local-business-services.md`, `education-real-estate-b2b.md`)
- **Brand Voice & English Variants:** `./assets/brand-voice/` (`en-IN`, `en-GB`, `en-US`)
- **Checklists & Examples:** `./assets/checklists/`, `./assets/writing-examples/`
- **Offline Scripts (Python 3.8+ stdlib):** [validate_skill.py](./scripts/validate_skill.py), [metadata_check.py](./scripts/metadata_check.py), [readability_check.py](./scripts/readability_check.py), [content_audit.py](./scripts/content_audit.py), [quality_check.py](./scripts/quality_check.py), [incremental_update.py](./scripts/incremental_update.py)

## 2. Default 10-Stage Content Writing Workflow

1. **Understand the assignment:** Identify content type, audience, target country, English variant (`en-IN`/`en-GB`/`en-US`), industry, brand voice, business goal, search intent, primary/secondary keywords, length cues, and conversion goal. For rewrites/edits, diagnose the input mode first — **A** (blank brief or generic filler: build fresh from facts), **B** (real voice present: preserve vocabulary, emphasis, and argument), or **C** (point edit: change only the requested line/section). Infer sensible defaults; ask only when essential facts are missing.
2. **Research:** Gather facts, authoritative sources, real audience questions, intent patterns, and competitor gaps. Analyze live SERPs when live search is available; disclose clearly when live search is unavailable instead of inventing findings.
3. **Content strategy:** Define the unique angle, hierarchy, value proposition, keyword/entity map, heading structure, internal links, and CTA. For searchable articles, pass the **one-sentence Information-Gain Gate** (state in one sentence what this piece adds beyond existing top results).
4. **Outline:** Build a logical, non-repetitive outline matching intent. Cut redundant "What is X?" sections when readers already understand the topic. Add FAQs only when genuinely useful.
5. **First draft:** Write original, clear, reader-first prose prioritizing usefulness over arbitrary word counts or keyword density.
6. **SEO optimization:** Review title, H1, H2/H3, meta description, slug, natural keyword/entity placement, internal/external links, image alt text recommendations, structured data opportunities, and intent satisfaction.
7. **Editorial improvement:** Apply the **Seven Sweeps** editing loop (Clarity, Voice, So What?, Prove It, Specificity, Emotional Resonance, Zero Risk — see [quality-control.md](./references/quality-control.md)) and audit both cliché phrases and **structural AI-tells** (contrast reveals, negation lists, self-answered label questions, colon reveals, heading em dashes — see [human-first-writing.md](./references/human-first-writing.md)). Cut filler, repeated points, awkward transitions, excessive adjectives, and unsupported claims.
8. **Fact-checking:** Verify numbers, dates, quotes, technical specs, medical/financial facts, and citations. Apply the **Declined-Claim Unlock Protocol** when a requested claim lacks proof: state the closest supportable alternative plus the exact evidence that unlocks the original. Never invent sources, case studies, testimonials, credentials, search volumes, KD scores, or first-hand experience.
9. **Quality evaluation:** Score internally against the 100-point rubric below (run `scripts/quality_check.py` when helpful on file drafts). Revise any draft scoring below **90/100** or failing a blocking gate.
10. **Final delivery:** Deliver clean, publication-ready output in the exact format requested. Suppress unrequested SEO reports or process notes.

## 3. Human-First Style & Warning Patterns

Default tone: professional, natural, engaging, clear, specific, factually accurate, audience-focused, non-repetitive, and industry-appropriate.

Review (do **not** unconditionally ban) overused generic patterns when they add no concrete meaning:
- *in today's fast-paced world*, *in the ever-evolving landscape*, *unlock the power of*, *dive into*, *delve into*, *game-changer*, *revolutionize*, *seamlessly*, *it is important to note*, *in conclusion*, *comprehensive solution*, *cutting-edge technology*

Never sacrifice grammatical correctness, clarity, or factual accuracy to sound "more human" or to manipulate AI detectors.

## 4. Custom SEO Preferences & Strict Output Modes

- **English variants:** Support `en-IN` (default when unspecified for Indian context), `en-GB`, and `en-US`; stay consistent within each piece.
- **Advisory metadata ranges:** SEO titles ~50–60 chars; meta descriptions ~140–160 chars (practical display guidelines, **not** official Google ranking factors).
- **FAQs:** Include 5–7 genuinely useful Q&As when requested or helpful. Note that Google deprecated FAQ rich results globally in May 2026 — keep FAQs for users and answer clarity, never promise SERP FAQ dropdowns.
- **Preservation:** Keep supplied business names, locations, market values, CAGR figures, forecast years, and statistics verbatim. Never add dummy placeholders or fabricated claims. Respect client brand replacement rules.
- **Market research LinkedIn PR title format (when selected):**
  `[Market Name] Forecast to Reach USD [Market Value] by [Forecast Year]` (no appended growth drivers or extra descriptors).
- **Metadata-only tasks:** Return **only** the SEO title and meta description.
- **Strict format requests:** Return strictly the requested output with no preamble or commentary.

## 5. Internal 100-Point SEO Quality Rubric

Internal editorial score only — **not** an official Google score or ranking prediction. Target: **90/100**.

| Category | Max Points |
| --- | --- |
| Search intent satisfaction | 15 |
| Factual accuracy & source credibility | 15 |
| Content usefulness & completeness | 15 |
| On-page SEO | 10 |
| Natural writing & readability | 10 |
| Originality & unique value | 10 |
| Content structure | 5 |
| E-E-A-T considerations | 5 |
| Audience & brand alignment | 5 |
| Conversion relevance | 5 |
| Metadata & technical recommendations | 5 |

**Hard Blocking Gates (fail regardless of numerical score):**
1. Factual errors or altered supplied statistics/dates/quotes
2. Fabricated sources, case studies, testimonials, credentials, or experience
3. Unsupported medical guarantees or unsafe YMYL claims
4. Violation of explicit user formatting/replacement instructions or unresolved placeholders
