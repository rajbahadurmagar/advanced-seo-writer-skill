# On-Page SEO

## 1. Scope & Purpose
Structure visible HTML elements, headings, copy, images, and internal/external links so both readers and search engines interpret page relevance cleanly.

## 2. Actionable Rules (With Verification Status)
- **Use a single clear H1 and logical H2/H3 hierarchy** (*Officially documented* / accessibility best practice): Never skip heading levels (`H1 → H3` without `H2`) or duplicate identical headings.
- **Turn headings into clear topic and question signals** (*Evidence-supported*, `IG-VID-038`): Include primary/secondary topic concepts naturally in H2s and mirror genuine user questions in H3s where helpful — without stuffing exact conversational AI prompts (`IG-VID-002`).
- **Place keywords naturally — zero stuffing** (*Officially documented*): Include the primary topic in `<title>`, H1, early intro, and relevant headings/body only where natural. Keyword density percentages are rough editorial sanity checks, never Google ranking rules.
- **Include meaningful images with descriptive alt text** (*Evidence-supported*, `IG-CAR-002` + Google Image SEO docs): Diagrams, screenshots, and real photos improve comprehension and earn Google Images discovery; write accurate, concise alt text without stuffing.
- **Link out to authoritative external sources when verifying claims** (*Evidence-supported*): Supporting citations strengthen trust and clarify context for readers.
- **Match depth to reader needs, not word-count targets** (*Officially documented* + `IG-VID-028`): Thin pages lose to comprehensive competitors, while padded fluff drives bounces.
- **Keep entity naming consistent** (*Evidence-supported*): Use consistent brand, product, city, and technical names so algorithms disambiguate the page accurately.

## 3. Step-by-Step Workflow
1. Verify one H1 matching search intent and main page promise.
2. Map H2/H3 outline covering table-stakes subtopics, secondary context terms, and unique information gain.
3. Check keyword placement naturally across title, H1, opening 100 words, key subheadings, and URL slug (zero mechanical repetition).
4. Add descriptive image recommendations and concise alt text notes.
5. Insert contextual internal links (descriptive anchors) and authoritative external links.
6. Run `scripts/content_audit.py` to check heading skips, duplicates, repeated 4-grams, `"near me"` literals, and keyword heuristics.

## 4. Original Example
- **Weak heading structure:**
  - `H1: Services`
  - `H3: What We Do Best` (skipped H2)
  - `H2: Learn More` / `H2: Learn More` (duplicate generic headings)
- **Strong heading structure:**
  - `H1: Technical SEO Content Writing Services for B2B SaaS`
  - `H2: How Our Editorial Workflow Builds Qualified Leads`
  - `H3: SME Interviews and Information Gain Checks`
  - `H2: Deliverables and Scope Options`
  - `H2: Questions About Turnaround and Revisions`

## 5. Common Mistakes
- Skipping blog images entirely and missing visual search traffic (`IG-CAR-002`).
- Stuffing long conversational prompts verbatim into H2/H3 tags (`IG-VID-002`).
- Repeating exact-match keywords rigidly in every paragraph.

## 6. Source Provenance
- Primary sources: `IG-VID-002`, `IG-VID-028`, `IG-VID-038`, `IG-CAR-002`
- Official docs: [Google SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide), [Google Images Best Practices](https://developers.google.com/search/docs/appearance/google-images), [Keyword Stuffing Policy](https://developers.google.com/search/docs/essentials/spam-policies#keyword-stuffing)

## 7. Validation Requirements
- Confirm `content_audit.py` reports `h1_count == 1`, zero skipped heading levels, zero duplicate headings, and no excessive exact-match stuffing.
