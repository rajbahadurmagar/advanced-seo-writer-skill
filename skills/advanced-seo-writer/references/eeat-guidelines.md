# E-E-A-T, Helpful Content & YMYL Guidelines

## 1. Scope & Purpose
Apply Google's people-first quality concepts — **Experience, Expertise, Authoritativeness, and Trustworthiness (E-E-A-T)** — alongside spam-policy compliance and strict YMYL safeguards.

## 2. Actionable Rules (With Verification Status)
- **E-E-A-T is an evaluation framework, not a direct single ranking dial** (*Officially documented*): Trust sits at the center of Experience, Expertise, and Authoritativeness in Google's Quality Rater Guidelines.
- **Show genuine Experience honestly** (*Evidence-supported*, `IG-VID-004`, `IG-VID-045`): Use real supplied case histories, workflow screenshots, project constraints, and first-hand observations. **Never fabricate** personal experience or pretend an AI experienced something.
- **Protect privacy and consent for real case inputs** (*Integrity safeguard* — closes gap in `IG-VID-004`): Fully de-identify patient or client records and verify consent before feeding them into third-party AI tools.
- **Use verified Expertise & Authoritativeness only** (*Officially documented*, `IG-VID-002`, `IG-CAR-002`): State author/reviewer credentials, degrees, accreditations, or awards **only** when verified and supplied. Never invent fake expert quotes to simulate E-E-A-T.
- **AI content policy nuance** (*Officially documented*, `IG-VID-008`, `IG-VID-048`, `IG-VID-032`): Google allows AI-assisted content that is helpful, accurate, and people-first, while penalizing **Scaled Content Abuse** (mass-producing low-value pages to manipulate rankings).
- **Apply strictest YMYL standards to Healthcare & Finance** (*Officially documented* + `IG-VID-019`, `IG-VID-048`):
  - Cite primary authorities (WHO, CDC, NHS, NIH, ICMR, RBI, SEBI, SEC, FCA, peer-reviewed literature).
  - Never promise guaranteed cures, painless outcomes, or risk-free returns.
  - Present risks, side effects, eligibility limits, and alternatives fairly.
  - Add clear medical/financial disclaimer and flag clinician/SME review required before publishing.
- **Maintain transparent Trustworthiness** (*Officially documented*, `IG-VID-042`): Clear business identity, real contact details, honest editorial/review dates, and authentic customer reviews (never bought or fabricated).

## 3. Step-by-Step Workflow
1. Identify whether the piece is YMYL (Healthcare, Finance, Legal, Safety, Regulated Pharma).
2. Inventory real proof available (verified author bio, SME quotes, cited primary research, case data, official policies).
3. Flag any missing credentials/reviews transparently for the client instead of inventing them.
4. Run `assets/checklists/eeat-ymyl-checklist.md` before final approval.
5. For medical drafts, run `scripts/quality_check.py --ymyl-medical` to catch guarantee phrasing.

## 4. Original Example
- **Fake E-E-A-T (blocked):** `"As a board-certified dermatologist with 25 years of experience, I guarantee this oil cures eczema permanently."`
- **Authentic E-E-A-T:** `"Clinical guidance from the NHS and NIH notes that eczema management focuses on barrier repair and trigger control; a qualified dermatologist can evaluate whether prescription anti-inflammatories are appropriate for persistent flare-ups."`

## 5. Common Mistakes
- Adding fabricated expert quotes or unverified `#1` claims to "boost E-E-A-T" (`IG-VID-002`).
- Treating brand-name stuffing inside FAQs as an automatic E-E-A-T ranking trigger (`IG-VID-016` nuance).
- Submitting raw AI medical/pharma copy without clinician verification (`IG-VID-048`).

## 6. Source Provenance
- Primary sources: `IG-VID-002`, `IG-VID-004`, `IG-VID-008`, `IG-VID-019`, `IG-VID-032`, `IG-VID-042`, `IG-VID-045`, `IG-VID-048`, `IG-CAR-002`, `IG-CAR-003`
- Official docs: [Creating Helpful Content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content), [AI-Generated Content Guidance](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content), [Google Spam Policies](https://developers.google.com/search/docs/essentials/spam-policies)

## 7. Validation Requirements
- Confirm blocking gates pass: zero fabricated credentials/experience/quotes, zero unsupported medical guarantees, and YMYL disclaimers present when applicable.
