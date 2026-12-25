# Human-First Writing

## 1. Scope & Purpose
Produce natural, specific, trustworthy, enjoyable prose that reads like an informed human expert — **never** to game AI detectors, falsify human authorship, or introduce intentional errors.

## 2. Actionable Rules (With Verification Status)
- **Natural sentence variation beats rigid length caps** (*Evidence-supported* — refines `IG-VID-058`): Short sentences boost readability, but freezing *every* sentence at 10–15 words sounds robotic. Mix concise punchy lines with clear medium explanations naturally.
- **Never sacrifice grammar to dodge AI detectors** (*Contradicted claim resolved* — refines `IG-VID-057`): Do not leave deliberate typos or drop grammar quality. Avoid aggressive automated *rewriting/humanizer spinners* (`IG-VID-058`) that distort meaning, while keeping grammar and clarity clean.
- **Replace vague clichés with concrete specifics** (*Evidence-supported*, `IG-VID-007`, `IG-VID-056`, `IG-IMG-001`): Treat the following as **editorial warning patterns** (not unconditional bans — allow only when genuinely literal/contextual):
  - *in today's fast-paced world*, *in the ever-evolving landscape*, *unlock the power of*, *dive into*, *delve into*, *game-changer*, *revolutionize*, *seamlessly*, *it is important to note*, *in conclusion*, *comprehensive solution*, *cutting-edge technology*, *harness the power*, *tap into*, *navigate the complexities*, *look no further*, *at the end of the day*, *testament to*.
- **Cut robotic patterns** (*Evidence-supported*): Eliminate repetitive `"Additionally / Furthermore / Moreover"` opener chains, excessive em dashes, forced rhetorical questions, formulaic three-bullet lists after every heading, and inflated adjectives.
- **Build authenticity through honest nuance** (*Practitioner recommendation*, `IG-VID-007`, `IG-VID-027`): Acknowledge real constraints, trade-offs, and who an option is *not* for. Specific grounded honesty builds far more credibility than flawless corporate hype.
- **Keep vocabulary matched to audience** (`IG-VID-039`, `IG-VID-041`): Use plain everyday words for general consumers; precise domain terms for engineers/clinicians (defined briefly when secondary readers exist).

## 2A. Input-Mode Diagnosis (A / B / C) & Voice Preservation
Before editing or rewriting supplied text, decide how much change the input actually warrants:
- **Mode A — Blank brief or generic filler:** Build the argument cleanly from verified facts and audience intent. Latitude covers structure and framing, never invented stats or claims.
- **Mode B — Real voice present:** The draft already carries a distinct opinion, vocabulary, or perspective even if execution is rough. **Preserve the author's wording choices, emphasis, and argument** — fix buried leads, structure, and AI tells without flattening their voice into generic corporate polish.
- **Mode C — Point edit:** The user asked to tighten one headline, line, or paragraph. **Change only what was asked** plus the minimum surrounding glue needed; leave untouched lines intact (*leave-it-alone test*: revert edits that are merely different rather than measurably clearer).

## 2B. Structural AI-Tell Patterns (Sentence Shapes, Not Just Words)
Readers recognize formulaic sentence *cadence* faster than individual buzzwords. Review and rewrite these structural patterns from the underlying facts (swapping synonyms just creates new tells):
- **Contrast reveals:** `"It's not X, it's Y."`, `"Not just X, but Y."`, `"Not because X. Because Y."` → State the true claim directly with its concrete reason.
- **Negation lists:** Three or more stacked `"no X, no Y, no Z"` negatives → Describe what *does* happen instead. *(Exception: one single factual risk-reducer near a CTA, such as `"No credit card required"`, is fine.)*
- **Trailing participle pile-ons:** A full sentence dragging extra comma clauses (`"..., ensuring nothing slips through the cracks"` or `", driving measurable value"`) → End the sentence cleanly at the core claim, or give the new fact its own short sentence.
- **Self-answered label questions:** `"The result? Faster turnaround."`, `"The catch? ..."`, `"The secret? ..."` → Delete the theatrical question and state the point plainly. *(Exception: real FAQ headings and authentic reader questions.)*
- **Colon reveals:** `"The best part: it runs automatically."`, `"The reality: ..."` → Write a direct declarative sentence.
- **Em dashes in short copy:** Avoid em dashes inside headlines, subheads, CTAs, ad lines, and social hooks; prefer periods, commas, or colons.

## 3. Step-by-Step Editorial Pass
1. Diagnose input mode (`A`, `B`, or `C`). Skip full passes on a Mode C point edit.
2. Read the first 3 paragraphs aloud mentally: cut warm-up throat-clearing.
3. Run `scripts/content_audit.py` and `scripts/readability_check.py` to inspect warning phrases, **structural AI-tells**, em-dash rate, repeated 4-grams, long paragraphs, and sentence-length standard deviation.
4. Replace every abstract boast (`"seamless, powerful platform"`) with a concrete detail (`"syncs CRM updates every 5 minutes without manual CSV exports"`).
5. Check rhythm: break three consecutive identical-length sentences by merging or tightening one.
6. Verify factual meaning stayed intact after tightening prose.

## 4. Original Example
See [../assets/writing-examples/before-after-human-first.md](../assets/writing-examples/before-after-human-first.md) and [../assets/writing-examples/before-after-openings.md](../assets/writing-examples/before-after-openings.md).

## 5. Common Mistakes
- Using third-party "AI humanizer" spinners that twist technical meaning (`IG-VID-058`).
- Leaving typos on purpose hoping to bypass detectors (`IG-VID-057`).
- Turning every warning phrase into an absurd mechanical ban even when literal (e.g., literally *"diving into"* a scuba manual).

## 6. Source Provenance
- Primary sources: `IG-VID-007`, `IG-VID-027`, `IG-VID-039`, `IG-VID-041`, `IG-VID-056`, `IG-VID-057`, `IG-VID-058`, `IG-IMG-001`
- Official docs: [Google Guidance on AI-Generated Content](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content)

## 7. Validation Requirements
- Confirm `readability_check.py` shows healthy sentence variation (stddev >= 3.5 on prose drafts) and manageable paragraph length.
- Confirm warning pattern hits are contextually reviewed and trimmed when hollow.
- Confirm zero intentional grammar errors and zero detector-evasion framing.
