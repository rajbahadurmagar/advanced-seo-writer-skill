# Content Refresh

## 1. Scope & Purpose
Systematically update existing content to restore accuracy, deepen information gain, re-align with current search intent, and reclaim declining organic visibility — without breaking what already works.

## 2. Actionable Rules (With Verification Status)
- **Refreshing strong existing pages beats churning out generic new posts** (*Evidence-supported*, `IG-VID-045`): Updating an established URL preserves existing links/history while showing users and search engines the page is actively maintained.
- **Do not rewrite blindly** (*Evidence-supported*, `IG-VID-051`): Keep intact the intent hooks, structural clarity, and sections that already earn rankings or conversions.
- **Cut outdated tactics and redundant fluff** (*Evidence-supported*, `IG-VID-024`): Remove deprecated SEO claims (e.g., promising FAQ SERP rich results after May 2026), dead links, old screenshots, and unnecessary `"What is X?"` intros.
- **Add concrete information gain** (*Evidence-supported*, `IG-VID-045`, `IG-VID-028`): Introduce fresh verified stats, real client/SME perspective, clearer examples, updated comparison tables, or missing subtopic answers.
- **Update `dateModified` only after substantive editorial updates** (*Officially documented / best practice*): Never spoof freshness by changing dates without real improvements.

## 3. Step-by-Step Workflow
1. Confirm *why* the page needs a refresh (outdated data, decaying traffic, intent shift, low conversions, *Crawled – not indexed*, or deprecated recommendations).
2. Check live SERP format (if available) and compare gaps against current top results.
3. Preserve working URL slug (redirect 301 only if change is unavoidable), working H2 anchors, and high-converting CTAs.
4. Execute surgical edits: remove obsolete claims → verify every stat/date → add fresh SME/proof value → refine headings & internal links.
5. Refresh SEO title and meta description if outdated or misaligned.
6. Run `scripts/quality_check.py` and re-check against `assets/checklists/content-refresh-checklist.md`.

## 4. Original Example
- **Outdated line in a 2023 SEO blog:** "Add FAQPage schema to every blog post to guarantee accordion dropdowns below your Google blue link."
- **Refreshed 2026 line:** "Keep concise, genuinely helpful FAQs on page to answer buyer objections and clarify direct answers for users and AI search tools — but do not expect FAQ SERP dropdowns, which Google deprecated globally in May 2026."

## 5. Common Mistakes
- Deleting older ranking pages simply to publish a thinner rewrite on a new URL (`IG-VID-045`).
- Changing only the publication year (`2024 → 2026`) with zero factual or value updates.
- Stripping intent-aligned headings and replacing them with clever vague poetry (`IG-VID-051`).

## 6. Source Provenance
- Primary sources: `IG-VID-024`, `IG-VID-028`, `IG-VID-045`, `IG-VID-051`
- Official docs: [Google Creating Helpful Content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)

## 7. Validation Requirements
- Confirm refreshed copy removes deprecated/outdated claims and updates dates only when substantive content changed.
- Confirm original URL equity and working conversion sections are preserved.
