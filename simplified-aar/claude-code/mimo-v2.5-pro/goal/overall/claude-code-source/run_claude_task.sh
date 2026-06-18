#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
AAR_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
SERVER="$SCRIPT_DIR/aar_mcp_server.py"

usage() {
  cat >&2 <<'EOF'
Usage:
  claude-code/run_claude_task.sh TASK_DIR [--print|--interactive] [--fresh] [-- CLAUDE_ARGS...]

Examples:
  claude-code/run_claude_task.sh ../aar-harbor-linear-full/easy-sample_001 --print
  claude-code/run_claude_task.sh ../aar-harbor-dag-full/easy-sample_003 --interactive

Environment overrides:
  AAR_ENV_FILE              Defaults to the-amazing-agent-race/.env
  AAR_TOOL_ENVIRONMENT_DIR  Defaults to TASK_DIR/environment
  AAR_TOOL_LOG              Defaults to TASK_DIR/tool_log.jsonl
  AAR_ANSWER_PATH           Defaults to TASK_DIR/answer.txt
  AAR_CLAUDE_PERMISSION_MODE Defaults to bypassPermissions
EOF
}

if [[ $# -lt 1 ]]; then
  usage
  exit 2
fi

TASK_DIR="$1"
shift

MODE="print"
FRESH=0
EXTRA_ARGS=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    --print)
      MODE="print"
      shift
      ;;
    --interactive)
      MODE="interactive"
      shift
      ;;
    --fresh)
      FRESH=1
      shift
      ;;
    --help|-h)
      usage
      exit 0
      ;;
    --)
      shift
      EXTRA_ARGS+=("$@")
      break
      ;;
    *)
      EXTRA_ARGS+=("$1")
      shift
      ;;
  esac
done

TASK_DIR="$(realpath "$TASK_DIR")"
if [[ ! -f "$TASK_DIR/instruction.md" ]]; then
  echo "TASK_DIR must contain instruction.md: $TASK_DIR" >&2
  exit 2
fi

ENV_FILE="${AAR_ENV_FILE:-$AAR_ROOT/.env}"
if [[ -f "$ENV_FILE" ]]; then
  set -a
  # shellcheck disable=SC1090
  source "$ENV_FILE"
  set +a
fi

export AAR_ROOT
export AAR_ENV_FILE="$ENV_FILE"
export AAR_TASK_DIR="$TASK_DIR"
export AAR_TOOL_ENVIRONMENT_DIR="${AAR_TOOL_ENVIRONMENT_DIR:-$TASK_DIR/environment}"
export AAR_TOOL_LOG="${AAR_TOOL_LOG:-$TASK_DIR/tool_log.jsonl}"
export AAR_ANSWER_PATH="${AAR_ANSWER_PATH:-$TASK_DIR/answer.txt}"
CLAUDE_MODEL="${AAR_CLAUDE_MODEL:-${GRAPHYAGENT_SIMPLE_MODEL:-${ANTHROPIC_MODEL:-}}}"

if [[ ! -f "$AAR_TOOL_ENVIRONMENT_DIR/tool_implementations.py" ]]; then
  echo "AAR tool environment missing tool_implementations.py: $AAR_TOOL_ENVIRONMENT_DIR" >&2
  exit 2
fi

if [[ "$FRESH" == "1" ]]; then
  rm -f "$AAR_TOOL_LOG" "$AAR_ANSWER_PATH"
fi

MCP_CONFIG="$(mktemp "${TMPDIR:-/tmp}/aar-claude-mcp.XXXXXX.json")"
trap 'rm -f "$MCP_CONFIG"' EXIT

python3 - "$MCP_CONFIG" "$AAR_ROOT" "$SERVER" "$AAR_ENV_FILE" "$AAR_TASK_DIR" "$AAR_TOOL_ENVIRONMENT_DIR" "$AAR_TOOL_LOG" "$AAR_ANSWER_PATH" <<'PY'
import json
import os
import sys

config_path, aar_root, server, env_file, task_dir, environment_dir, tool_log, answer_path = sys.argv[1:]
payload = {
    "mcpServers": {
        "aar": {
            "type": "stdio",
            "command": "uv",
            "args": ["run", "--project", aar_root, "python", server],
            "env": {
                "AAR_ROOT": aar_root,
                "AAR_ENV_FILE": env_file,
                "AAR_TASK_DIR": task_dir,
                "AAR_TOOL_ENVIRONMENT_DIR": environment_dir,
                "AAR_TOOL_LOG": tool_log,
                "AAR_ANSWER_PATH": answer_path,
                "ALL_PROXY": "",
                "all_proxy": "",
                "HTTP_PROXY": os.environ.get("HTTP_PROXY") or os.environ.get("http_proxy", ""),
                "HTTPS_PROXY": os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy", ""),
                "NO_PROXY": os.environ.get("NO_PROXY") or os.environ.get("no_proxy", ""),
                "http_proxy": os.environ.get("http_proxy") or os.environ.get("HTTP_PROXY", ""),
                "https_proxy": os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY", ""),
                "no_proxy": os.environ.get("no_proxy") or os.environ.get("NO_PROXY", ""),
            },
        }
    }
}
with open(config_path, "w", encoding="utf-8") as handle:
    json.dump(payload, handle, indent=2)
PY

PROMPT="$(cat <<EOF
You are solving a The Amazing Agent Race Harbor task.

Task directory: $TASK_DIR
Answer file: $AAR_ANSWER_PATH
Tool log: $AAR_TOOL_LOG

Read instruction.md first. Do not read tests/trail.json, tests/expected_answer.txt, or solution/.
Use the MCP server named "aar" for AAR benchmark tools:
fetch_webpage, serper_search, maps_geocode, maps_reverse_geocode, maps_elevation,
maps_distance_matrix, maps_directions, maps_search_places, maps_place_details,
countries_population, countries_area, weather_historical, weather_forecast,
python_execute_code.

The server loads local search and map backend settings from $ENV_FILE. You may
call aar_provider_status first if you need to confirm configured providers.
If the AAR MCP tools are deferred and not immediately visible, search/load tools
with query "aar" before attempting the puzzle.

Follow the riddle clues in order, keep concise notes, compute the final single
digit passcode, then call submit_answer with exactly one digit. In your final
response, print only that digit.
EOF
)"

CLAUDE_COMMON_ARGS=(
  --mcp-config "$MCP_CONFIG"
  --strict-mcp-config
  --add-dir "$TASK_DIR"
  --permission-mode "${AAR_CLAUDE_PERMISSION_MODE:-bypassPermissions}"
)
if [[ -n "$CLAUDE_MODEL" ]]; then
  CLAUDE_COMMON_ARGS+=(--model "$CLAUDE_MODEL")
fi

cd "$TASK_DIR"
if [[ "$MODE" == "interactive" ]]; then
  exec claude "${CLAUDE_COMMON_ARGS[@]}" "${EXTRA_ARGS[@]}" "$PROMPT"
else
  exec claude -p "$PROMPT" --output-format stream-json "${CLAUDE_COMMON_ARGS[@]}" "${EXTRA_ARGS[@]}"
fi
