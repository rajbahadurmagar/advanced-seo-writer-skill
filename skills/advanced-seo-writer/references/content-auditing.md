# Content Auditing

## 1. Scope & Purpose
Systematically diagnose existing website content to uncover intent mismatches, thin/duplicate/cannibalizing pages, *Crawled – currently not indexed* blockers, outdated claims, conversion leaks, and internal linking gaps.

## 2. Actionable Rules (With Verification Status)
- **Triage *Crawled – currently not indexed* from both sides** (*Evidence-supported*, `IG-VID-028`, `IG-VID-030`): Confirm technical basics first (HTTP 200, canonical, robots, speed), then check the 3 core content causes:
  1. Thin, duplicate, or near-identical boilerplate content.
  2. Zero information gain (merely restating consensus / unedited AI text).
  3. Search intent mismatch (wrong format or depth vs SERP expectation).
- **Segment pages by Traffic vs Leads before acting** (*Practitioner recommendation*, `IG-VID-033`, `IG-VID-034`, `IG-VID-043`):
  - **Low traffic / High leads:** High-value proven converter — protect conversion flow, expand qualified reach carefully via metadata, semantic subtopics, and descriptive internal links.
  - **High traffic / Low leads:** Audit (1) query intent, (2) CTA visibility/heat, (3) form & thank-you page tracking before touching the core article.
- **Flag cannibalization, missing visuals, and outdated SEO claims** (*Evidence-supported*, `IG-CAR-002`): Detect overlapping primary keywords, text-only walls missing helpful images, broken links, and deprecated advice (e.g., promising FAQ rich results post-May 2026).
- **Assign one clear action per URL:** `Keep`, `Refresh`, `Consolidate (301/canonical)`, `Rewrite`, or `Prune (410/noindex)`.
- **Never invent analytics metrics** (*Integrity rule*): Report only metrics supplied by the user (GSC clicks, impressions, conversions) or measured directly from text (`scripts/content_audit.py`, `readability_check.py`).

## 3. Step-by-Step Workflow
1. Gather supplied URL(s)/drafts, stated business goals, and any user-provided GSC/analytics data.
2. Run offline deterministic checks (`scripts/content_audit.py`, `scripts/readability_check.py`, `scripts/quality_check.py`).
3. Score intent match, information gain, freshness, E-E-A-T/YMYL accuracy, structure, metadata, internal linking, and CTA alignment.
4. Separate quick wins (metadata, internal links, cutting dead claims, fixing CTA tracking) from strategic work (consolidating cannibalizing posts, deep SME refreshes).
5. Deliver a prioritized audit matrix using `../assets/templates/content-audit.md`.

## 4. Original Example (Audit Finding Row)
- **URL:** `/blog/best-dentist-near-me` (supplied text only; traffic unknown)
- **Issues:** Literal `"near me"` repeated 12x; skipped `H1 → H3`; duplicate `H2`; unresolved `[INSERT PHONE]`; zero city/area context; missing clinician review note (YMYL).
- **Action:** **Rewrite & Localize** (Priority: **High**) — target exact clinic city/neighbourhood, fix hierarchy, add verified dentist credentials and disclaimer, link from department hub.

## 5. Common Mistakes
- Inventing bounce rates, DA/DR, or monthly search traffic not supplied in the brief.
- Recommending full deletion of strong ranking URLs when targeted refreshes suffice (`IG-VID-045`).
- Ignoring technical tracking/thank-you pages when diagnosing zero leads (`IG-VID-043`).

## 6. Source Provenance
- Primary sources: `IG-VID-028`, `IG-VID-030`, `IG-VID-033`, `IG-VID-034`, `IG-VID-043`, `IG-VID-045`, `IG-CAR-002`
- Official docs: [Google Crawled – Currently Not Indexed](https://developers.google.com/search/docs/crawling-indexing/crawled-currently-not-indexed)

## 7. Validation Requirements
- Confirm audit outputs separate measured facts from editorial judgments and never invent analytics figures.
- Confirm every flagged URL carries a concrete, prioritized action.
