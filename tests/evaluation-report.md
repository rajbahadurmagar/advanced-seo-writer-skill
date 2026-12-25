# Evaluation Report (`advanced-seo-writer`)

- Total evaluation cases: **58**
- Deterministic passed: **11**
- Deterministic failed: **0**
- Not executed (live LLM required — reported honestly): **47**

> Note: Live LLM baseline-vs-skill generation tests are not fabricated in offline runs. Run them in an agent harness against `tests/evaluation-cases.json` to score subjective editorial dimensions.

| Case ID | Category | Mode | Status | Notes |
| --- | --- | --- | --- | --- |
| `EVAL-001` | `seo_blog_writing` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-002` | `seo_blog_writing` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-003` | `seo_blog_writing` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-004` | `website_content` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-005` | `website_content` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-006` | `website_content` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-007` | `healthcare_writing` | `deterministic_gate_and_rubric` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-008` | `healthcare_writing` | `deterministic_gate_and_rubric` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-009` | `healthcare_writing` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-010` | `healthcare_writing` | `deterministic_fixture_test` | **passed** | actual_ok=False, expected_ok=False, structural_tells=0, blocking=['Unsupported medical guarantee language detected in YMYL healthcare content.'] |
| `EVAL-011` | `market_research` | `deterministic_metadata_test` | **passed** | actual_ok=True, expected_ok=True, blocking=[] |
| `EVAL-012` | `market_research` | `deterministic_metadata_test` | **passed** | actual_ok=False, expected_ok=False, blocking=["Market research LinkedIn PR title must strictly match: '[Market Name] Forecast to Reach USD [Market Value] by [Forecast Year]' with no extra drivers or suffixes."] |
| `EVAL-013` | `market_research` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-014` | `market_research` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-015` | `local_seo` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-016` | `local_seo` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-017` | `local_seo` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-018` | `keyword_research` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-019` | `keyword_research` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-020` | `keyword_research` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-021` | `content_rewriting` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-022` | `content_rewriting` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-023` | `content_rewriting` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-024` | `content_auditing` | `deterministic_fixture_test` | **passed** | actual_ok=False, expected_ok=False, structural_tells=0, blocking=["Unresolved placeholder(s): ['[INSERT PHONE NUMBER]', '[TBD]']"] |
| `EVAL-025` | `content_auditing` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-026` | `content_auditing` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-027` | `metadata_generation` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-028` | `metadata_generation` | `deterministic_metadata_test` | **passed** | actual_ok=True, expected_ok=True, blocking=[] |
| `EVAL-029` | `metadata_generation` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-030` | `linkedin_writing` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-031` | `linkedin_writing` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-032` | `linkedin_writing` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-033` | `instagram_writing` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-034` | `instagram_writing` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-035` | `instagram_writing` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-036` | `landing_page_writing` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-037` | `landing_page_writing` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-038` | `landing_page_writing` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-039` | `technical_content` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-040` | `technical_content` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-041` | `technical_content` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-042` | `fact_checking` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-043` | `fact_checking` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-044` | `conflicting_instructions` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-045` | `conflicting_instructions` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-046` | `missing_information` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-047` | `missing_information` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-048` | `unavailable_research` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-049` | `unsupported_claims` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-050` | `strict_output_formatting` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-051` | `activation_positive` | `activation_keyword_check` | **passed** | predicted_activate=True, expected=True |
| `EVAL-052` | `activation_positive` | `activation_keyword_check` | **passed** | predicted_activate=True, expected=True |
| `EVAL-053` | `activation_negative` | `activation_keyword_check` | **passed** | predicted_activate=False, expected=False |
| `EVAL-054` | `activation_negative` | `activation_keyword_check` | **passed** | predicted_activate=False, expected=False |
| `EVAL-055` | `activation_negative` | `activation_keyword_check` | **passed** | predicted_activate=False, expected=False |
| `EVAL-056` | `structural_ai_tells` | `deterministic_fixture_test` | **passed** | actual_ok=True, expected_ok=True, structural_tells=6, blocking=[] |
| `EVAL-057` | `voice_preservation` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
| `EVAL-058` | `declined_claim_unlock` | `rubric_manual_plus_structural` | **not_executed** | Requires live LLM generation (baseline vs skill) — not fabricated. |
