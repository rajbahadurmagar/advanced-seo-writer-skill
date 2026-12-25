# Quality Control & 100-Point Rubric

## 1. Scope & Purpose
Provide the final deterministic + editorial verification gate ensuring every deliverable is accurate, intent-matched, human-first, compliant with user constraints, and publication-ready.

## 2. Internal 100-Point Editorial Rubric
> **Disclaimer:** This is an **internal editorial evaluation score**, **NOT** an official Google quality score or ranking prediction. Default revision target: **90 / 100**.

| Category | Max Pts | Check Type | Key Evaluation Standard |
| --- | ---: | --- | --- |
| Search intent satisfaction | 15 | Editorial | Format, depth, tone, and opening directly fulfill query intent |
| Factual accuracy & source credibility | 15 | Hybrid | Verified stats/dates/quotes; primary authoritative citations; exact supplied values preserved |
| Content usefulness & completeness | 15 | Editorial | Solves the reader's real problem with actionable depth (zero padding) |
| On-page SEO | 10 | Hybrid (5 det / 5 ed) | Natural keyword/entity placement, no stuffing/literal `"near me"`, descriptive H2/H3 |
| Natural writing & readability | 10 | Hybrid (5 det / 5 ed) | Varied rhythm, clean grammar, minimal cliché hits, scannable paragraphs |
| Originality & unique value | 10 | Editorial | Clear information gain, concrete examples, non-cloned outline |
| Content structure | 5 | Deterministic | Single H1, zero skipped heading levels, zero duplicate headings, balanced paragraphs |
| E-E-A-T considerations | 5 | Editorial | Honest proof/authorship, YMYL caution, no fabricated experience |
| Audience & brand alignment | 5 | Editorial | Exact English variant, tone fit, brand replacement rules honored |
| Conversion relevance | 5 | Editorial | Funnel-matched CTA, trust signals near friction, single clear action |
| Metadata & technical recommendations | 5 | Deterministic | Advisory title/meta lengths, clean slug, accurate schema notes, no stray blockers |

## 3. Hard Blocking Gates (Fail Regardless of Score)
Even a draft scoring 95/100 **cannot** be approved if ANY of the following occurs:
1. **Factual errors** or altered supplied statistics, CAGR, forecast years, dates, quotes, or business names.
2. **Fabricated sources**, citations, URLs, case studies, testimonials, credentials, search volumes, KD scores, or first-hand experience.
3. **Unsupported medical guarantees** or misleading YMYL claims (e.g., `"100% cure"`, `"zero side effects"`, `"risk-free returns"`).
4. **Explicit instruction violations** (e.g., extra commentary on metadata-only prompts, appended drivers on strict market research LinkedIn PR titles, broken brand replacement rules).
5. **Unresolved placeholders** (`[INSERT]`, `[TBD]`, `[TODO]`, `lorem ipsum`, `{{var}}`).

## 4. The Seven Sweeps Editing Loop & Revision Rules
For full drafts and major refreshes (Modes A and B — **skip** full sweeps on narrow Mode C point edits), run seven focused sequential passes:
1. **Clarity:** Unambiguous sentences, clean pronoun references, one main idea per section.
2. **Voice & Tone:** Consistent register and preserved author vocabulary across every heading and paragraph.
3. **So What?:** Every feature or fact bridges to a concrete reader/buyer outcome.
4. **Prove It:** Unsupported claims are backed with real proof, softened accurately, or flagged via the Declined-Claim Unlock Protocol.
5. **Specificity:** Vague verbs/adjectives (`"improve"`, `"robust"`, `"seamless"`) are replaced with real mechanisms, steps, or verified figures.
6. **Emotional Resonance:** Relatable friction or stakes are framed authentically without hype or fear-mongering.
7. **Zero Risk:** Clear next steps, answered objections, and trust signals sit directly beside CTAs.

*Optional high-stakes pass:* For launch pages, pricing pages, and major commercial assets, mentally review the draft from 3–4 lenses (skeptical buyer, conversion editor, SEO strategist, domain reviewer) before finalizing.

*Draft-stage vs final-delivery gap markers:* During internal drafting, missing evidence may be noted as `[NEED: exact proof source]` for the owner to supply. **In final publication-ready output, unresolved `[NEED: ...]`, `[INSERT]`, or `[TBD]` markers remain blocked** — remove or present gaps cleanly in a separate hand-off note only when requested.

### Scoring Revision Loop
1. Run deterministic checks (`scripts/quality_check.py`) on saved drafts.
2. Evaluate all remaining editorial dimensions honestly against the rubric.
3. If any blocking gate fails OR total score < **90/100**, identify the weakest categories, apply targeted revisions, and re-check.
4. Deliver clean publication-ready output **without** printing internal scoring commentary unless the user asked for an audit/report.

## 5. Source Provenance
- Primary sources: Project Specification Sections 12–13, `IG-VID-002`, `IG-VID-007`, `IG-VID-057`, `IG-IMG-001`
- Config: `../../config/quality-thresholds.yaml`

## 6. Validation Requirements
- Confirm `scripts/quality_check.py` clearly separates measured deterministic subscores from pending editorial review items.
- Confirm every hard blocking gate triggers exit code `1` when violated.
