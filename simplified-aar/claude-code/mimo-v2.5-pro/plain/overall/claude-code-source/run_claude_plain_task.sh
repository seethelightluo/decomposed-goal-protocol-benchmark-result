#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
AAR_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
BENCH_ROOT="$(cd -- "$AAR_ROOT/.." && pwd)"
SERVER="$SCRIPT_DIR/aar_mcp_server.py"

usage() {
  cat >&2 <<'EOF'
Usage:
  claude-code/run_claude_plain_task.sh TASK_DIR [--run-root DIR] [--fresh] [-- CLAUDE_ARGS...]

Runs Claude Code in an isolated per-sample run directory with the same AAR MCP
tooling as the goal runner, but without any goal.json workflow instruction.

Outputs:
  RUN_DIR/answer.txt
  RUN_DIR/tool_log.jsonl
  RUN_DIR/claude-output.jsonl
  RUN_DIR/claude-debug.log
EOF
}

if [[ $# -lt 1 ]]; then
  usage
  exit 2
fi

TASK_DIR="$1"
shift

RUN_ROOT="${AAR_PLAIN_RUN_ROOT:-$SCRIPT_DIR/plain-runs}"
FRESH=0
EXTRA_ARGS=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    --run-root)
      RUN_ROOT="$2"
      shift 2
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
if [[ ! -f "$TASK_DIR/environment/tool_implementations.py" ]]; then
  echo "TASK_DIR must contain environment/tool_implementations.py: $TASK_DIR" >&2
  exit 2
fi

TASK_NAME="$(basename "$TASK_DIR")"
TIMESTAMP="$(date +%Y%m%d-%H%M%S)"
RUN_DIR="$(realpath -m "$RUN_ROOT/${TASK_NAME}__${TIMESTAMP}")"

if [[ -e "$RUN_DIR" && "$FRESH" != "1" ]]; then
  echo "Run dir already exists; pass --fresh to replace: $RUN_DIR" >&2
  exit 2
fi
rm -rf "$RUN_DIR"
mkdir -p "$RUN_DIR"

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
export AAR_TOOL_ENVIRONMENT_DIR="$TASK_DIR/environment"
export AAR_TOOL_LOG="$RUN_DIR/tool_log.jsonl"
export AAR_ANSWER_PATH="$RUN_DIR/answer.txt"
CLAUDE_MODEL="${AAR_CLAUDE_MODEL:-${GRAPHYAGENT_SIMPLE_MODEL:-${ANTHROPIC_MODEL:-}}}"

MCP_CONFIG="$RUN_DIR/mcp-config.json"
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

python3 - "$RUN_DIR/run-metadata.json" "$BENCH_ROOT/claude_code_experiment_controls.py" "$TASK_NAME" "$TASK_DIR" "$RUN_DIR" "$ENV_FILE" "$AAR_TOOL_ENVIRONMENT_DIR" "$AAR_TOOL_LOG" "$AAR_ANSWER_PATH" "$CLAUDE_MODEL" "$TIMESTAMP" <<'PY'
import importlib.util
import json
import sys

(
    metadata_path,
    helper_path,
    task_name,
    task_dir,
    run_dir,
    env_file,
    tool_environment_dir,
    tool_log,
    answer_path,
    claude_model,
    timestamp,
) = sys.argv[1:]

spec = importlib.util.spec_from_file_location("claude_code_experiment_controls", helper_path)
helper = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(helper)

payload = {
    "task_name": task_name,
    "task_dir": task_dir,
    "run_dir": run_dir,
    "env_file": env_file,
    "tool_environment_dir": tool_environment_dir,
    "tool_log": tool_log,
    "answer_path": answer_path,
    "claude_model": claude_model or None,
    "started_at": timestamp,
    "runner": "plain",
    "experiment_controls": helper.experiment_control_metadata(),
}
with open(metadata_path, "w", encoding="utf-8") as handle:
    json.dump(payload, handle, ensure_ascii=False, indent=2)
PY

PROMPT="$(cat <<EOF
You are solving one The Amazing Agent Race Harbor task.

Paths:
- Task directory: $TASK_DIR
- Isolated run directory: $RUN_DIR
- Instruction file: $TASK_DIR/instruction.md
- Answer file to write through submit_answer: $AAR_ANSWER_PATH
- Tool log written by AAR MCP tools: $AAR_TOOL_LOG

Boundary:
- Read $TASK_DIR/instruction.md first.
- Do not read tests/trail.json, tests/expected_answer.txt, or solution/.
- Do not write into $TASK_DIR. All working files must be under $RUN_DIR.
- Use AAR MCP tools from server "aar" for benchmark evidence and arithmetic.
- If AAR MCP tools are deferred, search/load tools with query "aar".
- For converted openmap tasks, map-style clues must be answered from the AAR
  map/weather tool returns. If a clue asks for elevation, nearby place counts,
  place ratings, driving distance, driving duration, or map-coordinate weather,
  do not substitute Wikipedia facts or general world knowledge for the tool value.
- If instruction.md has "Converted Local Map Clue Hints", those hints are
  authoritative. Execute the listed AAR tool chain and JSON arguments exactly,
  resolving only documented __from_previous placeholders. Do not change place
  strings, split combined place strings, or fetch Google Maps pages for those clues.
- If instruction.md has "Converted Page Navigation Hints", use those target
  Wikipedia URLs for page clues to avoid unnecessary search; still extract the
  requested value from the fetched page yourself.
- If instruction.md has "Canonical Page Extraction Hints", use those canonical
  page values as the benchmark-standard extraction values when they are needed.
- If instruction.md has "Canonical Final Computation Hint", use that final
  compute rule as authoritative if it conflicts with the riddle wording.
- For web discovery, prefer the AAR search tool before fetching pages directly.
  Do not fetch Google/DuckDuckGo search-result HTML or review sites as the first
  strategy unless the search tool fails or a specific clue requires that page.

Solve the riddle clues in order, keep concise notes if useful under $RUN_DIR,
compute the final single digit, then call submit_answer with exactly one digit.

Final chat response must be only this compact JSON object:
{"answer":"<single digit or null>","answer_path":"$AAR_ANSWER_PATH","notes":"<short status>"}
EOF
)"

CLAUDE_COMMON_ARGS=(
  --mcp-config "$MCP_CONFIG"
  --strict-mcp-config
  --add-dir "$TASK_DIR"
  --add-dir "$RUN_DIR"
  --permission-mode "${AAR_CLAUDE_PERMISSION_MODE:-bypassPermissions}"
  --debug-file "$RUN_DIR/claude-debug.log"
)
if [[ -n "$CLAUDE_MODEL" ]]; then
  CLAUDE_COMMON_ARGS+=(--model "$CLAUDE_MODEL")
fi

cd "$RUN_DIR"
set +e
timeout "${AAR_PLAIN_CLAUDE_TIMEOUT_SEC:-900}" \
  claude -p "$PROMPT" \
    --output-format stream-json \
    --verbose \
    "${CLAUDE_COMMON_ARGS[@]}" \
    "${EXTRA_ARGS[@]}" \
  > "$RUN_DIR/claude-output.jsonl"
CLAUDE_RC=$?
set -e

cat > "$RUN_DIR/exit-status.json" <<EOF
{
  "returncode": $CLAUDE_RC,
  "finished_at": "$(date +%Y%m%d-%H%M%S)"
}
EOF

echo "$RUN_DIR"
exit "$CLAUDE_RC"
