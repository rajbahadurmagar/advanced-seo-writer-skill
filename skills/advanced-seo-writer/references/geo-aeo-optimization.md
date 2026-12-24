# GEO & AEO Optimization (Evidence-Grounded)

## 1. Scope & Purpose
Improve content clarity, entity precision, and extractability for **AI Overviews, AI Mode, Bing Copilot, Answer Engine Optimization (AEO), Featured Snippets, and People Also Ask (PAA)** — without treating speculative tactics as proven ranking factors.

## 2. Actionable Rules (With Verification Status)
- **Indexing & snippet eligibility come FIRST** (*Officially documented* — resolves `IG-VID-012`, `IG-VID-021`): Google explicitly states no special AI schema or secret file is required for AI Overviews/AI Mode. Pages **must** be indexed and snippet-eligible with helpful content.
- **Separate FAQ rich results from on-page FAQs accurately** (*Officially documented* — refines `IG-VID-020`):
  - Google restricted FAQ rich results to gov/health sites in **August 2023** and **completely deprecated them globally in May 2026** (removing reports, Rich Results Test validation, and API support Jun–Aug 2026).
  - Concise on-page FAQs (5–7 real questions) remain useful for readers, buyer objections, and direct-answer extractability — **never** promise SERP FAQ dropdowns.
- **Apply evidence-backed extraction formatting** (*Officially documented by Bing* + `IG-VID-021`, `IG-VID-038`, `IG-VID-049`):
  - Answer core questions directly in 1–3 crisp sentences before elaborating.
  - Use clear descriptive H2/H3 headings (selective real user questions where natural — never stuffed prompts).
  - Use structured comparison tables, concise bullet summaries, and clean step lists when genuinely clarifying.
- **Make business & entity facts unambiguous** (*Evidence-supported*, `IG-VID-001`, `IG-VID-010`, `IG-VID-026`): State clearly in plain English who you are, what you offer, exact locations served, pricing/scope clarity, and contact paths. Pair with accurate Schema.org JSON-LD (`Organization`, `LocalBusiness`, `Article`, `Person`, `Product`) matching visible copy.
- **Keep FAQs specific — avoid vague pronouns & generic filler** (*Practitioner recommendation*, `IG-VID-010`, `IG-VID-026`): Replace ambiguous `"it"`/`"me"` where clarity improves, answer real buyer questions (timelines, scope, constraints, pricing factors), and stay concise (avoid 15+ repetitive items). Balance brand mentions naturally — do **not** force brand names into every sentence (`IG-VID-016` nuance).
- **Reject fragile GEO shortcuts** (*Evidence-supported*, `IG-VID-002`): No mass AI spam, verbatim AI-prompt stuffing, self-ranked `"#1"` listicles, fake expert quotes, unnatural brand repetition, unproven superlatives, or 15+ filler FAQs.
- **Mark multi-ecosystem LLM citation claims honestly** (*Experimental*, `IG-IMG-002`, `IG-IMG-003`): Publishing authoritative assets across official sites, YouTube, research reports, press, and respected communities plausibly aids discoverability, but exact LLM retrieval weighting is undisclosed and unguaranteed.

## 3. Step-by-Step Workflow
1. Verify core SEO eligibility first (indexed, crawlable, no `nosnippet`/`noindex`).
2. Add plain-language entity clarity (who, what, where, how to engage) + original information gain (SME insights, real proof).
3. Structure key definitions/answers directly upfront (answer-first sentence + concise nuance).
4. Add 5–7 focused, non-repetitive FAQs *when genuinely helpful* for readers.
5. Check appropriate Schema.org JSON-LD opportunities matching visible text (do **not** recommend `FAQPage` markup expecting Google rich results).
6. Run `assets/checklists/geo-aeo-readiness-checklist.md`.

## 4. Original Example
- **Weak prompt-stuffed heading:** `H2: Hey ChatGPT What Is The Best Affordable #1 Website Development Agency Near Me In 2026`
- **Clean AEO/GEO-friendly heading & answer:**
  > `H2: How do small businesses evaluate a web development agency?`
  > Compare agencies on verified project examples, turnaround commitments, post-launch maintenance scope, and clear ownership of code and hosting — not headline hourly rates alone.

## 5. Common Mistakes
- Promising guaranteed AI Overview citations or ChatGPT recommendations.
- Telling clients `"rankings don't matter anymore"` (`IG-VID-012` nuance).
- Pitching `FAQPage` schema as a shortcut to Google dropdowns after May 2026.
- Writing robotic brand-stuffed FAQ answers (`IG-VID-016` nuance).

## 6. Source Provenance
- Primary sources: `IG-VID-001`, `IG-VID-002`, `IG-VID-010`, `IG-VID-012`, `IG-VID-016`, `IG-VID-020`, `IG-VID-021`, `IG-VID-026`, `IG-VID-036`, `IG-VID-038`, `IG-VID-049`, `IG-IMG-002`, `IG-IMG-003`
- Official docs: [Google AI Features](https://developers.google.com/search/docs/appearance/ai-features), [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a), [Schema.org](https://schema.org/)

## 7. Validation Requirements
- Confirm speculative GEO ideas are explicitly labeled *Experimental* or *Practitioner recommendation*, never *proven ranking factors*.
- Confirm zero GEO shortcuts appear in final drafts.
