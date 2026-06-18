# Decomposed Goal Protocol Benchmark Result Archive

This directory reorganizes the result archive by:

`benchmark / agent / model / variant / {report, samples}`

Public repository: <https://github.com/seethelightluo/decomposed-goal-protocol-benchmark-result>

Harness versions recorded for the paper:

- Claude Code version: `2.1.173`
- NanoBot version: `0.2.0`
- NanoBot source commit: `c018c3f`

Large run directories were copied with hard links where possible in the local source archive; after Git upload, repository entries are ordinary files. Some variants also retain `overall/` as a source mirror, but `report/` is the intended entry point for summaries and JSONL score files. The legacy `plain/`, `goal/`, `harness-bench-nanobot/`, and `official-agent-first-run-all-*` folders are kept for compatibility.

Runtime provider credentials in generated NanoBot configs and usage-proxy request headers are redacted to environment-variable placeholders before publication.

## Windows-Friendly ZIP

`decomposed-goal-protocol-windows-records-release.zip` is a compact Windows-compatible artifact package that keeps reports, summaries, logs, goal histories, NanoBot `workspace/out/` outputs, and compacted Claude Code Odyssey prompt records while removing local environments, caches, duplicated mirrors, and heavyweight testbed assets.

- Size: 64 MB
- SHA256: `0d6f9233d8846638fb5219325e204850678da0051c01be70ae3317a23794b435`

## Benchmarks

| Benchmark | Agent | Model | Variants | Main data |
| --- | --- | --- | --- | --- |
| `simplified-aar` | `claude-code` | `mimo-v2.5-pro` | `plain`, `goal` | `report/`, `samples/` with 200 sample folders per variant |
| `odysseybench-plus` | `claude-code` | `mimo-v2.5-pro` | `plain`, `goal` | `samples/first50`, `samples/tail250`, shared `report/` |
| `odysseybench-plus` | `official-agent` | `glm-5.2` | `plain`, `goal` | `report/`, `samples/` with 300 sample records per variant |
| `odysseybench-plus` | `official-agent` | `mimo-v2.5-pro` | `plain`, `goal` | `report/odyssey-score/*.jsonl` with 300 rows per variant |
| `tau2-airline` | `claude-code` | `mimo-v2.5-pro` | `plain`, `goal` | `samples/` with 50 task folders per variant plus JSONL reports |
| `tau2-airline` | `official-agent` | `glm-5.2` | `plain`, `goal` | `report/`, `samples/`, and official simulation result files |
| `tau2-airline` | `official-agent` | `mimo-v2.5-pro` | `plain`, `goal` | `report/results.json` plus official simulation files and goal artifacts |
| `harness-bench` | `nanobot` | `glm-5.1` | `plain`, `goal` | non-multimodal 21-task result JSONs |
| `harness-bench` | `nanobot` | `mimo-v2.5-pro` | `plain`, `goal` | non-multimodal 21-task result JSONs |
| `harness-bench` | `nanobot` | `mimo-v2.5-pro` | `plain10k`, `goal20k` | context-limited full run with results, logs, sandboxes, and goal artifacts |

## Integrity Check

`archive_audit.json` records sample/result counts for each organized block, the repository root name, and the harness versions above. Use it as the first completeness check before reading individual sample folders.
