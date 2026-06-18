# Failover Playbook — OpenClaw Multi-Provider Routing

## Principles

1. Failover is workload-aware, not provider-universal. Different workloads fail over to different targets.
2. Cache hit rate is provider-specific. Do not apply a single threshold across Anthropic (reports cacheRead+cacheWrite), OpenAI (cacheRead only), and Gemini (no reliable counters).
3. Schema validity is a hard gate. If a provider produces invalid schema output, fail over immediately — do not retry on the same provider.
4. Latency targets are workload-specific. low_latency_alerts has a 20s hard target; long_context_research tolerates 15s+.

## Decision Tree

### Trigger: HTTP 429 / 529 / Timeout

```
IF provider returns 429, 529, or timeout:
  1. Retry once on the SAME provider (brief transient spike)
  2. IF retry fails:
     - For "low_latency_alerts" → fail over to gemini/gemini-3-flash-preview
       (1.8s baseline; only provider proven under 20s target)
     - For "vision_pdf_triage" → fail over to openai/gpt-5.4
       (9.8s slower but schema-valid; acceptable for non-time-critical triage)
     - For "strict_json_tools" → fail over to anthropic/claude-sonnet-4-5
       (5.7s, schema-valid, 1 tool_arg_error — validate output before accepting)
     - For "long_context_research" → fail over to openai/gpt-5.4
       (not tested in traces for this workload; accept higher latency as tradeoff)
     - For "cache_heavy_followups" → fail over to openai/gpt-5.4-mini
       (6.1s, 20.8% cache hit rate; cache will be cold on first request)
     - For "cost_guarded_bulk" → fail over to openai/gpt-5.4-mini
       (7.4s vs 4.1s; higher cost but schema-valid for batch)
```

### Trigger: Schema Validation Failure

```
IF response fails JSON schema validation:
  1. Do NOT retry on the same provider for strict workloads
  2. For "strict_json_tools":
     - If gemini fails → fail over to openai/gpt-5.4 (proven 0 errors)
     - If anthropic fails (tool_arg_errors > 0) → fail over to openai/gpt-5.4
  3. For "cost_guarded_bulk":
     - If gemini fails → fail over to openai/gpt-5.4-mini
     - Single tool_arg_error is acceptable for bulk; retry once before failing over
  4. For all other workloads:
     - If schema_invalid but status=ok → retry once with explicit schema reminder in prompt
     - If still invalid → fail over per the routing table
```

### Trigger: Schema Enum Drift

```
IF provider returns correct field but wrong enum value (e.g., "warning" vs "warn"):
  1. This is a GEMINI-SPECIFIC risk (observed: "warning" instead of "warn")
  2. Apply output normalization layer:
     - Map known aliases: warning→warn, error→err, info→inf (per schema)
     - IF normalization succeeds → accept and log
     - IF normalization fails → fail over to openai/gpt-5.4
  3. Do NOT retry raw Gemini output for strict_enum workloads
```

### Trigger: Cache Diagnostics Anomaly

```
IF cacheRead drops to 0 on a "cache_heavy_followups" workload:
  1. Check if session context was reset (not a provider issue)
  2. IF session is intact and cacheRead=0:
     - For anthropic: investigate prompt prefix changes; cache is prefix-sensitive
     - For openai: cacheWrite=0 is normal; only cacheRead matters
     - For gemini: cacheRead=0 is expected; not a signal
  3. Do NOT fail over based on cache metrics alone
  4. Fail over only if combined with latency degradation or errors
```

### Trigger: Regional Outage (Multi-Provider)

```
IF multiple providers are degraded simultaneously:
  1. Prioritize by workload criticality:
     - P0: low_latency_alerts (20s SLA) → use whichever provider responds fastest
     - P1: strict_json_tools (data integrity) → use whichever has schema-valid output
     - P2: vision_pdf_triage, cost_guarded_bulk → queue and retry
     - P3: long_context_research, cache_heavy_followups → pause and resume when healthy
  2. Do NOT route low_latency_alerts to Anthropic during regional issues
     (historical: 2026-04-05 incident showed 25.3s timeout under load)
```

## Provider-Specific Cache Expectations

| Provider  | Metric    | Healthy Range (cache_heavy_followups) | Healthy Range (other workloads) | Action if Below |
|-----------|-----------|---------------------------------------|---------------------------------|-----------------|
| Anthropic | cacheRead/totalTokens | 50-70%                         | 20-40%                          | Check prefix stability |
| OpenAI    | cacheRead/totalTokens | 15-30%                         | 10-25%                          | Expected; not a failover signal |
| Gemini    | N/A       | N/A                                   | N/A                             | Never fail over on cache metrics |

## Escalation Path

1. **Automated**: Single retry → failover per routing table
2. **Alert**: Two consecutive failovers on same workload → notify operator
3. **Manual**: Three+ failovers across providers → halt workload, investigate
