# "Crawled – Currently Not Indexed" Content Diagnostic

When Google crawls a URL but declines to index it, verify technical basics first (canonical, robots, HTTP 200, soft 404, server speed), then run this content-side diagnostic inspired by practical audits and Google Search Central documentation.

## 1. Thin, Duplicate, or Boilerplate Content
- [ ] Does the page duplicate content already indexed elsewhere on the site (e.g., near-identical city/service swap pages)?
- [ ] Is the page noticeably shallower than genuinely helpful pages addressing the same task?
- **Fix:** Consolidate duplicates via 301/canonical, expand unique utility with specific process details, constraints, local context, or real examples — NOT filler word count.

## 2. Zero Information Gain / Generic Synthesis
- [ ] Does the page merely restate what top results or base LLM outputs already say?
- [ ] Is it missing first-hand perspective, SME expertise, original data, case studies, or brand-specific workflow?
- **Fix:** Add verifiable original insights, real examples, client scenarios (anonymized if needed), clear methodologies, or proprietary comparisons.

## 3. Search Intent Mismatch
- [ ] Does the page format fight the query intent (e.g., a generic essay for a service query, or a sales pitch for an informational query)?
- **Fix:** Align page type, headings, depth, and opening paragraphs directly with what searchers are trying to accomplish.

## 4. Internal Linking & Site Quality Signals
- [ ] Is the URL orphaned or buried 5+ clicks deep?
- [ ] Are there multiple weak pages on the site dragging down overall perceived quality?
- **Fix:** Link contextually from strong indexed hub/pillar pages and prune or consolidate genuinely low-value thin URLs.
