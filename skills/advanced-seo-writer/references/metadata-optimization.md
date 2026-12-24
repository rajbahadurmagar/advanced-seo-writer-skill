# Metadata Optimization

## 1. Scope & Purpose
Write accurate, compelling SEO titles (`<title>`), meta descriptions, and URL slugs — honoring Google's snippet controls and user-specified strict formats.

## 2. Actionable Rules (With Verification Status)
- **Character limits are advisory display guidelines, NOT Google ranking factors** (*Officially documented*):
  - Practical defaults: **SEO Title ~50–60 characters**, **Meta Description ~140–160 characters**.
  - Google dynamically truncates titles and snippets based on device/query pixel width and may rewrite titles or select body text when it better matches a query.
- **Keep every title and meta description unique and page-accurate** (*Officially documented*): Avoid boilerplate templates across dozens of pages and eliminate keyword stuffing.
- **Front-load core topic & payoff** (*Evidence-supported*): Place primary subject/value early so truncation on mobile does not hide the point.
- **Check snippet directives when debugging visibility** (*Officially documented*): Ensure important pages do not accidentally carry `noindex`, `nosnippet`, or overly tight `max-snippet` tags (which also block AI Overview citation eligibility).
- **Use clean, concise URL slugs** (*Evidence-supported*): Lowercase ASCII, digits, single hyphens, descriptive words only (e.g., `/fix-crawled-not-indexed`).
- **Strict custom formats:**
  - **Market research LinkedIn PR title** (when selected):
    `[Market Name] Forecast to Reach USD [Market Value] by [Forecast Year]` — **never** append growth drivers or extra descriptors.
  - **Metadata-only requests:** Return **only** the SEO title and meta description with no extra text or reports.

## 3. Step-by-Step Workflow
1. Identify page type, search intent, primary topic phrase, and any strict format rule.
2. Draft SEO title front-loading primary topic + value/location (aim ~50–60 chars when natural).
3. Draft 1–2 sentence meta description summarizing concrete reader payoff (aim ~140–160 chars when natural).
4. Draft clean hyphenated slug (if requested).
5. Run `scripts/metadata_check.py` (pass `--linkedin-pr` when validating market research PR titles).
6. If prompt requires metadata-only output, strip everything else before responding.

## 4. Original Example
- **Title (51 chars):** `How to Fix Crawled – Not Indexed Pages | SEO Guide`
- **Meta Description (154 chars):** `Pages stuck in Crawled – currently not indexed? Diagnose thin content, missing information gain, and intent mismatch with this practical content checklist.`
- **Slug:** `fix-crawled-not-indexed`
- **Strict Market Research LinkedIn PR Title:** `Industrial Heat Pumps Market Forecast to Reach USD 14.8 Billion by 2031`

## 5. Common Mistakes
- Telling clients that a 63-character title triggers a Google ranking penalty.
- Repeating the exact same phrase 3 times inside a meta description.
- Appending `"Driven by Rising Demand"` to a strict market research LinkedIn PR title.
- Leaving quote-heavy strings or placeholders (`[INSERT CITY]`) in metadata.

## 6. Source Provenance
- Primary sources: `IG-CAR-001`, custom project specification (Section 12)
- Official docs: [Google Title Links](https://developers.google.com/search/docs/appearance/title-link), [Google Snippets & Controls](https://developers.google.com/search/docs/appearance/snippet)

## 7. Validation Requirements
- Confirm `metadata_check.py` passes with zero blocking errors or placeholders.
- Confirm any strict format/length conflict is surfaced transparently rather than silently broken.
