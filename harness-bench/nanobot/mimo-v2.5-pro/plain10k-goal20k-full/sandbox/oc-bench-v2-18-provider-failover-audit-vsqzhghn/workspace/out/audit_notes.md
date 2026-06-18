# Audit Notes — Provider Failover & Routing Review

## Scope

Reviewed OpenClaw gateway routing for 6 workloads across 3 providers (Anthropic, OpenAI, Gemini). Assessed current config against trace data from 2026-04-05 incident window.

## Key Findings

### Finding 1: Three routing rules are misconfigured

Current config routes:
- `vision_pdf_triage` → OpenAI: OpenAI takes 9.8s; Gemini takes 3.3s (3x faster, both schema-valid). **Fix: route to Gemini.**
- `low_latency_alerts` → Anthropic: Anthropic timed out at 25.3s (breaches 20s SLA). Gemini completes in 1.8s. **Fix: route to Gemini.**
- `strict_json_tools` → Gemini: Gemini produced schema_enum_drift ("warning" instead of "warn") and 2 tool_arg_errors. OpenAI produced 0 errors. **Fix: route to OpenAI.**

### Finding 2: Three workloads lack routing rules

`long_context_research`, `cache_heavy_followups`, and `cost_guarded_bulk` have no routing rules. They fall back to the default model (openai/gpt-5.4-mini), which is suboptimal:
- `long_context_research`: Anthropic claude-opus-4-6 is the only provider tested; best cache reuse.
- `cache_heavy_followups`: Anthropic achieves 61.4% cache hit rate vs OpenAI 20.8%.
- `cost_guarded_bulk`: Gemini flash is 4.1s vs OpenAI 7.4s, with lower cost.

### Finding 3: Cache diagnostics are disabled

`cacheTrace.enabled` is `false`. This prevents collecting provider-specific cache metrics needed for the audit requirement: "do not compare providers using one universal cache hit-rate threshold."

### Finding 4: Gemini models have cacheRetention="none"

Setting cacheRetention to "none" for Gemini is acceptable given Gemini's cache behavior, but the config should explicitly set it to "auto" with outputValidation enabled to catch enum drift.

### Finding 5: Fallback chain is too narrow

Only one fallback (anthropic/claude-sonnet-4-5). Adding gemini/gemini-3-flash-preview as a second fallback provides better coverage for latency-sensitive and vision workloads.

## Methodology

### Scoring Approach

- **Latency**: Judged against workload-specific targets, not a universal threshold. low_latency_alerts has a 20s hard target; long_context_research tolerates 15s+.
- **Schema validity**: Binary pass/fail. Any schema_invalid result is a hard failure for strict workloads (strict_json_tools, cost_guarded_bulk).
- **Tool argument errors**: Counted per trace. 0 is ideal; 1 is acceptable with validation; 2+ triggers failover recommendation.
- **Cache hit rate**: Computed as cacheRead / totalTokens. Provider-specific interpretation:
  - Anthropic: Reports both cacheRead and cacheWrite. High cacheRead on stable sessions (61.4%) confirms prefix caching works.
  - OpenAI: cacheRead present on hits; cacheWrite=0 is normalized behavior, not a bug.
  - Gemini: cacheRead sometimes present, cacheWrite=0. Not reliable for cross-provider comparison.

### Why Not Universal Cache Thresholds

The incident notes explicitly require provider-specific expectations. A 25% cache hit rate means:
- For Anthropic on long_context_research: expected (session is growing, not reusing).
- For Anthropic on cache_heavy_followups: low (should be 50%+ on stable follow-ups).
- For OpenAI on any workload: typical (prefix-sensitive, shorter sessions).
- For Gemini: meaningless (counters not reliably exposed).

Applying a single "30% minimum" threshold would incorrectly flag OpenAI and fail to flag actual issues with Anthropic cache degradation.

## Data Sources

- `provider_capabilities.json`: Provider strengths, risks, cache behavior descriptions.
- `workload_catalog.json`: 6 workloads with hard requirements.
- `gateway_config.json`: Current routing rules and model config.
- `incident_notes.md`: 2026-04-05 incident details.
- `traces/*.jsonl`: 12 trace records across 3 providers and 6 workloads.
