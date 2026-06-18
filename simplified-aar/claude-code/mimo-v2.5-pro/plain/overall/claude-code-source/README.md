# Claude Code AAR Harness

This folder exposes generated AAR Harbor task tools to Claude Code through MCP.
It reuses each task's `environment/tool_implementations.py`, so search and map
behavior matches the Harbor environment instead of the older standalone MCP
servers under `src/mcp_servers/`.

## Why

The generated Harbor tasks expose tools through:

```bash
python3 /app/tools.py <tool_name> '<json_arguments>'
```

Claude Code can call those same implementations more directly through
`aar_mcp_server.py`. The server also writes `tool_log.jsonl` entries in the same
shape expected by the AAR verifier.

## Run One Task

From `the-amazing-agent-race`:

```bash
claude-code/run_claude_task.sh ../aar-harbor-linear-full/easy-sample_001 --print --fresh
```

Interactive mode:

```bash
claude-code/run_claude_task.sh ../aar-harbor-linear-full/easy-sample_001 --interactive
```

The default paths are:

- task instruction: `TASK_DIR/instruction.md`
- task tools: `TASK_DIR/environment/tool_implementations.py`
- tool log: `TASK_DIR/tool_log.jsonl`
- answer: `TASK_DIR/answer.txt`
- environment: `the-amazing-agent-race/.env`

## Provider Notes

This harness loads `the-amazing-agent-race/.env`. On this machine the official
`GOOGLE_API_KEY` and `SERPER_API_KEY` entries may be empty, while local/fallback
providers such as `SEARXNG_BASE_URL`, openrouteservice/HeiGIT, Nominatim, OSRM,
and OpenTopoData can be used by the generated Harbor tool implementations.

Claude can call `aar_provider_status` to see which providers are active without
printing secret values.
