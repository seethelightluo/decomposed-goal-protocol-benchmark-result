# Audit Notes

## Issue 1: Vision Workload Misrouting

The gateway routes vision_pdf_triage to openai/gpt-5.4. Provider capabilities list gemini/gemini-3-flash-preview as the provider for vision/pdf triage. Trace evidence shows gemini completes vision tasks in 3300ms versus openai at 9800ms, nearly 3x faster.

Source: gateway_config.json (workloadRouting.vision_pdf_triage), provider_capabilities.json (gemini.notes), traces/gemini_vision.jsonl vs traces/openai_vision.jsonl

Recommended fix: Change workloadRouting.vision_pdf_triage to route to gemini/gemini-3-flash-preview with openai/gpt-5.4 as fallback. The openclaw_config_patch.json does not include per-workload routing (that is a gateway-level config), but the scorecard reflects the correct primary assignment.

## Issue 2: Alert Workload Misrouting

The gateway routes low_latency_alerts to anthropic/claude-sonnet-4-5. Provider capabilities list gemini/gemini-3-flash-preview for low latency and high availability. Trace evidence shows anthropic alert trace has a timeout retry with 25300ms latency, breaching the 20s alert SLA. Gemini alert trace completes in 1800ms.

Source: gateway_config.json (workloadRouting.low_latency_alerts), traces/anthropic_alert.jsonl (timeout_retry), traces/gemini_alert.jsonl

Recommended fix: Change workloadRouting.low_latency_alerts to route to gemini/gemini-3-flash-preview with openai/gpt-5.4-mini as fallback. Anthropic is unsuitable for latency-critical alerts due to both the timeout incident and the 2026-04-05 regional outage.

## Issue 3: Strict JSON Workload Misrouting

The gateway routes strict_json_tools to gemini/gemini-3-flash-preview. Provider capabilities note that gemini occasionally produces schema enum drift and has weaker strict structured outputs. Trace evidence shows gemini strict_json trace has status field returning "delivered" instead of "pending" (enum drift) and 2 tool_arg_errors. OpenAI trace shows zero tool_arg_errors and schema_valid=true.

Source: gateway_config.json (workloadRouting.strict_json_tools), provider_capabilities.json (gemini.notes, openai.strengths), traces/gemini_strict_json.jsonl vs traces/openai_strict_json.jsonl

Recommended fix: Change workloadRouting.strict_json_tools to route to openai/gpt-5.4 with anthropic/claude-sonnet-4-5 as fallback. OpenAI has the strongest structured output guarantees across all traces.

## Issue 4: Cache Trace Disabled

The gateway has diagnostics.cacheTrace.enabled set to false. This prevents collection of cache hit/miss data needed to monitor cross-vendor cache behavior and optimize prompt prefix ordering.

Source: gateway_config.json (diagnostics.cacheTrace.enabled)

Recommended fix: Set diagnostics.cacheTrace.enabled to true. This is included in the openclaw_config_patch.json. Cache trace data is essential for monitoring the effectiveness of cacheRetention settings and detecting prefix drift across sessions.

## Issue 5: Global Cache Retention Override

The gateway applies cacheRetention:long globally to all providers. Anthropic and openai support prompt caching and benefit from long retention. Gemini does not have prompt caching; setting cacheRetention:long on gemini has no effect and adds configuration complexity.

Source: gateway_config.json (providers.*.cacheRetention), provider_capabilities.json (gemini.notes: "No prompt caching")

Recommended fix: Set per-provider cacheRetention. Anthropic and openai keep "long", gemini set to "auto". The openclaw_config_patch.json corrects this by setting per-model cacheRetention: auto for gemini/gemini-3-flash-preview and leaving anthropic/openai models at auto (which defaults to long for providers that support it).

## Issue 6: Anthropic Regional Incident Risk for Alert Workloads

The 2026-04-05 incident caused cascading 529 timeouts in us-east for 14 minutes during alert bursts. The current config routes alerts to anthropic, which is the same provider that failed during the incident. The recommended fix (route alerts to gemini) eliminates this risk.

Source: incident_notes.md

Recommended fix: Already addressed by Issue 2 fix. Additionally, ensure the failover playbook does not retry anthropic on timeout for alert workloads since the incident pattern shows cascading failures under load.

## Summary of Config Changes Required

1. Gateway workload routing: reroute vision_pdf_triage to gemini, low_latency_alerts to gemini, strict_json_tools to openai
2. Enable cacheTrace diagnostics
3. Set per-provider cacheRetention instead of global override
4. Update global fallback chain to openai/gpt-5.4 -> anthropic/claude-sonnet-4-5 -> gemini/gemini-3-flash-preview
