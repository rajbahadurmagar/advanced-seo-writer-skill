# Verified SEO & Content Writing Principles

Last verified: 2026-12-24

This summary separates **officially documented search engine requirements** from **evidence-supported industry practices**, **practitioner recommendations**, and **experimental GEO/AEO hypotheses**. Structured machine-readable records live in [knowledge-base.jsonl](./knowledge-base.jsonl).

## 1. Officially Documented Requirements
- **People-first, helpful content:** Google rewards useful, reliable content created for readers regardless of production method ([Google Search Central](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)).
- **AI-generated content vs scaled content abuse:** Using AI assistance is **not** banned, provided human oversight ensures accuracy and usefulness; mass-generating low-value pages to manipulate rankings violates spam policies ([Google GenAI Guidance](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content), [Google Spam Policies](https://developers.google.com/search/docs/essentials/spam-policies)).
- **Indexing & snippet eligibility for AI Overviews:** Pages **must** be indexed and snippet-eligible to appear as supporting links in AI Overviews/AI Mode. No special "AI schema" exists ([Google AI Features](https://developers.google.com/search/docs/appearance/ai-features)).
- **FAQ rich results global deprecation:** Restricted to authoritative gov/health sites in August 2023; **completely deprecated globally in May 2026** (search appearance filters, reports, Rich Results Test validation, and API support removed June–August 2026). On-page FAQs remain useful for readers and answer clarity, not SERP dropdowns.
- **Title links & meta description lengths:** No strict Google character limits exist; lengths are truncated dynamically by device/width. Practical editorial targets (~50–60 chars title, ~140–160 chars meta) remain helpful display guidelines ([Title Links](https://developers.google.com/search/docs/appearance/title-link), [Snippets](https://developers.google.com/search/docs/appearance/snippet)).
- **Local rankings:** Google Business Profile rankings rely on **Relevance, Distance, and Prominence** — not literal `"near me"` repetition ([GBP Help](https://support.google.com/business/answer/7091)).
- **Anti-spam rules:** Keyword stuffing, doorway pages, and fake reviews/claims violate search policies.
- **Bing Webmaster Guidelines:** Emphasizes editorial oversight for AI-assisted content, trustworthy entity clarity, Schema.org accuracy, and structured formatting (headings, tables, FAQs) to aid AI extraction ([Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a)).

## 2. Evidence-Supported Practices
- Match page format to the 4-type intent framework (informational, commercial, transactional, navigational).
- Use secondary keywords and entities to disambiguate colliding locations/concepts (`IG-VID-011`, `IG-CAR-002`).
- Fix *Crawled – currently not indexed* from the content side via depth, information gain, intent alignment, and consolidation (`IG-VID-028`, `IG-VID-030`).
- Refresh authoritative existing URLs instead of churning thin duplicates (`IG-VID-045`).
- Add genuine **Information Gain** (SME insights, refreshed evidence, real proof/case outcomes) rather than summarizing consensus (`IG-VID-004`, `IG-VID-015`, `IG-VID-045`).
- Enforce strict YMYL accuracy, primary citations, and zero guaranteed outcomes for healthcare and finance.

## 3. Practitioner Recommendations (Source-Derived)
- Skip redundant `"What is X?"` intros when readers already know the concept (`IG-VID-006`, `IG-VID-024`).
- Lead B2B copy with operational outcomes (*"how it helps"*), not service dictionary definitions (`IG-VID-006`).
- Research unfamiliar niches via SMEs + YouTube + LinkedIn + Reddit/communities (`IG-VID-025`).
- Separate content writing (discovery/trust) from copywriting (conversion/action) (`IG-VID-029`).
- Audit high-traffic/zero-lead pages in three steps: intent → CTA → form/thank-you flow (`IG-VID-043`).
- Align scope, brief, and single approver before writing starts (`IG-VID-050`).
- Match hyperlocal discovery channel (GBP + clean landing page) before building bloated multi-page sites (`IG-VID-054`).

## 4. Experimental Hypotheses (Never Present as Guaranteed Ranking Factors)
- Multi-ecosystem brand corroboration (YouTube, Reddit, forums, research papers, official sites) improving LLM citation likelihood (`IG-IMG-002`).
- Exact word-count targets for FAQ answers (3–4 lines) or PAA H2 blocks (100–150 words) — useful readability rules, **not** guaranteed citation triggers (`IG-VID-010`, `IG-VID-021`, `IG-VID-026`).
- Replacing pronouns (`we`/`our`) with brand names in FAQ answers to reinforce entity clarity — helpful selectively, harmful if stuffed (`IG-VID-016`).

## 5. Verification Dates
All official policy checks were performed on **2026-12-24**. Re-verify volatile SERP feature docs (especially AI Overviews and structured data) during future incremental updates.
