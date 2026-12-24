# Internal Linking

## 1. Scope & Purpose
Connect pages thoughtfully so readers discover helpful next steps while search crawlers map site hierarchy, topical relationships, and priority URLs.

## 2. Actionable Rules (With Verification Status)
- **Link to help the reader complete the next logical task** (*Officially documented*): Place contextual links where a question naturally arises — not dumped randomly in footers.
- **Use descriptive, natural anchor text** (*Officially documented*): Tell readers and crawlers what the destination page covers (avoid bare `"click here"` or `"read more"`, and avoid robotic exact-match stuffing on every link).
- **Eliminate orphan pages** (*Officially documented*): Ensure every important guide, service page, and refreshed URL receives contextual links from relevant indexed pages.
- **Support pillar ↔ cluster architecture** (*Evidence-supported*): Clusters link up to their pillar; pillars link down to every cluster; high-authority informational posts link gently toward relevant commercial pages.
- **Prioritize quality over link count** (*Evidence-supported*): A few genuinely relevant contextual links beat stuffing 25 forced links into a 700-word article.
- **Verify targets exist** (*Operational rule*): Never invent fake URLs or broken slugs; use real supplied URLs or mark proposed slugs clearly as `[suggested slug: /...]` only in outlines/briefs (never in final publication-ready copy!).

## 3. Step-by-Step Workflow
1. Identify the destination's role (pillar, cluster, service page, case study, booking page).
2. Add 2–5 natural contextual links where the reader needs deeper background or next action.
3. Vary anchor phrasing accurately while keeping destination topic unmistakable.
4. Check for broken relative links (`scripts/content_audit.py --check-local-links` for local markdown repos).
5. During content audits, add inbound internal links to pages stuck in *Crawled – currently not indexed* or high-converting low-traffic pages.

## 4. Original Example
- **Weak anchor:** `"To learn more about fixing indexing issues, [click here](https://example.com/indexing)."`
- **Strong anchor:** `"If Search Console skips your URL after crawling, work through our [Crawled – currently not indexed content diagnostic](https://example.com/guides/crawled-not-indexed-diagnostic)."`

## 5. Common Mistakes
- Using generic anchors (`"here"`, `"this article"`) repeatedly.
- Linking every mention of a keyword rigidly to the same page.
- Inventing non-existent site URLs inside final client copy.

## 6. Source Provenance
- Primary sources: `IG-CAR-001`, `IG-VID-028`, `IG-VID-033`
- Official docs: [Google Link Best Practices](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)

## 7. Validation Requirements
- Confirm anchor text describes the target clearly without stuffing.
- Confirm zero fabricated or broken links appear in final deliverables.
