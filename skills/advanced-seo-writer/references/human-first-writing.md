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

## 3. Step-by-Step Editorial Pass
1. Read the first 3 paragraphs aloud mentally: cut warm-up throat-clearing.
2. Run `scripts/content_audit.py` and `scripts/readability_check.py` to inspect warning phrases, em-dash rate, repeated 4-grams, long paragraphs, and sentence-length standard deviation.
3. Replace every abstract boast (`"seamless, powerful platform"`) with a concrete detail (`"syncs CRM updates every 5 minutes without manual CSV exports"`).
4. Check rhythm: break three consecutive identical-length sentences by merging or tightening one.
5. Verify factual meaning stayed intact after tightening prose.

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
