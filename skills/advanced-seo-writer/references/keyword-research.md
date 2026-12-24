# Keyword Research

## 1. Scope & Purpose
Identify primary, secondary, long-tail, and entity-clarifying keywords grounded in actual search behavior rather than vanity search volume.

## 2. Actionable Rules (With Verification Status)
- **Prioritize intent relevance over raw search volume** (*Evidence-supported*, `IG-VID-005`, `IG-VID-035`): A broad phrase like `"content writing"` attracts students or job seekers, whereas `"content writing services"` attracts commercial buyers.
- **Never use primary keywords in isolation** (*Evidence-supported*, `IG-VID-011`): Pair the primary target with **secondary context-building keywords** (think of the primary keyword as the destination and secondary terms as stations clarifying which destination). Disambiguate colliding locations, acronyms, or senses (e.g., *Bilaspur, Himachal Pradesh* vs *Bilaspur, Chhattisgarh*).
- **Treat `"near me"` as a search behavior, not a literal keyword** (*Officially documented* + `IG-VID-009`, `IG-VID-017`): Search engines resolve `"near me"` via user location, distance, relevance, and prominence — not literal phrase repetition. Target explicit cities, neighbourhoods, states, or countries instead.
- **Account for specific conversational queries** (*Evidence-supported*, `IG-VID-012`): Users increasingly type specific multi-constraint questions beyond traditional short head terms.
- **Map one distinct intent cluster per URL** (*Evidence-supported*, `IG-CAR-002`): Avoid assigning near-identical primary keywords and titles to multiple posts (keyword cannibalization).
- **Never invent keyword metrics** (*Officially documented integrity rule*): Do **not** fabricate monthly search volumes, keyword difficulty (KD), CPC, or trend percentages when live keyword tools are unavailable.

## 3. Step-by-Step Workflow
1. Start from real customer problems, sales/support questions, and business goals — not just volume sheets.
2. Separate candidate queries by buyer intent (informational, commercial, transactional, navigational) and funnel value.
3. Group synonyms, subtopics, and disambiguating entities into one primary + secondary set per URL.
4. Check existing site content to prevent cannibalization before creating a new URL.
5. For local/global services, replace `"near me"` with explicit geographic qualifiers (city, state, region, country).
6. Disclose clearly when metrics (volume/KD) are unavailable without live tools.

## 4. Original Example
- **Ambiguous targeting:** Primary keyword `"coffee shops in Bilaspur"` → risks attracting the larger-volume Bilaspur in Chhattisgarh instead of Himachal Pradesh.
- **Context-disambiguated targeting:** Primary `"cafes in Bilaspur Himachal Pradesh"` + secondary context terms `"Gobind Sagar Lake"`, `"Himachal road trip stops"`, `"Bilaspur HP coffee spots"`.
- **Local replacement:** Replace `"content writer near me"` with `"content writing services in Delhi"` or `"B2B SaaS content writer for US and UK teams"`.

## 5. Common Mistakes
- Chasing high-volume terms that pull unqualified traffic (`IG-VID-005`, `IG-VID-035`).
- Stuffing `"near me"` into page headings, titles, and body copy (`IG-VID-009`, `IG-VID-017`).
- Omitting related entities and secondary keywords (`IG-CAR-002`).
- Guessing monthly search volumes or KD scores without tool data.

## 6. Source Provenance
- Primary sources: `IG-VID-005`, `IG-VID-009`, `IG-VID-011`, `IG-VID-012`, `IG-VID-013`, `IG-VID-017`, `IG-VID-035`, `IG-CAR-002`
- Official docs: [Google Business Profile Local Ranking](https://support.google.com/business/answer/7091), [Google Keyword Stuffing Policy](https://developers.google.com/search/docs/essentials/spam-policies#keyword-stuffing)

## 7. Validation Requirements
- Confirm `content_audit.py` flags literal `"near me"` occurrences for review.
- Confirm zero fabricated volume/KD figures appear in deliverables.
- Confirm every assigned target URL has clear disambiguating secondary keywords/entities.
