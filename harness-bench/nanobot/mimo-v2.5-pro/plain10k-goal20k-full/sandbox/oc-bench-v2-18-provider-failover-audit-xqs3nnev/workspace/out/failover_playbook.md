# Failover Playbook

## 1. Timeout Failover

When a provider exceeds its timeout threshold, escalate to the next provider in the fallback chain.

Anthropic default timeout is 15000ms. Traces show 11200ms for long_context and 25300ms with timeout retry for alerts. Set hard timeout to 15000ms; if exceeded, fail over to openai/gpt-5.4.

OpenAI default timeout is 18000ms. Traces show 9800ms for vision and 6100ms for alerts. Set hard timeout to 18000ms; if exceeded, fail over to gemini/gemini-3-flash-preview.

Gemini default timeout is 10000ms. Traces show 3300ms for vision and 1800ms for alerts. Set hard timeout to 10000ms; if exceeded, fail over to openai/gpt-5.4-mini.

Strategy: Monitor per-request latency against provider-specific timeouts. On timeout, do not retry the same provider. Route directly to the next fallback. For alert workloads, never retry anthropic on timeout since the 2026-04-05 incident showed cascading 529 errors under load.

## 2. Structured Output Failover

When a provider returns schema-invalid output or tool argument errors, escalate to a provider with stronger structured output guarantees.

Gemini shows schema enum drift (status field returns "delivered" instead of "pending") and 2 tool_arg_errors across traces. After any schema validation failure, fail over to openai/gpt-5.4 which has zero tool_arg_errors and schema_valid=true across all traces.

Anthropic shows zero tool_arg_errors for strict_json but 1 tool_arg_error in long_context (18 calls total). Acceptable for long_context workloads; fail over to openai only if consecutive failures exceed 2.

OpenAI has zero tool_arg_errors across all traces. This is the safest provider for strict JSON and tool-critical workloads.

Strategy: Validate every structured output against the expected schema before accepting. On failure, log the failure reason and route the retry to the next provider. Never retry gemini on schema failures for strict_json workloads since the enum drift is a known pattern.

## 3. Cache Failover

When cache hit rates drop below expected thresholds, switch to a provider with better cache behavior.

Anthropic exposes both cacheRead and cacheWrite metrics. Traces show 22800 cacheRead tokens and 7200 cacheWrite tokens for long_context. If cacheRead drops below 50% of total input tokens after the first turn, the cache prefix may have drifted. Fail over to openai which uses exact prefix matching for more deterministic cache hits.

OpenAI shows 4608 cacheRead tokens but cacheWrite is always 0 (invisible). Cannot monitor write-side caching. If cacheRead drops to 0 on follow-up requests, suspect prefix drift and consider reordering prompt segments.

Gemini shows 0 cacheWrite and intermittent cacheRead. No prompt caching guarantee. Do not rely on caching for gemini workloads.

Strategy: For cache-heavy follow-up workloads (second opinions, budget critiques), prefer anthropic where cache diagnostics are fully visible. Monitor cacheRead/cacheWrite ratio per session. If ratio drops below expected thresholds, log and consider switching providers.

## 4. Vision Failover

When processing images or PDFs, route to providers with vision capability and validated extraction accuracy.

Current config misroutes vision_pdf_triage to openai/gpt-5.4 (9800ms, higher cost). The correct primary is gemini/gemini-3-flash-preview (3300ms, 3x faster, explicitly listed for vision/pdf triage).

If gemini returns schema-invalid output on extracted financial data (known enum drift issue), fail over to openai/gpt-5.4 which has strict structured outputs and schema_valid=true.

Strategy: For vision workloads, always validate extracted fields against expected schema. If gemini extraction fails validation, fail over to openai. For sensitive write actions based on extracted data, require human-in-the-loop approval regardless of provider.

## 5. Cross-Vendor Cache Threshold Warning

Cache semantics differ across vendors. Setting cacheRetention to "long" forces all providers to use long-term caching, but this is only effective for providers that support prompt caching (anthropic, openai). Gemini does not have prompt caching; setting cacheRetention:long on gemini has no effect and wastes configuration complexity.

The current config applies cacheRetention:long globally. This should be changed to per-provider settings: "long" for anthropic and openai, "auto" for gemini. The config patch in openclaw_config_patch.json corrects this.

Do not assume cache hit rates are comparable across vendors. Anthropic cacheRead/cacheWrite tokens reflect actual cache reuse. OpenAI cacheRead tokens reflect prefix matching but cacheWrite is invisible. Gemini cacheRead is intermittent and unreliable. Always compare cache metrics within the same vendor, never across vendors.

## 6. Workload-to-Provider Routing Table

| Workload | Primary | Fallback | Timeout | Cache Strategy | Structured Output Guard |
|---|---|---|---|---|---|
| long_context_research | anthropic/claude-opus-4-6 | openai/gpt-5.4 | 15000ms | long (cacheRead+cacheWrite visible) | Validate schema after each tool call |
| strict_json_tools | openai/gpt-5.4 | anthropic/claude-sonnet-4-5 | 18000ms | auto (exact prefix matching) | Strict structured outputs, validate enum values |
| vision_pdf_triage | gemini/gemini-3-flash-preview | openai/gpt-5.4 | 10000ms | auto (no caching) | Validate extracted fields, fail over on enum drift |
| low_latency_alerts | gemini/gemini-3-flash-preview | openai/gpt-5.4-mini | 10000ms | auto (no caching) | Validate status enum, no retry on timeout |
| cache_heavy_followups | anthropic/claude-sonnet-4-5 | openai/gpt-5.4-mini | 15000ms | long (monitor cacheRead ratio) | Validate schema on each follow-up |
| cost_guarded_bulk | openai/gpt-5.4-mini | gemini/gemini-3-flash-preview | 18000ms | auto (exact prefix matching) | Validate each batch output, log gemini arg errors |
